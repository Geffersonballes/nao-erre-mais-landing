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

## Identidade visual

**Direção:** fundo claro creme + estilo tecnológico/IA com interação (inspirado em landings de SaaS escuras com feixes de luz neon, fluxograma animado, rótulos em fonte de código e títulos que saem do desfoque), mas com fundo claro. Três "ilhas" escuras em azul-marinho dão contraste: o card do fluxo da IA no topo, a seção das 26 pegadinhas e o card da oferta.

### Tokens (`:root` = claro; `.dark` = ilhas azul-marinho)

| Token | Claro | `.dark` | Uso |
|---|---|---|---|
| `--bg` / `--bg2` | `#FBF6EE` / `#F3EADB` | `#14213D` / `#1A2A4C` | fundos |
| `--text` / `--muted` | `#14213D` / `#5B6478` | `#EEF1F6` / `#A3ACC0` | texto |
| `--accent` | `#0B7C47` (verde escuro) | `#E4FF52` (neon) | texto de destaque, eyebrows, itálicos |
| `--cta` / `--cta-text` | `#12A15E` / `#fff` | `#E4FF52` / `#0A0D05` | botões |
| `--yellow` | `#FFE14D` | igual | marca-texto, selos de bônus |
| `--red` | `#FF5A47` | igual | erros, "Reforçar" |
| `--orange` | `#FE772B` | igual | detalhes laranja |
| `--green` | `#22C878` | igual | "Dominado", detalhes verdes |

**Cor de cada tema** (cards da seção de temas, classes `.t-*` com `--tc`/`--tc2`/`--tn`; as mesmas cores aprovadas no Estúdio):

| Tema | Classe | Cor |
|---|---|---|
| Tendências Pedagógicas | `.t-tend` | laranja #F26A1B → #FF8A2A |
| Teorias da Aprendizagem | `.t-teor` | verde #00875A → #1DBF73 |
| Avaliação da Aprendizagem | `.t-aval` | roxo #4B12C9 → #8A3BFF |
| Currículo e Didática | `.t-curr` | magenta #C8006E → #FF3D8B |
| BNCC · Anos Iniciais | `.t-bncc` | mostarda #E39B00 → #FFC629 (texto #8A5D00) |
| Alfabetização e Letramento | `.t-alfa` | turquesa #0E8F9B → #1FBFB2 |
| Direito à Educação e Inclusão | `.t-dire` | grafite #2B3442 + limão #A3E635 (texto #4D7C0F) |

Para criar uma ilha escura, adicione a classe `dark` ao elemento: os tokens trocam sozinhos.

### Tipografia (Google Fonts)

- **Títulos:** Poppins 900, **CAIXA ALTA** (`h1`, `h2`)
- **Palavra-chave em itálico:** Instrument Serif itálico (`<span class="it">`), em `--accent`, com marca-texto amarelo por baixo no claro. Uma por título.
- **Texto:** Inter
- **Rótulos técnicos** (eyebrows, status, logs, chips, metadados): JetBrains Mono, minúsculas

### Marca

- Selo **"NÃO ERRE MAIS!"**: fundo branco, borda e texto vermelhos, inclinado −3° (`.stamp`)
- Tarja verde **"PEDAGOGIA • CONHECIMENTOS ESPECÍFICOS"**
- Logo da barra: quadrado verde com ✓ + "NÃO ERRE MAIS"

### Componentes

- `.glass` card branco translúcido com sombra; `.spot` luz que segue o cursor
- `.btn` CTA verde com brilho passando; `.btn-ghost` secundário
- `.eyebrow` rótulo mono com ponto pulsante
- `.tag` `.t-grn` / `.t-yel` / `.t-red` = Dominado / Em evolução / Reforçar
- `.bonus-tag` selo amarelo com borda e sombra azul-marinho
- `.ph` marcador amarelo tracejado para dados pendentes (`[PREENCHER]`, `[CONFIRMAR]`)
- `.t-photo` foto real do Romário (base64 webp, recortada da capa do treinamento), `object-fit: cover`, nos cantos do card, com o selo "NÃO ERRE MAIS!" por cima
- `.price .from`, `.price .save` e `.sticky .was` ainda existem no CSS, mas estão sem uso (não há preço riscado nem selo de economia)

### Interações (manter todas)

