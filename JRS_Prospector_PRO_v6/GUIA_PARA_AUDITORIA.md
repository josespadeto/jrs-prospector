# JRS Prospector 4.5 — pacote para auditoria independente

## Objetivo

Auditar tecnicamente o JRS Prospector 4.5 sem modificar o código durante a primeira análise. A ferramenta pesquisa empresas, monta um dossiê, consulta um modelo de IA e classifica oportunidades, procurando excluir negócios com presença digital moderna.

## Arquivos principais

- `app/main.py`: backend FastAPI, pesquisa, análise de sites, integração com provedores de IA e geração do relatório.
- `app/static/index.html`: interface completa em HTML, CSS e JavaScript.
- `bootstrap.py`, `abrir.py`: inicialização e abertura local.
- `INICIAR_WINDOWS.bat`, `INICIAR_WINDOWS_POWERSHELL.ps1`, `REPARAR_WINDOWS.bat`: execução no Windows.
- `iniciar_linux.sh`: execução no Linux.
- `requirements.txt`: dependências Python.
- `README.md`: instalação, uso e limitações declaradas.
- `AUDITORIA_V4.json`: registro interno de verificações da versão.

## Solicitação ao auditor

Analise o código real, citando arquivo, função e trecho relevante para cada conclusão. Separe claramente:

1. falhas comprovadas;
2. riscos prováveis;
3. limitações assumidas do protótipo;
4. sugestões opcionais.

Avalie principalmente:

- precisão da pesquisa e risco de empresas inventadas, desatualizadas ou duplicadas;
- interpretação de HTTP 403, 404 e 500;
- capacidade real de distinguir site moderno, site limitado e ausência de site;
- validação de telefone, Instagram, domínio, identidade e localização;
- qualidade das evidências e rastreabilidade das fontes;
- parsing e validação da resposta dos modelos Qwen, DeepSeek e Claude;
- timeouts, repetição, fallback, limites e mensagens de erro;
- segurança das credenciais e dos arquivos locais;
- possíveis SSRF, XSS, injeção de prompt, exposição de dados e URLs perigosas;
- concorrência, consumo de memória, bloqueios da interface e desempenho;
- compatibilidade Windows e Linux;
- acessibilidade, responsividade e clareza da interface;
- exportação, persistência, reprodutibilidade e logs;
- dependências, licenças e facilidade de instalação;
- cobertura de testes automatizados inexistente ou insuficiente.

## Testes mínimos sugeridos

1. Executar sem credencial e avaliar a mensagem apresentada.
2. Executar com credencial inválida e credencial válida.
3. Pesquisar um nicho real em uma cidade conhecida e conferir manualmente cada lead.
4. Repetir a mesma pesquisa e medir consistência e duplicidades.
5. Testar empresas com site moderno, site antigo, página de rede social, domínio fora do ar, HTTP 403 e HTTP 500.
6. Testar entradas vazias, longas, caracteres especiais e conteúdo potencialmente malicioso.
7. Testar indisponibilidade, lentidão e resposta incompleta do provedor de IA.
8. Verificar se uma credencial pode aparecer em tela, log, exceção, arquivo exportado ou resposta HTTP.
9. Testar a interface em 360 px, 768 px e desktop.
10. Confirmar se a tabela final contém somente empresas reais, únicas, localizadas e com contato verificável.

## Formato desejado do relatório

Para cada achado, informar: severidade, evidência, efeito para o usuário, forma de reprodução e correção recomendada. Encerrar com uma lista priorizada em `crítico`, `alto`, `médio` e `baixo`, sem atribuir recursos que o código não possui.

## Observação de segurança

Este pacote não inclui tokens ou chaves reais. O auditor também não deve inserir credenciais no relatório nem publicar arquivos de configuração pessoais gerados durante os testes.
