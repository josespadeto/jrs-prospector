# JRS Prospector v5.4 — Validação de Identidade e Site Oficial

## Correção principal da v5.4

Esta versão corrige falsos positivos de empresas classificadas como “sem site”.

- A pesquisa agora procura também pelo **site oficial** do negócio.
- Nome e telefone são cruzados entre site, Facebook, Instagram e diretórios.
- Quando uma rede social pertence à mesma empresa que possui site próprio, ela deixa de ser apresentada como oportunidade sem site.
- O dossiê tenta localizar e usar o site oficial mesmo quando o resultado selecionado veio de uma rede social ou diretório.
- A ausência de um domínio nos resultados não é tratada como prova de que a empresa não possui site.
- Casos sem confirmação são identificados como **SITE PRÓPRIO NÃO LOCALIZADO — EXIGE VERIFICAÇÃO MANUAL**.
- O painel informa quantas duplicatas foram associadas a um site próprio e removidas das oportunidades.

> Importante: nenhum mecanismo de pesquisa garante sozinho que uma empresa não possui site. Confirme manualmente no Google Maps e no Google antes de abordar o cliente com essa afirmação.

## Base preservada da v5.3

## Correção de abertura da v5.3

Esta revisão corrige três causas de confusão entre a v5.2 e a v5.3:

- o launcher agora reutiliza somente uma instância que responda explicitamente como **versão 5.3**;
- a URL aberta no navegador recebe um marcador de versão/lançamento para impedir reaproveitamento silencioso de uma aba antiga;
- a sessão do navegador usa uma chave própria da v5.3, evitando restaurar dados salvos pela v5.2;
- a página principal é servida com política `no-cache/no-store`.

## Lista de nichos da v5.3

- Clique no campo **Nicho / atividade** para abrir a lista completa.
- As opções estão organizadas por saúde, serviços técnicos, automóveis, beleza, alimentação, serviços profissionais, educação e comércio.
- Se a atividade não estiver cadastrada, escolha **Outro nicho — digitar** e informe livremente o termo desejado.
- O nicho selecionado permanece salvo durante a sessão e também aparece corretamente na pesquisa exportada.

## Correção estrutural da v5.3

- Pacote e pasta têm nomes novos para não se misturarem às versões 5.0/5.0.1.
- O atalho passa a se chamar **JRS Prospector 5.3**.
- Além dos mecanismos agregados, existe uma segunda camada independente de pesquisa direta.
- A identificação 5.3 aparece no navegador, no servidor, nos inicializadores e no diagnóstico.
- O nome de cada empresa aprovada fica destacado em verde e pode ser clicado diretamente.
- A linha escolhida recebe destaque e mostra o painel **Cliente selecionado**.
- O botão **Buscar informações deste cliente** aparece imediatamente após a seleção.

## Correção v5.0.1

- A resposta vazia de um único provedor não encerra mais toda a pesquisa.
- O JRS tenta automaticamente mecanismos e regiões alternativas.
- A mensagem final agora orienta como ampliar os critérios quando nenhuma fonte pública é encontrada após todas as tentativas.

## Novidade da v5.0

O mecanismo de busca de informações agora faz parte do próprio JRS Prospector. Não é necessário abrir uma segunda ferramenta.

Fluxo de uso:

1. Faça a prospecção normalmente.
2. Na tabela de resultados, clique diretamente no nome da empresa destacado em verde.
3. Confira a linha marcada e o painel **Cliente selecionado**.
4. Clique em **Buscar informações deste cliente**.
5. Aguarde a coleta e a organização dos dados públicos disponíveis.
6. Confira a confiança, os conflitos e os campos ausentes antes de usar os dados.
7. Clique em **Exportar Ficha Mestre** para salvar o resultado em JSON UTF-8.

