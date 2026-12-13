# Roteiro de Apresentação — Defesa de Projeto de Monografia (TCC 1)

**Título:** Geração de Layouts de Fases 3D Assistida por Modelos de Linguagem de Grande Porte  
**Autor:** Gustavo Rafael Nunes Durães  
**Orientador:** Prof. Dr. Wagner Ferreira de Barros  
**Instituição:** Instituto Federal do Norte de Minas Gerais (IFNMG) – Campus Montes Claros  
**Curso:** Bacharelado em Ciência da Computação · **Data:** Dezembro de 2026  
**Apresentação de apoio:** `Defesa_TCC1_Gustavo.pptx` (**21 slides principais + 6 Apêndices**)  
**Duração Planejada:** **26,0 minutos** em ritmo calmo e pausado *(referência de **30 min** — 4 min de folga segura)*

---

## Painel de Gestão do Tempo (Checkpoints — Alinhado à Ficha de Avaliação)

| Bloco | Faixa | Foco da Etapa | Planejado | Checkpoint | Guia da Ficha (30 min) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Bloco 1** | Slides 1–2 | Abertura e Contextualização | 2,50 min | **02:30** | 03:36 |
| **Bloco 2** | Slides 3–4 | Problema, Lacuna e Ideia da Solução | 3,00 min | **05:30** | 03:36 |
| **Bloco 3** | Slides 5–6 | Questão, Hipóteses (`H₁`, `H₂`) e Objetivos | 2,50 min | **08:00** | 02:24 |
| **Bloco 4** | Slides 7–9 | Fundamentação Teórica *(Missão×Espaço, AABB/NavMesh/A*, Solvabilidade)* | 3,50 min | **11:30** | 03:36 |
| **Bloco 5** | Slide 10 | Trabalhos Relacionados e Lacuna Científica | 2,50 min | **14:00** | 03:36 |
| **Bloco 6** | Slides 11–18 | Metodologia, Efeito Lupa (`A → B → C1 → C2`), Verificação e Protocolo | 9,50 min | **23:30** | 10:48 |
| **Bloco 7** | Slides 19–21 | Cronograma (`Tabela 5.1`), Contribuições e Encerramento | 2,50 min | **26:00** | 02:24 |
| **Total** | **21 slides** | **Apresentação Principal (+ Apêndices A–F para Arguição)** | **26,0 min** | **26:00** | **30:00** |

### Regras de Ouro de Condução Oral (Devolutiva da Prévia)

1. **Ritmo calmo e pausas reais (`[PAUSA 2s]`):** você fechou a prévia em `28:54`, mas falando rápido demais. Agora os slides têm ~70% menos texto e o roteiro soma **26 minutos** — use os **4 minutos de folga** para respirar, falar devagar e marcar pausas claras antes de conceitos-chave.
2. **Dê ênfase vocal nos termos centrais:** desacelere e projete a voz nas palavras em **negrito** deste roteiro (especialmente nos **Objetivos**, em **`H₁` e `H₂`**, em **AABB / *NavMesh* / `A*`** e em **`T_sucesso`**).
3. **Costura contínua do conhecimento:** nunca "pule" de slide sem explicitar o porquê. Leia/use as frases de **Transição** para conectar: *Problema → Solução → Hipóteses/Objetivos → Fundamentação → Trabalhos Relacionados → Metodologia*.
4. **Conduza o "Efeito Lupa" nos Slides 12 a 16:** no Slide 12, apresente o mapa completo em visão macro; nos Slides 13 a 16, aponte rapidamente para o **minimapa no topo** mostrando onde a lupa deu *zoom* antes de explicar a etapa.
5. **Deixe detalhes numéricos finos para os Apêndices (`A`–`F`):** não recite equações de rotação ou toda a Listagem JSON na exposição principal; diga *"os detalhes formais estão disponíveis no Apêndice"*.
6. **Reforce o caráter de Projeto de TCC 1:** experimentos (`150` execuções + `12` piloto) e cenas `.tscn` finais são etapas planejadas para o **TCC 2**.

---

## Bloco 1 — Abertura e Contextualização (`02:30`)

### Slide 1 — Capa | Tempo: `0:30` *(Acumulado: 00:30)*

- **Na tela / O que apontar:** Título do projeto, seu nome e a identificação do orientador (`Prof. Dr. Wagner Ferreira de Barros`).
- **Fala sugerida:**

> Bom dia [boa tarde / boa noite] aos membros da banca examinadora e ao meu orientador, **professor doutor Wagner Ferreira de Barros**. Meu nome é Gustavo Rafael Nunes Durães, sou discente de Ciência da Computação aqui no IFNMG, campus Montes Claros.
>
> `[PAUSA 2s]`
>
> Apresento hoje o meu projeto de TCC 1, intitulado ***Geração de Layouts de Fases 3D Assistida por Modelos de Linguagem de Grande Porte***. De forma direta, este trabalho investiga como unir a **interpretação em linguagem natural** de um modelo de linguagem com **garantias geométricas e lógicas determinísticas** dentro da engine Godot para geração de masmorras (dungeons).

- **Transição:** Para entender por que essa combinação é necessária, começo contextualizando o desafio de construir fases 3D.

---

### Slide 2 — O Desafio do *Level Design* 3D | Tempo: `2:00` *(Acumulado: 02:30)*

- **Na tela / O que apontar:** Figura 1.1 à esquerda — primeiro o painel `(a)` (fase multi-salas real no editor Hammer/L4D2), depois o painel `(b)` (partição BSP procedural) — e os três cards à direita.
- **Fala sugerida:**

