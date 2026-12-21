---
name: landing-nao-erre-mais
description: Guia de identidade visual, estrutura, copy e publicação da landing page do Método Não Erre Mais (Pedagogia • Conhecimentos Específicos, Prof. Romário Costa). Use em QUALQUER pedido que altere o visual, o texto, a estrutura, os preços, as seções ou a publicação desta landing (index.html deste repositório), e também ao criar outra página ou peça que deva seguir a mesma identidade.
---

# Landing — Método Não Erre Mais

Página de vendas do curso **Método Não Erre Mais: Pedagogia • Conhecimentos Específicos**, do **Prof. Romário Costa** (@prof.romariocosta). Curso para professores que vão prestar concurso: pílulas de microaprendizagem em vídeo + simulado com Inteligência Artificial que descobre onde o aluno erra e treina até acertar.

- **Arquivo:** `index.html` (arquivo único: HTML + CSS + JS, sem build)
- **No ar:** https://naoerremais.engajadamente.cloud (GitHub Pages, branch `main`)
- **Repositório:** https://github.com/Geffersonballes/nao-erre-mais-landing

## REGRA DE OURO: esta skill aprende

**Toda instrução do usuário que mude visual, forma, texto, estrutura, preço ou regra da página deve ser registrada aqui**, na mesma alteração que a aplica:

1. Aplique a mudança no `index.html`.
2. Atualize a seção correspondente desta skill (tokens, seções, copy, regras) para refletir o estado novo.
3. Acrescente uma linha no **Registro de decisões** (fim do arquivo), com data, o que foi pedido e o porquê, se o usuário disse.
4. Faça commit da página e da skill juntas.

Se uma instrução nova contradiz uma regra antiga, a nova vale: atualize a regra e registre a troca no log. Nunca deixe a skill descrever algo que a página já não faz.

## Identidade visual (v7, 06/12/2026)

**Direção:** escura, imersiva e contemporânea, com a cara dos **banners do treinamento** (fundo escuro com grade, selo vermelho, pílula "PARA CONCURSOS", tarja azul com letra amarela, faixa com as cores dos temas, foto do professor com luz azul) e o clima da identidade **UbiQ Edu** (azul-marinho profundo, cartões de vidro, amarelo de destaque, títulos grandes). Efeitos 3D e movimento, mas sem poluir: poucas seções, cada uma com uma ideia. A versão clara anterior está em `versoes-anteriores/v6-clara-7-temas.html`.

### Tokens (`:root`)

| Token | Valor | Uso |
|---|---|---|
| `--bg` / `--bg2` / `--bg3` | `#070D24` / `#0B1433` / `#101C45` | fundos azul-marinho |
| `--blue` / `--blue2` / `--sky` | `#24398F` / `#3B5BDB` / `#7FA4FF` | luzes, halos, auroras |
| `--yellow` | `#FFD400` | destaque, botões, marca-texto (cor da capa da vitrine) |
| `--red` / `--cream` | `#C2452A` / `#FBF6EC` | selo "MÉTODO NÃO ERRE MAIS!" |
| `--text` / `--muted` / `--dim` | `#EEF1F8` / `#A6B0CF` / `#6C789E` | texto |
| `--glass` / `--line` | branco 4,5% / branco 8% | cartões de vidro e bordas |
| `--c-tend` … `--c-legi` | cores dos temas | faixa de cores, prefácios, pontos |

**Cor de cada tema** (vitrine, prefácio e faixa; as mesmas do Estúdio): Tendências #F26A1B · Teorias #1DBF73 · Avaliação #8A3BFF · Currículo #FF3D8B · BNCC #FFC629 · Alfabetização #1FBFB2 · Direito #A3E635 (grafite #2B3442 + limão) · Legislação #2E7BFF (azul royal #0A3AA8 → #2E7BFF).

### Tipografia (Google Fonts)

- **Títulos:** Poppins 800/900. O H1 do topo e o título final em **CAIXA ALTA**; os outros `h2` em caixa normal, com a parte forte em amarelo (`.hl`) ou degradê prata (`.grad`).
- **Texto:** Inter. **Rótulos** (`.kick`): Poppins 700, caixa alta, espaçado, amarelo, com tracinho.

### Marca

- Selo `.stamp` **"MÉTODO NÃO ERRE MAIS!"**: fundo creme, borda e texto vermelhos, inclinado −3°, sombra preta. Na barra, versão mini "NÃO ERRE MAIS!".
- Pílula `.pill` **"✓ PARA CONCURSOS"**: azul #14215C, borda e texto amarelos.
- `.colorbar`: faixa com as 7 cores dos temas (como no banner).
- Foto oficial de **camisa azul** (`Downloads\...\INTRODUÇÃO\FOTOS\Camisa azul.png`, sem fundo, webp 620 px), com halo azul e fundo esfumado embaixo.

### Efeitos e interações (manter)

1. Fundo fixo: grade com máscara, três auroras azuis/amarela se movendo devagar e luz que segue o cursor (só com mouse).
2. H1 entra palavra por palavra, saindo do desfoque.
3. Topo (08/12/2026): **uma imagem só**, feita pela sessão de banners e aprovada pelo Romário — professor de camisa azul + os livros no padrão dos banners em duas fileiras (`NaoErreMais/marca/landing_topo/Landing_Topo_Professor_Livros_4x4_sem_fundo_1400x1720.png` (desde 09/12: os 8 livros em 2 fileiras de 4; área do topo na proporção da imagem, `aspect-ratio:1400/1720`)), com halo azul atrás; chips de vidro (Dominado, Reforçar, mais de 450) com profundidade (`data-depth`), posicionados sem cobrir o rosto nem os livros. Sem órbitas e sem o livro que trocava de tema.
4. Faixa amarela inclinada com os nomes dos temas correndo (`.marquee`).
5. Números contam ao aparecer (`data-count`).
6. **Vitrine 3D dos livros** (`#livros`): leque com os 8 livros (o da frente em destaque, os outros recuados e girados), gira sozinho enquanto está na tela, aceita arrastar, setas, teclado e pontos coloridos; o brilho do chão e a borda do prefácio pegam a cor do tema.
7. Cartões do "Como funciona" inclinam com o mouse (`data-tilt`); barras do painel do simulado enchem ao aparecer.
8. Cartas das pegadinhas viram em 3D ao tocar (`.card3d`). No verso, "assista à pílula" com botões para **o vídeo daquela pegadinha** no YouTube, TikTok e Instagram (`.watch`, nova aba; tocar no botão não desvira a carta). Só entram cartas com vídeo postado; rede sem o vídeo fica sem botão.
9. Borda de luz girando no card da oferta (`@property --a`); selo de garantia flutuando; botão amarelo com brilho passando.
10. Barra de progresso com as cores dos temas; barra de navegação de vidro; CTA fixo no celular (some na oferta).

Sempre respeitar `prefers-reduced-motion`, pausar o giro fora da tela e manter `scrollWidth` igual à largura da janela (`html,body{overflow-x:clip}`).

### Como a página é montada

O `index.html` é gerado a partir de um modelo com as imagens em base64 (livros 3D dos temas e foto). Os livros aparecem uma vez no objeto `TEMAS` do `<script>` (nome, cor, questões, gancho, prefácio, assuntos, imagem) e são reaproveitados no topo e na vitrine. Para mudar um texto de tema, edite o `TEMAS`.

