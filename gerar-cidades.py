"""Gera as páginas fixas por cidade a partir do index.html (decisão do Gefferson, 21/12/2026).

Cada cidade tem página própria, igual para todo visitante (sem trocar conteúdo por ?cidade= nem por localStorage):
o Google suspendeu a conta de anúncios por "cloaking", e a página que mudava sozinha conforme o link é a causa provável.

Uso: depois de qualquer alteração no index.html, rode   python gerar-cidades.py   e publique junto (git add index.html */index.html).
Cidade nova: acrescente em CIDADES abaixo (com checkout, código do WhatsApp e material grátis) e rode de novo.
"""
import pathlib
import re
import sys
from html import escape
from urllib.parse import quote

RAIZ = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ / "pagina-duvida"))
import montar  # página "cara de dúvida" (27/12/2026)
SITE = "https://naoerremais.engajadamente.cloud"

# chave = valor de window.NEM_CIDADE usado pelo script do index.html (checkout, WhatsApp, presente grátis)
# Campos opcionais (revisão de 21/12/2026). Só preencha com dado conferido no edital; sem o dado, a página mostra o texto genérico:
#   "banca":  nome da banca, usado só no aviso do rodapé ("sem vínculo com ... a banca X"). Sem ele: "a banca organizadora do concurso".
#   "edital": lista de frases curtas para o bloco "Concurso de <cidade>" (cargo, peso da prova, número de questões, vagas...). Sem ele, o bloco não aparece.
#   "titulo": título da primeira tela (23/12/2026). Só com fato conferido no edital oficial. Sem ele: o título padrão ("Conhecimentos Específicos e legislação educacional para o concurso de <cidade>...").
#   "sub":    frase abaixo do título. Sem ela: SUB_PADRAO.
#   "nao_cobre": o que o curso não cobre naquela prova, dito antes do preço (27/12/2026). Só com o edital conferido. Sem ela: a linha não aparece.
#   "faq":    resposta da pergunta "Serve para o concurso de <cidade>?", dizendo o que o curso cobre e o que fica fora. Sem ela: FAQ_PADRAO.
# 23/12/2026: fatos de Barra e de Lucas conferidos no edital oficial (Edital nº 01/2026 de cada prefeitura, com as retificações), fichas em
# CLIENTES/06-NAO-ERRE-MAIS/raio-x-2026-12-23/edital-*.md. Não citar a banca nesses textos.
SUB_PADRAO = "O professor mostra a troca de palavra que a banca usa. O simulado aponta onde você ainda erra."
SUB_EDITAL = ("Com o Método Não Erre Mais!, você se prepara para essa parte da prova: são 9 temas de Pedagogia e legislação educacional, "
              "em vídeos com menos de 5 minutos que mostram a troca de palavra que a banca usa, e simulado que aponta onde você ainda erra.")