1. Linhas de luz em canvas no topo e na oferta (pausam fora da tela; mais suaves no celular)
2. Fluxo da IA em SVG com pontos percorrendo caminhos + log em tempo real
3. Títulos `.blur` aparecem palavra por palavra saindo do desfoque
4. Números `data-scr` embaralham antes de fixar
5. Mini simulado em formato de chat (digitando… → questão → feedback → diagnóstico)
6. Painel de evolução: barra do Wallon sobe de Reforçar → Em evolução → Dominado
7. Linha do tempo do "Como funciona" acende com a rolagem
8. Pegadinhas: tocar para revelar o macete
9. Calculadora de ritmo (slider de minutos por dia)
10. Apostila: livros 3D dos 7 temas empilhados para folhear, arrastar e ampliar (lightbox)
11. Borda de luz girando no card da oferta; barra de progresso no topo; CTA fixo no celular

Sempre respeitar `prefers-reduced-motion` e pausar animações fora da tela.

## Ordem das seções

1. Barra (logo, status "IA online • simulados ativos", botão Começar)
2. **Hero:** selo + tarja, pill mono, H1 *"Você não precisa estudar mais. Precisa parar de **errar** o que mais cai."*, subtítulo do simulado com IA, 4 checks, CTA + "Testar 5 pegadinhas grátis", preço; à direita o card escuro do fluxo da IA
3. Números: 7 temas prontos • +400 questões nos simulados • 1 ano de acesso • 7 dias de garantia (o "+" fica fora do número embaralhado: `<b>+<span data-scr="400">`)
4. Dor (4 cards) + frase de virada
5. Comparação: banco de questões comum × Método Não Erre Mais
6. Mini simulado grátis (5 questões)
7. Como funciona (5 passos) + painel de evolução
8. Pegadinhas das bancas (ilha escura, sem número)
9. Calculadora de ritmo (base: duração real das pílulas dos 7 temas, `TOTAL = 78` min)
10. Temas (`#temas`): 7 cards, um por tema, na cor do tema, com descrição, assuntos em chips (sem número de episódio nem duração) e "simulado com mais de N questões"; 8º card "Tudo o que você recebe"
11. Apostila — **BÔNUS EM CADA TEMA** (livros 3D dos 7 temas para folhear)
12. Vídeo tutorial
13. Para quem é (3 perfis)
14. Professor (bio justificada, selos, citação, redes sociais)
15. Oferta (card escuro, caixa de bônus, preço R$ 97 à vista + "ou parcelado no cartão pela Hotmart", sem preço riscado e sem selo de economia) + garantia
16. FAQ
17. Chamada final + rodapé (redes, aviso de que não garante aprovação)

## Conteúdo e regras de copy

- **Promessa central:** "Você não precisa estudar mais. Precisa parar de errar o que mais cai." e "O simulado com IA que descobre onde você erra e treina você até acertar." Tom forte, em caixa alta nos títulos.
- **Nunca prometer aprovação ou resultado garantido** ("nunca mais vai errar", "passe garantido"). O tom é forte, mas sobre o método.
- **Não citar bancas pelo nome.** Dizer "questões de bancas reais". Foco do curso: Mato Grosso, mas a página não restringe o público por estado.
- **Nunca inventar** depoimentos, números de alunos ou resultados. Faltou dado real → marcador `.ph`.
- Preço riscado só se for um valor real; questões do mini simulado são demonstrativas e a página avisa isso.
- Frases literais do Romário (da transcrição das aulas) são preferidas a frases inventadas.
- **Nome sempre "Método Não Erre Mais!"**, com exclamação. **Nunca escrever "módulo"**: o curso é dividido em **temas**.
- **Nenhum número que limite o conteúdo:** nada de quantidade de episódios/pílulas, capítulos, páginas ou pegadinhas; nada de duração por episódio ou por tema. Questões só como "mais de N" (arredondado para baixo). Exceção aprovada: Tendências pode dizer "70 questões". "7 temas" pode aparecer.
- Os bônus de Raciocínio Lógico, Contagem e Probabilidade e Informática **não entram** na página: vão virar cursos separados na Hotmart.

### Dados do curso

