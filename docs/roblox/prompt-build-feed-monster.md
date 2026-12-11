# Prompt para o chat de construção — Colosso Faminto

> Cole tudo abaixo do separador no outro chat (Claude Code, com este repositório ou com as skills instaladas).
> Antes de colar: valide/ajuste `docs/roblox/game-design-feed-monster.md` (seção 19 tem as decisões em aberto).

---

Você vai construir um jogo de Roblox chamado **Colosso Faminto** (nome de trabalho). O design completo está em `docs/roblox/game-design-feed-monster.md` — **leia-o inteiro antes de escrever código** e trate-o como a fonte da verdade. Onde o documento marca `[DECIDIR]`, use o padrão recomendado, a menos que eu diga outra coisa.

## Resumo do jogo
Um monstro gigante por servidor. Jogadores são cozinheiros que **arremessam comida na boca dele**. Cada comida tem sabor/temperatura/textura/física; o monstro tem **desejos** que mudam; acertar a língua, ricochetear nos dentes e fazer o monstro espirrar dá bônus. A **dieta coletiva do servidor (Diet DNA)** define a forma do monstro a cada estágio (Filhote → Jovem → Colosso → Ancião → Sonho, ciclo de ~25 min). Há cozinha de 2 slots com receitas, Dex pessoal, upgrades, cosméticos e temporadas.

## Regras de trabalho
1. **Skills do repo:** use as de `skills/` — `roblox-project-setup`, `roblox-luau-scripting`, `roblox-remote-security`, `roblox-data-persistence`, `roblox-validation`, `roblox-ui` / `roblox-ui-review`, `roblox-game-growth`; e, para arte, `roblox-blender-assets`, `roblox-textures`, `roblox-ugc-creator`. Se não estiverem instaladas, leia os `SKILL.md` diretamente.
2. **Servidor é a autoridade:** pontos, moedas, acertos, receitas e Diet DNA são calculados no servidor. O cliente só faz predição cosmética. Valide todo RemoteEvent (tipo, faixa, rate limit, estado).
3. **Dados:** DataStore com schema versionado, `UpdateAsync`, retries, session locking e `BindToClose`. Compras via `ProcessReceipt` idempotente.
4. **Conteúdo em tabelas** (`Config/Foods`, `Flavors`, `Monsters`, `Forms`, `Recipes`, `Upgrades`, `Quests`) — adicionar comida/forma/receita deve ser só editar dados.
5. **Funções puras testáveis** (`Ballistics`, `Scoring`, `DietDNA`) com testes via Lune fora do Studio.
6. **Segurança de conteúdo:** sem marcas reais, sem violência/gore, sem chat livre obrigatório; nomes e arte originais (não copiar jogos existentes do gênero).
7. **Monetização:** só cosméticos e passe de temporada no v1. **Não** criar caixas aleatórias pagas sem eu confirmar a política atual da Roblox.
8. **Números são placeholders** — deixe-os em `Config` para eu balancear depois.
9. **Não invente fatos da API do Roblox:** se não tiver certeza de uma propriedade/limite, diga e me peça para confirmar na documentação oficial.
10. **Mudanças pequenas e verificáveis:** rode lint/format/testes a cada etapa; não avance de marco sem os critérios de aceitação.

## Como proceder
1. **Primeiro responda** (sem código): um resumo de 10 linhas do que entendeu, os riscos que vê, e as perguntas bloqueantes (use as da seção 19 do design, com o padrão).
2. Depois execute **os marcos M0 → M7** da seção 16 do design, **um por vez**. Ao terminar cada marco: liste o que foi feito, como testar (passo a passo, eu uso só o app desktop, sem terminal), e o que ficou pendente. Espere meu "ok" antes do próximo.
3. Priorize o **MVP** (seção 17). Tudo fora do MVP fica anotado em `docs/roblox/backlog.md`, não implementado.
4. **M1 é o mais importante:** o arremesso precisa ser gostoso (física, hit-stop, som, reação do monstro). Se não estiver divertido com uma caixa e uma comida, não avance.

## Entregáveis esperados
- Projeto Rojo funcionando (`default.project.json`, `wally.toml`, `stylua.toml`, `selene.toml`).
- Código em `src/` conforme a seção 15.1 do design.
- `docs/roblox/backlog.md` com o que ficou fora do MVP.
- Um **checklist de playtest** (mobile, PC, gamepad) e um **plano de analytics** (funil da seção 13).

Comece agora pelo passo 1 (resumo + riscos + perguntas), sem escrever código.
