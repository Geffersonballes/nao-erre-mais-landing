# Landing Método Não Erre Mais

Antes de qualquer alteração em `index.html` (visual, texto, estrutura, preço, seções ou publicação), carregue a skill **landing-nao-erre-mais** (`.claude/skills/landing-nao-erre-mais/SKILL.md`) e siga-a.

Toda instrução do usuário que mude o visual ou a forma da página também deve ser registrada nessa skill, na mesma alteração e no mesmo commit, para que ela continue descrevendo a página como ela é.

Responda ao usuário em português do Brasil.

## Quem edita e como

- **Editor principal:** o colaborador convidado no GitHub é quem constrói a página e define a identidade visual. As instruções dele valem como as do dono: atualizam a skill e o registro de decisões, mesmo quando mudam regras antigas.
- **O colaborador mexe só na landing:** visual, textos (copy), seções e interações do `index.html`, com a skill e os subagentes. **Operação fica com o dono (Gefferson):** domínio, DNS, Hostinger, configurações do GitHub Pages, conectores e acessos. Se a sessão do colaborador precisar de algo de operação, não faça e não tente outro caminho. Escreva um **pedido de autorização** pronto para o colaborador encaminhar ao dono (por WhatsApp, por exemplo), neste formato:

  ```
  PEDIDO DE OPERAÇÃO — landing Não Erre Mais
  O que preciso: <ação exata, ex.: criar o registro DNS X → Y no engajadamente.cloud>
  Por quê: <o que isso destrava na página>
  Onde: <domínio, serviço ou configuração afetada>
  Urgência: <pode esperar / bloqueia o trabalho>
  ```

  O dono cola o pedido na sessão dele, que executa só depois que ele autorizar. Enquanto isso, siga com o que não depende do pedido.
- **Direto na `main`, uma pessoa por vez.** O dono (Gefferson) e o colaborador não trabalham ao mesmo tempo.
- **Antes de começar qualquer alteração:** `git pull origin main`, para partir da versão mais nova. Se o pull trouxer mudanças, releia a skill antes de editar.
- Cada push na `main` publica no ar em 1–2 minutos. Termine a sessão com tudo commitado e enviado, para a próxima pessoa não partir de uma versão velha.

## Equipe de subagentes (`.claude/agents/`)

A sessão principal conversa com o usuário, decide e delega:

| Subagente | Quando usar |
|---|---|
| `copywriter-nao-erre-mais` | O que a página diz: títulos, textos, oferta, FAQ, bio |
| `designer-interacoes` | Como a página parece ou se comporta: visual, animações, seções novas |
| `conteudo-curso` | Chegou material do curso (PDF, áudio, vídeo, Drive) para extrair dados e frases |
| `qa-publicacao` | Testar, auditar e publicar (commit, push, conferir no ar) |

Regras de orquestração:
- Copywriter e designer podem rodar em paralelo só quando mexem em seções diferentes; se a mesma seção estiver envolvida, rode um depois do outro.
- Subagentes de edição não fazem commit. A sessão principal revisa o resultado e pede ao `qa-publicacao` para testar e publicar.
- O que um subagente relatar como decisão ou pedido novo do material deve ser confirmado com o usuário antes de virar regra na skill.
- Ao delegar a publicação, passe ao `qa-publicacao` as linhas de atribuição de commit desta sessão.
