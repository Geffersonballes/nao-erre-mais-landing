"""Página "cara de dúvida" de Barra do Garças e de Lucas do Rio Verde (27/12/2026).
Quem chama é o gerar-cidades.py: ele monta a página comum da cidade e passa por pagina(), que troca o conteúdo.
O começo (pixels, Google, Clarity, modo interno) e o rodapé vêm da página comum, para não perder medição.
Preço, parcela e extras estão nas constantes abaixo: mudou na Hotmart, mude aqui e rode o gerar-cidades.py."""
import json, pathlib, re
from html import escape
from urllib.parse import quote

D = "https://naoerremais.engajadamente.cloud"
PRECO, PARC, TOTAL, DE, EXTRA = "R$ 47,00", "R$ 4,86", "R$ 58,32", "R$ 97,00", "R$ 27,97"
WA = "556592478366"
VALOR = PRECO.replace("R$ ", "").replace(",", ".")   # o mesmo preço, no formato do Google e do Meta
TEMAS = ["Tendências Pedagógicas", "Teorias da Aprendizagem", "Sociologia da Educação", "Avaliação da Aprendizagem", "Currículo e Didática",
         "BNCC (Educação Infantil e Anos Iniciais)", "Alfabetização e Letramento", "Direito à Educação, Inclusão e Diversidade", "Legislação Educacional"]
CIDADES = {
    "barradogarcas": dict(pasta="barra-do-garcas", nome="Barra do Garças", curto="Barra do Garças MT", prova="31/01/2027", iso="2027-01-31", off="iiafweaf", cod="BARRA",
        pontos="40 dos 70", edital=["<b>R$ 5.771,96</b> salário inicial, 30 horas semanais", "<b>254</b> vagas imediatas: Anos Iniciais e Educação Infantil"], banca="com a banca organizadora do concurso",
        serve="Quais são os 9 temas? Servem para o meu cargo?",
        cobre=["Servem para boa parte de Conhecimentos Específicos, nos Anos Iniciais e na Educação Infantil.",
               "<b>Na Educação Infantil</b>, tem aula das Diretrizes, do brincar e da rotina da creche e da pré-escola. Não tem de acolhimento, organização dos espaços nem segurança das crianças, e nem todos os 9 temas caem.",
               "<b>Outras partes da prova ficam de fora:</b> Português, Raciocínio Lógico, História de Barra do Garças, leis municipais, regras do serviço público e redação."],
        avulso="Português e Matemática são à parte: " + EXTRA + " cada, só se você adicionar.",
        gratis="material grátis de História e Leis do Município", gratis_art="o", convite="Grátis no WhatsApp, à parte do curso: História e Leis do Município"),
    "lucas": dict(pasta="lucas-do-rio-verde", nome="Lucas do Rio Verde", curto="Lucas do Rio Verde MT", prova="14/02/2027", iso="2027-02-14", off="nkedhhm5", cod="LUCAS",
        pontos="50 dos 80", edital=["<b>R$ 6.255,47</b> vencimento base do cargo, 30 horas semanais, para cadastro de reserva"], banca="com a banca Selecon",
        serve="Quais são os 9 temas? Servem para esta prova?",
        cobre=["Servem para boa parte de Conhecimentos Específicos.",
               "<b>Outras partes da prova ficam de fora:</b> Português, Legislação da Administração Pública e redação."],
        avulso="Português é à parte: " + EXTRA + ", só se você adicionar.",
        gratis="amostra grátis de Tendências Pedagógicas", gratis_art="a", convite="Amostra grátis no WhatsApp: Tendências Pedagógicas"),
}
FOTOS = [   # telas e páginas verdadeiras do curso; quem monta é o carrossel.py (pasta do cliente)
    ("2-por-dentro", "Por dentro da apostila", "Quadros do capítulo 6 da apostila de Tendências Pedagógicas: Pegadinhas (Libertadora é diferente de Libertária) e Curiosidade (as palavras geradoras no método freireano)"),
    ("3-questao", "Qual você marcaria?", "Questão da apostila de Tendências Pedagógicas: um estudo de caso e quatro alternativas"),
    ("1-apostilas", "9 apostilas em PDF, uma por tema", "Capas das 9 apostilas do curso: " + "; ".join(TEMAS)),
    ("4-aula", "Vídeos de cerca de 3 minutos", "Cena de uma aula em vídeo com a pergunta: sabe que tendência é essa?"),
    ("5-simuladao", "Simuladão de 30 questões", "Tela da questão 1 de 30 do Simuladão"),
]
ZAP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.600 15.100L2 22l5-1.300A10 10 0 1 0 12 2zm0 18.200a8.200 8.200 0 0 1-4.200-1.200l-.3-.2-3 .8.8-2.900-.2-.3A8.200 8.200 0 1 1 12 20.200zm4.700-6.100c-.3-.1-1.500-.7-1.800-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.700 6.700 0 0 1-3.300-2.900c-.3-.4.2-.4.7-1.300.1-.2 0-.3 0-.5l-.8-1.900c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.8.8-1 1.700-1 2.300 0 1.300 1 2.600 1.100 2.800.1.2 1.900 3 4.700 4.200 1.700.7 2.400.8 3.300.6.5-.1 1.500-.6 1.700-1.200.2-.6.2-1.100.1-1.200 0-.1-.2-.2-.5-.3z"/></svg>'