FAQ_PADRAO = "O curso cobre os 9 temas de Conhecimentos Específicos de Pedagogia listados acima. Compare com o conteúdo programático do seu edital."
CIDADES = {
    "barradogarcas": {"pasta": "barra-do-garcas", "nome": "Barra do Garças", "uf": "MT", "prova": "31/01/2027", "checkout": "iiafweaf", "wa": "BARRA", "material": "História e Leis do Município", "livro": "historia-leis-barra.webp",
                      "titulo": "Professor(a) Pedagogo(a) em Barra do Garças: Específicos valem 40 dos 70 pontos da prova objetiva",
                      "sub": SUB_EDITAL,
                      "edital": ["Inscrições até <b>07/01/2027</b>.",
                                 "<b>254 vagas</b> imediatas de professor: 82 na Educação Infantil e 172 nos Anos Iniciais.",
                                 "Subsídio inicial de <b>R$ 5.771,96</b> para 30 horas semanais.",
                                 "A prova objetiva tem 50 questões e vale 70 pontos. Conhecimentos Específicos são 20 questões de 2 pontos cada: <b>40 dos 70 pontos</b>.",
                                 "O mínimo é 35 pontos, sem zerar Conhecimentos Básicos nem Específicos.",
                                 '<span class="nota">Dados do Edital nº 01/2026, consolidado com as retificações 01 e 02. Confira sempre o edital oficial.</span>'],
                      "faq": ("Serve para a parte de Conhecimentos Específicos, que vale 40 dos 70 pontos da prova objetiva. Os 9 temas tratam de Pedagogia e de legislação educacional. "
                              "O curso não cobre Português, Raciocínio Lógico, História de Barra do Garças, leis municipais, regras do serviço público nem a redação. Nos Anos Iniciais, as Diretrizes do Ensino Fundamental de 9 anos, tecnologias digitais e convivência escolar não têm tema próprio; na Educação Infantil, boa parte do conteúdo de creche e pré-escola também fica fora. "
                              "Abra “Ver os assuntos de cada tema” e compare com o edital do seu cargo. Se não servir, você tem 7 dias para pedir o dinheiro de volta."),
                      "nao_cobre": "Português (é um curso à parte, veja abaixo do preço), Raciocínio Lógico, História de Barra do Garças, leis municipais, regras do serviço público e redação. Dos Conhecimentos Específicos, entram os 9 temas acima. Não têm tema próprio: nos Anos Iniciais, as Diretrizes do Ensino Fundamental de 9 anos, tecnologias digitais e convivência escolar; na Educação Infantil, boa parte do conteúdo de creche e pré-escola, como acolhimento, organização dos espaços e cuidados."},
    "lucas": {"pasta": "lucas-do-rio-verde", "nome": "Lucas do Rio Verde", "uf": "MT", "prova": "14/02/2027", "checkout": "nkedhhm5", "wa": "LUCAS", "material": "Tendências Pedagógicas",
              "banca": "Selecon",   # banca: já estava no rodapé publicado
              "titulo": "Professor(a) de Pedagogia em Lucas do Rio Verde: Específicos valem 50 dos 80 pontos da prova objetiva",
              "sub": SUB_EDITAL,
              "edital": ["Inscrições até <b>20/01/2027</b>.",
                         "<b>Cargo:</b> Professor de Pedagogia, 30 horas, vencimento base de <b>R$ 6.255,47</b>. O concurso é para <b>cadastro de reserva</b>.",
                         "A prova objetiva tem 40 questões e vale 80 pontos. Conhecimentos Específicos são 25 questões de 2 pontos cada: <b>50 dos 80 pontos</b>.",
                         "O mínimo é 40 pontos. Só as 500 melhores notas (com os empatados e as pessoas com deficiência habilitadas) têm a redação corrigida.",
                         '<span class="nota">Dados do Edital nº 01/2026, consolidado com a retificação 01. Confira sempre o edital oficial.</span>'],
              "faq": ("Serve para a parte de Conhecimentos Específicos, que vale 50 dos 80 pontos da prova objetiva. Os 9 temas tratam de Pedagogia e de legislação educacional. "
                      "O curso não cobre Português, a Legislação da Administração Pública nem a redação. Gestão da sala de aula e mediação de conflitos não têm tema próprio no curso. "
                      "Abra “Ver os assuntos de cada tema” e compare com o edital. Se não servir, você tem 7 dias para pedir o dinheiro de volta."),
              "nao_cobre": "Português (é um curso à parte, veja abaixo do preço), Legislação da Administração Pública e redação. Dos Conhecimentos Específicos, entram os 9 temas acima. Não têm tema próprio: gestão da sala de aula e mediação de conflitos."},
    "aparecida": {"pasta": "aparecida-de-goiania", "nome": "Aparecida de Goiânia", "uf": "GO", "prova": "31/01/2027", "checkout": "epu7z40q", "wa": "APARECIDA", "material": "Tendências Pedagógicas",
                  # do edital, registrado na skill em 09 e 10/12/2026 (50 questões; Conhecimentos Específicos: 30 questões com peso 2)
                  "edital": ["<b>Cargo:</b> PE-I Pedagogia", "Conhecimentos Específicos valem <b>60 dos 100 pontos</b> da prova objetiva."]},
    "santamaria": {"pasta": "santa-maria-da-vitoria", "nome": "Santa Maria da Vitória", "uf": "BA", "prova": "24/01/2027", "checkout": "dmtm7j9a", "wa": "SANTAMARIA", "material": "Tendências Pedagógicas"},
    "praiagrande": {"pasta": "praia-grande", "nome": "Praia Grande", "uf": "SP", "prova": "24/01/2027", "checkout": "gnbiu8os", "wa": "PRAIAGRANDE", "material": "Tendências Pedagógicas"},
    "montesbelos": {"pasta": "sao-luis-de-montes-belos", "nome": "São Luís de Montes Belos", "uf": "GO", "prova": "24/01/2027", "checkout": "g0otayvu", "wa": "MONTESBELOS", "material": "Tendências Pedagógicas"},
    "tresarroios": {"pasta": "tres-arroios", "nome": "Três Arroios", "uf": "RS", "prova": "31/01/2027", "checkout": "p2lwmorn", "wa": "TRESARROIOS", "material": "Tendências Pedagógicas"},
    "meriti": {"pasta": "sao-joao-de-meriti", "nome": "São João de Meriti", "uf": "RJ", "prova": "24/01/2027", "checkout": "qs79cfzm", "wa": "MERITI", "material": "Tendências Pedagógicas"},
}