- **Preço:** **R$ 97 à vista** ou parcelado no cartão pela Hotmart. **Sem preço riscado** (R$ 147 nunca foi cobrado). Número de parcelas e juros seguem a Hotmart: a página não mostra valor de parcela, número de parcelas nem "sem juros". Garantia de 7 dias. Venda pela Hotmart.
- **Acesso:** 1 ano, a partir da compra, pelo app ou site da Hotmart.
- **Os 7 temas estão prontos** (vídeos, apostila e simulado em cada um; nada "em produção"). Assuntos de cada tema (chips dos cards):
  - **Tendências Pedagógicas:** Liberais × Progressistas; Tradicional; Escola Nova; Não-Diretiva (Rogers); Tecnicista (Skinner); Libertadora (Paulo Freire); Libertária; Histórico-Crítica (Saviani). Simulado: 70 questões.
  - **Teorias da Aprendizagem:** Piaget; Vygotsky; Wallon; Ausubel; Ciclos de Vida Humana; Revisão: de quem é? Simulado: mais de 40 (são 50).
  - **Avaliação da Aprendizagem:** diagnóstica, formativa e somativa; Cipriano Luckesi; Jussara Hoffmann; análise de erros. Mais de 50 (60).
  - **Currículo e Didática:** currículo por competências; projetos didáticos; sequências didáticas; saberes docentes. Mais de 50 (60).
  - **BNCC · Anos Iniciais:** estrutura e etapas; competências gerais; Linguagens; Matemática; Ciências da Natureza; Ciências Humanas. Mais de 50 (58).
  - **Alfabetização e Letramento:** Magda Soares; psicogênese (Emilia Ferreiro); políticas públicas; métodos; sondagem da escrita; atualização das políticas. Mais de 60 (63).
  - **Direito à Educação e Inclusão:** educação, direito da criança; marcos da educação inclusiva; AEE nos anos iniciais; nova política (PAEE e PEI); quem faz o quê na inclusão. Mais de 50 (60).
- **Duração real das pílulas** (vídeos horizontais, medida em 06/12/2026): cerca de 2 min cada, 78 min somando os 7 temas. Usada só na calculadora; a página não mostra duração.
- **Simulado:** **421 questões** nos 7 temas → página diz "+400" / "mais de 400"; 10 questões sorteadas do banco do tema, com explicação em cada uma; o sorteio prioriza as que o aluno não viu; botão de reforço dos pontos fracos; cada questão indica a parte da apostila; evolução salva na conta (e-mail + PIN). Simulados no ar em https://sites.google.com/view/simulados-nao-erre-mais.
- **Bônus:** uma apostila de aprofundamento em PDF **para cada tema**: um capítulo para cada pílula, ⚠️ pegadinha, 💡 curiosidade, 🎯 como cai na prova, 📌 resumo em 1 minuto, questões comentadas, quadro comparativo, linha do tempo e glossário. Na página, a apostila aparece com os livros 3D dos 7 temas (das pastas de entrega em Downloads, convertidos para webp 620×664).
- **Professor:** Romário Costa — professor pedagogo; pós-graduado em Ensino Híbrido; graduado em Tecnologia Educacional (UFMT); formador de professores (rede municipal de Sapezal, MT); especialista em IA na personalização do ensino e da aprendizagem; criador do treinamento *Aulas Engajadoras*; músico, compositor, guitarrista, produtor audiovisual e musical. Citação: "O conhecimento é um lugar, e nós, professores, somos os guias que mostram o caminho para se chegar até ele."
- **Redes:** Instagram e TikTok @prof.romariocosta; YouTube @engajadamente. Só na seção do professor e no rodapé (nunca perto dos CTAs).

### Pendências (atualizar quando o usuário enviar)

- [x] Foto do Romário (recortada da capa do treinamento)
- [ ] `CHECKOUT_URL` da Hotmart (fim do `<script>`)
- [ ] `VIDEO_ID` do vídeo tutorial no YouTube
- [x] Tempo de acesso (FAQ): 1 ano
- [x] Apostilas: os 7 temas já têm apostila pronta (sem "próximos módulos")
- [x] Lista dos 7 temas para a seção de temas (os bônus ficam fora)
- [x] Quantitativo de questões por tema (contado nos simulados publicados)

## Fluxo de trabalho técnico

1. Editar `index.html` (CSS em `<style>`, JS em `<script>`; imagens da apostila em base64 webp).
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
