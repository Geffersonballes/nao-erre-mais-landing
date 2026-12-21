"""Gera as páginas fixas por cidade a partir do index.html (decisão do Gefferson, 21/12/2026).

Cada cidade tem página própria, igual para todo visitante (sem trocar conteúdo por ?cidade= nem por localStorage):
o Google suspendeu a conta de anúncios por "cloaking", e a página que mudava sozinha conforme o link é a causa provável.

Uso: depois de qualquer alteração no index.html, rode   python gerar-cidades.py   e publique junto (git add index.html */index.html).
Cidade nova: acrescente em CIDADES abaixo (e o checkout no mapa CIDADES do script do index.html) e rode de novo.
"""
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent
SITE = "https://naoerremais.engajadamente.cloud"

# chave = valor de window.NEM_CIDADE usado pelo script do index.html (checkout, WhatsApp, presente grátis)
CIDADES = {
    "barradogarcas": {"pasta": "barra-do-garcas", "nome": "Barra do Garças", "uf": "MT", "prova": "31/01/2027"},
    "lucas": {"pasta": "lucas-do-rio-verde", "nome": "Lucas do Rio Verde", "uf": "MT", "prova": "14/02/2027"},
    "aparecida": {"pasta": "aparecida-de-goiania", "nome": "Aparecida de Goiânia", "uf": "GO", "prova": "31/01/2027"},
    "santamaria": {"pasta": "santa-maria-da-vitoria", "nome": "Santa Maria da Vitória", "uf": "BA", "prova": "24/01/2027"},
    "praiagrande": {"pasta": "praia-grande", "nome": "Praia Grande", "uf": "SP", "prova": "24/01/2027"},
    "montesbelos": {"pasta": "sao-luis-de-montes-belos", "nome": "São Luís de Montes Belos", "uf": "GO", "prova": "24/01/2027"},
    "tresarroios": {"pasta": "tres-arroios", "nome": "Três Arroios", "uf": "RS", "prova": "31/01/2027"},
    "meriti": {"pasta": "sao-joao-de-meriti", "nome": "São João de Meriti", "uf": "RJ", "prova": "24/01/2027"},
}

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
        # faixa da cidade no topo, acima do título
        faixa = (f'<p class="cid-faixa" style="display:inline-block;margin:0 0 14px;padding:7px 16px;border-radius:999px;'
                 f'background:#ffd600;color:#13205e;font-weight:800;font-size:.95rem;letter-spacing:.2px">'
                 f'Concurso de {c["nome"]} - {c["uf"]} · Prova em {c["prova"]}</p>')
        if html.count('<div class="std-hero">') != 1:
            raise SystemExit("não achei o <div class=\"std-hero\"> do topo")
        html = html.replace('<div class="std-hero">', '<div class="std-hero">\n      ' + faixa, 1)
        destino = RAIZ / c["pasta"] / "index.html"
        destino.parent.mkdir(exist_ok=True)
        destino.write_text(html, encoding="utf-8", newline="\n")
        print("gerada:", destino.relative_to(RAIZ), "->", url)


if __name__ == "__main__":
    gerar()