WHATS = "556592478366"   # 23/12/2026: WhatsApp do Romário de novo (com fila se cair), igual aos links wa.me do index.html
HOTMART = "https://pay.hotmart.com/R108836375E?off={}&checkoutMode=10&split=1"   # split=1 (23/12/2026): checkout abre com R$ 47,00 à vista em destaque, e não com "12 x de R$ 4,86"


def link_gratis(c):
    """Link de WhatsApp do pedido de amostra/material grátis da cidade (bloco #gratis, depois da oferta)."""
    mod = c["material"] == "Tendências Pedagógicas"
    msg = (f"Olá! Quero receber {'a amostra' if mod else 'o material'} grátis de {c['material']} "
           f"da turma de {c['nome']} e tirar uma dúvida. NEM-MATERIAL-{c['wa']}")
    return f"https://wa.me/{WHATS}?text={quote(msg)}"


def bloco_gratis(c):
    """Bloco #gratis pronto no HTML (22/12/2026, revisão anti-cloaking: antes era montado por script)."""
    mod = c["material"] == "Tendências Pedagógicas"   # um dos 9 temas do curso; Barra tem material à parte
    msg = (f"Olá! Quero receber {'a amostra' if mod else 'o material'} grátis de {c['material']} "
           f"da turma de {c['nome']} e tirar uma dúvida. NEM-MATERIAL-{c['wa']}")
    wa = link_gratis(c)
    sem_prazo = c["pasta"] in {CIDADES[k]["pasta"] for k in MELHORIAS_27_12}   # a Hotmart não corta o acesso: "3 dias" não era verdade
    if mod:
        topo = ('<img class="gratis-img" src="/img/amostra-livro.webp" width="391" height="617" loading="lazy" decoding="async" '
                'alt="Apostila do tema Tendências Pedagógicas, do Método Não Erre Mais">\n      '
                f'<span class="gratis-selo">AMOSTRA GRÁTIS{"" if sem_prazo else " · 3 DIAS"}</span>\n      ')
        tit = f"Amostra grátis: o tema {c['material']}"
        txt = ("É um dos 9 temas do curso. Entre e veja por dentro: aulas em vídeo, mapa mental, apostila e o clipe musical. "
               + ("" if sem_prazo else "Acesso por 3 dias. ") + ("O acesso chega" if sem_prazo else "Chega") + " no seu WhatsApp, e por lá você também tira suas dúvidas.")
        bt = "🎁 Quero a amostra grátis"
    else:
        topo = ""
        if c.get("livro"):   # 22/12/2026: capa do próprio material à parte (Gefferson: "Livro de História e Leis")
            topo = (f'<img class="gratis-img" src="/img/{c["livro"]}" width="364" height="617" loading="lazy" decoding="async" '
                    f'alt="Material grátis {escape(c["material"])} de {escape(c["nome"])}, do Método Não Erre Mais">\n      '
                    '<span class="gratis-selo">MATERIAL GRÁTIS</span>\n      ')
        tit = f"Material grátis: {c['material']} de {c['nome']}"
        txt = ("É um material à parte, que não faz parte dos 9 temas do curso. Serve para você ver como o professor ensina. "
               "O acesso chega no seu WhatsApp, e por lá você também tira suas dúvidas.")
        bt = "🎁 Quero o material grátis"
    return (f'<div class="gratis{" com-img" if (mod or c.get("livro")) else ""}" id="gratis">\n      {topo}<h3>{escape(tit)}</h3>\n'
            f'      <p>{escape(txt)}</p>\n      <a class="bt2" data-g-bt href="{escape(wa)}" target="_blank" rel="noopener">{bt}</a>\n    </div>')