> Projetar uma fase tridimensional vai muito além da aparência visual. Como vemos aqui no painel **(a)** da Figura 1.1, uma fase 3D real precisa coordenar duas dimensões ao mesmo tempo: a **missão** — que é a lógica de progressão, chaves e objetivos — e o **espaço físico**, que são as salas e corredores encaixados sem colisões em três dimensões. Fazer tudo isso manualmente tem um custo alto.
>
> `[PAUSA 2s]`
>
> Para reduzir esse esforço, a **PCG clássica** — ilustrada no painel **(b)** pela partição BSP — garante estrutura geométrica válida, mas exige **regras formais rígidas**, codificadas manualmente, e não responde a descrições intuitivas em texto.
>
> Por outro lado, os **LLMs** oferecem controle imediato por **linguagem natural**. Porém, uma fase de jogo não é uma imagem decorativa: ela é um **artefato estritamente funcional**. Se o modelo gerar objeto plausível, mas sem garantia estrutural, a fase simplesmente não funciona.

- **Transição:** Mas o que acontece na prática quando pedimos diretamente a um LLM que construa uma fase 3D completa? É exatamente esse o nosso problema de pesquisa.

---

## Bloco 2 — Problema, Lacuna e Ideia da Solução (`03:00` | Acumulado: `05:30`)

### Slide 3 — O Problema: Falta de Ancoragem Espacial em ℝ³ | Tempo: `1:30` *(Acumulado: 04:00)*

- **Na tela / O que apontar:** Percorra os 3 cards visuais da esquerda para a direita (`1. Colisão 3D`, `2. NavMesh Obstruída`, `3. Deadlock Lógico`) e finalize apontando a faixa vermelha da **Causa raiz** na base.
- **Fala sugerida:**

> Quando o LLM tenta gerar a lógica e as coordenadas tridimensionais ao mesmo tempo, surgem **três classes distintas de falha**, mostradas nestes três quadros.
>
> Primeiro, à esquerda: **colisão 3D, ou *clipping*** — duas salas se sobrepõem no espaço ou ficam com conectores desalinhados.
>
> Segundo, ao centro: mesmo sem colisão entre paredes, pode haver **obstrução do caminho** — a passagem existe na planta, mas algum bloqueio impede que um agente atravesse fisicamente.
>
> E terceiro, à direita: o ***deadlock* lógico** — por exemplo, a chave `c₁` é colocada dentro da sala objetivo, atrás da própria porta que exige `c₁` para abrir.
>
> `[PAUSA 2s]`
>
> E qual é a **causa raiz** disso? LLMs operam prevendo sequências de tokens textuais: eles **não possuem um motor geométrico nativo em ℝ³** capaz de enxergar volumes ou calcular rotas físicas.

- **Transição:** Se o modelo de linguagem não enxerga geometria tridimensional, qual é o caminho para resolver esse problema? Separar responsabilidades.

---

### Slide 4 — A Solução: Geração Direta × Arquitetura Híbrida | Tempo: `1:30` *(Acumulado: 05:30)*

- **Na tela / O que apontar:** Primeiro a trilha vermelha superior (**Geração Direta**); depois a trilha verde inferior (**Arquitetura Híbrida Proposta**), destacando o retorno lógico abaixo do bloco `LLM ↔ Godot`; por fim, a faixa azul na base respondendo *por que delegar coordenadas*.
- **Fala sugerida:**

> Este contraste resume a nossa proposta. Na trilha superior, temos a **Geração Direta**, que será a nossa **linha de base**: o LLM recebe o pedido em texto e tenta gerar tudo de uma vez — grafo lógico **mais coordenadas 3D** — ficando sujeito a *clipping*, bloqueios e *deadlocks*.
>
> Na trilha inferior, temos a **Arquitetura Híbrida Proposta**. Aqui, o LLM atua exclusivamente como **planejador semântico**: ele gera **apenas a missão, o objetivo**, sem nenhuma coordenada espacial.
>
> `[PAUSA 2s]`
>
> Em seguida, todo o trabalho exato passa para a **Godot**: ela valida a missão — devolvendo diagnósticos ao LLM se houver erro —, instancia os módulos 3D sem colisão e audita a navegabilidade antes de entregar uma **Cena `.tscn` válida**.
>
> E por que delegar as coordenadas ao algoritmo em vez de tentar forçar o LLM a acertá-las? Porque restrições geométricas exatas são **decidíveis deterministicamente por código**, e não por probabilidade sobre texto.

- **Transição:** *[Checkpoint 05:30]* Com o problema e a ideia da solução bem definidos, apresento agora a questão científica, as hipóteses e os objetivos que orientam este trabalho.

---

## Bloco 3 — Questão, Hipóteses e Objetivos (`02:30` | Acumulado: `08:00`)

### Slide 5 — Questão de Pesquisa e Hipóteses (`H₁` e `H₂`) | Tempo: `1:15` *(Acumulado: 06:45)*

- **Na tela / O que apontar:** Leia com calma a faixa azul-marinho no topo (**Questão Central**); depois aponte sucessivamente os dois cards abaixo (`H₁` à esquerda e `H₂` à direita).
- **Fala sugerida:**

