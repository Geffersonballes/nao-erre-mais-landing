# Método Não Erre Mais — Landing Page

Página de vendas do curso **Método Não Erre Mais: Pedagogia • Conhecimentos Específicos**, do Prof. Romário Costa (@prof.romariocosta).

Microaprendizagem + simulado com Inteligência Artificial para concursos de professor.

## Estrutura

```
index.html                  → a landing page (arquivo único: HTML + CSS + JS)
versoes-anteriores/         → versões antigas, só para consulta
CLAUDE.md                   → instrução para o Claude seguir a skill
.claude/skills/             → skill com a identidade visual, regras e decisões da landing
.claude/agents/             → subagentes: copywriter, designer, conteúdo do curso e QA/publicação
```

A página não depende de build nem de framework. Basta abrir o `index.html` no navegador.

## O que trocar antes de publicar

No fim do `index.html`, dentro do `<script>`:

```js
const CHECKOUT_URL = "#oferta";   // cole o link do checkout da Hotmart
const VIDEO_ID = "";              // ID do vídeo tutorial no YouTube
```

Busque também por `[PREENCHER]`, `[CONFIRMAR]` e `[FOTO DO PROF. ROMÁRIO AQUI]` no arquivo.

## Pendências

- [x] Foto do Prof. Romário
- [ ] Link do checkout da Hotmart
- [ ] Vídeo tutorial no YouTube
- [x] Tempo de acesso ao curso (1 ano)
- [x] Os 7 temas prontos, cada um com apostila e simulado (+400 questões no total)

## Publicação

- **Endereço:** https://naoerremais.ballestech.com.br
- **Hospedagem:** GitHub Pages (branch `main`, pasta raiz). Cada envio para `main` atualiza o site em 1 a 2 minutos.
- **Domínio:** o arquivo `CNAME` aponta o Pages para o subdomínio. No DNS da Hostinger (`ballestech.com.br`) existe o registro `CNAME naoerremais → geffersonballes.github.io`.
- **Trocar de domínio no futuro:** altere o arquivo `CNAME`, crie o registro equivalente no DNS do novo domínio e atualize o domínio em *Settings → Pages*.

## Recursos da página

- Visual escuro na linha dos banners do treinamento (azul-marinho, amarelo, selo vermelho, cores dos temas)
- Topo com foto, livro 3D que troca entre os temas e camadas com profundidade
- Vitrine 3D com os livros dos 7 temas e o prefácio de cada um
- Cartas de pegadinha que viram em 3D, painel do simulado animado
- Respeita `prefers-reduced-motion`; o giro dos livros pausa fora da tela