# Letra do Google sem segurar a tela (24/12/2026): a página aparece com a letra do celular e troca quando a Figtree chega.
# Só nas cidades com anúncio no ar; para valer nas outras, acrescente a chave aqui.
LETRA_SEM_ESPERA = {"barradogarcas", "lucas"}
LINK_LETRA = re.compile(r'<link href="(https://fonts\.googleapis\.com/css2\?family=Figtree[^"]*)" rel="stylesheet">')


def letra_sem_espera(html):
    html, n = LINK_LETRA.subn(
        r"""<link rel="stylesheet" href="\1" media="print" onload="this.onload=null;this.media='all'">\n"""
        r"""<noscript><link rel="stylesheet" href="\1"></noscript>""", html)
    if n != 1:
        raise SystemExit("não achei (ou achei mais de um) link da letra Figtree no index.html")
    return html


# Pagamento da Hotmart dentro da página: DESLIGADO em 26/12/2026. O modo embutido da Hotmart esconde o order bump.
# Não religar cidade aqui sem o order bump aparecer (conferir-order-bump.py, na pasta do cliente).
PAGAR_NA_PAGINA = set()

# Página "cara de dúvida". Para voltar à página anterior: deixe set() aqui e rode o gerador.
PAGINA_DUVIDA = {"barradogarcas", "lucas"}

# Correções de 27/12/2026 (Gefferson: "faça as correções na página"), só nas cidades com anúncio. Cidade nova: conferir o edital e acrescentar a chave.
# Todo botão verde abre a página de pagamento da Hotmart (antes, 5 dos 6 só desciam até o preço: em 251 visitas, 21 tocaram e cerca de 5 abriram o pagamento),
# bloco "Veja o curso por dentro" (questão 3007 do simulado, tema Avaliação, texto igual ao do banco em /teste/; trecho da apostila de Tendências), quem é o professor na primeira tela, o que o curso não cobre e a linha do Português perto do preço, amostra sem o prazo de 3 dias.
MELHORIAS_27_12 = {"barradogarcas", "lucas"}
PROF_LINHA = "Formador de professores na rede municipal de Sapezal (MT)"
# ATENÇÃO na troca de preço: o preço e a parcela também estão aqui (NOTA_BOTAO, EXTRA e os textos trocados em melhorias()); o trocar-preco.py só mexe no index.html.
NOTA_BOTAO = '<p class="bt-nota"><b>R$ 47,00 à vista</b> ou 12x de R$ 4,86<br>O botão abre o pagamento na Hotmart, com Pix ou cartão<br>7 dias de garantia</p>'
EXTRA = '<p class="extra"><b>Precisa de Português?</b> É um curso à parte: + R$ 27,97. Na tela de pagamento, desça até “Aproveite e compre junto” e, no quadro “Língua Portuguesa”, toque em “Adicionar produto”.</p>'


def um(html, antigo, novo, n=1):
    if html.count(antigo) != n:
        raise SystemExit(f"esperava {n}x e achei {html.count(antigo)}x: {antigo[:80]}")
    return html.replace(antigo, novo)


AVISO_INFANTIL = ('\n        <p class="bt-nota">Vai para Educação Infantil? '
                  '<a class="ver-antes" href="#nao-cobre" data-ev="ver_nao_cobre">Veja antes o que o curso não cobre</a></p>')