> Nossa questão central investiga exatamente o ganho dessa separação: **uma arquitetura híbrida — com o LLM no âmbito lógico e a Godot validando e construindo em 3D — eleva a validade simultânea e a aderência ao pedido frente à geração direta?**
>
> `[PAUSA 2s]`
>
> Para responder a essa pergunta, formulamos duas hipóteses explícitas:
>
> Na hipótese **`H₁`**, prevemos que confinar o LLM à **missão** e delegar validação e *montagem 3D* à Godot **aumenta a validade estrutural e a aderência já sob o mesmo orçamento de uma única entrada (`k = 1`)**.
>
> E na hipótese **`H₂`**, prevemos que o mecanismo de **retroalimentação iterativa**, devolvendo diagnósticos determinísticos ao modelo até um teto `N_max`, **reduz ainda mais as falhas sintáticas, topológicas e lógicas nos grafos**.

- **Transição:** A partir dessas duas hipóteses, estruturamos o objetivo geral e os quatro objetivos específicos científicos.

---

### Slide 6 — Objetivos do Trabalho | Tempo: `1:15` *(Acumulado: 08:00)*

- **Na tela / O que apontar:** Faixa superior com o **Objetivo Geral** e, em seguida, cada um dos quatro pilares numerados (`01` a `04`), fazendo uma micropausa em cada um para dar ênfase.
- **Fala sugerida:**

> O nosso **Objetivo Geral** é claro: investigar se a **arquitetura híbrida** entre LLM e Godot aumenta de fato a **validade estrutural simultânea** — lógica, geométrica e de navegabilidade — e a **aderência ao pedido**, em comparação à geração direta.
>
> `[PAUSA 2s]`
>
> Para cumprir esse objetivo de forma científica, sem confundi-lo com tarefas de implementação, definimos **quatro objetivos específicos**:
>
> **01 · Comparar em paridade:** confrontar as taxas de validade lógica, geométrica, navegacional e composta sob orçamento idêntico de uma única chamada;
>
> **02 · Isolar a retroalimentação:** verificar quanto o laço iterativo recupera falhas no grafo lógico;
>
> **03 · Variar a complexidade:** avaliar como as duas abordagens se comportam diante de **três níveis crescentes de complexidade estrutural**;
>
> **04 · Avaliar sucesso efetivo e custo:** medir aderência exata ao pedido, tempo de execução e *tokens*, complementados por inspeção visual.

- **Transição:** *[Checkpoint 08:00]* Mas para que essa separação entre LLM e Godot funcione com rigor técnico, quais conceitos teóricos precisamos amarrar? Nos próximos três slides, mostro exatamente os **três pilares conceituais** que resolvem os desafios que acabamos de levantar.

---

## Bloco 4 — Fundamentação Teórica Conectada ao Problema (`03:30` | Acumulado: `11:30`)

### Slide 7 — Pilar 1: Dissociação Missão × Espaço | Tempo: `1:00` *(Acumulado: 09:00)*

- **Na tela / O que apontar:** Faixa no topo conectando ao problema (*"Como tirar o LLM do ℝ³?"*); depois percorra os painéis `(a)`, `(b)` e `(c)` da Figura 2.1; feche nos dois cards da base (`Missão → LLM` e `Espaço → Godot`).
- **Fala sugerida:**

> Como tiramos o LLM do espaço tridimensional sem perder o controle da fase? Apoiando-nos no princípio clássico de **Dormans (2010)**: a **dissociação entre missão e espaço**.
>
> A Figura 2.1 mostra essa separação no exemplo `dungeon_sample_01`:
> - No painel **(a)** temos a **missão**: um grafo puramente lógico de cinco salas, um *hub*, uma ala opcional e uma dependência causal. Aqui **não existe coordenada nem metro** — esse é o **papel do LLM**.
> - Nos painéis **(b)** e **(c)**, esse mesmo grafo é materializado como **espaço** em uma grade modular de **4 metros** no pavimento `y = 0`, onde um único grafo admite várias plantas válidas sem colisão — esse passa a ser o **papel da Godot**.

- **Transição:** Bem, uma vez que a Godot assume o espaço no painel `(b)` e `(c)`, quais técnicas garantem que esse espaço seja livre de colisões e realmente atravessável? É o segundo pilar.

---

### Slide 8 — Pilar 2: AABBs, *NavMesh* e Algoritmo `A*` | Tempo: `1:30` *(Acumulado: 10:30)*

- **Na tela / O que apontar:** Percorra as 3 colunas visuais da esquerda para a direita apontando o mini-diagrama de cada uma (`AABB`, `NavMesh`, `Algoritmo A*`), depois aponte a faixa inferior respondendo *"Por que essa escolha?"*.
- **Fala sugerida:**

> Para auditar o espaço gerado na Godot, combinamos três técnicas clássicas com papéis muito bem definidos.
>
> `[PAUSA 2s]`
>
> Primeiro, à esquerda, a **AABB** — *Axis-Aligned Bounding Box* — é simplesmente uma caixa retangular envoltória alinhada aos eixos da grade. Como suas faces acompanham os eixos, o teste de interseção entre duas salas é **exato e imediato**: ele garante que não haverá **nenhum *clipping* geométrico**.
>
> Segundo, no centro, está a ***NavMesh*** — a malha de navegação. Diferente da geometria visual bruta, a *NavMesh* calcula a superfície poligonal **realmente caminhável** descontando uma margem equivalente ao **raio físico do agente**. É isso que revela portas estreitas demais ou obstáculos no corredor que passariam despercebidos por uma simples checagem de AABBs.
>
> Terceiro, à direita, entra o **Algoritmo `A*`**: uma busca heurística determinística de **caminho mínimo** executada diretamente sobre os polígonos da *NavMesh*. Ele **prova** que existe uma trajetória contínua ligando o início, todas as salas e o objetivo.
>
> `[PAUSA 2s]`
>
> **E por que escolhemos esse trio?** Porque ele é **100% determinístico**, **nativo na Godot** via *Recast*, rápido e reprodutível — dispensando simular *bots* estocásticos para testar cada fase.