AQUI = pathlib.Path(__file__).parent
limpo = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).replace(" .", ".").replace(" ,", ",").strip()


def pagina(atual, c):
    link = f"https://pay.hotmart.com/R108836375E?off={c['off']}&checkoutMode=10&split=1"
    url = f"{D}/{c['pasta']}/"
    bt = lambda ev, txt=f"Quero ser aprovado · {PRECO}": f'<a class="bt cta" href="{link}" data-ev="{ev}">{txt}</a>'
    zap = lambda ev: (f'<a class="bt2 wa" target="_blank" rel="noopener" data-ev="{ev}" href="https://wa.me/{WA}?text=' + quote(
        f"Olá! Vim pela página do Método Não Erre Mais e quero tirar uma dúvida da turma de {c['nome']}. NEM-{c['cod']}") + f'">{ZAP}Tirar dúvida no WhatsApp</a>')
    pede = f"https://wa.me/{WA}?text=" + quote(f"Olá! Quero receber {c['gratis_art']} {c['gratis']} da turma de {c['nome']} e tirar uma dúvida. NEM-MATERIAL-{c['cod']}")

    faq = [
        ("serve", c["serve"],
         f"<p><b>Os 9 temas:</b> {'; '.join(TEMAS)}.</p>" + "".join(f"<p>{x}</p>" for x in c["cobre"])),
        ("tempo", "Ainda dá tempo até a prova?",
         "<p>Dá para começar hoje. São menos de 6 horas de aula, em vídeos de cerca de 3 minutos, e o simulado mostra o que rever primeiro.</p>"),
        ("gratis", "Isso não tem de graça na internet?",
         "<p>Aula solta tem. O simulado do curso mostra em qual assunto você ainda erra, com a questão comentada.</p>"),
        ("seguro", "É seguro? Como eu recebo?",
         "<p>O pagamento é na Hotmart, uma empresa que vende cursos pela internet. É ela que pede o CPF. O acesso chega no seu e-mail, e você assiste no celular ou no computador. Travou? A gente ajuda no WhatsApp.</p>"),
        ("volta", "Como peço o dinheiro de volta?",
         "<p>Em até 7 dias da compra, em refund.hotmart.com, com o e-mail e o código da compra. A Hotmart devolve 100%.</p>"),
    ]
    dados = {"@context": "https://schema.org", "@graph": [
        {"@type": "Course", "@id": url + "#curso", "name": f"Método Não Erre Mais! Pedagogia para o concurso de {c['nome']} - MT", "url": url, "inLanguage": "pt-BR",
         "description": f"Curso online de Pedagogia e leis da educação para quem vai fazer o concurso de professor de {c['nome']} - MT: vídeos curtos, apostila em PDF de cada tema e simulado com mais de 800 questões comentadas.",
         "image": D + "/tour_capa.jpg", "teaches": TEMAS,
         "provider": {"@type": "Organization", "name": "Método Não Erre Mais!", "url": D + "/"},
         "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "instructor": {"@type": "Person", "name": "Romário Costa", "jobTitle": "Formador de professores na rede municipal de Sapezal (MT)"}},
         "offers": {"@type": "Offer", "price": VALOR, "priceCurrency": "BRL", "category": "Paid", "availability": "https://schema.org/InStock", "url": url}},
        {"@type": "VideoObject", "@id": url + "#video", "name": "Prof. Romário Costa fala do Método Não Erre Mais!", "description": "O professor fala do curso e mostra por dentro os temas, as aulas em vídeo, a apostila em PDF e o simulado.",
         "thumbnailUrl": D + "/tour_capa.jpg", "contentUrl": D + "/video/curso2-720.mp4", "uploadDate": "2026-12-26T12:00:00-04:00", "duration": "PT58S", "inLanguage": "pt-BR"},
        {"@type": "FAQPage", "@id": url + "#duvidas", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": limpo(r)}} for _, q, r in faq]}]}

    titulo = f"Concurso {c['curto']}: Pedagogia | Método Não Erre Mais!"
    desc = f"Vai fazer o concurso de professor de {c['nome']} - MT? Curso online de Pedagogia e leis da educação: vídeos curtos, apostila em PDF e simulado. {PRECO}."
    cab = atual[:atual.index("</head>")].replace("edite o index.html) */", "edite pagina-duvida/montar.py) */")
    cab = re.sub(r"<style>[\s\S]*?</style>", lambda m: "<style>\n" + (AQUI / "estilo.css").read_text(encoding="utf-8") + "</style>", cab, count=1)
    cab = re.sub(r"<title>[^<]*</title>", f"<title>{escape(titulo)}</title>", cab)
    cab = re.sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{escape(desc)}">', cab)
    cab = re.sub(r'<meta property="og:title"[^>]*>\n<meta property="og:description"[^>]*>',
        f'<meta property="og:type" content="website">\n<meta property="og:locale" content="pt_BR">\n<meta property="og:site_name" content="Método Não Erre Mais!">\n<meta property="og:url" content="{url}">\n'
        f'<meta property="og:title" content="Você estuda e, na prova, mistura tudo?">\n<meta property="og:description" content="{escape(desc)}">\n'
        f'<meta property="og:image" content="{D}/tour_capa.jpg">\n<meta property="og:image:width" content="1280">\n<meta property="og:image:height" content="720">\n<meta name="twitter:card" content="summary_large_image">', cab)
    assert "og:image" in cab and cab.count("<title>") == 1
    cab += '<script type="application/ld+json">' + json.dumps(dados, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"

    fotos = "\n".join(f'    <figure><img src="/img/material/{n}.webp?v=1" width="1200" height="1000" alt="{escape(alt)}" loading="lazy" decoding="async"><figcaption>{leg}</figcaption></figure>' for n, leg, alt in FOTOS)
    corpo = f"""</head>
<body>
<div class="faixa">Concurso de {c['nome']} - MT · Prova prevista para {c['prova']} <span class="dias" data-prova="{c['iso']}"></span></div>
<main>
<!-- 1. TOPO: a dor em pergunta. Os dados do edital ficam aqui: foi o bloco que mais prendeu gente no Clarity de 24/12 -->
<section class="topo"><div class="col">
  <h1>Professor(a) Pedagogo(a), você estuda e, na prova, mistura tudo?</h1>
  <div class="dupla">
    <div class="diz"><p class="sub">Às vezes, só um detalhe separa a certa da errada. O Método Não Erre Mais! mostra qual é.</p>
    <img class="capas" src="/img/material/capas-topo.webp" width="546" height="203" alt="Capas de 3 das 9 apostilas do curso" decoding="async"></div>
    <figure><img src="/img/professor-romario.webp?v=1" width="640" height="786" alt="Prof. Romário Costa" fetchpriority="high" decoding="async"><figcaption>Prof. Romário</figcaption></figure>
  </div>
  <div class="compra">
    {bt('cta_topo')}
    <p class="oque"><b>Curso online só de Específicos: Pedagogia e leis da educação.</b></p>
    <p class="gar">7 dias para pedir o dinheiro de volta.</p>
  </div>
  <ul class="edital" aria-label="Dados do edital">
    {''.join(f"<li>{x}</li>" for x in c['edital'])}<li class="largo"><b>{c['pontos']} pontos</b> da prova objetiva são de Específicos</li>
  </ul>
</div></section>

<!-- 2. VOCÊ TEM ESSA DÚVIDA? Perguntas abertas: a página não responde, o curso responde -->
<section id="duvidas" class="alt"><div class="col">
  <h2>Você tem essa dúvida?</h2>
  <ul class="per">
    <li>Duas alternativas parecem certas. Qual marcar?</li>
    <li>Piaget, Vygotsky, Wallon: quem disse o quê?</li>
    <li>Já leu Paulo Freire, a LDB e a BNCC, e mesmo assim erra a questão?</li>
    <li>Qual assunto está tirando os seus pontos?</li>
  </ul>
  <p class="vira">As respostas estão dentro do curso.</p>
</div></section>

<!-- 3. O QUE VOCÊ RECEBE: fotos nítidas (28/12), preço e botão. A amostra grátis só aparece depois daqui -->
<section id="recebe"><div class="col" id="oferta">
  <h2>O que você recebe</h2>
  <div class="fotos" id="fotos" tabindex="0" role="group" aria-label="Fotos do material: deslize para o lado">
{fotos}
  </div>
  <div class="passa"><button type="button" data-p="-1" aria-label="Foto anterior">‹</button><span id="conta">1 de {len(FOTOS)}</span><button type="button" data-p="1" aria-label="Próxima foto">›</button></div>
  <ul class="lista">
    <li><b>9 apostilas</b> em PDF</li>
    <li><b>Simulado que mostra onde você erra</b>: mais de 800 questões comentadas</li>
    <li><b>Mais de 100 vídeos</b> curtos</li>
    <li><b>6 meses</b> de acesso, no celular ou no computador</li>
  </ul>
  <div id="preco">
    <p class="de">Custava <s>{DE}</s> até 23/12/2026</p>
    <p class="preco">{PRECO} <small>à vista</small></p>
    <p class="n">no Pix, no cartão ou em 12x de {PARC} (total {TOTAL})</p>
    {bt('cta_oferta', 'Quero ser aprovado')}
    <p class="n">7 dias para pedir o dinheiro de volta.</p>
    <p class="n">{c['avulso']}</p>
  </div>
</div></section>

<!-- 4. QUEM FEZ -->
<section id="quem" class="alt"><div class="col">
  <h2>Quem fez o curso?</h2>
  <p class="nome">Prof. Romário Costa</p>
  <p class="cargo">Forma professores na rede municipal de Sapezal (MT)</p>
  <button class="tour-v" id="tourV" type="button" aria-label="Assistir ao vídeo do professor, 1 minuto">
    <img src="/tour_capa.jpg?v=20261224" width="1280" height="720" alt="Prof. Romário Costa fala do curso" loading="lazy" decoding="async">
    <span class="tour-play" aria-hidden="true"></span><span class="tour-dur">Ouça o professor · 1 min</span>
  </button>
  <p class="antes"><a class="pede" target="_blank" rel="noopener" data-ev="bonus_whatsapp" href="{pede}">{c['convite']}</a></p>
</div></section>

<!-- 5. FICOU ALGUMA DÚVIDA? -->
<section id="faq"><div class="col">
  <h2>Ficou alguma dúvida?</h2>
  <div class="faq">
""" + "\n".join(f'    <details id="{i}"><summary>{q}</summary>{r}</details>' for i, q, r in faq) + f"""
  </div>
</div></section>

<!-- 6. FECHAMENTO -->
<section id="fim" class="alt"><div class="col">
  <h2>Cansou de misturar tudo na prova?</h2>
  <div class="compra">
    {bt('cta_fim')}
    {zap('duvida_fim')}
  </div>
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
