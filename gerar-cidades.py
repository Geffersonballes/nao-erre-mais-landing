"""Gera as páginas fixas por cidade a partir do index.html (decisão do Gefferson, 21/12/2026).

Cada cidade tem página própria, igual para todo visitante (sem trocar conteúdo por ?cidade= nem por localStorage):
o Google suspendeu a conta de anúncios por "cloaking", e a página que mudava sozinha conforme o link é a causa provável.

Uso: depois de qualquer alteração no index.html, rode   python gerar-cidades.py   e publique junto (git add index.html */index.html).
Cidade nova: acrescente em CIDADES abaixo (com checkout, código do WhatsApp e material grátis) e rode de novo.
"""
import pathlib
import re
from html import escape
from urllib.parse import quote

RAIZ = pathlib.Path(__file__).resolve().parent
SITE = "https://naoerremais.engajadamente.cloud"

# chave = valor de window.NEM_CIDADE usado pelo script do index.html (checkout, WhatsApp, presente grátis)
# Campos opcionais (revisão de 21/12/2026). Só preencha com dado conferido no edital; sem o dado, a página mostra o texto genérico:
#   "banca":  nome da banca, usado só no aviso do rodapé ("sem vínculo com ... a banca X"). Sem ele: "a banca organizadora do concurso".
#   "edital": lista de frases curtas para o bloco "Concurso de <cidade>" (cargo, peso da prova, número de questões, vagas...). Sem ele, o bloco não aparece.
CIDADES = {
    "barradogarcas": {"pasta": "barra-do-garcas", "nome": "Barra do Garças", "uf": "MT", "prova": "31/01/2027", "checkout": "iiafweaf", "wa": "BARRA", "material": "História e Leis do Município", "livro": "historia-leis-barra.webp"},
    "lucas": {"pasta": "lucas-do-rio-verde", "nome": "Lucas do Rio Verde", "uf": "MT", "prova": "14/02/2027", "checkout": "nkedhhm5", "wa": "LUCAS", "material": "Tendências Pedagógicas",
              "banca": "Selecon"},   # banca: já estava no rodapé publicado
    "aparecida": {"pasta": "aparecida-de-goiania", "nome": "Aparecida de Goiânia", "uf": "GO", "prova": "31/01/2027", "checkout": "epu7z40q", "wa": "APARECIDA", "material": "Tendências Pedagógicas",
                  # do edital, registrado na skill em 09 e 10/12/2026 (50 questões; Conhecimentos Específicos: 30 questões com peso 2)
                  "edital": ["<b>Cargo:</b> PE-I Pedagogia", "Conhecimentos Específicos valem <b>60 dos 100 pontos</b> da prova objetiva."]},
    "santamaria": {"pasta": "santa-maria-da-vitoria", "nome": "Santa Maria da Vitória", "uf": "BA", "prova": "24/01/2027", "checkout": "dmtm7j9a", "wa": "SANTAMARIA", "material": "Tendências Pedagógicas"},
    "praiagrande": {"pasta": "praia-grande", "nome": "Praia Grande", "uf": "SP", "prova": "24/01/2027", "checkout": "gnbiu8os", "wa": "PRAIAGRANDE", "material": "Tendências Pedagógicas"},
    "montesbelos": {"pasta": "sao-luis-de-montes-belos", "nome": "São Luís de Montes Belos", "uf": "GO", "prova": "24/01/2027", "checkout": "g0otayvu", "wa": "MONTESBELOS", "material": "Tendências Pedagógicas"},
    "tresarroios": {"pasta": "tres-arroios", "nome": "Três Arroios", "uf": "RS", "prova": "31/01/2027", "checkout": "p2lwmorn", "wa": "TRESARROIOS", "material": "Tendências Pedagógicas"},
    "meriti": {"pasta": "sao-joao-de-meriti", "nome": "São João de Meriti", "uf": "RJ", "prova": "24/01/2027", "checkout": "qs79cfzm", "wa": "MERITI", "material": "Tendências Pedagógicas"},
}

WHATS = "556596401269"   # TEMPORÁRIO (20/12/2026): WhatsApp do Gefferson no lugar do Romário, igual aos links wa.me do index.html
HOTMART = "https://pay.hotmart.com/R108836375E?off={}&checkoutMode=10"


