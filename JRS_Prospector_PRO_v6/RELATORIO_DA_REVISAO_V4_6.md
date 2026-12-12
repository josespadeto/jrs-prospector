# JRS Prospector 4.6 — relatório da revisão

## Correções incorporadas

- Links de fontes são criados com API do DOM, protocolo restrito a HTTP/HTTPS e `textContent`.
- O renderizador simples de Markdown também escapa aspas em texto e atributos.
- HTTP 401, 403, 407 e 429 passam para verificação manual.
- HTTP 404, 410 e 5xx permanecem como sinais objetivos de oportunidade.
- Toda linha aprovada pela IA precisa citar uma `FONTE N` existente no dossiê auditado.
- Respostas com URL não auditada, fonte inexistente ou candidato bloqueado são recusadas integralmente.
- Claude não acrescenta buscas próprias ao resultado final; utiliza o mesmo dossiê pré-auditado dos demais provedores.
- Títulos e trechos da web são delimitados como dados externos não confiáveis no prompt.
- A deduplicação entre lotes usa chaves persistentes de domínio, nome, telefone e Instagram.
- A condição redundante em `_qualify_sources` foi removida.
- O inicializador informa a possível ausência de `python3-venv`/`python3-pip`, verifica `requirements.txt`, tolera falha de gravação do marcador e aguarda o encerramento do processo.
- Imports não utilizados foram removidos de `bootstrap.py`.

## Verificações executadas

- Compilação de `app/main.py`, `bootstrap.py` e `abrir.py`.
- Instalação limpa das dependências declaradas em ambiente virtual isolado.
- Oito testes automatizados aprovados.
- Teste local das rotas `/` e `/api/status`: HTTP 200; versão declarada 4.6.

## Limites ainda existentes

- Não houve chamada real aos provedores de IA nesta validação, pois nenhuma credencial foi incorporada ao pacote.
- A proteção contra SSRF bloqueia endereços não públicos e revalida redirecionamentos, mas não implementa pinagem completa de DNS/IP contra um ataque avançado de DNS rebinding.
- As credenciais continuam armazenadas em arquivo local com permissões restritas; não foi adicionado cofre nativo do Windows/Linux nesta versão.
- Ainda não existe cancelamento cooperativo de uma pesquisa já enviada ao provedor.
- A cobertura principal continua baseada no mecanismo DDGS; novas fontes de descoberta não foram adicionadas sem antes definir regras de qualidade e licenciamento.

Esses limites não são apresentados como recursos concluídos. A versão 4.6 prioriza correções que afetam diretamente a confiabilidade dos leads e a segurança da execução local.