def melhorias(html, chave, c):
    """Liga (Barra e Lucas) ou apaga (outras cidades) as correções de 27/12/2026."""
    marca = re.compile(r"/\*\[\[DENTRO\]\]\n(.*?)\[\[/DENTRO\]\]\*/\n", re.S)   # CSS e script
    bloco = re.compile(r"[ ]*\[\[DENTRO\]\](.*?)\[\[/DENTRO\]\]\n", re.S)          # HTML
    if len(marca.findall(html)) != 2:
        raise SystemExit("não achei os dois trechos /*[[DENTRO]] (CSS e script)")
    if chave not in MELHORIAS_27_12:
        html = bloco.sub("", marca.sub("", html))
        return re.sub(r"[ ]*\{\{(?:NAO_COBRE|EXTRA)\}\}\n", "", html)
    html = um(html, "<!-- OFERTA: só o botão daqui (a.cta) vai ao checkout da Hotmart; os outros botões da página descem até aqui -->",
              "<!-- OFERTA: todos os botões verdes (a.cta) abrem o checkout da Hotmart desde 27/12/2026 -->")
    html = marca.sub(lambda m: m.group(1), html)
    html = bloco.sub(lambda m: "    " + m.group(1) + "\n", html)
    html = um(html, "{{NAO_COBRE}}", f'<p class="nao-cobre" id="nao-cobre"><b>O que este curso não cobre:</b> {escape(c["nao_cobre"], quote=False)}</p>')
    html = um(html, "{{EXTRA}}", EXTRA)
    html = um(html, "<div><b>Prof. Romário Costa</b></div>", f"<div><b>Prof. Romário Costa</b><span>{PROF_LINHA}</span></div>")
    pagar = HOTMART.format(c["checkout"])
    html, n = re.subn(r'<a class="bt" href="#preco" (data-ev="cta_\w+")>', rf'<a class="bt cta" href="{pagar}" \1>', html)
    if n != 5:
        raise SystemExit(f"esperava 5 botões que descem até o preço, achei {n}")
    html = um(html, '<a class="bt cta" href="#preco">', f'<a class="bt cta" href="{pagar}">')
    for ev in ("cta_meio", "cta_relatos", "cta_fim"):   # o preço fica embaixo de todo botão
        html = um(html, f'data-ev="{ev}">Quero ser aprovado</a>\n', f'data-ev="{ev}">Quero ser aprovado</a>\n      {NOTA_BOTAO}\n')
    # frases que passavam do que dá para provar (conferência de fatos de 27/12/2026)
    html = um(html, "· Prova em {{PROVA}}", "· Prova prevista para {{PROVA}}")   # o edital trata a data como prevista
    html = um(html, "<b>Data da prova:</b>", "<b>Data prevista da prova:</b>")
    html = um(html, "Cada um mostra uma troca de palavra da banca.", "Eles mostram as pegadinhas e as trocas de palavra que confundem na hora da questão.")
    html = um(html, "Jholiana S., aluna, em aulas de Informática e de Português do método (Hotmart).",
              "Jholiana S., aluna, em aulas de Informática e de Português do professor (Hotmart). Essas matérias não fazem parte deste curso.")
    html = um(html, "até 12 vezes de R$ 4,86 no cartão", "até 12 vezes de R$&nbsp;4,86 no cartão")   # o valor não quebra no meio
    # Barra: o botão do topo pula o quadro do que não cobre, e na Educação Infantil falta boa parte do edital
    aviso = AVISO_INFANTIL if chave == "barradogarcas" else ""
    return um(html, "ou 12x de R$ 4,86<br>7 dias de garantia · acesso na hora pelo celular</p>",
              "ou 12x de R$ 4,86<br>O botão abre o pagamento na Hotmart<br>7 dias de garantia · acesso na hora pelo celular</p>" + aviso)


BLOCO_CIDADE = re.compile(r"<script>/\* cidade da visita.*?</script>", re.S)


