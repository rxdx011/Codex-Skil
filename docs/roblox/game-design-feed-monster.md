# Colosso Faminto — Game Design Document (rascunho para validação)

> Status: **RASCUNHO v0.1** para você revisar/validar. Tudo que está marcado como `[DECIDIR]` tem um padrão recomendado; se você não mudar, o chat de construção usa o padrão.
> Números (custos, tempos, danos) são **placeholders de balanceamento** — ajuste com dados reais depois do playtest.
> Nome de trabalho: **Colosso Faminto** (alternativas: *Banquete Bizarro*, *Boca do Mundo*, *Larga a Comida!*). `[DECIDIR]`

---

## 0. Leitura do gênero e por que este jogo é diferente

**O que o gênero "throw food for monster/animals" faz hoje** (pelo que achei em buscas; não consegui confirmar o título exato que você tem em mente):
- Joga comida o mais longe possível (timing/força), a **distância define a zona/raridade**, o bicho aparece, vira coleção na base e **gera dinheiro passivo**. Treino de força (barras) aumenta o alcance.
- Ou seja: o arremesso é só um "gacha com animação". A comida é irrelevante (tudo é "comida"), o monstro é um prêmio, e o jogador joga sozinho.

**Problema:** gênero já lotado → um clone "joga mais longe, ganha bicho" cai no filtro de originalidade e no bounce do primeiro play.

**Nossa virada ("fora da caixinha"):** em vez de jogar comida **para ganhar monstros**, os jogadores **criam UM monstro gigante por servidor com a dieta deles**.

> **Pitch em 1 frase:** "Um colosso faminto vive no meio do servidor. O que você joga na boca dele *muda o que ele vira* — e vocês têm 25 minutos para criar o monstro mais incrível da história do servidor."

### Os 4 diferenciais (pilares)

1. **Arremessar é o jogo, e é gostoso.** Física real (peso, quique, aderência). Acertar a língua, ricochetear no dente, fazer o monstro espirrar.
2. **A comida importa.** Cada comida tem *sabor, temperatura, textura e física*. O monstro tem **desejos** (querer doce quente agora, odiar azedo). Cada arremesso é um mini-puzzle.
3. **A dieta coletiva molda o monstro (Diet DNA).** O servidor inteiro, sem se falar, decide se o monstro vira Dragão de Açúcar, Kraken Salgado, Vulcão Picante… com cor, música, bioma e habilidades diferentes. Cada servidor gera um monstro único.
4. **Ciclo social de 25 min com clímax.** Filhote → Jovem → Colosso → Ancião → Sonho (recompensa por contribuição). Sempre tem algo acontecendo e um final que dá vontade de contar para amigos.

---

## 1. Loop de gameplay

### 1.1 Loop de 10 segundos (micro)
1. Pega uma comida do **balcão** (ou da sua mochila de 3 slots).
2. **Mira** (arco previsto curto) e **segura para carregar força**.
3. **Solta** → comida voa → acerta (ou erra) a boca/língua/dentes/nariz/olho.
4. Monstro **reage** (mastiga, faz careta, arrota, espirra) + **popup de pontos** + som/VFX.

### 1.2 Loop de 2 minutos (meso)
- O monstro mostra um **Desejo** (balão com ícone: ex. 🍬 + 🔥 = "doce quente").
- Jogador escolhe a comida certa, acerta a zona certa, mantém **combo** (acertos seguidos sem errar).
- Completar o desejo → **Satisfação** sobe → recompensa + o Diet DNA muda um pouco.

### 1.3 Loop de 25 minutos (macro — "Ciclo da Refeição")
1. **Ovo/Filhote** (0–3 min): fácil, tutorial vivo, comida básica.
2. **Jovem** (3–10 min): desejos mais complexos, primeiros eventos.
3. **Colosso** (10–18 min): monstro enorme, zonas móveis, habilidades da forma.
4. **Ancião / Banquete Final** (18–23 min): pico — chuva de comida, mini-boss do próprio monstro, multiplicador do servidor.
5. **Sonho** (23–25 min): monstro dorme; resultados: **forma final**, ranking de contribuição, **Baú dos Sonhos** (tier por contribuição, não por sorte pura), entrada no **Dex**.
6. Novo ovo → recomeça (o servidor decide a dieta de novo).

