# JRS Prospector

Ferramenta **local** de pesquisa e validação de leads para criação de sites:
busca empresas por nicho e cidade, examina o site atual de cada uma antes da
análise por IA, cruza nome e telefone entre fontes, separa prioridade de
oportunidade e confiança da evidência e exporta a Ficha Mestre do cliente
escolhido em JSON.

> **Não roda no GitHub Pages.** O motor é um servidor Python local (FastAPI,
> em `JRS_Prospector_PRO_v6/app/main.py`) e as chaves de IA ficam guardadas na
> sua máquina. O Pages hospeda só arquivos estáticos: a página inicial do
> repositório (`index.html` na raiz) é a porta de entrada com o download e as
> instruções, e a interface em `JRS_Prospector_PRO_v6/app/static/index.html`
> só pesquisa com o servidor local rodando (ela chama `/api/status`,
> `/api/config` e `/api/search`).

## Como rodar

### Linux

```bash
cd JRS_Prospector_PRO_v6
chmod +x iniciar_linux.sh
./iniciar_linux.sh
```

### Windows

Extraia em uma pasta nova e dê duplo clique em
`JRS_Prospector_PRO_v6/INICIAR_WINDOWS.bat`.

Na primeira execução as dependências são instaladas automaticamente e o
painel abre no navegador em endereço local (`127.0.0.1`, portas 8765–8775).
Mantenha a janela do terminal aberta durante o uso.

## Estrutura

- `index.html` (raiz) — página de entrada publicada no GitHub Pages.
- `JRS_Prospector_PRO_v6/` — a ferramenta: servidor, interface, inicializadores
  e testes. O guia completo está no `README.md` dentro dessa pasta.