O dossiê procura nome, categoria, descrição, telefones, WhatsApp, endereço, horário, e-mail, redes sociais, serviços, profissionais, logotipo, imagens e páginas que sustentam os dados. Quando o site permite acesso, o sistema examina a página principal e páginas internas relevantes. Quando uma fonte bloqueia a consulta, o JRS entrega apenas um dossiê parcial, claramente marcado para revisão, sem inventar informações.

> Regra de segurança: dado encontrado não significa dado confirmado. Revise conflitos e valide com o cliente antes de publicar um site.

## Novidades da v4.6

- HTTP 401/403/407/429 agora exige verificação manual; não é tratado como site quebrado.
- Cada lead devolvido pela IA precisa apontar para uma `FONTE N` previamente auditada.
- Respostas que reinserem sites modernos, inconclusivos ou URLs não auditadas são recusadas.
- Claude usa somente o dossiê produzido pelo JRS; novas URLs não auditadas não entram no resultado.
- Deduplicação persistente por domínio, nome, telefone e Instagram entre lotes.
- Links externos são criados de forma segura pela interface, sem interpolação de HTML.
- Inicialização Linux orienta sobre `python3-venv`/`python3-pip` quando necessário.
- Testes automatizados cobrem códigos HTTP, validação pós-IA e deduplicação.
- Instaladores criam um ícone de abertura no Windows e no menu de aplicativos do Linux.

## Criar o botão de abertura

### Windows

Execute uma única vez `INSTALAR_ATALHO_WINDOWS.bat`. Ele chama `criar_atalho_windows.ps1`, confirma a criação e informa na tela os dois locais usados. Será criado o ícone **JRS Prospector** na Área de Trabalho e no menu Iniciar. Nas próximas vezes, abra pelo ícone.

### Linux

Execute uma única vez:

```bash
chmod +x instalar_atalho_linux.sh
./instalar_atalho_linux.sh
```

Depois procure por **JRS Prospector** no menu de aplicativos.

## Base preservada da v4.5

- abre e examina os sites encontrados antes da análise por IA;
- exclui da lista principal sites com sinais fortes de estrutura moderna, responsividade e contato acessível;
- mantém sites com deficiências técnicas objetivas;
- não aprova casos inconclusivos apenas para completar a quantidade solicitada;
- mostra quantos resultados foram examinados, descartados e qualificados;
- protege a auditoria contra endereços locais/privados e redirecionamentos inseguros.

## Correção da v4.4

- remove o limite rígido de 110 segundos;
- prioriza modelos diretos e mais rápidos, evitando modelos de raciocínio prolongado;
- reduz o dossiê e a saída sem retirar as fontes essenciais;
- permite até cinco minutos para o provedor concluir;
- preserva os critérios preenchidos quando o provedor não responde.

## Correção da v4.3

- substitui o modelo Qwen 2.5 que deixou de ser aceito por provedores habilitados em algumas contas;
- consulta os modelos atuais do roteador da Hugging Face;
- tenta automaticamente alternativas da mesma família;
- orienta habilitar um Inference Provider quando nenhuma alternativa estiver disponível.

## Novidade da v4.2

- Qwen e DeepSeek por um token da Hugging Face.
- Claude/Anthropic continua disponível.
- Qwen e DeepSeek não fingem pesquisar: o JRS executa uma metapesquisa web local, reúne títulos, endereços e trechos públicos e envia esse dossiê ao modelo.
- A resposta mostra as fontes encontradas e exige verificação manual quando o trecho público não é suficiente.
- A credencial escolhida fica salva localmente em `.jrs_config.json`, com acesso restrito ao usuário do Windows quando suportado.

Na primeira abertura após a atualização, o instalador acrescentará automaticamente o componente `ddgs` usado na pesquisa web.