## Ordem das seções

1. Barra de vidro (selo mini + "Pedagogia", links Os livros · Como funciona · Professor · Dúvidas, botão "Quero entrar")
2. **Topo:** selo + pílula; H1 **"ESTUDE CERTO. PARE DE ERRAR."** ("Pare de errar." com marca-texto amarelo); frase "Não é sobre estudar por horas. É sobre **acertar o que mais cai.**"; texto "Sem horas de vídeo nem material denso: pílulas de 2 minutos direto ao ponto-chave de cada tema…"; faixa de cores; CTA "Quero parar de errar" + "Abrir os livros"; preço. À direita: foto, livro 3D e chips.
3. Faixa amarela com os temas
4. Números: 8 temas prontos · +390 questões comentadas · 1 ano de acesso · 7 dias de garantia
5. O que derruba na prova: "Você estudou. Leu, grifou, resumiu. E na hora da questão, dois nomes pareciam certos." + Piaget ou Vygotsky? · Libertadora ou Libertária? · Alfabetização ou Letramento? + virada
6. **A biblioteca do método** (vitrine 3D + **prefácio** de cada tema)
7. Como funciona: Assista · Aprofunde · Treine + painel do simulado (exemplo ilustrativo)
8. "Você cairia nessa?" (3 cartas que viram)
9. Vídeo tutorial (só aparece quando `VIDEO_ID` tiver valor)
10. Professor **com a mesma estrutura e identidade das páginas "Quem sou" das apostilas** (`NaoErreMais/marca/quem_sou/` no Estúdio): duas páginas creme quadriculadas lado a lado (no celular, uma embaixo da outra). Esquerda: "quem criou o método", foto oficial de camisa branca na moldura amarela com selo "NÃO ERRE MAIS!", "Prof. Romário Costa" com marca-texto, selos, bio oficial justificada ("ponto nevrálgico" → "ponto-chave") e citação no quadro azul com trecho amarelo. Direita: "Continue estudando comigo" + cartões de Instagram, TikTok, YouTube, WhatsApp, Facebook e e-mail + "Bons estudos e NÃO ERRE MAIS!". Textos oficiais: não alterar
11. Oferta (card com borda de luz, lista, bônus da apostila, R$ 97 à vista + "ou parcelado no cartão pela Hotmart") + garantia
12. FAQ (8 perguntas) + embaixo "Ficou com alguma dúvida? Fale com a gente no WhatsApp." e o botão `.ghost` **"Tirar dúvida no WhatsApp"** (`.wa-duvida`). Antes dele, o bloco **"Material bônus grátis"** (`#material`), **em teste**: só aparece com `?material=1` e só para Lucas, Campo Verde e Barra (ver registro de 19/12)
13. Chamada final ("ESTUDE CERTO. PARE DE ERRAR.") + rodapé (redes, aviso de que não garante aprovação)

## Conteúdo e regras de copy

- **Promessa central (06/12/2026):** **"Estude certo. Pare de errar."** + **"Não é sobre estudar por horas. É sobre acertar o que mais cai."** A ideia: o aluno deve estudar, mas sem perder horas em vídeos longos e materiais densos; estudar de forma correta, objetiva e produtiva, no ponto-chave. **Não usar** "Você não precisa estudar mais" (desvaloriza o estudo) nem "ponto nevrálgico" (trocado por "ponto-chave").
- Copy **magnética, sem exagero**: frases curtas que prendem a atenção, nada "cartesiano" nem de apostila, e nada sensacionalista.
- **Nunca prometer aprovação ou resultado garantido** ("nunca mais vai errar", "passe garantido"). O tom é forte, mas sobre o método.
- **Não citar bancas pelo nome.** Não dizer que as questões são "de bancas reais" nem que "a IA monta o simulado" enquanto não houver confirmação: o simulado mostra o desempenho por assunto e monta um treino de reforço com os pontos fracos (botão do simulado). Foco do curso: Mato Grosso, mas a página não restringe o público por estado.
- **Nunca inventar** depoimentos, números de alunos ou resultados. Faltou dado real → marcador `.ph`.
- Preço riscado só se for um valor real. O painel do simulado na página é um exemplo e a página avisa isso.
- Frases literais do Romário (da transcrição das aulas) são preferidas a frases inventadas.
- **Nome sempre "Método Não Erre Mais!"**, com exclamação. **Nunca escrever "módulo"**: o curso é dividido em **temas**.
- **Nenhum número que limite o conteúdo:** nada de quantidade de episódios/pílulas, capítulos, páginas ou pegadinhas; nada de duração por episódio ou por tema. Questões só como "mais de N" (arredondado para baixo). Exceção aprovada: Tendências pode dizer "70 questões". "8 temas" pode aparecer.
- Os bônus de Raciocínio Lógico, Contagem e Probabilidade e Informática **não entram** na página: vão virar cursos separados na Hotmart.

### Dados do curso

- **Preço (07/12/2026):** **"de R$ 197 por R$ 97"** (R$ 197 riscado em vermelho), à vista ou parcelado no cartão pela Hotmart. R$ 197 é o preço base cadastrado na Hotmart; R$ 97 é a oferta promocional. Checkout com banner (personalizado, sem boleto): `https://pay.hotmart.com/R108836375E?off=tezm9qv8&checkoutMode=10` (`CHECKOUT_URL`); sem `&checkoutMode=10` abre o checkout padrão, sem banner. Preço cheio (R$ 197), se um dia precisar: `https://pay.hotmart.com/R108836375E?checkoutMode=10`. Número de parcelas e juros seguem a Hotmart: a página não mostra valor de parcela, número de parcelas nem "sem juros". Garantia de 7 dias. Venda pela Hotmart.
- **Acesso:** 1 ano, a partir da compra, pelo app ou site da Hotmart.
- **Os 8 temas estão prontos** (Legislação Educacional entrou como 8º tema em 08/12/2026) (vídeos, apostila e simulado em cada um; nada "em produção"). Assuntos de cada tema (chips dos cards):
  - **Tendências Pedagógicas:** Liberais × Progressistas; Tradicional; Escola Nova; Não-Diretiva (Rogers); Tecnicista (Skinner); Libertadora (Paulo Freire); Libertária; Histórico-Crítica (Saviani). Simulado: 70 questões.
  - **Teorias da Aprendizagem:** Piaget; Vygotsky; Wallon; Ausubel; Ciclos de Vida Humana; Revisão: de quem é? Simulado: mais de 40 (são 50).
  - **Avaliação da Aprendizagem:** diagnóstica, formativa e somativa; Cipriano Luckesi; Jussara Hoffmann; análise de erros. Mais de 50 (60).
  - **Currículo e Didática:** currículo por competências; projetos didáticos; sequências didáticas; saberes docentes. Mais de 50 (60).
  - **BNCC · Educação Infantil e Anos Iniciais:** estrutura e etapas; competências gerais; Linguagens; Matemática; Ciências da Natureza; Ciências Humanas. Mais de 50 (58).
  - **Alfabetização e Letramento:** Magda Soares; psicogênese (Emilia Ferreiro); políticas públicas; métodos; sondagem da escrita; atualização das políticas. Mais de 60 (63).
  - **Direito à Educação, Inclusão e Diversidade** (nome novo desde 07/12/2026)**:** educação, direito da criança; marcos da educação inclusiva; AEE nos anos iniciais; nova política (PAEE e PEI); quem faz o quê na inclusão; relações étnico-raciais (Lei 10.639); educação indígena (Lei 11.645, LDB 78–79). Mais de 70 (78).
  - **Legislação Educacional:** CF/88 arts. 205 a 214; financiamento e Fundeb; LDB: organização; etapas e modalidades; Novo PNE 2026–2036 (Lei nº 15.388/2026). Simulado com mais de 70 questões