- **Transição:** Agora juntamos a parte lógica com a física no terceiro pilar: como essas três validações independentes se combinam?

---

### Slide 9 — Pilar 3: Solvabilidade Estrutural | Tempo: `1:00` *(Acumulado: 11:30)*

- **Na tela / O que apontar:** Os 3 blocos superiores ligados pelo sinal **`∧`** apontando para **`= SOLVABILIDADE ESTRUTURAL`**, e por fim a faixa âmbar de escopo na base.
- **Fala sugerida:**

> O terceiro conceito que amarra nossa auditoria é que **nenhuma das três dimensões implica as outras**. Uma fase sem colisões (`V_overlap = 0`) pode ter uma porta bloqueada para a *NavMesh*. E uma fase com caminho livre no `A*` ainda pode estar logicamente travada por um *deadlock* no grafo.
>
> Por isso definimos a **Solvabilidade Estrutural** como a **conjunção obrigatória** das três propriedades: **Validade Lógica ∧ Validade Geométrica ∧ Navegabilidade**.
>
> `[PAUSA 2s]`
>
> E faço aqui uma fronteira conceitual honesta: a solvabilidade estrutural é um **pré-requisito necessário** para que a fase seja jogável, mas ela **não mede diversão, ritmo ou balanceamento de combate** — o foco deste TCC é garantir primeiro a integridade estrutural.

- **Transição:** *[Checkpoint 11:30]* Com esses três pilares claros, podemos olhar para a literatura e ver exatamente o que falta nos trabalhos existentes.

---

## Bloco 5 — Trabalhos Relacionados e Lacuna Científica (`02:30` | Acumulado: `14:00`)

### Slide 10 — Diferenças entre Abordagens e a Lacuna | Tempo: `2:30` *(Acumulado: 14:00)*

- **Na tela / O que apontar:** Matriz visual (`✓ / ~ / ✗`) linha por linha — foque nas diferenças e deficiências principais sem recitar métricas numéricas de cabeça (números exatos estão no Apêndice E) — destacando a última linha azul (**Este TCC**) e a faixa da **Lacuna** na base.
- **Fala sugerida:**

> Em vez de listar dezenas de parâmetros, esta matriz sintetiza as **principais diferenças** entre as vertentes da literatura e o que este trabalho propõe — os números detalhados dos estudos estão no Apêndice E.
>
> `[PAUSA 2s]`
>
> Na primeira linha, a **PCG clássica** baseada em grafos, como *van der Linden e colaboradores*, oferece garantias formais, mas depende de **gramáticas manuais rígidas** e não gera a partir de linguagem natural nem audita *NavMesh* 3D.
>
> Na segunda linha, trabalhos recentes com **LLMs em 2D**, como o *Word2World*, trazem geração por texto e reparo com busca `A*`, mas ficam **restritos a grades planas 2D**.
>
> Já quando olhamos para **LLMs em 3D**, vemos duas limitações claras: abordagens de interiores como o *RoomPlanner* resolvem **um único cômodo** em processo *offline* lento e sem grafo de missão; e trabalhos voltados a jogos 3D, como os de **Xu e Verbrugge**, ou se restringem a uma arena com otimização estocástica, ou movem o LLM para bancos *offline* usando **remoção destrutiva de objetos** — o que ainda deixa falhas residuais quando o corte remove algo importante.
>
> `[PAUSA 2s]`
>
> É exatamente aí que surge a nossa **lacuna científica**, destacada na última linha e na faixa inferior: ainda falta uma abordagem de geração **3D multi-salas sob demanda** que consiga unir **missão causal em DAG**, **encaixe modular rígido sem remoção destrutiva** e **auditoria conjunta de *NavMesh* e `A*`** dentro de uma cena `.tscn` editável na Godot.

- **Transição:** *[Checkpoint 14:00]* Tendo demonstrado essa lacuna e os conceitos que a resolvem, entro agora no Bloco 6 — o coração operacional do projeto — para mostrar **como** vamos construir e testar essa arquitetura na Metodologia.

---

## Bloco 6 — Metodologia com Efeito Lupa (`09:30` | Acumulado: `23:30`)

### Slide 11 — Método de Pesquisa em 6 Etapas | Tempo: `0:45` *(Acumulado: 14:45)*

- **Na tela / O que apontar:** Figura 4.1 percorrendo rapidamente as caixas `1` a `6` e os 3 badges inferiores (`Experimental controlada`, `Verificação antes do LLM`, `Piloto fixa configuração`).
- **Fala sugerida:**

> Antes de abrir a arquitetura do software, esta é a **visão científica do método de pesquisa**, estruturado em seis etapas segundo Wazlawick.
>
> Trata-se de uma pesquisa **experimental controlada**. Destaco aqui duas salvaguardas essenciais antes da coleta em massa: na **Etapa 2**, verificamos todos os algoritmos determinísticos *antes* de gastar chamadas ao LLM; e na **Etapa 4**, executamos um experimento piloto para calibrar e **fixar a configuração** antes dos 150 testes definitivos da Etapa 5.

- **Transição:** Agora vamos olhar para o produto da Etapa 1: a arquitetura híbrida em funcionamento.

---

### Slide 12 — Arquitetura Híbrida: Visão do Todo (Mapa da Lupa) | Tempo: `0:45` *(Acumulado: 15:30)*