### 1.4 Loop meta (dias/semanas)
- **Monstro Dex pessoal:** formas vistas, receitas descobertas, desejos completados.
- **Missões diárias** + streak, **cozinha pessoal** (upgrades), **cosméticos** (aventais, chapéus, rastros de arremesso).
- **Temporadas** (3–4 semanas): novo bioma + 1 monstro novo + comidas novas + passe de temporada gratuito/premium.

---

## 2. Mundo e câmera

- **Arena central** (uma ilha-festa/arena de banquete): o monstro enorme no centro ou em uma extremidade (decidir na prototipagem; recomendado: **monstro numa ponta, jogadores em semicírculo/plataformas** para o arremesso ter distância legível). `[DECIDIR]`
- **Plataformas de arremesso** em anéis em 3 distâncias (perto/médio/longe). Mais longe = mais pontos de risco, mais fácil de errar.
- **Balcão de comida** (spawner coletivo): comida aparece em esteiras; corrida leve para pegar o que o monstro quer → incentiva cooperação.
- **Cozinha-pote** (estação de cozinhar, §6).
- **Cenário muda com a forma do monstro** (bioma dinâmico: a ilha vira doce, vulcânica, coral, etc.) — barato de fazer com troca de Lighting/materiais/props via tabela de dados.
- Câmera: **terceira pessoa padrão do Roblox** com modo de mira (zoom + OTS). Mobile: botão de arremesso (segurar/soltar) + arrastar para mirar. Gamepad: gatilho para carregar.

---

## 3. O monstro

### 3.1 Estrutura
- Um **Monstro por servidor** (grande, modelo único com partes móveis: boca, língua, dentes, nariz, olhos, barriga).
- **Estados (máquina de estados no servidor):** `Egg → Hatchling → Juvenile → Colossus → Elder → Sleeping`. Cada estado tem tamanho, hitboxes, velocidade de reação e catálogo de desejos próprios.
- **Barras:**
  - **Fome** (cai com o tempo; se zerar, o monstro fica "mal-humorado": cospe de volta/ruge, multiplicador cai).
  - **Satisfação** (sobe com acertos e desejos atendidos; chegar a 100% avança o estágio).
  - **Humor** (feliz/neutro/bravo/enjoado) — afeta reações e a pontuação.
  - **Empanzinamento** (comeu demais seguido → dor de barriga → ele **arrota e arremessa jogadores perto**; vira evento divertido, não punição pesada).

### 3.2 Zonas de acerto (hitzones)
| Zona | Efeito | Observação |
|---|---|---|
| **Língua** | Bônus alto (x2.0) + "lambida" que traz a comida | A língua se mexe → exige timing |
| **Boca (garganta)** | Acerto padrão (x1.0) | Base de combo |
| **Dente** | A comida **quica** de volta; pode cair na língua (combo "ricochete" x1.5) | Física divertida |
| **Nariz** | **Espirro**: arremessa jogadores/comida; chance de "espirro dourado" (drop extra) | Risco/recompensa |
| **Olho** | Monstro fica **bravo** (humor ↓), grita; usado em mini-boss de "deixar ele furioso" | Penalidade leve |
| **Barriga** | Comida ricocheteia / ativa "ronco" (dá hint do desejo) | Alvo secundário |

### 3.3 Desejos (a alma do jogo)
- Cada comida tem **atributos**: `sabor` (doce/salgado/picante/azedo/umami), `temperatura` (gelado/morno/quente), `textura` (crocante/mole/líquido/gosmento), `tamanho`, `peso`.
- O monstro tem **desejo ativo** (1 ou 2) e **aversões** (ex.: "hoje não aguento azedo").
- Pontuação:
  `pontos = base × match_sabor × match_temperatura × zona × precisão × combo × evento_servidor`
