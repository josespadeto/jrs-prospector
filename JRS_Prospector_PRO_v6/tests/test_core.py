import unittest
from unittest.mock import patch
from pathlib import Path

import httpx
from fastapi import HTTPException

from app.main import (
    _answer_entity_keys,
    _audit_site,
    _filter_previous_sources,
    _reconcile_company_presence,
    _same_business,
    _search_web,
    _source_keys,
    _validate_model_answer,
    SearchPayload,
)


def response(status: int, url: str = "https://empresa.example/") -> httpx.Response:
    request = httpx.Request("GET", url)
    return httpx.Response(status, request=request, headers={"content-type": "text/html"}, text="<html></html>")


class AuditHttpStatusTests(unittest.TestCase):
    def test_403_requires_manual_verification(self):
        with patch("app.main._fetch_public_html", return_value=(response(403), "https://empresa.example/")):
            result = _audit_site({"url": "https://empresa.example/"})
        self.assertEqual(result["classification"], "MANUAL")

    def test_404_is_opportunity(self):
        with patch("app.main._fetch_public_html", return_value=(response(404), "https://empresa.example/")):
            result = _audit_site({"url": "https://empresa.example/"})
        self.assertEqual(result["classification"], "OPORTUNIDADE")

    def test_500_is_opportunity(self):
        with patch("app.main._fetch_public_html", return_value=(response(500), "https://empresa.example/")):
            result = _audit_site({"url": "https://empresa.example/"})
        self.assertEqual(result["classification"], "OPORTUNIDADE")


class DeterministicValidationTests(unittest.TestCase):
    def setUp(self):
        self.qualified = [{"title": "Empresa Exemplo", "url": "https://empresa.example/", "snippet": "(61) 99999-0000 @empresa"}]
        self.blocked = [{"title": "Empresa Moderna", "url": "https://moderna.example/", "snippet": ""}]

    def test_accepts_table_linked_to_audited_source(self):
        answer = "| Código | Nome | Fonte |\n|---|---|---|\n| 1 | Empresa Exemplo | FONTE 1 |\n\nAPROVADOS: 1"
        _validate_model_answer(answer, self.qualified, self.blocked)
        keys = _answer_entity_keys(answer, self.qualified)
        self.assertIn("host:empresa.example", keys)

    def test_rejects_unknown_source_number(self):
        answer = "| Código | Nome | Fonte |\n|---|---|---|\n| 1 | Outra | FONTE 9 |"
        with self.assertRaises(HTTPException):
            _validate_model_answer(answer, self.qualified, self.blocked)

    def test_rejects_blocked_candidate(self):
        answer = "| Código | Nome | Fonte |\n|---|---|---|\n| 1 | Empresa Moderna | FONTE 1 |"
        with self.assertRaises(HTTPException):
            _validate_model_answer(answer, self.qualified, self.blocked)

    def test_rejects_unaudited_url(self):
        answer = "| Código | Nome | Site | Fonte |\n|---|---|---|---|\n| 1 | Outra | https://outra.example/ | FONTE 1 |"
        with self.assertRaises(HTTPException):
            _validate_model_answer(answer, self.qualified, self.blocked)


class DeduplicationTests(unittest.TestCase):
    def test_filters_previous_host_phone_and_instagram(self):
        item = {"title": "Empresa Exemplo", "url": "https://empresa.example/", "snippet": "(61) 99999-0000 @empresa"}
        keys = sorted(_source_keys(item))
        self.assertEqual(_filter_previous_sources([item], keys), [])

    def test_recognizes_same_company_across_official_site_and_facebook(self):
        facebook = {"title": "Ótica Versátil | Brasília - Facebook", "url": "https://facebook.com/oticaversatil", "snippet": ""}
        official = {"title": "Óticas Versatil | Site Oficial", "url": "https://opticaversatil.com.br/", "snippet": ""}
        self.assertTrue(_same_business(facebook, official))

    def test_rejects_same_name_when_public_phones_conflict(self):
        first = {"title": "Ótica Versátil", "url": "https://facebook.com/otica1", "snippet": "(61) 99999-1111"}
        second = {"title": "Ótica Versátil", "url": "https://oticaversatil.example/", "snippet": "(61) 98888-2222"}
        self.assertFalse(_same_business(first, second))

    def test_removes_social_lead_when_modern_official_site_exists(self):
        social = {"title": "Ótica Versátil | Facebook", "url": "https://facebook.com/oticaversatil", "snippet": "", "audit": {"classification": "TERCEIRO", "signals": [], "problems": []}}
        official = {"title": "Óticas Versatil | Site Oficial", "url": "https://opticaversatil.com.br/", "snippet": "", "audit": {"classification": "MODERNO_DESCARTAR", "signals": ["viewport móvel"], "problems": []}}
        kept, excluded, manual, removed = _reconcile_company_presence([social], [official], [])
        self.assertEqual(kept, [])
        self.assertEqual(manual, [])
        self.assertEqual(removed, 1)
        self.assertEqual(excluded[-1]["audit"]["classification"], "MODERNO_RELACIONADO")


class SearchFallbackTests(unittest.TestCase):
    @patch("app.main.DDGS")
    def test_uses_next_backend_after_no_results_error(self, ddgs):
        first = ddgs.return_value.text
        first.side_effect = [RuntimeError("No results found"), [{
            "title": "Empresa Exemplo",
            "href": "https://empresa.example/",
            "body": "Contato em Brasília",
        }]]
        sources, query_count = _search_web(SearchPayload(
            cidade="Brasília", uf="DF", nicho="clínica"
        ))
        self.assertEqual(query_count, 4)
        self.assertEqual(sources[0]["url"], "https://empresa.example/")
        self.assertGreaterEqual(first.call_count, 2)

    @patch("app.main._search_html_provider")
    @patch("app.main.DDGS")
    def test_uses_independent_html_layer_when_all_ddgs_backends_fail(self, ddgs, html_search):
        ddgs.return_value.text.side_effect = RuntimeError("No results found")
        html_search.return_value = [{
            "title": "Clínica Local",
            "href": "https://clinica.example/",
            "body": "Clínica em Brasília",
        }]
        sources, _ = _search_web(SearchPayload(
            cidade="Brasília", uf="DF", nicho="clínica"
        ))
        self.assertEqual(sources[0]["url"], "https://clinica.example/")
        html_search.assert_called()


class DirectClientSelectionTests(unittest.TestCase):
    def test_interface_selects_company_name_and_exposes_information_action(self):
        html = (Path(__file__).parents[1] / "app" / "static" / "index.html").read_text(encoding="utf-8")
        self.assertIn("enableLeadSelection", html)
        self.assertIn("Buscar informações deste cliente", html)
        self.assertIn("clique diretamente no nome da empresa", html)


class NicheSelectorTests(unittest.TestCase):
    def test_has_predefined_niches_and_custom_option(self):
        html = (Path(__file__).parents[1] / "app" / "static" / "index.html").read_text(encoding="utf-8")
        self.assertIn("<option>Chaveiro</option>", html)
        self.assertIn("<option>Odontologia</option>", html)
        self.assertIn("Outro nicho — digitar", html)
        self.assertIn("function nichoValue()", html)


if __name__ == "__main__":
    unittest.main()