- **Na tela / O que apontar:** Percorra os 6 blocos horizontais da esquerda para a direita (`Pedido → Etapa A → Etapa B → Etapa C1 → Etapa C2 → Cena .tscn`), aponte a linha vermelha de retorno (`B → A`), a divisão *Neural × Simbólico*, e avise que os próximos 4 slides darão "lupa" em cada etapa.
- **Fala sugerida:**

> Aqui temos o **fluxo completo da arquitetura híbrida** em uma visão limpa de ponta a ponta. O usuário envia um **pedido em texto livre**. A **Etapa A** é o único componente neural: o LLM gera apenas o grafo JSON, sem coordenadas 3D.
>
> A partir da **Etapa B**, tudo é **simbólico e determinístico na Godot**. A Etapa B valida a lógica com laço de retorno ao LLM se houver erro. Aprovado o grafo, a **Etapa C1** faz a construção modular 3D sem colisões e a **Etapa C2** audita a navegabilidade com *NavMesh* e `A*`, entregando a **Cena `.tscn` editável**. Caso C1 ou C2 falhem, encerram formalmente em falha, sem apagar ativos.
>
> `[PAUSA 2s]`
>
> Nos próximos quatro slides, vamos usar um **efeito lupa** — destacado sempre nesse minimapa no topo — para ampliar **cada etapa individualmente**, começando pela Etapa A.

- **Transição:** Dando zoom primeiro na Etapa A.

---

### Slide 13 — Lupa na Etapa A: Planejamento Lógico via LLM | Tempo: `1:15` *(Acumulado: 16:45)*

- **Na tela / O que apontar:** Aponte rapidamente para `A · LLM` aceso no **minimapa no topo**, depois para a pilha de 4 camadas à esquerda, e finalmente para o trecho JSON e o selo verde **`ZERO coordenadas`** à direita.
- **Fala sugerida:**

> Ampliando a **Etapa A**: para evitar respostas ambíguas ou coordenadas indesejadas, montamos o *prompt* em **quatro camadas fixas**: a primeira define o sistema e **proíbe expressamente coordenadas 3D**; a segunda traz as regras de domínio; a terceira injeta o esquema JSON estrito; e a quarta recebe o pedido do cenário.
>
> Um cuidado experimental importante está embaixo: falhas transitórias de rede acionam retentativas HTTP separadas e **não consomem** o orçamento lógico do experimento.
>
> À direita, este recorte mínimo do exemplo `dungeon_sample_01` mostra exatamente o que o LLM devolve: apenas nós com seus papéis e condições, e arestas com pré-requisitos — **zero coordenadas `(x, y, z, θ)` no JSON**. *(A listagem completa está no Apêndice B.)*

- **Transição:** Assim que esse JSON chega, a lupa avança para a Etapa B para auditá-lo.

---

### Slide 14 — Lupa na Etapa B: Validação (B1/B2) e *Feedback Loop* | Tempo: `1:30` *(Acumulado: 18:15)*

- **Na tela / O que apontar:** Aponte `B · Validação` no minimapa; percorra o fluxo vertical à esquerda (`B1 → B2 → Válido? → State-replacement`); depois aponte rapidamente os 4 quadros `(a)–(d)` da Figura 4.4 à direita.
- **Fala sugerida:**

> Dando zoom na **Etapa B**, validamos o grafo em **duas camadas acumulativas** antes de tocar em qualquer objeto 3D:
> - A **Camada B1** verifica sintaxe JSON, conformidade ao esquema — rejeitando campos espaciais se o modelo desobedecer — e teto de até 10 condições ativas.
> - A **Camada B2** executa **seis invariantes polinomiais**, barrando exatamente os quatro erros ilustrados na Figura 4.4 à direita: **(a)** ciclos de dependência no DAG causal, **(b)** salas opcionais bloqueando a rota obrigatória, **(c)** desconexões ou ciclos espaciais — já que impomos topologia em árvore — e **(d)** excesso de conexões acima do catálogo.
>
> `[PAUSA 2s]`
>
> Se tudo passar, segue para a Etapa C. Se houver erro e ainda houver tentativas dentro de `N_max` entre 3 e 5, devolvemos diagnósticos objetivos por ***state-replacement***: em vez de inflar um histórico de chat, reenviamos **apenas** o contrato fixo, o pedido original, a última saída e a lista de erros.

- **Transição:** Aprovado o grafo lógico na Etapa B, a lupa entra agora na Etapa C — primeiro na construção geométrica 3D, Camada C1.

---

### Slide 15 — Lupa na Etapa C1: Construção Modular 3D | Tempo: `1:15` *(Acumulado: 19:30)*

- **Na tela / O que apontar:** Aponte `C1 · 3D Modular` no minimapa; percorra os 3 cards à esquerda (`Catálogo greybox`, `Encaixe rígido + AABBs`, `Sem remoção destrutiva`) relacionando com os quadros `1`, `2` e `3` da Figura 4.6 à direita.
- **Fala sugerida:**

> Na lupa da **Etapa C1**, construímos a fase em três dimensões usando um **catálogo *greybox*** compacto em grade de **4 metros** — de 4 a 6 salas, corredor reto, corredor em L e *wall caps* internos para vedar portas não usadas.
>
> Como o grafo aprovado é uma árvore, percorremos as salas em ordem **BFS** e calculamos o **encaixe rígido** de forma determinística, testando colisões com **AABBs disjuntas** e usando *backtracking* quando um ramo bloqueia o outro — como vemos nos quadros `1` e `2` da Figura 4.6.
>
> `[PAUSA 2s]`
>
> E um ponto crucial: **zero remoção destrutiva**. Se nenhuma configuração livre de colisões couber no orçamento de busca, o sistema encerra em **falha geométrica formal**, em vez de apagar salas para "forçar" um resultado. *(As equações fechadas de encaixe estão no Apêndice C.)*

