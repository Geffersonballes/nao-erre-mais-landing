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
        pontos="40 dos 70", banca="com a banca organizadora do concurso",
        ver='Serve para <a href="#serve" class="abre">Anos Iniciais</a> e <a href="#infantil" class="abre">Educação Infantil</a>.',
        serve="Sim. Serve para boa parte de Conhecimentos Específicos, matéria que vale",
        cobre=["<b>Nos Anos Iniciais, também tem aula de:</b> Diretrizes do Ensino Fundamental de 9 anos, tecnologias digitais e convivência escolar.",
               "<b>Na Educação Infantil, também tem aula de:</b> Diretrizes da Educação Infantil, cuidar e educar, rotina e brincar.",
               "<b>Ficam de fora:</b> Português, Raciocínio Lógico, História de Barra do Garças, leis municipais, regras do serviço público e redação."],
        infantil="<p>Sim. Entram a BNCC da Educação Infantil, as teorias da aprendizagem, a inclusão e parte das leis da educação. Também tem aula das <b>Diretrizes da Educação Infantil</b> e do <b>dia a dia da creche e da pré-escola</b>: cuidar e educar, rotina, segurança e brincar.</p><p>Nem todos os 9 temas caem para esse cargo. <a class=\"wa\" data-ev=\"whatsapp_infantil\" target=\"_blank\" rel=\"noopener\" href=\"ZAPINFANTIL\">Ficou em dúvida? Pergunte no WhatsApp</a>.</p>",
        extras="dois cursos à parte, de Português e de Matemática, por " + EXTRA + " cada", perg="E Português e Matemática?", avulso="Português e Matemática são à parte, " + EXTRA + " cada.",
        gratis="material grátis de História e Leis do Município", gratis_art="o", gratis_txt="Não faz parte dos 9 temas, mas mostra como o professor ensina."),
    "lucas": dict(pasta="lucas-do-rio-verde", nome="Lucas do Rio Verde", curto="Lucas do Rio Verde MT", prova="14/02/2027", iso="2027-02-14", off="nkedhhm5", cod="LUCAS",
        pontos="50 dos 80", banca="com a banca Selecon",
        ver='<a href="#serve" class="abre">Veja o que entra e o que fica de fora</a>', infantil="",
        serve="Sim. Serve para boa parte de Conhecimentos Específicos, matéria que vale",
        cobre=["<b>Também tem aula de:</b> gestão da sala de aula e mediação de conflitos.",
               "<b>Ficam de fora:</b> Português, Legislação da Administração Pública e redação."],
        extras="um curso à parte, de Português, por " + EXTRA, perg="E Português?", avulso="Português é à parte, " + EXTRA + ".",
        gratis="amostra grátis de Tendências Pedagógicas", gratis_art="a", gratis_txt="É um dos 9 temas do curso."),
}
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
        ("serve", f"Serve para o concurso de {c['nome']}?",
         f"<p>{c['serve']} {c['pontos']} pontos da prova objetiva.</p><p><b>Os 9 temas:</b> {'; '.join(TEMAS)}.</p>"
         + "".join(f"<p>{x}</p>" for x in c["cobre"])),
        *([("infantil", "Vou para a Educação Infantil. Serve?", c["infantil"].replace("ZAPINFANTIL", f"https://wa.me/{WA}?text=" + quote(f"Olá! Vou fazer o concurso de {c['nome']} para a Educação Infantil e quero saber se o curso serve para mim. NEM-{c['cod']}")))] if c["infantil"] else []),
        ("tempo", "Ainda dá tempo até a prova?",
         "<p>Dá para começar hoje. Os vídeos são curtos, e o simulado mostra o que rever primeiro, para você usar os dias que faltam no que ainda erra. Ver tudo até a prova depende da sua rotina.</p>"),
        ("gratis", "Isso não tem de graça na internet?",
         "<p>Aula solta tem. Mas mais uma aula não mostra onde você ainda erra. Aqui os 9 temas estão num lugar só, e o simulado explica cada questão.</p>"),
        ("antes", "Posso ver como ele ensina antes de pagar?",
         f'<p>Pode. <a class="pede" target="_blank" rel="noopener" data-ev="bonus_whatsapp" href="{pede}">Peça no WhatsApp {c["gratis_art"]} {c["gratis"]}</a>. Abre na Hotmart, com um cadastro grátis, sem cartão. {c["gratis_txt"]}</p>'),
        ("seguro", "É seguro? Por que pede CPF?",
         "<p>Quem recebe o pagamento é a Hotmart, uma empresa que vende cursos pela internet. É ela que pede nome, e-mail, CPF e celular. No WhatsApp, nunca mande senha nem número de cartão: a gente não precisa deles.</p>"),
        ("recebo", "Como eu recebo? E se eu não conseguir entrar?",
         "<p>O acesso chega no e-mail que você colocar na compra. Você assiste no aplicativo ou no site da Hotmart, no celular ou no computador. No simulado, você entra com seu e-mail e uma senha de 4 números que você cria. Travou? A gente ajuda no WhatsApp.</p>"),
        ("extras", c["perg"],
         f"<p>{'São dois cursos' if 'dois' in c['extras'] else 'É um curso'} à parte, por {EXTRA}{' cada' if 'dois' in c['extras'] else ''}. Aparece{'m' if 'dois' in c['extras'] else ''} na tela de pagamento e só entra{'m' if 'dois' in c['extras'] else ''} se você tocar em “Adicionar produto”. O curso de Pedagogia funciona sem {'eles' if 'dois' in c['extras'] else 'ele'}.</p>"),
        ("volta", "Como peço o dinheiro de volta?",
         "<p>Em até 7 dias da compra, na página de reembolso da Hotmart (refund.hotmart.com). Tenha em mãos o e-mail da compra e o código da compra, que chega nesse e-mail. A Hotmart devolve 100%. Travou? A gente ajuda no WhatsApp.</p>"),
    ]
    dados = {"@context": "https://schema.org", "@graph": [
        {"@type": "Course", "@id": url + "#curso", "name": f"Método Não Erre Mais! Pedagogia para o concurso de {c['nome']} - MT", "url": url, "inLanguage": "pt-BR",
         "description": f"Curso online de Pedagogia e leis da educação para quem vai fazer o concurso de professor de {c['nome']} - MT: vídeos curtos, apostila em PDF de cada tema e simulado com mais de 800 questões comentadas.",
         "image": D + "/tour_capa.jpg", "teaches": TEMAS,
         "provider": {"@type": "Organization", "name": "Método Não Erre Mais!", "url": D + "/"},
         "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "instructor": {"@type": "Person", "name": "Romário Costa", "jobTitle": "Formador de professores na rede municipal de Sapezal (MT)"}},
         "offers": {"@type": "Offer", "price": VALOR, "priceCurrency": "BRL", "category": "Paid", "availability": "https://schema.org/InStock", "url": url}},
        {"@type": "VideoObject", "@id": url + "#video", "name": "Prof. Romário Costa fala do Método Não Erre Mais!", "description": "O professor fala do curso e mostra por dentro os temas, as aulas em vídeo, a apostila em PDF e o simulado.",
         "thumbnailUrl": D + "/tour_capa.jpg", "contentUrl": D + "/video/duvida-720.mp4", "uploadDate": "2026-12-26T12:00:00-04:00", "duration": "PT58S", "inLanguage": "pt-BR"},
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

    corpo = f"""</head>
<body>
<div class="faixa">Concurso de {c['nome']} - MT · Prova prevista para {c['prova']} <span class="dias" data-prova="{c['iso']}"></span></div>
<main>
<!-- 1. TOPO: a dor em pergunta e a promessa curta -->
<section class="topo"><div class="col">
  <h1>Professor(a) Pedagogo(a), você estuda e, na prova, mistura tudo?</h1>
  <div class="dupla">
    <p class="sub">O Método Não Erre Mais! ajuda você a separar um autor do outro e uma lei da outra. Específicos valem <b>{c['pontos']} pontos</b> da prova objetiva.</p>
    <figure><img src="/img/professor-romario.webp?v=1" width="640" height="786" alt="Prof. Romário Costa" fetchpriority="high" decoding="async"><figcaption>Prof. Romário</figcaption></figure>
  </div>
  <div class="compra">
    {bt('cta_topo')}
    <p class="oque"><b>Curso online de Pedagogia e leis da educação: vídeos curtos, apostilas em PDF e mais de 800 questões comentadas.</b> Não inclui Português nem as outras matérias.</p>
    <p class="gar">7 dias para pedir o dinheiro de volta.</p>
    <p class="n">{c['ver']}</p>
    {zap('duvida_topo')}
  </div>
</div></section>

<!-- 2. VOCÊ TEM ESSA DÚVIDA? -->
<section id="duvidas" class="alt"><div class="col">
  <h2>Você tem essa dúvida?</h2>
  <ul class="per">
    <li>Duas alternativas parecem certas e você marca a errada?</li>
    <li>Piaget, Vygotsky, Wallon: na prova, vira uma salada?</li>
    <li>Já leu Paulo Freire, a LDB e a BNCC, e mesmo assim erra a questão?</li>
    <li>Estuda por conta própria e não sabe em que assunto ainda erra?</li>
    <li>A prova está chegando e não dá para rever tudo?</li>
  </ul>
  <p class="vira"><b>Chega de misturar.</b> O curso mostra a diferença, e o simulado mostra onde você ainda erra.</p>
  <div class="compra">{bt('cta_duvidas')}</div>
</div></section>

<!-- 3. O QUE AJUDA A DESCOBRIR (o quê, nunca como) -->
<section id="descobrir"><div class="col">
  <h2>O que o curso ajuda você a descobrir?</h2>
  <ul class="lista">
    <li>O que separa a alternativa certa da que só parece certa</li>
    <li>Quem defendeu o quê: Piaget, Vygotsky, Wallon, Paulo Freire e outros autores</li>
    <li>O que é da LDB, o que é da BNCC e o que é da Constituição</li>
    <li>Em quais assuntos você ainda erra e o que rever primeiro</li>
  </ul>
  <div class="compra">{bt('cta_descobrir')}</div>
</div></section>

<!-- 4. O QUE VOCÊ RECEBE -->
<section id="recebe" class="alt"><div class="col">
  <h2>O que você recebe?</h2>
  <video class="dentro" src="/video/por-dentro.mp4" poster="/img/por-dentro.jpg" width="960" height="540" muted loop playsinline preload="none" tabindex="0" aria-label="Cenas do curso, sem som: os temas, uma aula em vídeo, a apostila em PDF e o simulado"></video>
  <ul class="lista">
    <li><b>9 temas em mais de 100 vídeos curtos</b>, de 2 a 4 minutos cada</li>
    <li><b>Uma apostila em PDF</b> para cada tema</li>
    <li><b>Simulado</b> com mais de 800 questões comentadas</li>
    <li><b>6 meses de acesso</b>, no celular ou no computador</li>
  </ul>
</div></section>

<!-- 5. QUEM FEZ -->
<section id="quem"><div class="col">
  <h2>Quem fez o curso?</h2>
  <p class="nome">Prof. Romário Costa</p>
  <p class="cargo">Forma professores na rede municipal de Sapezal (MT)</p>
  <button class="tour-v" id="tourV" type="button" aria-label="Assistir ao vídeo do professor, 1 minuto">
    <img src="/tour_capa.jpg?v=20261224" width="1280" height="720" alt="Prof. Romário Costa fala do curso" loading="lazy" decoding="async">
    <span class="tour-play" aria-hidden="true"></span><span class="tour-dur">Ouça o professor · 1 min</span>
  </button>
  <p>É ele quem grava os vídeos do curso. Formado em Tecnologia Educacional pela UFMT.</p>
  <p class="antes"><a class="pede" target="_blank" rel="noopener" data-ev="bonus_whatsapp" href="{pede}">Quer ver antes como ele ensina? Peça {c['gratis_art']} {c['gratis']}</a></p>
</div></section>

<!-- 6. FICOU ALGUMA DÚVIDA? -->
<section id="faq" class="alt"><div class="col">
  <h2>Ficou alguma dúvida?</h2>
  <div class="faq">
""" + "\n".join(f'    <details id="{i}"><summary>{q}</summary>{r}</details>' for i, q, r in faq) + f"""
  </div>
</div></section>

<!-- 7. FECHAMENTO -->
<section id="oferta-sec"><div class="col" id="oferta">
  <h2>Cansou de misturar tudo na prova?</h2>
  <p>9 temas de Pedagogia e leis da educação, com vídeos curtos, apostilas e simulado.</p>
  <div id="preco">
    <p class="de">Custava <s>{DE}</s> até 23/12/2026</p>
    <p class="preco">{PRECO} <small>à vista</small></p>
    <p class="n">No Pix ou no cartão em 1 vez. Em 12x de {PARC} no cartão, o total fica em {TOTAL}, com os juros da Hotmart.</p>
    {bt('cta_fim')}
    <p class="n">7 dias para pedir o dinheiro de volta. Se travar para entrar, a gente ajuda no WhatsApp.</p>
    <p class="n">{c['avulso']} Só leva quem quiser.</p>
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