def gerar():
    base = (RAIZ / "index.html").read_text(encoding="utf-8")
    if len(BLOCO_CIDADE.findall(base)) != 1:
        raise SystemExit("não achei (ou achei mais de um) bloco <script>/* cidade da visita ... no index.html")
    for chave, c in CIDADES.items():
        url = f"{SITE}/{c['pasta']}/"
        html = BLOCO_CIDADE.sub(
            f"<script>/* página fixa de {c['nome']} (gerada por gerar-cidades.py; não edite aqui, edite o index.html) */"
            f"window.NEM_CIDADE='{chave}';</script>", base)
        # imagens: caminho absoluto, porque a página fica numa subpasta
        html = re.sub(r'(["\s,(])img/', r"\1/img/", html)
        html = re.sub(r'(["\s,(])tour_capa\.jpg', r"\1/tour_capa.jpg", html)
        html = re.sub(r"<title>.*?</title>",
                      f"<title>Método Não Erre Mais! · Pedagogia · Concurso de {c['nome']} - {c['uf']}</title>", html, count=1, flags=re.S)
        html = re.sub(r'<link rel="canonical"[^>]*>\s*', "", html)
        html = html.replace("</title>", f'</title>\n<link rel="canonical" href="{url}">', 1)
        # trechos por cidade (revisão de 21/12/2026): sai o que está entre <!--GERAL--> e <!--/GERAL-->;
        # o que está dentro de <!--CIDADE ... /CIDADE--> vira conteúdo, com os dados da cidade
        if "<!--GERAL-->" not in html or "<!--CIDADE" not in html:
            raise SystemExit("não achei os marcadores GERAL/CIDADE no index.html")
        html = re.sub(r"<!--GERAL-->.*?<!--/GERAL-->", "", html, flags=re.S)
        html = re.sub(r"<!--CIDADE(.*?)/CIDADE-->", lambda m: m.group(1).strip(), html, flags=re.S)
        html = melhorias(html, chave, c)
        # bloco "Concurso de <cidade>": só entra onde há dado real do edital além da data (campo "edital"); senão sai inteiro
        if c.get("edital"):
            html = html.replace("[[EDITAL]]", "").replace("[[/EDITAL]]", "")
        else:
            html = re.sub(r"\[\[EDITAL\]\].*?\[\[/EDITAL\]\]\s*", "", html, flags=re.S)
        if chave in PAGAR_NA_PAGINA:
            html = html.replace("[[PAGAR]]", "").replace("[[/PAGAR]]", "")
            passo = "<li>Você toca no botão e o pagamento da Hotmart abre aqui mesmo, nesta página.</li>"
        else:
            html = re.sub(r"\[\[PAGAR\]\].*?\[\[/PAGAR\]\]\s*", "", html, flags=re.S)
            passo = "<li>Você toca no botão e vai para a Hotmart, a plataforma de pagamento.</li>"
        d, m, a = c["prova"].split("/")
        extra = "\n    ".join(f"<p>{linha}</p>" for linha in c.get("edital", []))
        banca = f"a banca {c['banca']}" if c.get("banca") else "a banca organizadora do concurso"
        # checkout: só o da própria cidade (a página geral fica sem mapa e usa o GERAL)
        if html.count("/*CHECKOUT_CIDADE*/") != 1:
            raise SystemExit("não achei o marcador /*CHECKOUT_CIDADE*/ no index.html")
        html = html.replace("/*CHECKOUT_CIDADE*/", f'{chave}: {{ url: "{HOTMART.format(c["checkout"])}", preco: 47 }}')
        titulo = c.get("titulo") or f"Conhecimentos Específicos e legislação educacional para o concurso de {c['nome']} com apostila, simulado online e vídeos curtos."
        for marca, valor in (("{{PASSO_1}}", passo), ("{{GRATIS}}", bloco_gratis(c)), ("{{TITULO}}", escape(titulo, quote=False)),
                             ("{{SUB}}", escape(c.get("sub") or SUB_PADRAO, quote=False)), ("{{FAQ_SERVE}}", escape(c.get("faq") or FAQ_PADRAO, quote=False)),
                             ("{{NOME}}", c["nome"]), ("{{UF}}", c["uf"]), ("{{PROVA}}", c["prova"]),
                             ("{{PROVA_ISO}}", f"{a}-{m}-{d}"), ("{{BANCA}}", banca), ("{{EDITAL_EXTRA}}", extra)):
            html = html.replace(marca, valor)
        if "{{" in html.split("<script>/* visita interna")[0] or re.search(r"\{\{[A-Z_]+\}\}", html):
            raise SystemExit("sobrou marcador {{...}} sem preencher na página de " + c["nome"])
        if chave in LETRA_SEM_ESPERA:
            html = letra_sem_espera(html)
        if chave in PAGINA_DUVIDA:
            d = montar.CIDADES[chave]
            if (d["off"], d["prova"], montar.WA, d["cod"]) != (c["checkout"], c["prova"], WHATS, c["wa"]):
                raise SystemExit(f"{c['nome']}: checkout, data da prova ou WhatsApp diferente entre gerar-cidades.py e pagina-duvida/montar.py")
            html = montar.pagina(html, d)
        destino = RAIZ / c["pasta"] / "index.html"
        destino.parent.mkdir(exist_ok=True)
        destino.write_text(html, encoding="utf-8", newline="\n")
        print("gerada:", destino.relative_to(RAIZ), "->", url)


if __name__ == "__main__":
    gerar()