- **Transição:** Com as salas encaixadas sem colisão, falta o último passo da lupa: provar que um agente realmente atravessa essa fase na Camada C2.

---

### Slide 16 — Lupa na Etapa C2: Auditoria *NavMesh* + `A*` na Godot | Tempo: `1:15` *(Acumulado: 20:45)*

- **Na tela / O que apontar:** Aponte `C2 · NavMesh + A*` no minimapa, siga os 3 círculos grandes (`1. Bake síncrono → 2. Buscas A* bilaterais → 3. Proteções de borda`) e finalize na faixa verde de saída **`Cena .tscn editável`**.
- **Fala sugerida:**

> Fechando a lupa na **Etapa C2**, aplicamos na prática os conceitos de *NavMesh* e `A*` que vimos na Fundamentação, em três passos determinísticos na Godot:
>
> Primeiro, executamos o ***bake* síncrono** da *NavMesh* via `NavigationRegion3D`, garantindo ausência de condições de corrida no lote experimental.
>
> Segundo, disparamos **buscas `A*` bilaterais** entre a sala inicial, o objetivo e todas as demais salas da fase.
>
> Terceiro, aplicamos **proteções de borda** rigorosas — exigindo passagem livre mínima de **0,90 m** e impedindo que o *snap* de navegação "pule" através de paredes finas para gerar falsos positivos.
>
> Aprovado em C2, entregamos a **Cena `.tscn` editável na Godot**. *(O percurso completo em `dungeon_sample_01` está no Apêndice A e os parâmetros numéricos da C2 no Apêndice D.)*

- **Transição:** Visto todo o *pipeline* arquitetural, como garantimos que o nosso próprio código de validação B1–C2 não tem defeitos antes de testar o LLM, e como ele se integra à Godot?

---

### Slide 17 — Verificação Algorítmica e Addon na Godot | Tempo: `1:15` *(Acumulado: 22:00)*

- **Na tela / O que apontar:** Percorra o fluxograma no topo da esquerda para a direita (`Suíte sintética → Validadores → 100% igual ao gabarito?`), apontando a seta de retorno vermelha (`Não → corrige e reexecuta`) e a saída verde (`Sim`); depois aponte os dois cards inferiores (`Dock interativo` e `Batch runner`).
- **Fala sugerida:**

> Como vimos na Etapa 2 do método, este **fluxograma iterativo** garante a confiabilidade dos nossos validadores *antes* da coleta com o modelo de linguagem. Construímos uma **suíte sintética** com casos positivos e casos intencionalmente corrompidos para cada regra de B1, B2, C1 e C2, executamos os validadores e conferimos se há **100% de concordância com o gabarito**. Enquanto houver divergência, corrigimos o algoritmo e reexecutamos; apenas após atingir 100% liberamos os experimentos com o LLM — deixando claro que isso valida os casos previstos, sem pretender provar ausência geral de bugs.
>
> `[PAUSA 2s]`
>
> Na base do slide, todo o código é empacotado como um **Addon (`EditorPlugin`) na Godot 4.x** em duas interfaces: um **Dock interativo**, que preserva a herança de `PackedScene` para o designer editar a `.tscn` manualmente, e um **Batch runner**, que automatiza as execuções experimentais gravando *logs* em JSON e CSV.

- **Transição:** Com a arquitetura e a ferramenta especificadas, apresento o protocolo experimental para testar nossas hipóteses com imparcialidade.

---

### Slide 18 — Protocolo Experimental, Métricas e Escopo | Tempo: `1:30` *(Acumulado: 23:30)*

- **Na tela / O que apontar:** Os dois cards superiores (**Comparação justa** e **Amostra estratificada**) e os três cards inferiores (**Métrica principal `T_sucesso`**, **Análise comparativa** e **Recorte do TCC 2**).
- **Fala sugerida:**

> Para que a comparação entre a linha de base e a arquitetura híbrida seja rigorosamente justa, mantemos **exatamente o mesmo modelo de linguagem (`M = 1`) e o mesmo catálogo modular** nos dois grupos, realizando dois contrastes:
> - Primeiro, **paridade em chamada única (`k = 1`)**: Direto contra Híbrido;
> - Segundo, **ablativo de retroalimentação**: Híbrido em `k = 1` contra Híbrido em `k ≤ N_max`.
>
> Avaliaremos **15 cenários** distribuídos em **3 níveis de complexidade** — de 4 a 15 salas — com 5 repetições em cada grupo, somando **150 execuções experimentais** após as 12 rodadas do piloto.
>
> `[PAUSA 2s]`
>
> Na análise, nossa **métrica principal é o Sucesso Efetivo (`T_sucesso`)**: não basta passar tecnicamente em todas as camadas (`T_val`), a fase precisa também **atender exatamente ao pedido estrutural** do cenário. Os dados serão analisados de forma **comparativa descritiva** — por cenário e por nível, com médias, medianas e dispersão — somados a tempo, *tokens* e **inspeção visual na Godot**.
>
> Por fim, mantemos o **recorte realista** no TCC 2 em pavimento único (`y = 0`), árvores e *NavMesh* estática — registrando extensões para trabalhos futuros no Apêndice E.

