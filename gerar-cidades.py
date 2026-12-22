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
# Campos opcionais (revisão de 21/12/2026). Só preencha com dado conferido no edital; sem o dado, a página mostra o texto genérico:
#   "banca":  nome da banca, usado só no aviso do rodapé ("sem vínculo com ... a banca X"). Sem ele: "a banca organizadora do concurso".
#   "edital": lista de frases curtas para o bloco "Concurso de <cidade>" (cargo, peso da prova, número de questões, vagas...). Sem ele, o bloco não aparece.
CIDADES = {
    "barradogarcas": {"pasta": "barra-do-garcas", "nome": "Barra do Garças", "uf": "MT", "prova": "31/01/2027"},
    "lucas": {"pasta": "lucas-do-rio-verde", "nome": "Lucas do Rio Verde", "uf": "MT", "prova": "14/02/2027",
              "banca": "Selecon"},   # banca: já estava no rodapé publicado
    "aparecida": {"pasta": "aparecida-de-goiania", "nome": "Aparecida de Goiânia", "uf": "GO", "prova": "31/01/2027",
                  # do edital, registrado na skill em 09 e 10/12/2026 (50 questões; Conhecimentos Específicos: 30 questões com peso 2)
                  "edital": ["<b>Cargo:</b> PE-I Pedagogia", "Conhecimentos Específicos valem <b>60 dos 100 pontos</b> da prova objetiva."]},
    "santamaria": {"pasta": "santa-maria-da-vitoria", "nome": "Santa Maria da Vitória", "uf": "BA", "prova": "24/01/2027"},
    "praiagrande": {"pasta": "praia-grande", "nome": "Praia Grande", "uf": "SP", "prova": "24/01/2027"},
    "montesbelos": {"pasta": "sao-luis-de-montes-belos", "nome": "São Luís de Montes Belos", "uf": "GO", "prova": "24/01/2027"},
    "tresarroios": {"pasta": "tres-arroios", "nome": "Três Arroios", "uf": "RS", "prova": "31/01/2027"},
    "meriti": {"pasta": "sao-joao-de-meriti", "nome": "São João de Meriti", "uf": "RJ", "prova": "24/01/2027"},
    # concurso PREVISTO (21/12/2026, pedido do Gefferson): o Edital REDA 004/2026 de Campo Formoso diz que a Prefeitura "prevê a realização
    # de concurso público para o provimento de cargos efetivos", mas ainda não há edital nem data. Sem "prova": a faixa diz que é previsto.
    # Checkout: ainda sem oferta própria na Hotmart (usa o geral) até o Romário criar a turma.
    "campoformoso": {"pasta": "campo-formoso", "nome": "Campo Formoso", "uf": "BA", "prova": None},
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
        if not c["prova"]:   # concurso previsto, sem data: faixa própria, sem contagem de dias
            html, n = re.subn(r'<div class="faixa">Concurso de \{\{NOME\}\}.*?</div>',
                              '<div class="faixa">Concurso de {{NOME}} - {{UF}} · previsto pela Prefeitura, edital ainda não publicado</div>',
                              html, count=1, flags=re.S)
            if n != 1:
                raise SystemExit("não achei a faixa da cidade no index.html")
            d, m, a = "", "", ""
        else:
            d, m, a = c["prova"].split("/")
        extra = "\n    ".join(f"<p>{linha}</p>" for linha in c.get("edital", []))
        banca = f"a banca {c['banca']}" if c.get("banca") else "a banca organizadora do concurso"
        for marca, valor in (("{{NOME}}", c["nome"]), ("{{UF}}", c["uf"]), ("{{PROVA}}", c["prova"] or ""),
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