- Desejos mudam a cada 20–40 s (curtos o suficiente para ter variedade, longos o suficiente para organizar com amigos).
- **Aversão** quebrada → monstro faz careta/cospe de volta (jogador que errou leva um respingo cosmético; **sem dano real** para manter o jogo fofo/seguro).

### 3.4 Personalidade do monstro
- Cada forma tem **voz** (sons sintetizados / SFX), **idle animations**, **frases em balão** curtas (PT/EN via tabela) e **mania**: "o Colosso Doce odeia picante", "o Kraken ama peixe cru", etc.
- Reações únicas: arrota-lança, soluça (zonas se movem), ri (ganha satisfação extra), faz careta (jogador acerta e vira meme).

---

## 4. Diet DNA — evolução pela dieta coletiva (o grande diferencial)

### 4.1 Como funciona
- O servidor acumula **5 contadores** durante o ciclo: `Doce, Salgado, Picante, Azedo, Umami` (+ 3 de temperatura/textura como "tags" secundárias).
- No fim de cada estágio (Filhote→Jovem, Jovem→Colosso, Colosso→Ancião) o **maior contador (e o segundo)** decide a **forma** do próximo estágio.
- **Formas base (6)** `[DECIDIR]`:
  | Dominante | Forma | Visual / Bioma | Habilidade especial |
  |---|---|---|---|
  | Doce | **Dragão de Açúcar** | Algodão-doce, glacê, arco-íris | "Chuva de confete": bônus de pontos para quem acerta pelo ar |
  | Salgado | **Kraken Salgado** | Mar, tentáculos, espuma | Tentáculos "pegam" a comida no ar (zonas móveis) |
  | Picante | **Vulcão Dentuço** | Lava, brasas | Cospe brasas; aquece comida para x2 se jogar "frio→quente" |
  | Azedo | **Gosma Ácida** | Pântano neon | Muda aversões mais rápido; premia "contraste" |
  | Umami | **Ancião do Caldo** | Névoa, cogumelos, floresta | Aumenta o "tempo de combo" e a boca cresce |
  | Equilíbrio (nenhum domina) | **Quimera Banquete** | Feira de comida, tudo misturado | Desejos duplos; raro e valioso |
- **Híbridos (≈10)** quando 2 sabores empatam (ex.: Doce+Picante = *Unicórnio de Brasa*; Salgado+Umami = *Leviatã do Caldo*).
- Forma final = combinação de 3 escolhas (uma por estágio) → **dezenas de combinações**, todas com paleta/shader/música próprios (barato: tabelas + troca de materiais/partículas).

### 4.2 Por que isso é bom para retenção e conteúdo
- Cada servidor vira uma **história diferente** → conteúdo para vídeos/curtos ("fizemos o Quimera Banquete!").
- **Dex pessoal** dá objetivo de longo prazo (completar formas) sem precisar de "caça-níquel".
- Incentiva **coordenação espontânea** (chat/emoji): "bora tudo doce!" → social sem exigir voz.

### 4.3 Anti-grief
- Contador por **peso por jogador** (um jogador sozinho não decide o monstro): contribuição de cada um é limitada por janela de tempo (ex.: máx. X% por jogador por estágio).
- "Votação por prato": jogadores podem **marcar** o próximo sabor com um sinal (ping). `[DECIDIR]`

---

## 5. Comidas e física (o "feel")

### 5.1 Propriedades físicas
| Propriedade | Efeito |
|---|---|
| **Peso** | Alcance e queda; pesadas exigem mais força |
| **Quique** | Ricochete em dentes/lábios; bola de queijo vs. gelatina |
| **Aderência** | Gosmentas grudam no nariz/dente (efeito visual; pontos por "comer depois") |
| **Aerodinâmica** | Pizza gira (voo "frisbee" curvo), sorvete cai reto, macarrão ondula |
| **Fragilidade** | Ovo estala se bater em dente (mela e perde pontos) |