- **Transição:** *[Checkpoint 23:30]* Fechada toda a metodologia, concluo no Bloco 7 apresentando o cronograma de execução para o TCC 2 e as contribuições esperadas.

---

## Bloco 7 — Cronograma, Contribuições e Encerramento (`02:30` | Acumulado: `26:00`)

### Slide 19 — Cronograma de Execução do TCC 2 (M1 a M6) | Tempo: `1:15` *(Acumulado: 24:45)*

- **Na tela / O que apontar:** Tabela 5.1 destacando o agrupamento natural nos dois trimestres e os dois **Marcos de Controle** abaixo (**Marco 1 · Fim de M3** e **Marco 2 · Fim de M4**). *(Evite ler cada linha palavra por palavra para não correr.)*
- **Fala sugerida:**

> O Capítulo 5 organiza a execução do TCC 2 ao longo de **seis meses (`M1` a `M6`)**, em nove atividades alinhadas às seis etapas do método, com **dois marcos claros de controle de risco**:
>
> No primeiro trimestre (**`M1` a `M3`**), executamos toda a implementação (`A1` a `A3`) e concluímos a verificação algorítmica com a suíte sintética (`A4`). Esse é o nosso **Marco 1 no fim de `M3`**: nenhum experimento com LLM em lote começa antes da aprovação total em `A4`.
>
> Entre **`M3` e `M4`**, preparamos os *prompts*, rodamos o piloto e fixamos a configuração (`A5`). Em **`M4`**, o *batch runner* executa integralmente as **150 rodadas experimentais** (`A6`). Esse é o nosso **Marco 2 no fim de `M4`**: garantir que todos os dados brutos estejam coletados para preservar **`M5` e `M6`** inteiros para a análise descritiva e visual (`A7`), redação dos capítulos finais (`A8`) e revisão e defesa pública (`A9`).

- **Transição:** Cumprindo esse cronograma, sintetizo agora as três contribuições esperadas do trabalho.

---

### Slide 20 — Contribuições Esperadas | Tempo: `0:45` *(Acumulado: 25:30)*

- **Na tela / O que apontar:** Os três cards grandes `01`, `02` e `03` da esquerda para a direita.
- **Fala sugerida:**

> Ao término do TCC 2, esperamos entregar **três contribuições concretas**:
> - **01 · Evidência empírica em 3D** sobre o ganho real da separação neuro-simbólica missão–espaço;
> - **02 · Um protocolo reproduzível** com paridade em chamada única e prioridade transparente ao **sucesso efetivo (`T_sucesso`)**;
> - **03 · Um addon determinístico na Godot 4.x**, demonstrando construção modular 3D sem remoção destrutiva de ativos.
>
> *(As principais referências bibliográficas encontram-se organizadas no Apêndice F.)*

- **Transição:** Com isso, encerro a apresentação e passo à banca.

---

### Slide 21 — Encerramento e Perguntas | Tempo: `0:30` *(Acumulado: 26:00)*

- **Na tela / O que apontar:** Slide final de agradecimento.
- **Fala sugerida:**

> Agradeço aos membros da banca pela atenção e avaliação cuidadosa, e ao meu orientador, **professor Wagner**, por toda a orientação e pelas devolutivas que estruturaram este projeto. Fico à disposição para as perguntas, considerações e sugestões da banca para a execução no TCC 2. Muito obrigado!

---

## Guia de Arguição da Banca (Q&A + Mapa de Apêndices `A`–`F`)

### Mapa Rápido de Apêndices (para projetar na hora das perguntas)

| Se a banca perguntar sobre… | Abrir Slide | Conteúdo pronto na tela |
| :--- | :---: | :--- |
| Exemplo completo passo a passo (`dungeon_sample_01`) | **Apêndice A** *(Slide 22)* | Figura 4.3 (4 quadros) |
| Contrato JSON completo ou erros/timeout HTTP | **Apêndice B** *(Slide 23)* | Listagem 4.1 integral + `R_api = 3`, `60 s` |
| Geometria do catálogo *greybox* ou equações de rotação/colisão | **Apêndice C** *(Slide 24)* | Fig. 4.5 + equações C1 + `2ε = 2 mm`, `B_max = 1000` |
| Parâmetros do *Recast*, *wall-snap* e tolerância vertical | **Apêndice D** *(Slide 25)* | Fig. 4.7 + `r_a = 0,40 m`, `δ_nav^xz = 0,25 m`, `0,15 m` |
| Números exatos de Xu & Verbrugge / RoomPlanner ou trabalhos futuros | **Apêndice E** *(Slide 26)* | Figs. 3.4(a) e 3.6 + métricas da literatura + futuros |
| Referências bibliográficas completas | **Apêndice F** *(Slide 27)* | Lista dos 12 trabalhos-chave |

---

### Respostas Estruturadas para as Perguntas da Ficha (Prioridade Máxima)

