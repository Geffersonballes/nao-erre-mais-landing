"""Página "cara de dúvida" de Barra do Garças e de Lucas do Rio Verde (27/12/2026; edital na frente desde 28/12).
Quem chama é o gerar-cidades.py: ele monta a página comum da cidade e passa por pagina(), que troca o conteúdo.
O começo (pixels, Google, Clarity, modo interno) e o rodapé vêm da página comum, para não perder medição.
Preço, parcela e extras estão nas constantes abaixo: mudou na Hotmart, mude aqui e rode o gerar-cidades.py."""
import json, pathlib, re
from html import escape
from urllib.parse import quote

D = "https://naoerremais.engajadamente.cloud"
EXTRA = "R$ 27,97"
# Promoção: data FIXA, combinada com o proprietário em 28/12/2026 (duas semanas antes da prova). No dia seguinte o preço sobe de verdade: oferta na Hotmart, aqui e no robô.
WA = "556592478366"
TEMAS = ["Tendências Pedagógicas", "Teorias da Aprendizagem", "Sociologia da Educação", "Avaliação da Aprendizagem", "Currículo e Didática",
         "BNCC (Educação Infantil e Anos Iniciais)", "Alfabetização e Letramento", "Direito à Educação, Inclusão e Diversidade", "Legislação Educacional"]
CIDADES = {
    "barradogarcas": dict(pasta="barra-do-garcas", nome="Barra do Garças", curto="Barra do Garças MT", prova="31/01/2027", iso="2027-01-31", off="iiafweaf", promo="17/01/2027", promo_iso="2027-01-17", depois="R$ 77,00", preco="R$ 47,00", parc="R$ 4,86", total="R$ 58,32", cod="BARRA",
        pontos="40 dos 70", edital=["<b>R$ 5.771,96</b> salário inicial, 30 horas semanais", "<b>254</b> vagas imediatas: Anos Iniciais e Educação Infantil"], banca="com a banca organizadora do concurso",
        duvidas=[("Piaget, Vygotsky e Wallon", "Na questão, você sabe quem disse o quê?"),
                 ("Avaliação", "Duas alternativas parecem certas. Qual marcar?"),
                 ("LDB e BNCC", "Você já leu. E, mesmo assim, erra a questão?")],
        fora="Português, Raciocínio Lógico e Matemático, História de Barra do Garças, leis municipais, regras do serviço público e redação",
        cargo=[("cargo", "Serve para Anos Iniciais e Educação Infantil?",
                "<p><b>Anos Iniciais:</b> é onde o curso mais bate com o edital.</p>"
                "<p><b>Educação Infantil:</b> serve em parte. Tem aula das Diretrizes, do brincar e da rotina da creche e da pré-escola. Não há aula de história da educação infantil, acolhimento, passagem para o ensino fundamental, organização dos espaços nem cuidados de saúde, higiene, alimentação e segurança. E nem tudo do curso cai para esse cargo: Tendências Pedagógicas, Sociologia da Educação e a parte de Anos Iniciais não estão nesse edital.</p>"
                "<p><b>Outras matérias e outros cargos:</b> não serve.</p>")],
        infantil="Educação Infantil: o curso serve só em parte. Veja nas perguntas abaixo.",
        avulso="Português e Matemática são cursos à parte: " + EXTRA + " cada, só se você adicionar.",
        gratis="material grátis de História e Leis do Município", gratis_art="o", convite="Grátis pelo WhatsApp, sem precisar comprar: 6 aulas em vídeo, apostila e simulado de História e Leis do Município"),
    "lucas": dict(pasta="lucas-do-rio-verde", nome="Lucas do Rio Verde", curto="Lucas do Rio Verde MT", prova="14/02/2027", iso="2027-02-14", off="nkedhhm5", promo="31/01/2027", promo_iso="2027-01-31", depois="R$ 77,00", preco="R$ 47,00", parc="R$ 4,86", total="R$ 58,32", cod="LUCAS",
        pontos="50 dos 80", edital=["<b>R$ 6.255,47</b> vencimento base do cargo, 30 horas semanais, para cadastro de reserva"], banca="com a banca Selecon",
        duvidas=[("Piaget, Vygotsky, Wallon e Ausubel", "Na questão, você sabe quem disse o quê?"),
                 ("Avaliação", "Duas alternativas parecem certas. Qual marcar?"),
                 ("Paulo Freire, LDB e BNCC", "Você já leu. E, mesmo assim, erra a questão?")],
        fora="Português, Legislação da Administração Pública e redação", cargo=[],
        avulso="Português é um curso à parte: " + EXTRA + ", só se você adicionar.",
        gratis="material grátis de Administração Pública e Leis do Município", gratis_art="o", convite="Grátis pelo WhatsApp, sem precisar comprar: 5 aulas em vídeo, 2 apostilas e 2 simulados de Administração Pública e Leis do Município"),
}
FOTOS = [   # arquivo, legenda, segundos na tela, descrição. Telas e páginas verdadeiras do curso; quem monta é o carrossel.py (pasta do cliente)
    ("2-por-dentro", "Por dentro da apostila", 8, "Quadros do capítulo 6 da apostila de Tendências Pedagógicas: Pegadinhas (Libertadora é diferente de Libertária) e Curiosidade (as palavras geradoras no método freireano)"),
    ("3-questao", "Qual você marcaria?", 13, "Questão da apostila de Tendências Pedagógicas: um estudo de caso e quatro alternativas"),
    ("4-aula", "Uma aula em vídeo", 5, "Cena de uma aula em vídeo com a pergunta: sabe que tendência é essa?"),
    ("5-simuladao", "Simuladão de 30 questões", 13, "Tela da questão 1 de 30 do Simuladão"),
]
ZAP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.600 15.100L2 22l5-1.300A10 10 0 1 0 12 2zm0 18.200a8.200 8.200 0 0 1-4.200-1.200l-.3-.2-3 .8.8-2.900-.2-.3A8.200 8.200 0 1 1 12 20.200zm4.700-6.100c-.3-.1-1.500-.7-1.800-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.700 6.700 0 0 1-3.300-2.900c-.3-.4.2-.4.7-1.300.1-.2 0-.3 0-.5l-.8-1.900c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.8.8-1 1.700-1 2.300 0 1.300 1 2.600 1.100 2.800.1.2 1.900 3 4.700 4.200 1.700.7 2.400.8 3.300.6.5-.1 1.500-.6 1.700-1.200.2-.6.2-1.100.1-1.200 0-.1-.2-.2-.5-.3z"/></svg>'