## Principais melhorias da v4.1
- detecção do Python pelo inicializador oficial `py -3` e, como alternativa, por `python`;
- prevenção de duas instâncias do JRS abertas ao mesmo tempo;
- modelo padrão corrigido para `claude-sonnet-4-20250514`;
- sessão e resultados preservados no navegador local;
- exportação da pesquisa em TXT;
- central de mensagens para empresas com site e sem site;
- encerramento seguro pelo próprio painel;
- reparador do ambiente Python para Windows;
- remoção de arquivos temporários do pacote.

## Por que esta versão existe
A v3.3 falhava no Windows com:

`'""' não é reconhecido como um comando interno...`

A causa era a expansão de `%VPY%` dentro de um bloco `if (...)` do CMD.
A variável era definida e usada dentro do mesmo bloco; o CMD expandia `%VPY%`
antes da execução do `set`, portanto o comando virava `"" -m pip ...`.

## Mudança arquitetural
A v4 remove do arquivo `.bat` toda a lógica de:
- criação de `.venv`;
- instalação via pip;
- composição de caminhos;
- ativação de ambiente virtual;
- inicialização do Uvicorn.

O `.bat` agora só chama `python bootstrap.py`.

O `bootstrap.py` usa Python para:
1. criar o `.venv` com `venv.EnvBuilder`;
2. localizar o Python do `.venv`;
3. instalar/verificar dependências usando `subprocess` com lista de argumentos;
4. iniciar `abrir.py`.

Isso evita a maior parte dos problemas de quoting do CMD em caminhos com:
- espaços;
- acentos;
- OneDrive;
- nomes longos.

## Inicialização do navegador
O `abrir.py`:
1. escolhe porta livre de 8765 a 8775;
2. inicia Uvicorn;
3. testa `/api/status`;
4. só abre o navegador quando o servidor responde.

## Logs
- `jrs_bootstrap.log`
- `jrs_server.log`

Se houver erro, envie esses dois arquivos.

## Windows
1. Extraia o ZIP em uma pasta nova.
2. Dê duplo clique em `INICIAR_WINDOWS.bat`.
3. Na primeira execução haverá instalação de dependências.
4. Depois o navegador deve abrir automaticamente.

## Linux
`chmod +x iniciar_linux.sh`
`./iniciar_linux.sh`

## API
Na interface, clique em **Configurar ferramenta de IA** e escolha:

- **Qwen** ou **DeepSeek**: cole um token Hugging Face que comece com `hf_` e tenha permissão para Inference Providers.
- **Claude**: cole uma API key Anthropic que comece com `sk-ant-`.

O campo da credencial pode ficar vazio nas próximas alterações de ferramenta se a chave correspondente já estiver salva.

## Windows — uso normal
1. Extraia todo o ZIP para uma pasta nova.
2. Dê duplo clique em `INICIAR_WINDOWS.bat`.
3. Na primeira execução, aguarde a instalação das dependências.
4. O painel será aberto automaticamente no navegador.
5. Mantenha a janela preta aberta durante o uso.

O sistema aceita tanto o inicializador `py` quanto o comando `python`, o que melhora a compatibilidade com instalações atuais do Python para Windows.

## Windows — reparação
Se uma atualização do Python ou uma instalação interrompida impedir a abertura:
1. execute `REPARAR_WINDOWS.bat`;
2. confirme a reparação;
3. aguarde a recriação do ambiente local.

A reparação remove somente o ambiente `.venv` e os logs. A configuração da API é preservada.

## Novos recursos do painel
- **Mensagens de abordagem:** sequência para empresa sem site e empresa com site.
- **Exportar pesquisa:** salva os resultados em arquivo TXT.
- **Nova pesquisa:** limpa a sessão atual após confirmação.
- **Encerrar JRS:** encerra o servidor local e permite fechar a aba.

## Segurança
- O servidor escuta somente em `127.0.0.1` e não fica acessível pela rede externa.
- A chave permanece no computador no arquivo `.jrs_config.json`.
- Não compartilhe o ZIP depois de configurar a chave.
- Verifique manualmente os dados antes de abordar qualquer empresa.