### 5.2 Tipos de arremesso `[DECIDIR] — MVP: 2 primeiros`
1. **Lob (parábola):** padrão.
2. **Giro (spin):** curva lateral para contornar obstáculos/tentáculos.
3. **Boliche (rasteiro):** rola no chão para a boca quando o monstro "abaixa a cabeça".
4. **Catapulta (co-op):** 2 jogadores empurram e soltam para comidas gigantes (pesos extras).

### 5.3 Comidas (conteúdo inicial ~30) — exemplos, nomes originais, sem marcas
- **Doce:** donut gigante, pirulito de espiral, bolo fatiado, sorvete duplo, algodão-doce, gelatina verde.
- **Salgado:** pretzel gigante, nuggets de cogumelo, queijo ralado, batata ondulada, pão de alho.
- **Picante:** pimenta-bomba, taco incandescente, curry flamejante, costelas de brasa.
- **Azedo:** limão-mascote, picles roxo, iogurte azedo, bala ácida.
- **Umami:** sopa de miso, cogumelo-trufa, ramen torcido, bolinho de caldo.
- **Especiais (raras):** "Banquete Dourado" (tudo ao mesmo tempo), "Cereja da Meia-Noite" (só à noite do ciclo), "Ovo-surpresa" (muda sabor na hora).
- **Sem marcas reais** (evita problema de moderação/copyright). Visual: low-poly estilizado ou "toy/brinquedo", com **contornos fortes** e leitura clara de sabor por cor/ícone.

---

## 6. Cozinhar (descoberta de receitas) — o "fora da caixinha" de combinação

- **Pote de 2 slots:** coloque 2 comidas → sai um **prato novo** (ex.: Pimenta + Sorvete = "Sorvete de Brasa", que tem sabor/temperatura inesperados).
- **~25 receitas no lançamento** (pares). Primeira vez que **o servidor** descobre uma receita: **anúncio global** ("Maria inventou o Taco Gelado!") com fogos e bônus para quem estava perto.
- **Receitas viram "livro pessoal"** (Dex) e são persistentes.
- Receitas dão **atributos híbridos** para atender desejos raros (doce+salgado, quente+gelado, etc.). Estimula experimentação sem precisar de monetização forçada.
- Cozinhar **leva tempo** (3–6 s), aumentando a interação social ("quem vai até o pote?"). `[DECIDIR]`

---

## 7. Co-op e social

- **Passe de comida (relay):** um jogador *passa* comida a outro (jogada em arco curto). Quem acertar leva **bônus parcial** para quem passou.
- **Combo coletivo ("Banquete"):** 3+ jogadores acertando em janela curta → multiplicador de servidor (x1.2–x2.0), visível numa barra no topo.
- **Cadeia de pratos (Entrada→Prato Principal→Sobremesa):** monstro mostra "menu" de 3 passos; completar na ordem dá satisfação grande e raridade extra do Baú.
- **Pedidos de amigos:** convite com bônus para jogar juntos (cada amigo presente = +X% de Moedas, limitado). Reforça co-play (ver skill `roblox-game-growth`).
- **Emotes de equipe** (sem chat livre dependente): "doce!", "salgado!", "ali!", "ajuda!", "boa!". Importante para idiomas e moderação.
- **Solo/Duo/Squad:** o servidor é sempre compartilhado (8–16 jogadores; `[DECIDIR]`), mas há **equipe de amigos** com bônus próprio.

---

## 8. Monstros especiais (eventos de servidor)