AQUI = pathlib.Path(__file__).parent
limpo = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).replace(" .", ".").replace(" ,", ",").strip()


def pagina(atual, c):
    PRECO, PARC, TOTAL = c["preco"], c["parc"], c["total"]   # o preço é de cada cidade: a promoção acaba em dias diferentes
    VALOR = PRECO.replace("R$ ", "").replace(",", ".")   # o mesmo preço, no formato do Google e do Meta
    link = f"https://pay.hotmart.com/R108836375E?off={c['off']}&checkoutMode=10&split=1"
    url = f"{D}/{c['pasta']}/"
    bt = lambda ev, txt=f"Quero ser aprovado · {PRECO}": f'<a class="bt cta" href="{link}" data-ev="{ev}">{txt}</a>'
    zap = lambda ev: (f'<a class="bt2 wa" target="_blank" rel="noopener" data-ev="{ev}" href="https://wa.me/{WA}?text=' + quote(
        f"Olá! Vim pela página do Método Não Erre Mais e quero tirar uma dúvida da turma de {c['nome']}. NEM-{c['cod']}") + f'">{ZAP}Tirar dúvida no WhatsApp</a>')
    pede = f"https://wa.me/{WA}?text=" + quote(f"Olá! Quero receber {c['gratis_art']} {c['gratis']} da turma de {c['nome']} e tirar uma dúvida. NEM-MATERIAL-{c['cod']}")

    faq = [
        ("serve", "O curso cobre todo o edital?",
         f"<p><b>Não.</b> É só de Conhecimentos Específicos, a parte que mais vale pontos. Comparamos os assuntos do edital com os nomes das 103 aulas: vários aparecem só em parte{' e, na Educação Infantil, alguns não têm aula' if c.get('infantil') else ''}.</p>"
         f"<p><b>Ficam de fora:</b> {c['fora']}.</p><p><b>Os 9 temas:</b> {'; '.join(TEMAS)}.</p>"),
        *c["cargo"],
        ("tempo", "Ainda dá tempo até a prova?",
         "<p>Dá para começar hoje. São menos de 6 horas de aula, em vídeos de cerca de 3 minutos, e o simulado mostra o que rever primeiro.</p>"),
        ("gratis", "Isso não tem de graça na internet?",
         "<p>Aula solta tem. O simulado do curso mostra em qual assunto você ainda erra, com a questão comentada.</p>"),
        ("quem", "Quem é o professor?",
         "<p>Prof. Romário Costa. Forma professores na rede municipal de Sapezal (MT).</p>"),
        ("seguro", "É seguro? E se eu não gostar?",
         "<p>O pagamento é na Hotmart, uma empresa que vende cursos pela internet. É ela que pede o CPF. O acesso chega no seu e-mail e abre no celular ou no computador. Travou? A gente ajuda no WhatsApp.</p>"
         "<p>Não gostou? Em até 7 dias da compra, peça em refund.hotmart.com, com o e-mail e o código da compra. A Hotmart devolve 100%.</p>"),
    ]
    dados = {"@context": "https://schema.org", "@graph": [
        {"@type": "Course", "@id": url + "#curso", "name": f"Método Não Erre Mais! Pedagogia para o concurso de {c['nome']} - MT", "url": url, "inLanguage": "pt-BR",
         "description": f"Curso online de Pedagogia, com Conhecimentos Específicos e Legislação Educacional, para quem vai fazer o concurso de professor de {c['nome']} - MT: vídeos curtos, apostila em PDF de cada tema e simulado com mais de 800 questões comentadas.",
         "image": D + "/tour_capa.jpg", "teaches": TEMAS,
         "provider": {"@type": "Organization", "name": "Método Não Erre Mais!", "url": D + "/"},
         "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "instructor": {"@type": "Person", "name": "Romário Costa", "jobTitle": "Formador de professores na rede municipal de Sapezal (MT)"}},
         "offers": {"@type": "Offer", "price": VALOR, "priceCurrency": "BRL", "priceValidUntil": c["promo_iso"], "category": "Paid", "availability": "https://schema.org/InStock", "url": url}},
        {"@type": "FAQPage", "@id": url + "#duvidas", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": limpo(r)}} for _, q, r in faq]}]}

    titulo = f"Concurso {c['curto']}: Pedagogia | Método Não Erre Mais!"
    desc = f"Concurso de professor de {c['nome']} - MT: curso online de Pedagogia, Conhecimentos Específicos e Legislação Educacional. Vídeos, apostilas e simulado. {PRECO}."
    cab = atual[:atual.index("</head>")].replace("edite o index.html) */", "edite pagina-duvida/montar.py) */")
    cab = re.sub(r"<style>[\s\S]*?</style>", lambda m: "<style>\n" + (AQUI / "estilo.css").read_text(encoding="utf-8") + "</style>", cab, count=1)
    cab = re.sub(r"<title>[^<]*</title>", f"<title>{escape(titulo)}</title>", cab)
    cab = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{escape(desc)}">', cab)
    cab = re.sub(r'<meta property="og:title"[^>]*>\n<meta property="og:description"[^>]*>',
        f'<meta property="og:type" content="website">\n<meta property="og:locale" content="pt_BR">\n<meta property="og:site_name" content="Método Não Erre Mais!">\n<meta property="og:url" content="{url}">\n'
        f'<meta property="og:title" content="Você lê, grifa, resume. E na hora da questão?">\n<meta property="og:description" content="{escape(desc)}">\n'
        f'<meta property="og:image" content="{D}/tour_capa.jpg">\n<meta property="og:image:width" content="1280">\n<meta property="og:image:height" content="720">\n<meta name="twitter:card" content="summary_large_image">', cab)
    assert "og:image" in cab and cab.count("<title>") == 1
    cab += '<script type="application/ld+json">' + json.dumps(dados, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"

    fotos = "\n".join(f'    <figure data-d="{(0, 1, 2, -1)[k]}" data-t="{seg}"><img src="/img/material/{n}.webp?v=4" width="1200" height="1000" alt="{escape(alt)}" loading="lazy" decoding="async"><figcaption>{leg}</figcaption></figure>' for k, (n, leg, seg, alt) in enumerate(FOTOS))
    corpo = f"""</head>
<body>
<div class="faixa">Concurso de {c['nome']} - MT · Prova prevista para {c['prova']} <span class="dias" data-prova="{c['iso']}"></span></div>
<main>
<!-- 1. TOPO: a dor em pergunta e o edital da cidade. Os números do edital ficam aqui: foi o bloco que mais prendeu gente no Clarity de 24/12 -->
<section class="topo">
  <figure class="cena"><picture><source media="(min-width:760px)" srcset="/img/professor-lousa-larga.webp?v=1"><img src="/img/professor-lousa.webp?v=1" width="1080" height="1293" alt="Prof. Romário Costa na frente da lousa" fetchpriority="high" decoding="async"></picture><figcaption>Prof. Romário</figcaption></figure>
  <h1><span class="diz">Professor(a) Pedagogo(a), você lê, grifa, resume.</span> <span class="hora">E na hora da questão?</span></h1>
  <div class="acao">
    {bt('cta_topo')}
    <p class="oque"><b>Método Não Erre Mais! Curso online de Pedagogia para concursos: só Conhecimentos Específicos e Legislação Educacional.</b></p>
    <p class="gar">Promoção até {c['promo'][:5]}. Depois, {c['depois']}.<br>7 dias para pedir o dinheiro de volta.</p>
  </div>
</section>
<section class="dados"><div class="col">
  <p class="conf">Curso conferido com o edital de {c['nome']}</p>
  <ul class="edital" aria-label="Dados do edital">
    {''.join(f"<li>{x}</li>" for x in c['edital'])}<li class="largo"><b>{c['pontos']} pontos</b> da prova objetiva são de Específicos</li>
  </ul>
</div></section>

<!-- 2. ESTÁ NO EDITAL: o assunto escrito no edital e a dúvida da hora da questão. A página não responde, o curso responde -->
<section id="duvidas" class="alt"><div class="col">
  <h2>Está no edital de {c['nome']}</h2>
  <p class="sub">Às vezes, só um detalhe separa a certa da errada.</p>
  <ul class="per">
    {''.join(f"<li><b>{a}</b>{b}</li>" for a, b in c['duvidas'])}
  </ul>
  <p class="vira">O detalhe que muda a resposta está dentro do curso.</p>
</div></section>

<!-- 3. ESPIE: só o carrossel mostra o curso (pedido de 28/12), preço e botão. A amostra grátis só aparece depois daqui -->
<section id="recebe"><div class="col" id="oferta">
  <h2>Espie o método por dentro</h2>
  <img class="capas" src="/img/material/capas-9.webp?v=1" width="1136" height="728" alt="Capas das 9 apostilas do curso: {'; '.join(TEMAS)}" loading="lazy" decoding="async">
  <p class="dir"><b>Direto ao ponto, sem enrolação.</b> 9 apostilas objetivas, vídeos de cerca de 3 minutos e mais de 800 questões comentadas. 6 meses de acesso.</p>
  <div class="fotos" id="fotos" tabindex="0" role="group" aria-label="Fotos do material: passe com o dedo ou com as setas">
{fotos}
  </div>
  <noscript><style>.fotos{{display:block}}.fotos figure{{margin:0 auto 12px;transform:none!important;opacity:1!important}}.passa{{display:none}}</style></noscript>
  <div class="passa"><button type="button" data-p="-1" aria-label="Foto anterior">‹</button><span class="meio"><span class="tr" aria-hidden="true">{"<i></i>" * len(FOTOS)}</span><span id="conta">1 de {len(FOTOS)}</span></span><button type="button" data-p="1" aria-label="Próxima foto">›</button></div>
  <div id="preco">
    <p class="promo">Promoção válida até {c['promo']}</p>
    <p class="preco">{PRECO} <small>à vista</small></p>
    <p class="n">no Pix, no cartão ou em 12x de {PARC} (total {TOTAL})</p>
    <p class="n"><b>Depois dessa data: {c['depois']}.</b></p>
    {bt('cta_oferta', 'Quero ser aprovado')}
    <p class="n">7 dias para pedir o dinheiro de volta.</p>
    {f'<p class="n"><b>{c["infantil"]}</b></p>' if c.get("infantil") else ''}
    <p class="n">{c['avulso']}</p>
  </div>
</div></section>

<!-- 4. FICOU ALGUMA DÚVIDA? -->
<section id="faq" class="alt"><div class="col">
  <h2>Ficou alguma dúvida?</h2>
  <div class="faq">
""" + "\n".join(f'    <details id="{i}"><summary>{q}</summary>{r}</details>' for i, q, r in faq) + f"""
  </div>
</div></section>

<!-- 5. FECHAMENTO -->
<section id="fim"><div class="col">
  <h2>E se o que falta for o método?</h2>
  <div class="compra">
    {bt('cta_fim')}
    {zap('duvida_fim')}
  </div>
  <p class="antes"><a class="pede" target="_blank" rel="noopener" data-ev="bonus_whatsapp" href="{pede}">{c['convite']}</a></p>
</div></section>
</main>
"""
    rod = atual[atual.index("<footer>"):atual.index("</footer>") + 9]
    js = (AQUI / "pagina.js").read_text(encoding="utf-8").replace("{{LINK}}", link).replace("{{PRECO}}", f"{float(VALOR):g}")
    fim = f"""{rod}
<div class="barra" id="sticky"><div class="p">{PRECO}<small>à vista</small></div><a class="bt cta" href="{link}" data-ev="cta_barra">Quero ser aprovado</a></div>
<script>
{js}</script>
</body>
</html>
"""
    corpo = re.sub(r"<!--.*?-->\n?", "", corpo, flags=re.S)   # anotações ficam só aqui, não na página
    corpo, fim = (re.sub(r"R\$ (?=\d)", "R$&nbsp;", x) for x in (corpo, fim))  # o preço nunca quebra de linha
    return cab + corpo + fim