def bloco_gratis(c):
    """Bloco #gratis pronto no HTML (22/12/2026, revisão anti-cloaking: antes era montado por script)."""
    mod = c["material"] == "Tendências Pedagógicas"   # um dos 9 temas do curso; Barra tem material à parte
    msg = (f"Olá! Quero receber {'a amostra' if mod else 'o material'} grátis de {c['material']} "
           f"da turma de {c['nome']} e tirar uma dúvida. NEM-MATERIAL-{c['wa']}")
    wa = f"https://wa.me/{WHATS}?text={quote(msg)}"
    if mod:
        topo = ('<img class="gratis-img" src="/img/amostra-livro.webp" width="391" height="617" loading="lazy" decoding="async" '
                'alt="Apostila do tema Tendências Pedagógicas, do Método Não Erre Mais">\n      '
                '<span class="gratis-selo">AMOSTRA GRÁTIS · 3 DIAS</span>\n      ')
        tit = f"Amostra grátis: o tema {c['material']}"
        txt = ("É um dos 9 temas do curso. Entre e veja por dentro: aulas em vídeo, mapa mental, apostila e o clipe musical. "
               "Acesso por 3 dias. Chega no seu WhatsApp, e por lá você também tira suas dúvidas.")
        bt = "🎁 Quero a amostra grátis"
    else:
        topo = ""
        if c.get("livro"):   # 22/12/2026: capa do próprio material à parte (Gefferson: "Livro de História e Leis")
            topo = (f'<img class="gratis-img estreita" src="/img/{c["livro"]}" width="267" height="617" loading="lazy" decoding="async" '
                    f'alt="Material grátis {escape(c["material"])} de {escape(c["nome"])}, do Método Não Erre Mais">\n      '
                    '<span class="gratis-selo">MATERIAL GRÁTIS</span>\n      ')
        tit = f"Material grátis: {c['material']} de {c['nome']}"
        txt = ("É um material à parte, que não faz parte dos 9 temas do curso. Serve para você ver como o professor ensina. "
               "O acesso chega no seu WhatsApp, e por lá você também tira suas dúvidas.")
        bt = "🎁 Quero o material grátis"
    return (f'<div class="gratis{" com-img" if (mod or c.get("livro")) else ""}" id="gratis">\n      {topo}<h3>{escape(tit)}</h3>\n'
            f'      <p>{escape(txt)}</p>\n      <a class="bt2" data-g-bt href="{escape(wa)}" target="_blank" rel="noopener">{bt}</a>\n    </div>')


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
        # bloco "Concurso de <cidade>": só entra onde há dado real do edital além da data (campo "edital"); senão sai inteiro
        if c.get("edital"):
            html = html.replace("[[EDITAL]]", "").replace("[[/EDITAL]]", "")
        else:
            html = re.sub(r"\[\[EDITAL\]\].*?\[\[/EDITAL\]\]\s*", "", html, flags=re.S)
        d, m, a = c["prova"].split("/")
        extra = "\n    ".join(f"<p>{linha}</p>" for linha in c.get("edital", []))
        banca = f"a banca {c['banca']}" if c.get("banca") else "a banca organizadora do concurso"
        # checkout: só o da própria cidade (a página geral fica sem mapa e usa o GERAL)
        if html.count("/*CHECKOUT_CIDADE*/") != 1:
            raise SystemExit("não achei o marcador /*CHECKOUT_CIDADE*/ no index.html")
        html = html.replace("/*CHECKOUT_CIDADE*/", f'{chave}: {{ url: "{HOTMART.format(c["checkout"])}", preco: 97 }}')
        for marca, valor in (("{{GRATIS}}", bloco_gratis(c)), ("{{NOME}}", c["nome"]), ("{{UF}}", c["uf"]), ("{{PROVA}}", c["prova"]),
                             ("{{PROVA_ISO}}", f"{a}-{m}-{d}"), ("{{BANCA}}", banca), ("{{EDITAL_EXTRA}}", extra)):
            html = html.replace(marca, valor)
        if "{{" in html.split("<script>/* visita interna")[0] or re.search(r"\{\{[A-Z_]+\}\}", html):
            raise SystemExit("sobrou marcador {{...}} sem preencher na página de " + c["nome"])
        destino = RAIZ / c["pasta"] / "index.html"
        destino.parent.mkdir(exist_ok=True)
        destino.write_text(html, encoding="utf-8", newline="\n")
        print("gerada:", destino.relative_to(RAIZ), "->", url)


if __name__ == "__main__":
    gerar()