Disparados no meio do ciclo (probabilidade controlada; nunca perto do fim do ciclo):
1. **Monstro Alérgico:** uma categoria de sabor causa **espirros caóticos** (dar a ele só 2 sabores corretos).
2. **Glutão Insaciável:** tudo vale dobrado, mas a barra de fome cai 3x mais rápido (corrida contra o tempo).
3. **Exigente:** só aceita **receitas** (nenhuma comida crua) — força cozinhar.
4. **Fantasma Frio:** só aceita comida **gelada**; temperatura vira o puzzle.
5. **Mímico:** imita a forma do dono da última comida (humor/meme); aceita tudo, mas pontos variam.
- Cada especial tem **recompensa exclusiva** (cosmético da lista de temporada) para criar urgência saudável.

---

## 9. Progressão e economia

### 9.1 Moedas
- **Moedas (soft)**: ganha por pontos/arremessos acertados; usadas em upgrades e cosméticos básicos.
- **Gemas (premium, Robux)**: cosméticos exclusivos, passe, conveniência (nunca poder de arremesso).
- **Fichas de Temporada**: ganhas jogando; compram itens do passe/loja de temporada.

### 9.2 Upgrades pessoais (ver tabela no fim da seção) `[DECIDIR] números`
| Upgrade | Efeito | Custo base | Crescimento |
|---|---|---|---|
| **Braço (força)** | Alcance máx. de arremesso | 100 | ~1.55^nível |
| **Mira assistida** | Arco previsto mais longo (assist cosmético, **não** tira skill) | 150 | ~1.55^nível |
| **Mochila** | +1 slot de comida (até 5) | 300 | ~1.8^nível |
| **Cozinha rápida** | −% tempo de cozinhar | 200 | ~1.5^nível |
| **Faro (olfato)** | Mostra o sabor dos desejos 3 s antes | 250 | ~1.6^nível |

- **Cap por nível** e **rendimentos decrescentes**; objetivo: um jogador novo sente progresso em < 2 min; um veterano ainda tem meta em 20 h.

### 9.3 Anti pay-to-win
- Nada que dá "precisão perfeita" ou "pontos x10" por Robux.
- Pode comprar **cosméticos, passes, "convites de lobby"** e atalhos de **tempo** (cozinha mais rápida?) apenas se não violar equilíbrio. `[DECIDIR]`

### 9.4 Loot / Baú dos Sonhos (cuidado com regras)
- Recompensa por contribuição **não é loteria paga**. Baú só se ganha jogando (tier por pontuação no ciclo).
- **Não vender "caixas aleatórias" com Robux sem checar a política atual da Roblox** (probabilidades devem ser divulgadas; verificar regras vigentes antes de lançar). Preferir **itens diretos** na loja.

---

## 10. Cosméticos e identidade

- **Aventais/avatars**: chef, padeiro, ninja do sushi, mago do caldo.
- **Chapéus**: toucas, cabeças de comida.
- **Rastro de arremesso**: pétalas, estrelas, vapor.
- **Efeitos de acerto**: confete, fogos, "glitch de sabor".
- **Pets**: mini-monstros que seguem o jogador e comemoram acertos.
- **Poses de vitória** e **emotes de banquete**.
- Tudo cosmético = **sem impacto na jogabilidade** (importante para confiança + risco de reclamação "pay to win").

---

## 11. UI/UX (telas)

Usar skills `roblox-ui` e `roblox-ui-review`. Telas:
1. **HUD de partida:** barra de **Fome/Satisfação** do monstro (topo), **Desejo atual** (ícones), combo, pontos, mochila (3 slots), botão de arremesso (mobile), indicador de **servidor combo**.
2. **Tutorial overlay** (primeiros 90 s, §14).
3. **Cozinha:** 2 slots + resultado + livro de receitas.
4. **Dex:** formas, receitas, desejos.
5. **Loja:** cosméticos, passe.
6. **Fim do ciclo:** forma final, ranking de contribuição, Baú dos Sonhos, "compartilhar" (replay curto/print da forma).
7. **Missões diárias** + streak.
8. **Configurações:** sensibilidade, assistência de mira, acessibilidade (reduzir flash/shake).
- Mobile-first: safe insets, botões ≥ 44 px, HUD enxuto; gamepad suportado.