- **Duração real das pílulas** (vídeos horizontais, medida em 06/12/2026): cerca de 2 min cada, 78 min somando os 7 temas. A página só diz "cerca de 2 minutos" por pílula.
- **Simulado:** **421 questões** nos 7 primeiros temas + **76** de Legislação (08/12/2026) + **18** novas do Direito (07/12) = 515 → página diz "+390" / "mais de 390" (desde 16/12/2026, pedido do Gefferson, igual aos anúncios do Google; antes "+450"); 10 questões sorteadas do banco do tema, com explicação em cada uma; o sorteio prioriza as que o aluno não viu; botão de reforço dos pontos fracos; cada questão indica a parte da apostila; evolução salva na conta (e-mail + PIN). Simulados no ar em https://sites.google.com/view/simulados-nao-erre-mais.
- **Prefácios da vitrine:** gancho + prefácio de cada tema tirados da abertura da apostila do tema ("Antes de começar", "Para quem?", introdução), em `NaoErreMais/temas/<tema>/fonte/` no Estúdio do professor. Mudou a apostila → revise o prefácio.
- **Bônus:** uma apostila de aprofundamento em PDF **para cada tema**: um capítulo para cada pílula, ⚠️ pegadinha, 💡 curiosidade, 🎯 como cai na prova, 📌 resumo em 1 minuto, questões comentadas, quadro comparativo, linha do tempo e glossário. Na página, a apostila aparece com os livros 3D dos 8 temas (das pastas de entrega em Downloads, convertidos para webp 620×664).
- **Professor:** Romário Costa — professor pedagogo; pós-graduado em Ensino Híbrido; graduado em Tecnologia Educacional (UFMT); formador de professores (rede municipal de Sapezal, MT); especialista em IA na personalização do ensino e da aprendizagem; criador do treinamento *Aulas Engajadoras*; músico, compositor, guitarrista, produtor audiovisual e musical. Citação: "O conhecimento é um lugar, e nós, professores, somos os guias que mostram o caminho para se chegar até ele."
- **Redes:** Instagram **@metodonaoerremais** (instagram.com/metodonaoerremais, desde 06/12/2026; antigo @romarioaulasengajadoras); TikTok @prof.romariocosta; YouTube @engajadamente. A assinatura da citação do livro ("Romário Costa · @prof.romariocosta") fica como está no livro. Só na seção do professor e no rodapé (nunca perto dos CTAs).

### Pendências (atualizar quando o usuário enviar)

- [x] Foto do Romário (recortada da capa do treinamento)
- [ ] `CHECKOUT_URL` da Hotmart (fim do `<script>`)
- [ ] `VIDEO_ID` do vídeo tutorial no YouTube
- [x] Tempo de acesso (FAQ): 1 ano
- [x] Apostilas: os 7 temas já têm apostila pronta (sem "próximos módulos")
- [x] Lista dos 7 temas para a seção de temas (os bônus ficam fora)
- [x] Quantitativo de questões por tema (contado nos simulados publicados)

### Páginas fixas por cidade (21/12/2026)

Cada cidade tem página própria, igual para qualquer visitante: `/barra-do-garcas/` e `/lucas-do-rio-verde/`. Elas são **geradas** a partir do `index.html` por `python gerar-cidades.py` (troca o bloco `<script>/* cidade da visita` por `window.NEM_CIDADE='<chave>'`, põe caminho absoluto nas imagens, título e `canonical` da cidade e a faixa "Concurso de <cidade> - MT · Prova em <data>" acima do título). **Nunca edite as páginas de cidade à mão:** edite o `index.html` e rode o gerador. Publicar sempre junto: `git add index.html */index.html`. A raiz é a página geral: não guarda cidade no navegador; link antigo com `?cidade=barradogarcas|lucas` vai para a página fixa (mantém UTMs e `#`). Cidade nova: linha em `CIDADES` do `gerar-cidades.py` + checkout no mapa `CIDADES` do script + `P` do bloco de redirecionamento.

## Fluxo de trabalho técnico

1. Editar `index.html` (CSS em `<style>`, JS em `<script>`; imagens da apostila em base64 webp) e rodar `python gerar-cidades.py`.
2. Testar com Playwright em **375 px** e **1280 px**: sem erros no console e `scrollWidth` igual à largura da janela (nada vazando na lateral). Tirar print das seções alteradas e olhar.
3. Atualizar esta skill (regra de ouro acima).
4. Commit em português, explicando o que mudou, e `git push origin main`.
5. Conferir no ar: `curl -s https://naoerremais.engajadamente.cloud | grep -q '<trecho novo>'`. Publica em 1 a 2 minutos. **Se não publicar**, o GitHub às vezes não dispara o build: envie um commit vazio (`git commit --allow-empty -m "Republica o site no GitHub Pages"`) e confira de novo.

### Domínio

- `CNAME` no repositório: `naoerremais.engajadamente.cloud`
- DNS na Hostinger (`engajadamente.cloud`): `CNAME naoerremais → geffersonballes.github.io`. **Nunca alterar** registros de e-mail nem de verificação.
- O endereço antigo `naoerremais.ballestech.com.br` foi **desativado** (registro removido do DNS de `ballestech.com.br`). Em `ballestech.com.br`, nunca mexer nos registros de e-mail (MX, SPF, DKIM, autodiscover/autoconfig), de verificação do Google nem nos outros subdomínios.
- Domínio, DNS, Hostinger e configuração do GitHub Pages são **operação**: ficam com o dono (Gefferson), não com o colaborador. Veja "Quem edita e como" no CLAUDE.md.

## Equipe de subagentes

Definidos em `.claude/agents/` e orquestrados pela sessão principal (regras no `CLAUDE.md`):
`copywriter-nao-erre-mais` (textos), `designer-interacoes` (visual e interações), `conteudo-curso` (leitura de materiais) e `qa-publicacao` (testes e publicação). Todos seguem esta skill; copywriter e designer a atualizam ao terminar.

## Registro de decisões

