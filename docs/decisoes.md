# Registo de decisões

Porque é que o site é como é. Antes de mudar alguma destas coisas, ler a razão; se a decisão mudar, acrescentar uma entrada nova (não apagar a antiga) com a data e o motivo.

Formato: **decisão**: razão. *(data, pull request quando existe)*

## Arquitetura

- **Site estático sem build e sem Jekyll** (`.nojekyll`): três páginas HTML, um CSS e dois scripts pequenos. Nada para compilar nem dependências para atualizar; o GitHub Pages serve os ficheiros tal como estão. *(19-11-2026)*
- **Duas línguas em páginas separadas** (`/` e `/en/`) com a mesma estrutura: mais simples do que traduzir no browser e indexável pelo Google em cada língua (`hreflang`, sitemap). A verificação obriga a terem os mesmos cartões e links. *(19-11-2026)*
- ~~**Tema Catppuccin** (Latte no claro, Mocha no escuro), seguindo a preferência do sistema; o bloco de terminal é sempre Mocha, de propósito.~~ *(19-11-2026; substituída a 23-11-2026, ver "Design")*
- **Sem domínio próprio**: fica em `lcmadeira.github.io` por decisão do autor. *(23-11-2026)*
- **CSS e JS com `?v=` do conteúdo** (início do SHA-256), verificado pelo `check-site.py`: o GitHub Pages guarda-os 10 minutos em cache e, sem versão, o browser juntava HTML novo com CSS antigo (no #44 a página apareceu partida). `--fix-versions` atualiza as três páginas. *(26-11-2026, #46)*

## Conteúdo

- **Tom técnico e nominal nos cartões** ("Extração automática de…", não "Descarrega… sozinho"); cada "Objetivo" começa por verbo, nas duas línguas. *(23-11-2026, #14 e #28)*
- **Frase do topo**: "Automação de processos, monitorização de operações e infraestrutura self-hosted." Escolhida entre três opções por ser nominal como os cartões. Está repetida em vários sítios (ver `docs/manutencao.md`). *(23-11-2026, #20)*
- **Projetos do trabalho descritos de forma genérica**: sem setor, equipa, plataforma, origem dos dados nem horários, para não expor ferramentas internas. O grupo chama-se "Automação operacional". *(23-11-2026, #26)*
- **Lista de serviços (`ls -F apps/`) sem peças de infraestrutura ou administração do servidor**: um site público não ganha nada com o detalhe da arquitetura de segurança. O número do topo conta só os serviços. *(23-11-2026, #27)*
- **Termos técnicos exatos**: "sem suporte CORS" (confirmado no README do repositório `dash`) e "SMART" (confirmado pelo autor). *(23-11-2026, #29)*
- **Chaves do fastfetch em inglês nas duas páginas**: é uma imitação do comando real, que as mostra em inglês. *(23-11-2026, #19)*
- **Bandeira de Portugal em SVG**, não em emoji: o emoji de bandeira não aparece no Windows (mostra "PT"). *(23-11-2026, #19)*
- **"self-hosted" com `<span class="nw">`**: evita que a palavra parta no hífen. *(23-11-2026, #20 e #30)*
- **Email público de contacto**: só o do botão do topo, declarado em `PUBLIC_EMAIL` no `check-site.py`; qualquer outro email publicado faz falhar a verificação. *(23-11-2026, #18)*

## Design

- **Sistema visual do Painel Pessoal** (`lcmadeira.github.io/dash`): fundo quase preto em três níveis (fundo, superfície, cartão), texto em três níveis, azul `#6EA8FE` para interação e destaque, verde, âmbar e vermelho só com significado (recente, aviso, erro); letra Inter; pílulas arredondadas para selos, tecnologias e estado; etiquetas em maiúsculas espaçadas. O autor preferia este estilo ao Catppuccin: o portfólio e o projeto em destaque ficam com a mesma identidade. *(23-11-2026, #32)*
- **`~ $ whoami` no topo, em destaque** (letra monoespaçada, `~` a azul): dá o tom técnico e liga ao terminal de "O que uso". Foi trocado por uma etiqueta "Portfólio · Évora, Portugal" ao adotar o estilo do painel e reposto a pedido do autor; Évora fica no rodapé. *(23-11-2026, #33)*
- **Só tema escuro**, como o painel: um segundo tema duplicava o trabalho de cada alteração visual sem ganho claro para um portfólio técnico. `color-scheme: dark` e uma única `theme-color`. *(23-11-2026, #32)*
- **Ícone LM desenhado com traços** (`favicon.svg`), sem depender de letra instalada: L claro e M azul sobre o cartão escuro; legível a 16 px. Os PNG e o ICO são gerados a partir do SVG. O logótipo do fastfetch em "O que uso" é o mesmo ficheiro, para haver uma só marca. *(23-11-2026, #32 e #35)*
- **Paleta do fastfetch** com as cores do sistema visual, em vez das 14 do Catppuccin. *(23-11-2026, #32)*
- **Frase do topo com `text-wrap: balance`**: as linhas ficam com tamanho parecido e nenhuma palavra fica sozinha na última ("self-hosted." ficava). *(23-11-2026, #34)*
- **Sem selo "Privado" nos cartões**: a introdução da secção já o diz, e o selo repetido criava ruído e partia títulos. *(23-11-2026, #15)*
- **Verde só para estado** (atividade recente); o rodapé de cada cartão (horário/contexto) é texto neutro. *(23-11-2026, #15)*
- **Ícone de traço por cartão**, desenhado à mão em SVG (sem bibliotecas), para distinguir os grupos de relance. *(23-11-2026, #16)*
- **Números no topo** à direita em ecrã largo, por baixo no telemóvel; os que podem ser verificados são-no (`data-count`). *(23-11-2026, #16, #17, #19)*
- **Só dois números no topo** (projetos e serviços self-hosted): "3 backups diários" e "30 s de atualização do painel" saíram a 11-12-2026, porque diziam pouco a quem visita e eram os únicos que não se verificavam automaticamente. *(11-12-2026)*
- **Contraste medido pela fórmula WCAG** em todas as combinações de cores; o texto mais fraco (`--t3`) tem pelo menos 5,6:1 sobre o cartão. As bordas dos cartões ficam abaixo de 3:1 de propósito: são decorativas. *(23-11-2026, #17; refeito com o sistema visual novo)*
- **Auditoria Lighthouse na CI, com acessibilidade a 100 obrigatória**: o contraste era verificado por cálculo e a estrutura à mão; o Lighthouse (que usa o axe) apanha regressões em cada pull request. Desempenho só como aviso, porque varia com a máquina da CI. A primeira execução encontrou links demasiado juntos no terminal de "O que uso" (alvo de toque abaixo de 24 px, WCAG 2.5.8), corrigido com `min-height: 24px`. Lighthouse preferido ao axe isolado: cobre também boas práticas, SEO e desempenho com uma só ferramenta. *(26-11-2026, #38)*
- **Frase do topo numa só linha em ecrã largo, nas duas línguas**: com `max-width: 40rem` só a inglesa cabia (a portuguesa tem ~676 px e partia-se em duas mesmo com espaço). Passou a `46rem`, e o espaço entre a frase e os números de `3rem` para `2.25rem`, para caber a partir de ~1120 px de janela; abaixo disso continua equilibrada em duas linhas. *(26-11-2026, #43)*
- **Sem faixa de captura por baixo dos cartões**: experimentada no #44 (captura do Homelab Control com dados fictícios, largura total da grelha) e retirada a pedido do autor no mesmo dia; não repetir este formato. *(26-11-2026, #45)*
- **Capturas dentro de cada cartão, com dados inventados**: os nove projetos privados (Monitor de SLA, Painel de operação, Indicador de serviço, Servidor doméstico, Automação do servidor, Homelab Control, Inbox Assistant, Radar X e buffer-cli, este um terminal com dados inventados) têm uma miniatura 16:9, com um detalhe do painel (legível no tamanho do cartão) e a página inteira ao clicar, no próprio cartão (clique para ampliar), em vez da faixa de largura total do #44. As imagens são páginas desenhadas de raiz (`scripts/capturas-ficticias.py`), não capturas dos projetos reais, para não haver risco de expor nomes, endereços ou métricas; as imagens trazem a nota «Imagem ilustrativa» (legenda por baixo da miniatura e rodapé na página inteira) para não passarem pelo ecrã verdadeiro. *(02-12-2026)*

## Privacidade, segurança e confiança

- **Estatísticas: Cloudflare Web Analytics**: sem cookies, dados agregados, conta Cloudflare já existente. Self-hosting no servidor de casa foi rejeitado (o servidor desliga-se à noite e não está exposto à Internet). *(23-11-2026, #21)*
- **CSP por meta tag e sem scripts ou estilos embutidos**: o GitHub Pages não permite cabeçalhos HTTP próprios; a meta tag é a alternativa. `frame-ancestors` não funciona em meta tag, fica de fora. *(23-11-2026, #24)*
- **GitHub Actions fixadas por SHA** e atualizadas pelo Dependabot: uma tag pode ser movida, um SHA não. *(23-11-2026, #24)*
- **Regra do `master`: proíbe apagar e reescrever à força, mas não obriga a pull request**: a automação diária faz push direto de `data/activity.json`, e uma regra de pull request obrigatório bloqueava-a. *(23-11-2026)*
- **Email dos commits: o `noreply` do GitHub**, com bloqueio de pushes que exponham o email pessoal. Os commits antigos ficam como estão: reescrever o histórico é destrutivo e o endereço já tinha sido recolhido. *(23-11-2026)*
- **Histórico do Git não reescrito**: versões antigas do HTML contêm descrições mais detalhadas dos projetos do trabalho. Aceite: tirá-las obrigava a push forçado, que a regra do `master` agora impede. *(23-11-2026)*
- **Email do bot no workflow de atividade** (`41898282+github-actions[bot]@users.noreply.github.com`): é o endereço público e oficial do bot das GitHub Actions, não um segredo. No Git o email é só uma etiqueta; o que dá acesso ao repositório é o token temporário de cada execução (`contents: write`) e o autor é o único com escrita. Usado para os commits automáticos não aparecerem em nome do autor. *(23-11-2026)*
- **Licença MIT só para o código**; textos, nome, marca "LM" e imagens reservados. *(23-11-2026, #24)*

## Pesquisa

- **`robots.txt`, `sitemap.xml` e JSON-LD `Person`**; site verificado no Google Search Console por meta tag em `index.html` (não remover: o Google volta a confirmá-la). *(23-11-2026, #22 e #23)*
- **`og:image` com `?v=N`**: ao refazer as imagens de pré-visualização, subir o número para as redes não usarem a imagem em cache. *(23-11-2026, #20)*
- **O sitemap inclui o Painel Pessoal** (`/dash/`): é publicado noutro repositório mas no mesmo domínio, e o `robots.txt` só pode existir na raiz; é a página com mais pesquisas potenciais (eletricidade, combustíveis, Euribor). As metas e o JSON-LD do painel vivem no repositório `dash`. *(26-11-2026, #39; dash#44)*
- **O sitemap inclui os Números de spam e burla** (`/numeros-spam/`), pela mesma razão do painel: está no mesmo domínio e é uma página que se procura. O projeto tem cartão próprio junto do painel, nos públicos, com uma captura ao lado do texto (real, porque a página é pública; recortada para não mostrar números de telefone; o clique abre o site); em inglês o botão avisa que o site é em português. O cabeçalho do cartão ocupa as duas colunas, para a etiqueta "Público" ficar no canto superior direito (pedido do autor). *(11-12-2026, #62, #63 e #66)*
- **Bing Webmaster Tools verificado por meta tag** (`msvalidate.01` em `index.html`), como o Google: o GitHub Pages não permite DNS próprio no domínio `github.io` e um ficheiro XML na raiz seria mais um ficheiro a manter. Não remover: o Bing volta a confirmá-la. *(26-11-2026, #40)*
- **Logótipo do terminal com `alt` curto** ("Monograma LM"), em vez de `alt=""`: a imagem é decorativa e o vazio era o correto para a acessibilidade, mas o Bing assinala-o como texto alternativo em falta; duas palavras resolvem o aviso sem incomodar os leitores de ecrã. *(26-11-2026, #41)*
- **Meta description entre 25 e 160 caracteres, verificada na CI** (`check-site.py` no site, teste no `dash`): o Bing assinalou a do painel, com 201. *(26-11-2026, #42; dash#45 e dash#46)*
- **Painel Pessoal com metas próprias, imagem de pré-visualização e texto estático** ("Sobre este painel" no fim da página, em HTML): o resto da página é gerado por JavaScript e não tinha descrição, canonical nem Open Graph. Feito no repositório `dash`. *(26-11-2026, dash#44 e dash#46)*
- **Perfil do GitHub aponta para o site**: README de perfil (repositório público `lcmadeira/lcmadeira`) com links para o portfólio e o painel, e descrição, site e tópicos nos repositórios públicos `lcmadeira.github.io` e `dash`. São os links normais (sem `nofollow`) mais fáceis de ter; os das bios do X e do Threads (normalmente `nofollow`) ajudam a descobrir o site mas pouco contam para a classificação. *(26-11-2026)*
- **Descoberta por agentes de IA** (teste de *agent readiness* da Cloudflare: 25/100 antes, 75/100 depois, a 30-11-2026): `Content-Signal` no `robots.txt` com `search`, `ai-input` e `ai-train` a `yes` (escolha do autor). Em `/.well-known/` ficam: o índice de *agent skills* (com uma *skill* que explica os dados do painel), o `ai-catalog.json` (AI Catalog 0.9), o `api-catalog` (RFC 9727) e o `mcp/server-card.json`. Estes ficheiros apontam para os JSON estáticos do painel, para o `openapi.json` do `dash` e para o servidor MCP do gateway (ver a entrada seguinte). As rotas `/v1/*` do gateway não são anunciadas: só aceitam a origem do painel e os fornecedores têm limites apertados. Ficam por fazer os cabeçalhos `Link`, a negociação de Markdown e o DNS-AID: o GitHub Pages não define cabeçalhos e o `github.io` não permite DNS próprio. Só seriam possíveis com domínio próprio, o que mudaria o URL do site e por isso não é recomendado. O `api-catalog` é servido como `application/octet-stream` (o ficheiro não tem extensão); mesmo assim, o teste aceita-o. Procedimento de alteração em `docs/manutencao.md`. *(30-11-2026, #49 e #50; dash#65 a dash#67)*
- **Servidor MCP no gateway do painel** (`/mcp` no worker do `dash`, Streamable HTTP sem estado, só leitura, sem autenticação): 4 ferramentas (lista e leitura dos JSON do painel, eletricidade OMIE com datas limitadas a 31 dias para trás e amanhã, Euribor) que reutilizam as rotas e a cache do gateway, por isso não abre caminhos novos aos fornecedores. O `server-card.json` daqui junta ao formato final (SEP-2127) os campos antigos (`serverInfo`, `transport`, `capabilities`) que o teste ainda lê; o worker serve o mesmo cartão em `/mcp/server-card`. *(30-11-2026)*