---

## 12. Áudio e "juice" (o que faz parecer um jogo bom)

- **Arremesso:** whoosh com pitch pela força; câmera com leve FOV pulse.
- **Acerto na língua:** "slurp" + **hit-stop** de 60–80 ms + popup de pontos grande + haptic (mobile).
- **Dente:** "tonc" cômico + quique.
- **Espirro:** câmera treme + partículas + knockback leve em jogadores (sem dano).
- **Combo:** nota musical que sobe a cada acerto (escala).
- **Música dinâmica** por forma e estágio (loops por camada: base, percussão, melodia).
- **Monstro:** idle breathing, olhar segue o jogador que está mirando, boca abre antes do desejo mudar (telegraph).
- **Fim de ciclo:** sequência cinemática curta (câmera orbitando o monstro).

---

## 13. Retenção e crescimento (ver skill `roblox-game-growth`)

| Janela | Objetivo | Features |
|---|---|---|
| **Primeiro play (0–60 s)** | Evitar bounce | Spawn já ao lado do balcão; primeiro arremesso em 10 s; acerto garantido leve; primeiro "popup de pontos" grande |
| **D1** | Voltar amanhã | Missão diária + streak; "monstro de amanhã" teaser; 1 cosmético grátis |
| **D2–7** | Hábito | Dex (formas faltando), receitas novas, desafio semanal, amigos |
| **D8–28** | Plano de conteúdo | Temporada com novo monstro/bioma/comidas; evento especial semanal |
| **Co-play** | Amigos | Bônus por amigos no servidor, convite, "banquete de amigos" |

- **Thumbnail/vídeo:** usar **gameplay real** (clip do arremesso na língua + espirro + forma final) — jamais arte que não representa o jogo.
- **Originalidade:** título, ícones e arte próprios; evitar nomes/estética de jogos existentes do gênero.
- **Analytics (AnalyticsService):** funil `Join → FirstThrow → FirstHit → FirstDesireComplete → FirstCycleEnd → Day2Return`; tracking de estágio, forma final, receitas descobertas, quit points.

---

## 14. Tutorial (primeiros 90 segundos)

1. (0–10 s) Jogador entra **de frente para o monstro filhote**; texto curto: "Ele está com fome! Segure para carregar, solte para jogar." Primeiro arremesso com **assist** de mira.
2. (10–30 s) Acerta → grande reação do filhote; mostra **desejo** (ícone doce) e pede a comida certa (balcão a 3 passos).
3. (30–60 s) Introduz **combo** (3 acertos) e **língua** (bônus).
4. (60–90 s) Introduz **mochila** e dá **primeiro upgrade** de graça. Convite para amigos aparece depois do primeiro clímax.
- Tudo pulável após o primeiro play; sem paredes de texto.

---

## 15. Arquitetura técnica (para o chat que vai construir)

> Use as skills do repo: `roblox-project-setup`, `roblox-luau-scripting`, `roblox-remote-security`, `roblox-data-persistence`, `roblox-validation`, `roblox-ui`, `roblox-ui-review`, `roblox-blender-assets`, `roblox-textures`, `roblox-ugc-creator`, `roblox-game-growth`.

### 15.1 Estrutura Rojo (sugestão)
```
src/
  ReplicatedStorage/Shared/        -- tipos, constantes, funções puras (física analítica)
    Config/Foods.luau  Flavors.luau  Monsters.luau  Forms.luau  Recipes.luau  Upgrades.luau  Quests.luau
    Math/Ballistics.luau  Scoring.luau  DietDNA.luau
  ServerScriptService/Server/
    Services/MonsterService  ThrowService  DietService  CookingService
              DataService  EconomyService  EventService  QuestService  AnalyticsService
    Main.server.luau
  StarterPlayer/StarterPlayerScripts/Client/
    Controllers/ThrowController  MonsterFXController  InputController  UIController  AudioController
    Main.client.luau
  StarterGui/ ... (UI em código ou componentes)
```
Dependências com **Wally**; formatação **StyLua**; lint **Selene** (`std = "roblox"`).