#### 1. Qual a lacuna científica, considerando que já existem geradores procedurais e métodos híbridos?
*(Base: Slide 10 + Apêndice E)*
> "Existem geradores clássicos com garantias formais — como *van der Linden* —, mas eles dependem de gramáticas manuais e não atendem pedidos em linguagem natural. Existem métodos híbridos com LLMs em 2D — como *Word2World* — que não enfrentam o espaço 3D contínuo. E nos métodos 3D recentes com LLMs, há uma lacuna clara: sistemas como *RoomPlanner* resolvem apenas um cômodo interno *offline* (~20 min) sem progressão lógica; *UnrealLLM* gera terrenos abertos sem grafo de missão; e *Xu & Verbrugge* ou restringem o pedido sob demanda a uma arena única usando Têmpera Simulada com falhas relacionais (25,38% de aderência em 2025a), ou deslocam o LLM para bancos *offline* usando **remoção destrutiva de objetos** na Unity (2025b, ainda com 3,47% irreparáveis). O que ainda não foi investigado de forma controlada é a geração **3D multi-salas sob demanda** que una **missão causal em DAG**, **encaixe rígido não destrutivo** e **auditoria conjunta *NavMesh*/`A*`** dentro de cenas `.tscn` editáveis."

#### 2. Por que delegar coordenadas ao algoritmo em vez de ao LLM?
*(Base: Slides 3, 4, 7 + Apêndices B e C)*
> "Porque um LLM é um modelo estatístico autorregressivo de linguagem: ele é excelente para interpretar a intenção criativa do usuário e organizar conceitos causais (como 'uma sala opcional antes do chefe'), mas não possui representação geométrica interna em ℝ³ nem verifica desigualdades métricas contínuas. Delegar poses `(x, y, z, θ)` ao LLM cria deriva numérica e violações de *spatial grounding*. Em contraste, dado o grafo abstrato validado, calcular rotações discretas de 90°, testar interseção de AABBs e verificar caminhos `A*` sobre uma *NavMesh* são problemas **exatos e decidíveis em tempo polinomial** por código determinístico na engine. Mantemos cada tecnologia no que ela faz melhor."

#### 3. Como garantir uma comparação justa entre geração direta e arquitetura híbrida?
*(Base: Slides 5 e 18)*
> "Garantimos a imparcialidade por cinco controles explícitos no protocolo experimental:
> 1. **Mesmo orçamento no contraste primário (`k = 1`):** comparamos Direto (`k = 1`) vs. Híbrido (`k = 1`) com exatamente uma chamada lógica ao modelo (isolando o *feedback loop* em um contraste ablativo separado);
> 2. **Variáveis fixas:** mesmo modelo de linguagem (`M = 1`), mesma faixa de temperatura (`[0,1; 0,3]`) e exatamente o mesmo catálogo modular *greybox*;
> 3. **Mesmos validadores e políticas:** erros de rede (`R_api = 3`) são isolados fora das métricas lógicas, e ambos os grupos passam exatamente pelas mesmas regras de auditoria B2, C1 e C2 na Godot;
> 4. **Sem viés de sobrevivência:** todas as taxas usam o denominador incondicional `N_exec` (erros de sintaxe em B1 contam como falha global);
> 5. **Anti-trapaça (`T_val` vs. `T_sucesso`):** se uma geração simplificar o mapa ignorando o pedido para passar na validação, ela pontua em `T_val`, mas falha na métrica principal `T_sucesso`, com a diferença reportada à parte."

#### 4. Um layout navegável é necessariamente jogável ou divertido?
*(Base: Slides 9 e 18)*
> "Não — e fazemos questão de demarcar essa diferença no trabalho. A **Solvabilidade Estrutural** (validade lógica em DAG + ausência de colisões + rota física na *NavMesh* via `A*`) é uma **condição estrutural necessária**, porém não suficiente para diversão, ritmo estético ou balanceamento lúdico. Sem solvabilidade estrutural, o nível é objetivamente quebrado e qualquer avaliação lúdica fica inviabilizada. O escopo deste TCC garante de forma automatizada e auditável essa fundação estrutural — complementada por inspeção visual descritiva no editor —, deixando o balanceamento de gameplay e os testes com jogadores humanos mapeados como trabalhos futuros."

---

### Perguntas Técnicas Extras (Reserva Rápida)

- **Por que árvores (`|E| = |V| − 1`) e pavimento único (`y = 0`)?** → Assegura planaridade automática no plano `XZ`, predecessor único na ordem BFS da Camada C1 e viabilidade empírica de `150` execuções no prazo de 6 meses do TCC 2, preservando ramificações, alas opcionais (`G_req`) e DAGs causais (`G_dep`). Ciclos espaciais (Boyer–Myrvold) e múltiplos pavimentos ficam para trabalhos futuros *(Apêndice E)*.
- **Por que não reimplementar Xu & Verbrugge (2025b)?** → Paradigmas diferentes (banco estático *offline* na Unity vs. geração sob demanda na Godot) e alto risco de introduzir vieses de reimplementação em 6 meses; além disso, nossa linha de base (`k = 1` direto) isola com exatidão causal o efeito da arquitetura híbrida.
- **Como evitam falsos positivos na *NavMesh* (atravessar parede) e preservam herança na `.tscn`?** → Em C2 *(Apêndice D)*, usamos âncoras nominais **não projetadas** (`a_v^geom`), deslocamento máximo `δ_nav^xz = 0,25 m < t_wall = 0,40 m`, pertinência à AABB e *bake* síncrono (`bake_navigation_mesh(false)` + `map_force_update()`). Na cena `.tscn`, atribuímos `owner = edited_scene_root` apenas ao contêiner e à raiz de cada `PackedScene`.
- **Por que apenas `M = 1` modelo de linguagem e sem testes estatísticos inferenciais?** → Para isolar o contraste arquitetural dentro do cronograma semestral sem explodir o desenho fatorial (`150` execuções já cobrem `15` cenários × `5` repetições × `2` grupos), adotando **análise comparativa descritiva** detalhada por cenário e por estrato de complexidade somada à inspeção visual na Godot.