| Data | Decisão |
|---|---|
| 2026-11-18 | Promessa sem garantia de resultado; frase principal "Você não precisa estudar mais…" em caixa alta no topo |
| 2026-11-18 | Destaque para o simulado com IA que adapta o estudo; questões de bancas reais; acesso pelo celular via Hotmart |
| 2026-11-18 | Página interativa no estilo tecnológico da referência (vídeo "Relay"): feixes de luz, fluxograma, mono, títulos com desfoque |
| 2026-11-18 | Fundo escuro rejeitado: voltar ao claro mantendo todas as interações; três ilhas escuras para contraste |
| 2026-11-18 | Apostila em PDF vira **BÔNUS**, separada das aulas; mapas mentais ficam para depois |
| 2026-11-18 | Não focar em uma banca; foco do curso é Mato Grosso, sem restringir o público na página |
| 2026-11-18 | Bio do professor atualizada; idade (39) fora da página por escolha de copy |
| 2026-11-18 | Redes sociais só na seção do professor e no rodapé; link do TikTok sem parâmetros de rastreamento |
| 2026-11-18 | Preço: de R$ 147 por R$ 47 à vista ou 5x de R$ 9,40, com selo "você economiza R$ 100" |
| 2026-11-19 | Texto da bio do professor **justificado**, com hifenização automática em português |
| 2026-11-23 | Trabalho dividido em 4 subagentes especialistas dentro da sessão principal (opção 1), em vez de sessões separadas |
| 2026-11-23 | Preço passa a R$ 97 à vista: o Romário, em áudio, disse que o curso ficou mais profundo, com apostila e simulado, e por isso sai de R$ 47 para R$ 97 |
| 2026-11-23 | Preço riscado de R$ 147 e selo "você economiza R$ 100" removidos: os R$ 147 nunca foram cobrados |
| 2026-11-23 | Parcelamento e juros pela Hotmart: a página diz só "ou parcelado no cartão pela Hotmart", sem valor nem número de parcelas e sem "sem juros" |
| 2026-11-23 | Banco do simulado: +500 questões (sem quantidade por tema); stat dos números com "+" fora do embaralhador |
| 2026-11-23 | Acesso de 1 ano (FAQ); próximos módulos sem custo extra confirmado (tirado o `[CONFIRMAR]` dos módulos; o da apostila fica) |
| 2026-11-23 | Foto real do Romário, recortada da capa do treinamento, na seção do professor (`.t-photo`) |
| 2026-12-06 | Colaborador convidado no GitHub passa a ser o editor principal: constrói a página e define a identidade visual. Trabalho direto na `main`, uma pessoa por vez, sempre com `git pull` antes (regras no CLAUDE.md) |
| 2026-12-06 | A página vai para um subdomínio de `engajadamente.cloud` (nome a definir), configurado pelo colaborador |
| 2026-12-06 | Endereço definido: `naoerremais.engajadamente.cloud` (DNS criado na Hostinger, arquivo `CNAME` trocado). O antigo `naoerremais.ballestech.com.br` foi desativado, por escolha do dono |
| 2026-12-06 | Divisão de papéis: o colaborador edita só a landing (visual, copy, seções); domínio, DNS, Hostinger e publicação/infra são pedidos ao dono |
| 2026-12-06 | Colaborador sem conector da Hostinger (opção A): edita só a landing; operação vira um "pedido de operação" escrito pelo Claude dele, que o dono autoriza e executa na sessão dele (formato no CLAUDE.md) |
| 2026-12-06 | Remodelação pedida pelo Romário com o estado atual do Estúdio: os 7 temas prontos, cada um na sua cor, no lugar de "2 módulos + em produção"; "módulo" trocado por "tema" em toda a página; saem os números que limitam (pílulas, episódios, pegadinhas, páginas, capítulos, durações); questões "mais de N" contadas nos simulados (+400 no total); apostila de bônus em cada tema, com os livros 3D; nome sempre "Método Não Erre Mais!"; bônus de matemática e informática fora (cursos separados) |
| 2026-12-06 | **Nova identidade (v7)**, pedida pelo Romário: página escura, moderna e imersiva, com a cara dos banners do treinamento e o clima do UbiQ Edu, sem poluir; efeitos 3D; vitrine 3D com os livros dos 7 temas e um prefácio de cada (tirado da apostila); copy magnética sem exagero. Saem o mini simulado em chat, a calculadora, a comparação e o "para quem é". A versão clara foi guardada em `versoes-anteriores/v6-clara-7-temas.html` |
| 2026-12-06 | Promessa nova: "Estude certo. Pare de errar." + "Não é sobre estudar por horas. É sobre acertar o que mais cai." (o Romário: "você não precisa estudar mais" desvaloriza o estudo). "Ponto nevrálgico" vira "ponto-chave". Saem "questões de bancas reais" e "a IA monta o simulado" até haver confirmação |
| 2026-12-07 | Tema "BNCC · Anos Iniciais" passa a se chamar "BNCC · Educação Infantil e Anos Iniciais" (aprovado pelo Romário, repassado pela sessão BNCC) |
| 2026-12-07 | Vitrine: livro 3D novo da BNCC ("Educação Infantil e Anos Iniciais", de `temas/bncc-anos-iniciais/fonte/ebook/book_3d.png`) e prefácio com a Educação Infantil (direitos de aprendizagem e campos de experiência) + assunto "Educação Infantil", seguindo o CAP. 3 novo da apostila |
| 2026-12-08 | Botões de compra apontam para o checkout com banner (`&checkoutMode=10`), pedido da sessão Hotmart com autorização do Romário |
| 2026-12-08 | Topo: o livro de Tendências ao lado da foto deu lugar à imagem do professor com todos os livros no padrão dos banners (pedido do Romário; imagem da sessão de banners, aprovada por ele) |
| 2026-12-08 | **Legislação Educacional entra como 8º tema** (Romário: "Sim, ir para 8 temas"): livro 3D e prefácio na vitrine (tirado do "Antes de começar" da apostila), cor #2E7BFF, "mais de 70 questões"; "7 temas"/"Sete livros" viram "8 temas"/"Oito livros" em números, vitrine, oferta e FAQ; faixa de cores com 8 cores |
| 2026-12-08 | Questões: "mais de 400" vira "mais de 450" (topo, números, oferta), pedido do Romário. Carta da Libertadora ganha o botão Instagram (reel Dgp3NWUN-y4). Botão Facebook nas cartas: o Romário preferiu não pôr por enquanto (links achados: Escola Nova reel 1636034001333244, Liberais × Progressistas reel 3976089272542286; Libertadora não achada no Facebook) |
| 2026-12-08 | **Ícone da aba** (pedido do Romário: só aparecia o globo): quadrado azul-marinho #14215C→#0B1440 com borda amarela fina e o ✓ amarelo do selo "PARA CONCURSOS"; SVG + PNG 32 + apple-touch 180, embutidos no `<head>` |
| 2026-12-09 | **Topo com os 8 livros em 4 + 4** (imagem nova da sessão de banners, modelo aprovado pelo Romário em 09/12; Direito já com a capa "Inclusão e Diversidade"): a área do topo segue a proporção da imagem para ela aparecer inteira; selos nas laterais, à altura do rosto e do peito, sem cobrir o rosto |
| 2026-12-09 | **Direito vira "Direito à Educação, Inclusão e Diversidade"** (Romário: "Sim, trocar"): livro 3D novo na vitrine, nome no prefácio, faixa corrida e FAQ; prefácio cita a diversidade (Leis 10.639 e 11.645, educação escolar indígena); chips + "Relações étnico-raciais" e "Educação indígena"; "mais de 70 questões" (simulado com 78). Total de questões passa de 500 (página segue "mais de 450") |
| 2026-12-09 | Microsoft Clarity no `<head>` (projeto `zo117d0cjj`, o mesmo do painel Balles Sales; o painel separa as visitas pelo domínio), pedido do Gefferson para ver visitas, rolagem e origem por anúncio no painel |
| 2026-12-14 | **Tag do Google (gtag.js) do Google Ads** no `<head>`, antes do Clarity (`AW-18595396645`, conta 762-936-1644 da Balles Tech), pedido do Gefferson para o Google Ads medir as visitas das campanhas de Pesquisa e Demand Gen do NEM. No clique dos botões de compra (junto do `InitiateCheckout` do Pixel) dispara a conversão "NEM | Início de checkout (clique comprar)" (`send_to: AW-18595396645/ng2ZCJSx0MwdEKX4_KJF`, value = `PRECO`, BRL). A venda em si (Purchase) só entra pela integração Hotmart → Google Ads |
| 2026-12-14 | Botões de compra repassam também `gclid`, `gbraid` e `wbraid` ao checkout, pedido do Gefferson: o pixel do Google Ads na Hotmart (conversão "NEM | Compra Hotmart", `AW-18595396645/BEtQCJu2yswdEKX4_KJF`) precisa do clique do anúncio para atribuir a venda |
| 2026-12-09 | Botões de compra repassam também o `sck` ao checkout (o `sck` da visita ou, sem ele, o `utm_content` do anúncio), pedido do Gefferson para o painel saber de qual anúncio veio cada venda na Hotmart |
| 2026-12-09 | **Página mais leve + faixa de Aparecida** (Romário: "Sim, fazer as duas", depois de um diagnóstico do tráfego do anúncio): as fotos saíram de dentro do HTML para a pasta `img/` (topo em 2 tamanhos, 520 e 900; livros e foto do professor com carregamento preguiçoso; `?v=` com hash para renovar o cache). HTML de 724 KB para 101 KB. Faixa "PE-I Pedagogia · Aparecida de Goiânia · Prova 31/01/2027 · Conhecimentos Específicos valem 60 de 100 pontos na objetiva" no topo, só quando o endereço tem "aparecida" (ex.: `utm_campaign=...aparecida...`); quem chega por outro caminho vê a página de sempre. Ao publicar: `git add index.html img/` |
| 2026-12-10 | Versão de Aparecida (link com "aparecida", classe `ap` no `<html>`): barra amarela no topo, título "60 dos 100 pontos da prova objetiva" (edital: 50 questões, CE 30 × peso 2), R$ 67 com 12x de R$ 6,93 (conferido no checkout), três pilares e checkout de R$ 67 (`off=7r9qk781`); Pixel com value 67; Clarity marca `versao=aparecida`. A página comum segue em R$ 97. A imagem do topo e o selo de garantia viraram link para o checkout (cliques mortos do Clarity). Os selos sobre a foto ficam (sobrepor é permitido quando ilustra e não esconde informação) |
| 2026-12-11 | Nova estrutura (aprovada pelo professor): topo provocação "Você acha que já domina Conhecimentos Específicos?" → por que você vai mal (`#espelho`) → teste rápido (`#pegadinhas`) → a boa notícia (`.virada`, "preparado para gabaritar", nunca promessa) → pilares de Aparecida → o método (`#como`) → livros → simulado em destaque (`#simulado`, painel) → números → professor → oferta → dúvidas → final. **Nenhum link para fora da página** (pedido do professor): redes do professor só como texto (`div.net`), sem "assista à pílula" nas cartas, sem ícones no rodapé; só o checkout sai. **Preço R$ 67 para todos** ("de R$ 197 por R$ 67", mega oferta para o edital, pedido do professor 11/12, 12x de R$ 6,93), checkout `off=7r9qk781` para todos, Pixel value 67; a oferta antiga de R$ 97 era `off=tezm9qv8` |
| 2026-12-11 | Topo com a pergunta em primeiro (pedido do professor): saíram os selos "MÉTODO NÃO ERRE MAIS!" e "PARA CONCURSOS" acima do título; Aparecida também abre com "Você acha que já domina Conhecimentos Específicos?" e, abaixo, "Eles valem 60 dos 100 pontos…" (`.ap-q`). **No celular (até 979px) a foto do professor com os livros (`#heroArt`) não aparece.** No computador o "ROLE" fica abaixo da linha do preço (hero com padding-bottom 120px) |
| 2026-12-11 | **Simulado na página** (aprovado pelo professor): as 3 cartas de pegadinha saíram; no `#pegadinhas` entra um iframe `#testeCE` com `teste/` (cópia de `NaoErreMais/simulados/teste_ce/Teste_Conhecimentos_Especificos.html`, feito pela sessão de simulados; o `build.py` copia a cada build). Mesmo site, então o JS da página ajusta a altura, rola para o topo do teste a cada questão e troca o link do botão final (`#cta`) por `checkoutComUtm()` + Pixel `InitiateCheckout`. CSS injetado só no embed: `.topo` sem quebra |
| 2026-12-11 | **Menu de cima** (aprovado): Faça o teste (#pegadinhas) · O método (#como) · O que você recebe (#livros) · Preço (#oferta) · Dúvidas (#faq). "Simulado" saiu do menu (repetia o teste); a seção #simulado continua na página |
| 2026-12-11 | **Simulado com 15 questões** (sessão de simulados; aprovado): texto "15 questões no nível da prova" |
| 2026-12-11 | **Pagamento por cidade** (aprovado): `?cidade=<nome>` (sem acento/maiúscula; "aparecida" em qualquer parte do link também vale), guardada em localStorage `nem_cidade`. Mapa `CIDADES` no JS: aparecida → off=7r9qk781 (R$ 67, turma Aparecida, liga a versão `ap`). Sem cidade/desconhecida → `GERAL` off=tezm9qv8 (R$ 97, Turma A); os preços so-std voltaram a R$ 97 "ou parcelado". Campo Verde: falta a oferta na Hotmart. Clarity tag `cidade` |
| 2026-12-11 | **Vídeo tour** (pedido do professor via sessão de banners; aprovado): seção `#tour` entre a faixa amarela e `#espelho`; capa `tour_capa.jpg` (copiada pelo build) e o player youtube-nocookie 6uYbk7lEt1Q só carrega no clique; Clarity `tour_play`. Obs.: o player do YouTube tem links para o YouTube (logo, "Mais vídeos") |
| 2026-12-12 | **Simulado saiu da página** (pedido do professor: muita interação, o teste virava filtro contra a compra). Voltaram as 3 cartas de pegadinha (`.card3d`) e o texto antigo; menu volta a "Teste rápido". JS/CSS do iframe removidos; `build.py` não copia mais o teste (a pasta `teste/` ficou no repositório, sem link na página) |
| 2026-12-07 | Segundo Meta Pixel "Método Não Erre Mais! (Jefferson)" (1954955822535842, portfólio Balles Tech), pedido da sessão Meta Ads: `fbq('init')` logo após o do professor (1169486838799896, que continua); PageView, ViewContent e InitiateCheckout vão para os dois (sem trackSingle); noscript com os dois IDs |
| 2026-12-07 | Preço "de R$ 197 por R$ 97" (texto do Romário) e link do checkout promocional da Hotmart, repassados pela sessão Hotmart com o OK dele. Substitui a regra "sem preço riscado" |
| 2026-12-06 | Instagram da página trocado para @metodonaoerremais (pedido do Romário, repassado pela sessão Meta Ads). Os botões das cartas continuam apontando para cada Reels |
| 2026-12-06 | Pedido do Romário: o verso de cada carta de pegadinha leva ao vídeo certo no Instagram, TikTok e YouTube. A carta Piaget × Vygotsky (sem vídeo postado) deu lugar a "'Liberal' quer dizer liberdade?" |
| 2026-12-06 | Pedido do Romário: a seção do professor segue a estrutura e a identidade do livro (páginas "Quem sou" + "Continue estudando comigo") |
| 2026-12-06 | Meta Pixel "Método Não Erre Mais!" (1169486838799896), pedido da sessão Meta Ads: PageView; ViewContent quando a oferta aparece (uma vez); InitiateCheckout no clique dos botões quando `CHECKOUT_URL` for o link da Hotmart; as UTMs da visita são repassadas ao link do checkout. Purchase vem da Hotmart |
| 2026-12-15 | Pedido do Romário: topo com título grande "Pedagogia para Concursos / Conhecimentos Específicos" e a pergunta inteira no amarelo (geral e Aparecida); acesso passa a 6 meses e as pílulas viram "vídeos curtos (microlearning)" em todo o texto. Mantidos o Google Ads, o gclid e a CSP da outra sessão. |
| 2026-12-16 | Pedido do Romário: foto do topo com ele no centro das estantes (imagem da sessão Criativos, marca/landing_topo/centro/); o preço "de R$ 197" sai de toda a página (fica só R$ 97, ou R$ 67 em Aparecida). |
| 2026-12-16 | **Modo interno** (pedido do Gefferson): abrir a página uma vez com `?interno=1` marca o aparelho (localStorage `nem_interno`); a partir daí a página não carrega o Clarity nem a tag do Google Ads e troca o `fbq` por uma função vazia (Pixels da Meta não disparam), para as visitas do dono, do professor e da equipe não entrarem nas estatísticas nem no painel. Aparece um aviso pequeno "Modo interno: esta visita não conta" no canto. `?interno=0` desmarca. A tag do Google passou a ser carregada por script (mesmo ID `AW-18595396645`) |
| 2026-12-16 | Pedido do Gefferson: "mais de 450" vira "mais de 390" em toda a página (topo, como funciona, simulado, números, oferta), para bater com os anúncios do Google Ads (390+ Questões Comentadas) |
| 2026-12-18 | Pedido da sessão Hotmart, OK do Romário: tema novo Sociologia da Educação (livro 3D na estante logo depois de Teorias, faixa amarela, FAQ, contador 9 temas); textos sem o número 8 ("Um livro por tema", "Os temas que mais caem"). Fonte da montagem agora em NaoErreMais/landing_fonte/ (antes numa pasta temporária). |
| 2026-12-18 | Pedido do Romário: foto do topo com camisa azul original e 9 livros (4 em cima, 5 embaixo; marca/landing_topo/centro/Professor_9_Livros_camisa_azul_4mais5_1400x1720.png) e os 9 livros da estante com "Pedagogia para Concursos" (marca/landing_topo/livros_nome_novo/, sessão Criativos). |
| 2026-12-18 | Pedido do Romário: nome do curso atualizado para "Pedagogia para Concursos" no título da aba, no título de compartilhamento (og:title), no cartão da oferta e no rodapé. |
| 2026-12-18 | Pedido do Romário: Aparecida de Goiânia encerrada (oferta 7r9qk781 apagada na Hotmart). Visita com ?cidade=aparecida ou "aparecida" na UTM agora vê a página geral e vai para a oferta de R$ 97 (tezm9qv8); a classe "ap" não é mais ligada. |
| 2026-12-18 | Pedido do Romário: checkouts por cidade novos (R$ 97). ?cidade=campoverde → 391dbh4z (turma Campo Verde); ?cidade=barradogarcas → iiafweaf (turma Barra do Garças). O "de 197" continua fora da landing (pedido de 16/12). |
| 2026-12-18 | **WhatsApp de dúvidas e suporte** (pedido do Gefferson: "pode aplicar o número do whats"). O botão "Tirar dúvida no WhatsApp" fica abaixo do FAQ, e o cartão WhatsApp da seção do professor virou link. Os dois têm a classe `a.wa-link` e abrem `wa.me/556592478366` (o número do Romário, registrado sem o 9 extra) com a mensagem pronta "Olá! Vim pela página do Método Não Erre Mais e quero tirar uma dúvida[ da turma de <cidade>]. NEM-<CÓDIGO>". Códigos: lucas → NEM-LUCAS, campoverde → NEM-CAMPOVERDE, barradogarcas → NEM-BARRA, os outros → NEM-GERAL. **Não tire o código NEM-…**: é por ele que o CRM de leads (n8n, robô do Romário) reconhece a pessoa e a turma. Cidade nova: acrescente o código no objeto `WA` do script e avise a sessão do CRM. No clique, a página manda o evento `whatsapp_duvida` ao Clarity e `Contact` ao Pixel. Isso muda a regra de 11/12 ("nenhum link para fora"): agora saem o checkout e o WhatsApp. **Quem monta a página a partir de `NaoErreMais/landing_fonte/` deve levar este trecho para a fonte**, senão ele some no próximo build. |
| 2026-12-19 | **Material bônus grátis por cidade, EM TESTE** (pedido do Gefferson). Bloco `#material` acima do "Tirar dúvida no WhatsApp": botão "Quero o material grátis" abre um formulário (nome, e-mail, WhatsApp com DDD, campo escondido `site` contra robô). Ao enviar, a página manda os dados ao CRM (`POST https://n8n.ballestech.com.br/webhook/nem-material`, fluxo `nem06MaterialFor`, que só aceita a origem desta landing) e abre o WhatsApp do Romário com "Quero receber o material grátis da turma de <cidade>. NEM-MATERIAL-<LUCAS/CAMPOVERDE/BARRA>". **É a pessoa quem manda a primeira mensagem** (decisão do dono, para não bloquear o número); o robô responde com o PDF da cidade. Por enquanto o bloco **só aparece com `?material=1`** e não manda evento ao Pixel nem ao Google (não pode alimentar as campanhas com teste). Sem cidade (geral) o bloco não aparece. **Não tire o código NEM-MATERIAL-…** nem mude o endereço do envio sem avisar a sessão do CRM. Para liberar a todos: tirar a condição `teste` do script e, se o dono quiser, mandar `Lead` ao Pixel no envio. **Quem monta a página a partir de `NaoErreMais/landing_fonte/` deve levar este trecho para a fonte.** |
| 2026-12-19 | **Atalhos no menu do topo** (pedido do Gefferson: "essa parte do bônus grátis e fale conosco tem que estar nos menus lá em cima"). No menu: "🎁 Material grátis" (amarelo, leva ao `#material` já com o formulário aberto; atributo `data-mat-ir`, só aparece quando o bloco aparece, isto é, com `?material=1` e cidade) e "Fale conosco" (classe `wa-link`, abre o WhatsApp com o código NEM-<CIDADE>). No celular (até 759px) o menu some, então os dois viram a fileira `.atalhos` abaixo da barra, e o topo do hero desce para 156px. Entre 760 e 1180px somem "O método" e "O que você recebe" (`.nav-opc`); até 959px ficam só os dois atalhos. Quando liberar o material a todos, o atalho aparece sozinho. **Levar também para `landing_fonte`.** |
| 2026-12-19 | **Apostila grátis aberta a todos** (decisão do Gefferson: "O item, garanta já a sua apostila grátis, precisa ficar visível para todo mundo"). O atalho do menu e o título do bloco viraram **"Garanta já a sua apostila grátis"**, e o bloco `#material` aparece para todos, sem `?material=1`. Quando a visita não tem cidade (página geral), o formulário mostra "Sua cidade" (Lucas, Campo Verde, Barra) e a cidade escolhida decide o código NEM-MATERIAL-…. "O método" e "O que você recebe" ficam sempre fora do menu, porque o item é longo. No celular a fileira é: apostila (amarela) **ou** um botão redondo verde do WhatsApp ("Fale conosco"). O "ou" foi pedido do dono, para deixar claro que são dois caminhos. O Pixel e o Google continuam sem evento. **O envio automático do PDF pelo robô segue travado no CRM (`materialAoVivo=False`) até o dono dizer "pode ligar"**: quem pede fora do número de teste vira aviso no grupo para a equipe mandar. |
| 2026-12-20 | **Barra ganha o curso grátis de Tendências Pedagógicas no lugar da apostila** (pedido do Gefferson: "Muda lá na landing, garanta o seu curso grátis de tendências pedagógicas"; o curso é só para Barra, Lucas terá outro curso depois). No bloco `#material` e no atalho do menu, para Barra (visita `?cidade=barradogarcas` ou cidade escolhida no formulário da página geral): "Garanta já o seu curso grátis", "Ganhe o curso grátis de Tendências Pedagógicas, com videoaulas, apostila e simulado…", botão "Quero o meu curso grátis" e mensagem do WhatsApp "Quero receber o curso grátis da turma de Barra do Garças. NEM-MATERIAL-BARRA". O código não mudou: o robô do CRM responde com o link do curso na área de membros. Lucas e a página geral continuam com a apostila. Textos no objeto `presente()` do script do material. |
| 2026-12-20 | **Lucas também ganha curso grátis** (Gefferson mandou o link 9337157: "Faz a mesma coisa para Lucas do Rio Verde"). Lucas mostra "Garanta já o seu curso grátis" / "Ganhe o curso grátis, com videoaulas, apostila e simulado…" (nome do curso ainda não informado: `CURSO.lucas = ''`). A página geral passou a falar em curso grátis, porque Lucas e Barra dão curso; Campo Verde segue "em breve". |
| 2026-12-21 | **Página geral sem curso grátis** (Gefferson: "quando a pessoa vier do geral, ele só ter o checkout da Hotmart … o robô vai falar com ele … mas vai para o link geral para ele comprar, escolher os order bumps"). Sem `?cidade=` o bloco do presente e o atalho do menu ficam escondidos; ficam o checkout geral (off=tezm9qv8) e o WhatsApp de dúvida (NEM-GERAL), onde o robô vende com o link geral. Páginas de cidade não mudam. |
| 2026-12-21 | **Topo mais limpo e botão do presente maior** (Gefferson: "essa primeira parte da landing está muito poluída de textos… o botão para a pessoa pegar o presente grátis precisa ser maior… tira esse texto de baixo"). Saiu do hero das páginas de cidade o parágrafo `.sub` ("O Método Não Erre Mais! mostra o que a banca cobra em cada tema…"); o topo agora é título, pergunta, "É exatamente aí que a banca te pega.", faixa de cores e botões (Aparecida tem hero próprio e não mudou). No celular (até 759px) o botão amarelo do curso grátis na fileira `.atalhos` passou de 0,78rem/9px para **1rem com padding 14×20 e brilho amarelo**, e o botão redondo do WhatsApp de 36 para 46px; abaixo de 390px a fonte cai para .86rem. O topo do hero desceu de 156 para 172px para acomodar. |
| 2026-12-21 | **Sai o aviso de preço do topo** (Gefferson: "Pode tirar esse texto aí também, 97 à vista"). Removido o `.price-note` ("R$ 97 à vista ou parcelado no cartão pela Hotmart · 7 dias de garantia") logo abaixo dos botões do hero. O preço e a garantia continuam na seção de oferta (`#oferta`). |
| 2026-12-21 | **"Quero parar de errar" discreto nas páginas com curso grátis** (Gefferson aprovou a prévia: "Pode deixar"). No celular (até 759px), quando existe o atalho do presente visível (`.atalhos .mat-ir`, via `html:has(...)`), o botão `.std-hero .cta-row .btn.cta` vira só contorno amarelo, sem preenchimento nem brilho, para o curso grátis ser o botão principal. A página geral (sem curso grátis) mantém o botão cheio. |
| 2026-12-21 | **Página fixa por cidade** (Gefferson: "criar página para cada cidade … campanha, página, checkout e bônus daquela cidade"). `/barra-do-garcas/` e `/lucas-do-rio-verde/` geradas por `gerar-cidades.py`; a raiz deixa de trocar conteúdo pela cidade guardada no navegador e redireciona `?cidade=` para a página fixa. Motivo: o Google suspendeu a conta de anúncios por "cloaking" e a página que mudava sozinha é a causa provável. |
| 2026-12-21 | **Bônus certo de cada cidade** (conferido na área de membros e confirmado pelo Gefferson): Barra → curso grátis "História e Leis do Município" (products/9332214); Lucas → "Tendências Pedagógicas" (products/9337157). Saiu do texto do presente "com videoaulas, apostila e simulado". |
| 2026-12-21 | **Formulário do bônus só com o WhatsApp** (Gefferson: "deixe apenas o número de telefone para solicitar"). Saíram nome e e-mail; o envio ao CRM segue com nome e e-mail vazios (o CRM grava "Sem nome"). Aviso de consentimento: contato só pelo WhatsApp. |
| 2026-12-21 | **Página fixa de Aparecida de Goiânia** (`/aparecida-de-goiania/`, Gefferson: "o Romário já gerou a turma de Aparecida… pode dar sequência"). Checkout próprio `off=epu7z40q` ("Aparecida de Goiânia · Lançamento R$ 97"), código NEM-APARECIDA no WhatsApp, curso grátis de Tendências Pedagógicas, faixa "Concurso de Aparecida de Goiânia - GO · Prova em 31/01/2027". `?cidade=aparecida` agora redireciona para a página fixa. A antiga versão `ap` (R$ 67) continua desligada. |
| 2026-12-21 | **5 páginas fixas novas** (Gefferson: "Vai criar uma página para cada cidade"; "o bônus de todas elas são tendências pedagógicas"). `/santa-maria-da-vitoria/` (BA, off=dmtm7j9a, prova 24/01/2027), `/praia-grande/` (SP, off=gnbiu8os, 24/01/2027), `/sao-luis-de-montes-belos/` (GO, off=g0otayvu, 24/01/2027), `/tres-arroios/` (RS, off=p2lwmorn, 31/01/2027), `/sao-joao-de-meriti/` (RJ, off=qs79cfzm, 24/01/2027). Códigos de WhatsApp NEM-SANTAMARIA, NEM-PRAIAGRANDE, NEM-MONTESBELOS, NEM-TRESARROIOS, NEM-MERITI; curso grátis de Tendências Pedagógicas em todas. `?cidade=` com o nome curto ou completo redireciona para a página da cidade. |
| 2026-12-21 | **Botão verde do WhatsApp do topo leva ao bônus** nas páginas de cidade (Gefferson: "tá vindo os contatos, tudo solicitando dúvida, não pelo material… Deixe o botãozinho do WhatsApp com o mesmo link do cardzinho do bônus"). Abre o formulário do bônus, como o atalho amarelo. Na página geral (sem bônus) continua indo ao WhatsApp; o "Tirar dúvida no WhatsApp" do fim da página segue como suporte. |
| 2026-12-21 | **Formulário do bônus saiu; bônus agora pelo WhatsApp** (Gefferson: "exclui da landing page a parte do formulário… Deixa num cardzinho só em amarelo, bônus e tira a dúvida. E aí do lado o íconezinho do WhatsApp"). Nas páginas de cidade, o card amarelo "🎁 Bônus e tire sua dúvida", o ícone verde e o "Tirar dúvida no WhatsApp" abrem o WhatsApp com "Quero receber o bônus grátis da turma de X e tirar uma dúvida. NEM-MATERIAL-<CIDADE>"; o robô manda o curso grátis e segue a conversa. O bloco #material fica escondido. Substitui a linha anterior do botão verde. Página geral sem mudança. Risco: com o WhatsApp do atendimento fora do ar, o pedido não fica mais gravado no CRM pelo formulário. |
| 2026-12-21 | **Topo fixo removido (local, aguardando publicar)**. Gefferson pediu página mais limpa e humana (referência: landing da Revisão Premium do Professor Pinguim; público de professores mais velhos). Removido o topo fixo inteiro: logo "NÃO ERRE MAIS!", botão "Quero entrar" e o cartão "Bônus e tire sua dúvida" com o ícone do WhatsApp. A primeira tela sobe (padding 48px). O WhatsApp com o código NEM-MATERIAL continua no "Tirar dúvida no WhatsApp" e nos contatos. | Clarity: 50% saem na 1ª tela; botões do topo levavam gente fria ao checkout. |
| 2026-12-21 | **Imagem do topo e selo de garantia deixaram de abrir o checkout; início de checkout 1 vez por visita** (local, aguardando publicar). Auditoria do pixel: a montagem do professor (#heroArt) e o selo "7 dias de garantia" eram links .buy que abriam a Hotmart e disparavam InitiateCheckout com um toque; viraram <div>. O InitiateCheckout (e as conversões do Google Ads no clique) agora só contam no primeiro clique de compra da visita (window.__nemIC). | Gefferson: "refaça com essas correções e manda aqui antes de subirmos". |
| 2026-12-21 | **Versão limpa, inspirada na landing do Professor Pinguim** (local, aguardando publicar). Gefferson: "segue com a limpeza inspirada no Professor Pinguim" (público de professores mais velhos; página não pode ter cara de IA). Uma fonte só (Figtree no lugar de Poppins + Inter), letras maiores (texto 18px), sem letra espaçada nem caixa alta nos rótulos, sem animações, sem revelar ao rolar. Saíram: aurora, grade, luz do cursor, faixa amarela correndo, faixa de cores, barra de progresso, montagem do topo com chips. Blocos escondidos: espelho ("Você leu Freire…"), virada, simulado, números (stats) e final. Primeira tela: foto do Prof. Romário, cidade e data em texto amarelo simples, título = a pergunta "Você acha que já domina Conhecimentos Específicos?", uma frase e um link "Ver como funciona ↓" (vai para o vídeo por dentro, não para o checkout). Tudo num bloco CSS "versão limpa" no fim do <style>, fácil de reverter. | Referências: Nutlope/hallmark e blader/humanizer (GitHub). |
| 2026-12-21 | **Foto com degradê e textos resumidos** (local, aguardando publicar). Gefferson: "deixar com degradê a foto do professor… muita informação de textos… deixar os textos mais resumidos e objetivos". Foto do topo sem caixa: brilho azul atrás e some embaixo (mask). Textos cortados com as skills copy-pagina-vendas-professores e coreyhaines31/marketingskills (copy-editing): página caiu de ~880 para ~480 palavras. Teste rápido, passos (sem emoji), livros (sem o parágrafo longo e os chips do prefácio), professor (só foto, nome e 1 parágrafo; saíram chips, 2º parágrafo, citação e a página das redes sociais), oferta (itens curtos; garantia em 1 frase). Nenhum fato novo, só cortes. | |
| 2026-12-21 | Rótulo do vídeo trocado de "veja por dentro" para "Como é por dentro do curso" (com C maiúsculo) (pedido do Gefferson). | |
| 2026-12-21 | Bloco dos livros (#livros, estante 3D) escondido a pedido do Gefferson ("tire a sessão dos livros"). | |
| 2026-12-21 | Bloco do teste rápido (#pegadinhas, cartas "Você cairia nessa?") escondido a pedido do Gefferson. | |
| 2026-12-21 | Fotos do professor tiradas da primeira tela e do bloco "Quem criou o método" (Gefferson: "está muito com cara de IA, parecendo que teve muita edição"). | |
| 2026-12-21 | **Bloco de relatos (#relatos)** antes da oferta (Gefferson: "crie uma sessão com relatos, e vamos apenas adicionando"). Só relatos reais e autorizados; sem nome nem foto sem permissão. Primeiro: Profa. J. pelo WhatsApp (autorizou usar o texto, com nome e foto desfocados). Para adicionar: copiar um <figure class="relato">. | |
| 2026-12-21 | Relatos: 2 comentários aprovados da Jholiana S. nas aulas da Hotmart (Informática e Português, 18/12/2026), com o curso indicado e só a inicial do sobrenome. Gefferson: "Pode colocar". | |
| 2026-12-21 | Relatos com o print real (Gefferson: "coloque o print real, para não parecer genérico"): WhatsApp da Profa. J. com nome e foto desfocados; comentários da Hotmart com o sobrenome desfocado. Imagens em img/relatos/. | |
| 2026-12-21 | Foto nova do professor (camisa branca, enviada pelo Gefferson) de volta no bloco "Quem criou o método", com o fundo preto recortado para ficar com a cor do cartão; sem selo e sem fundo amarelo. img/professor-romario.webp | |
| 2026-12-21 | Cartão do professor centralizado no computador (uma página só, sem a inclinação de livro), a pedido do Gefferson. | |
| 2026-12-21 | Landing com um pixel só: 1954955822535842 ("Método Não Erre Mais! (Jefferson)", conta Ofertas Low Ticket), o mesmo agora configurado na Hotmart do Romário (produto 9176508: Vendas realizadas, todos os métodos, valor da transação, Visitas na página de pagamento; envio via Web, API de Conversões pendente por token). Saiu o 1169486838799896 do professor. autoConfig desligado: sem SubscribedButtonClick. Pedido do Gefferson. | |