### 15.2 Arremesso (autoridade do servidor)
- **Cliente** envia `ThrowRequest { foodId, dir, power, clientTime }`.
- **Servidor** valida (rate limit, slot da comida, `power` clamped, posição do jogador perto da plataforma), calcula **trajetória analítica** (parábola com arrasto/spin simples) e **resolve o acerto** deterministicamente.
- **Cliente** só faz **predição cosmética** (projétil visual); servidor replica via RemoteEvent/atributos o resultado + evento visual.
- **Pooling** de projéteis e **caps** (ex.: máx. N projéteis ativos por jogador/servidor) para performance.
- **Hitzones** por geometria simples no servidor (esferas/OBBs) alinhadas aos ossos da boca/língua (atualizadas em baixa frequência, ex.: 20 Hz).

### 15.3 Monstro
- **MonsterService** mantém `MonsterState` (estágio, fome, satisfação, humor, empanzinamento, desejos, DietDNA).
- Replicação por **Attributes** no modelo (estado) + RemoteEvents (eventos pontuais: espirro, arroto).
- Animações **client-side** dirigidas por estado (`AnimationController`/tweens) — o servidor só diz o estado.

### 15.4 Dados (DataStore)
- Schema versionado, `UpdateAsync`, retries com backoff, **session locking**, `BindToClose` (ver skill `roblox-data-persistence`).
```lua
-- PlayerData v1 (exemplo)
{
  version = 1,
  coins = 0, gems = 0, seasonTokens = 0,
  upgrades = { arm = 0, aim = 0, bag = 0, cook = 0, nose = 0 },
  dex = { forms = {}, recipes = {}, desires = {} },
  cosmetics = { owned = {}, equipped = {} },
  quests = { daily = {}, streak = 0, lastDay = 0 },
  stats = { throws = 0, hits = 0, bestCombo = 0, cycles = 0 },
}
```

### 15.5 Segurança
- Todo RemoteEvent: validar tipos, ranges, rate limit, estado do jogador (ver skill `roblox-remote-security`).
- **Nunca confiar** no cliente para pontos, moeda, acertos, receita criada.
- Compras: `ProcessReceipt` idempotente.

### 15.6 Conteúdo orientado a dados
- Tudo em `Config/*.luau` (Foods, Flavors, Monsters, Forms, Recipes…). Adicionar uma forma/comida = **editar tabela**, não código. Facilita temporadas.

### 15.7 Performance
- Mobile alvo ≥ 30 fps: limite de partículas, LODs do monstro, desligar sombras suaves em baixo-end, evitar `Touched` (usar hitzones analíticas), tween/Model pooling.
- `StreamingEnabled` com cuidado (arena central; monstro sempre carregado).

### 15.8 Testes
- **Lune** para testar funções puras (`Ballistics`, `Scoring`, `DietDNA`) fora do Studio.
- Playtest local multi-jogador (Studio "Start Server + N players").
- Checklist de validação com `roblox-validation`.

---

## 16. Roteiro de construção (marcos) com critérios de aceitação

| Marco | Entrega | Aceitação |
|---|---|---|
| **M0 — Setup** | Rojo, Wally, StyLua, Selene, estrutura de pastas | `rojo build` ok; lint/format passam |
| **M1 — Prototype do arremesso** | Um monstro blocky (caixa com boca), 1 comida, arremesso server-authoritative, 3 hitzones | Acerta/erra de forma determinística; 60 arremessos/min sem lag |
| **M2 — Desejos + pontos + combo** | Sabores, desejos, scoring, HUD básico | Monstro muda desejo; pontos corretos (testes Lune) |
| **M3 — Estágios + Diet DNA** | Filhote→Jovem→Colosso, 3 formas base, troca de visual | Dois servidores com dietas diferentes geram formas diferentes |
| **M4 — Cozinha + Dex + DataStore** | Pote 2 slots, 10 receitas, dados persistentes | Sair e voltar mantém Dex/upgrades |
| **M5 — Juice + UI + Tutorial** | SFX, VFX, música, tutorial 90 s, mobile | Playtest: 8/10 testers acertam em ≤ 15 s |
| **M6 — Eventos + Temporada 1 + Analytics** | 3 monstros especiais, quests, funis | Dashboard de funil funcionando |
| **M7 — Soft launch** | Thumbnail com gameplay real, descrição, botões de convite | D1 ≥ meta (ver abaixo) |

**Metas iniciais (ordem de grandeza, a ajustar com dados):** primeiro play bounce < 30%, D1 ≥ 20–25%, sessão média ≥ 12 min. *(São metas de trabalho, não garantias.)*

---

## 17. MVP (o que construir primeiro, nada além)

- 1 arena, 1 monstro com **3 formas** (Doce / Salgado / Picante) e 3 estágios.
- 12 comidas, 6 receitas, 3 hitzones (língua/boca/dente) + espirro.
- Desejos simples + combo + Diet DNA.
- 4 upgrades (Braço, Mira, Mochila, Cozinha rápida).
- DataStore (moedas + upgrades + Dex mínimo).
- Tutorial 90 s, HUD mobile.
- **Sem** monstros especiais, passe, pets, múltiplos biomas (v1.1+).

---

## 18. Riscos e mitigação

| Risco | Mitigação |
|---|---|
| Gênero saturado | Diet DNA + comida com propriedades + ciclo social; thumbnail/vídeo com gameplay real |
| Física inconsistente online | Autoridade no servidor + trajetória analítica |
| Cheaters (auto-aim) | Servidor valida alcance/posição/rate limit; sem confiar no cliente |
| Performance mobile | Pooling, caps, partículas leves |
| Moderação (conteúdo infantil) | Sem marcas, sem violência, sem texto livre obrigatório; monstro "fofo/engraçado", nada de gore |
| Monetização problemática | Cosméticos diretos; checar política de caixas aleatórias antes de qualquer item aleatório pago |
| Conteúdo acaba rápido | Estrutura orientada a dados + temporadas |
| Escopo grande demais | MVP enxuto (§17); cortar monstros especiais/pets para v1.1 |

---

## 19. Perguntas para você validar amanhã `[DECIDIR]` (com padrão recomendado)

1. **Nome do jogo:** *Colosso Faminto* (padrão). Quer outro?
2. **Monstro numa ponta (padrão) ou no centro (arena circular)?**
3. **Jogadores por servidor:** 12 (padrão).
4. **Duração do ciclo:** 25 min (padrão) ou 15 min (mais rápido, mais mobile).
5. **Arremessos no MVP:** Lob + Giro (padrão).
6. **Tom visual:** *brinquedo/low-poly colorido* (padrão) ou mais realista/estilo desenho animado.
7. **Monetização v1:** só cosméticos + passe de temporada (padrão).
8. **Idioma:** inglês como base + PT-BR (padrão), tudo em tabelas de texto.
9. **Monstros especiais:** v1.1 (padrão) ou já no MVP?
10. **Quer alguma "assinatura" extra?** Ex.: o monstro responde com emojis às frases do chat? (opcional, exige cuidado de moderação)

---

## 20. Ideias futuras (v2+)

- **Expedições na Barriga:** minigame de exploração dentro do monstro (cada forma = dungeon).
- **Duelo de Colossos:** dois servidores competem por quem cria o monstro mais "cobiçado" (ranking global).
- **Chefs convidados:** monstros de temporada com regras únicas.
- **Modo criativo de receita:** jogadores nomeiam e compartilham receitas.
- **Colecionáveis UGC:** itens de avatar inspirados nas formas (usar `roblox-ugc-creator`).
