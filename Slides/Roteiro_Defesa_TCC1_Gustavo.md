# Roteiro de Apresentação — Defesa de Projeto de Monografia (TCC 1)

**Título:** Geração de Layouts de Fases 3D Assistida por Modelos de Linguagem de Grande Porte  
**Autor:** Gustavo Rafael Nunes Durães  
**Orientador:** Prof. Wagner Ferreira de Barros  
**Instituição:** Instituto Federal do Norte de Minas Gerais (IFNMG) – Campus Montes Claros  
**Curso:** Bacharelado em Ciência da Computação · **Data:** Dezembro de 2026  
**Duração Alvo:** **40 minutos** (25 slides) · **Apresentação de apoio:** `Defesa_TCC1_Gustavo.pptx`  

---

## Painel de Gestão do Tempo (Checkpoints)

| Bloco | Faixa de Slides | Foco Principal | Duração | Checkpoint (Cronômetro) |
| :--- | :--- | :--- | :---: | :---: |
| **Bloco 1** | Slides 1 a 5 | Introdução, Problema, Hipótese (`H₁`) e Objetivos | 6,0 min | **06:00** |
| **Bloco 2** | Slides 6 a 9 | Fundamentação Teórica e Trabalhos Relacionados | 6,0 min | **12:00** |
| **Bloco 3** | Slides 10 a 22 | Metodologia, Arquitetura (A, B, C) e Protocolo *(Foco)* | 22,0 min | **34:00** *(23:00 após B · 30:00 após Addon)* |
| **Bloco 4** | Slides 23 a 25 | Cronograma (Tabela 5.1), Contribuições e Encerramento | 6,0 min | **40:00** |
| **Total** | **25 slides** | **Defesa Completa de Projeto (TCC 1)** | **40,0 min** | **40:00** |

### Orientações Práticas de Condução Oral

- **Os slides são apoio visual, não teleprompter:** cada slide está enxuto em tópicos curtos, figuras e tabelas. Use este roteiro nos ensaios para internalizar o raciocínio e as ligações entre os slides, sem ler a tela linha por linha.
- **Aponte sempre para a figura antes de detalhá-la:** guie o olhar da banca pelos painéis `(a)`, `(b)`, `(c)` ou pelos quadros numerados (`1 → 6`), destacando o que cada diagrama prova.
- **Reforce o caráter de Projeto de TCC 1:** sempre fale dos experimentos (150 rodadas, testes estatísticos, cenas `.tscn` finais) como **execução planejada para o TCC 2**. No Slide 13, deixe explícito que o layout 3D no quadro 6 da Figura 4.3 é **ilustrativo**.
- **Regra de ajuste de ritmo nos checkpoints:** se chegar ao Slide 9 além de `13:00`, enxugue brevemente exemplos verbais no Slide 11 ou 17 sem cortar as fórmulas e garantias dos Slides 15, 18, 19, 21, 22 e 23; se estiver adiantado, respire antes do Slide 12 e percorra com calma o exemplo `dungeon_sample_01` no Slide 13.

---

## Bloco 1 — Introdução, Problema, Hipótese e Objetivos (6,0 min)

### Slide 1 — Capa | Tempo: 1,0 min (Acumulado: 1,0 / 40,0 min)

- **Na tela / O que apontar:** Título completo do projeto, identificação de autor, orientador (`Prof. Wagner Ferreira de Barros`), curso e instituição (`IFNMG – Campus Montes Claros`).
- **Fala sugerida:**

> Bom dia [ou boa tarde / boa noite] aos membros da banca examinadora e ao meu orientador, professor Wagner Ferreira de Barros. Meu nome é Gustavo Rafael Nunes Durães, sou discente do Bacharelado em Ciência da Computação aqui no IFNMG – Campus Montes Claros, e hoje apresento meu Projeto de Monografia de TCC 1, intitulado *Geração de Layouts de Fases 3D Assistida por Modelos de Linguagem de Grande Porte*.
>
> De forma resumida, este trabalho investiga como combinar a capacidade de Modelos de Linguagem de Grande Porte em interpretar requisições em texto livre com garantias matemáticas e geométricas implementadas na engine Godot 4.x. Ao longo dos próximos quarenta minutos, vou apresentar a motivação e o problema de pesquisa, a hipótese central, o embasamento teórico e os trabalhos relacionados, concentrando a maior parte do tempo na metodologia proposta — tanto na arquitetura neuro-simbólica quanto no protocolo experimental e no cronograma para execução no TCC 2.

- **Pontos-chave para não esquecer:**
  - Cumprimentar formalmente a banca e o orientador.
  - Situar em uma frase a ideia central: arquitetura híbrida neuro-simbólica na Godot 4.x para gerar layouts de fases 3D estruturalmente válidos.
- **Transição:** Vamos começar contextualizando por que gerar fases 3D válidas a partir de texto livre é um problema tecnicamente desafiador.

---

### Slide 2 — Contextualização e Motivação | Tempo: 1,0 min (Acumulado: 2,0 / 40,0 min)

- **Na tela / O que apontar:** Figura 1.1: painel `(a)` mostrando o ambiente multi-salas no editor Hammer/L4D2 (Xu & Verbrugge, 2025b) e painel `(b)` mostrando a partição espacial binária clássica BSP (Shaker et al., 2016), além dos três blocos conceituais abaixo.
- **Fala sugerida:**

> Na concepção de jogos digitais, projetar uma fase 3D exige articular duas dimensões muito distintas, como apontado por Dormans: de um lado, a **missão**, isto é, a organização lógica de progressão, chaves e desafios; de outro, o **espaço**, que é a materialização física dessas áreas em coordenadas tridimensionais. Fazer esse posicionamento e validá-lo manualmente em ℝ³ consome muito tempo de equipe.
>
> A Geração Procedural de Conteúdo clássica — como a partição espacial binária ilustrada aqui na Figura 1.1, painel `(b)`, ou gramáticas formais — resolve bem a geometria conectada, mas depende de regras codificadas de forma rígida e não aceita intenções descritas em linguagem natural. Em contraste, o painel `(a)` ilustra o tipo de estrutura multi-salas com fluxo de travessia que queremos controlar de maneira intuitiva via LLMs. Só que uma fase de jogo não é um ativo meramente estético: ela é um **artefato estritamente funcional**. Se houver colisão bloqueando uma passagem ou uma dependência impossível, a fase simplesmente quebra e exige reparo manual custoso.

- **Pontos-chave para não esquecer:**
  - Diferenciar **missão** (lógica) vs. **espaço** (físico) segundo Dormans (2010).
  - Apontar o painel `(a)` (multi-salas real, Hammer/L4D2) e o painel `(b)` (BSP clássica geométrica sem noção de missão).
  - Destacar que fases são **artefatos estritamente funcionais**, não apenas visuais.
- **Transição:** Mas por que exatamente pedir diretamente ao LLM que gere uma fase 3D falha com tanta frequência? É isso que delimita o nosso problema de pesquisa.

---

### Slide 3 — Problema de Pesquisa: Falta de *Spatial Grounding* em 3D | Tempo: 1,5 min (Acumulado: 3,5 / 40,0 min)

- **Na tela / O que apontar:** Figura 1.2 na direita, percorrendo de `(a)` até `(c)`: colisão com `V_overlap > 0` em `(a)`, corte na *NavMesh* mesmo com `V_overlap = 0` em `(b)`, e dependência circular da chave atrás da porta em `(c)`; em seguida, apontar o card azul inferior com a Questão Central de Pesquisa.
- **Fala sugerida:**

> O cerne do problema está na falta de *spatial grounding* nos LLMs atuais. Como operam por predição autorregressiva de tokens, não possuem motor geométrico nativo em ℝ³ nem garantem invariantes métricos, como aponta Feng e colaboradores. Ao pedir progressão lógica e coordenadas tridimensionais ao mesmo tempo, ocorrem três classes de falha mostradas na Figura 1.2: em `(a)`, *clipping* com sobreposição geométrica positiva; em `(b)`, mesmo com `V_overlap = 0`, obstrução rompendo a *NavMesh*; e em `(c)`, exemplo inspirado em Dormans, a falha lógica da chave `c₁` atrás da própria porta que exige `c₁`, gerando *deadlock*.
>
> Além disso, métodos 3D recentes restringem-se a cômodos únicos *offline*, arenas abertas ou bancos estáticos. Formulamos, assim, nossa questão central: **em que medida uma arquitetura híbrida — LLM gerando apenas o grafo lógico e algoritmos determinísticos validando lógica, instanciando módulos e auditando navegabilidade — aumenta a proporção de layouts 3D válidos nas três classes e aderentes ao pedido, frente à geração direta?**

- **Pontos-chave para não esquecer:**
  - Apontar cada painel da Figura 1.2: `(a)` *clipping*, `(b)` corte na *NavMesh* mesmo com `V_overlap = 0`, `(c)` chave `c₁` atrás da porta `req. c₁`.
  - Citar déficit de *spatial grounding* (predição autorregressiva sem motor geométrico; Feng et al., 2026).
  - Ler/formular fielmente a Questão Central de Pesquisa (Seção 1.2).
- **Transição:** Para responder objetivamente a essa pergunta, definimos nossa hipótese de pesquisa e a arquitetura de solução que veremos no próximo slide.

---

### Slide 4 — Hipótese de Pesquisa (`H₁`) e Ideia da Solução | Tempo: 1,5 min (Acumulado: 5,0 / 40,0 min)

- **Na tela / O que apontar:** Figura 1.3 no topo (contraste entre a faixa vermelha superior — Geração Direta — e a faixa verde/azul inferior — Arquitetura Híbrida Proposta sobre `dungeon_sample_01`), e os dois cards inferiores (`H₁` e *Feedback Loop*).
- **Fala sugerida:**

> Nossa hipótese de pesquisa `H₁` estabelece que confinar o LLM estritamente ao planejamento conceitual de um grafo de progressão em JSON — proibindo a geração de coordenadas 3D — e delegar a validação lógica, o encaixe modular com detecção de colisões e a auditoria de *NavMesh* com busca A* a algoritmos determinísticos na Godot eleva significativamente tanto a validade estrutural simultânea quanto o sucesso efetivo aderente ao pedido já em chamada única (`k = 1`), quando comparada à geração direta. Além disso, prevemos que o laço determinístico de retroalimentação até `N_max` reduz ainda mais as falhas lógicas residuais.
>
> A Figura 1.3 contrasta exatamente os dois caminhos sobre o mesmo exemplo, `dungeon_sample_01`. Na faixa superior, que será o nosso Grupo Controle, o LLM recebe o texto e tenta emitir grafo e poses `(x, y, z, θ)` em uma tacada, ficando vulnerável a sobreposições e bloqueios. Na faixa inferior, o LLM planeja apenas o grafo JSON abstrato; os validadores checam árvore, DAG de dependências e alcance, devolvendo diagnósticos ao LLM se houver erro lógico; aprovado o grafo, o construtor instancia módulos em AABBs disjuntas e audita a *NavMesh* com A*, sem nunca recorrer à remoção destrutiva de salas ou objetos. Essa expectativa se ancora em números reais da literatura: Xu e Verbrugge registraram em 2025a apenas 25,38% de correspondência em restrições espaciais relacionais e 9,5% de chaves inalcançáveis com Têmpera Simulada, e em 2025b ainda observaram 3,47% de fases irreparáveis mesmo após remoção destrutiva na Unity.

- **Pontos-chave para não esquecer:**
  - Enfatizar comparação justa inicial em `k = 1` antes de medir o ganho do *feedback loop* (`k ≤ N_max`).
  - Destacar **zero remoção destrutiva** de ativos (diferencial contra pós-processamento destrutivo).
  - Citar corretamente os números de sustentação: Xu & Verbrugge (2025a: **25,38% de correspondência relacional**, **9,5% chaves inalcançáveis**; 2025b: **3,47% irreparáveis**).
- **Transição:** A partir dessa hipótese, desdobramos o objetivo geral e os quatro objetivos específicos que guiam o estudo.

---

### Slide 5 — Objetivos (Geral e Específicos) | Tempo: 1,0 min (Acumulado: 6,0 / 40,0 min)

- **Na tela / O que apontar:** Card superior com o Objetivo Geral e a grade 2×2 com os 4 Objetivos Específicos enumerados de 1 a 4.
- **Fala sugerida:**

> Nosso Objetivo Geral sintetiza a questão de pesquisa: investigar se essa arquitetura híbrida — LLM restrito ao grafo JSON mais validação, construção modular e *NavMesh*/A* determinísticos na Godot — amplia a taxa de layouts 3D simultaneamente válidos e aderentes ao pedido em comparação à geração direta.
>
> Seguindo a orientação metodológica de Wazlawick, separamos as tarefas operacionais de engenharia, que integram a Metodologia, dos quatro Objetivos Específicos propriamente científicos: primeiro, comparar as taxas de validade lógica, geométrica, navegacional e composta sob orçamento rigorosamente idêntico de `k = 1`; segundo, realizar um estudo ablativo comparando `k = 1` contra `k ≤ N_max` para isolar quanto o *feedback loop* contribui na correção de falhas lógicas; terceiro, investigar como o aumento da complexidade estrutural em três estratos impacta a confiabilidade de ambas as abordagens; e quarto, medir o sucesso efetivo com aderência ao pedido, as latências por etapa e o consumo de tokens, complementados por inspeção visual descritiva dentro do editor da Godot.

- **Pontos-chave para não esquecer:**
  - Reforçar a distinção de Wazlawick (2014): implementar o addon não é o fim científico; é o instrumento para responder aos 4 objetivos específicos.
  - Destacar o equilíbrio entre validade técnica, ablação (`k = 1` vs. `k ≤ N_max`), escalonamento em 3 níveis e custo computacional/visual.
- **Transição:** *[Checkpoint 06:00]* Com o problema, a hipótese e os objetivos bem delimitados, passo agora ao Bloco 2, com os fundamentos teóricos e o mapeamento dos trabalhos relacionados.

---

## Bloco 2 — Fundamentação Teórica e Trabalhos Relacionados (6,0 min)

### Slide 6 — Dissociação Missão vs. Espaço em Três Níveis | Tempo: 1,5 min (Acumulado: 7,5 / 40,0 min)

- **Na tela / O que apontar:** Figura 2.1 na direita, mostrando de `(a)` para `(c)` a mesma fase `dungeon_sample_01`: `(a)` grafo lógico `G`, `(b)` planta 2D no plano `XZ` sobre a grade `u_grid = 4 m`, e `(c)` vista isométrica 3D ilustrativa no pavimento `y = 0`; depois apontar os 3 cards da esquerda.
- **Fala sugerida:**

> A base conceitual que sustenta o confinamento do LLM vem dos trabalhos clássicos de Dormans e de van der Linden, Lopes e Bidarra sobre geração procedural de masmorras: a **dissociação entre missão e espaço**. A ideia central é impedir que escolhas narrativas ou causais fiquem presas prematuramente a coordenadas espaciais fixas.
>
> Na Figura 2.1, ilustramos essa separação em três níveis de abstração sobre o mesmo exemplo `dungeon_sample_01`. No painel `(a)`, temos apenas o grafo de progressão `G`, com sala inicial, um *hub* central, uma sala de desafio que provê uma condição, uma ala opcional e o objetivo trancado por essa condição. Veja que, nesse nível, não existe norte, sul ou metros — existem apenas relações causais e adjacências. Já no painel `(b)`, esse grafo abstrato é projetado em planta ortogonal no plano `XZ` sobre uma grade modular de passo `u_grid = 4 m`, mostrando que o **mesmo** grafo `G` admite múltiplas realizações geométricas igualmente válidas, desde que respeitem conectividade e ausência de colisões. Por fim, o painel `(c)` ilustra a realização volumétrica correspondente no pavimento `y = 0`. Na nossa arquitetura, o LLM trabalha exclusivamente no nível `(a)`, enquanto os níveis `(b)` e `(c)` ficam inteiramente a cargo de algoritmos determinísticos na Godot.

- **Pontos-chave para não esquecer:**
  - Citar Dormans (2010) e van der Linden et al. (2013, 2014).
  - Ressaltar a relação um-para-muitos entre o grafo `G` e múltiplas plantas válidas no pavimento `y = 0` (`u_grid = 4 m`).
  - Fixar a divisão: LLM = nível `(a)`; Godot = níveis `(b)` e `(c)`.
- **Transição:** Mas garantir cada uma dessas dimensões isoladamente ainda não basta para ter uma fase estruturalmente utilizável; precisamos entender por que validá-las em conjunto é indispensável.

---

### Slide 7 — Tríplice Dissociação da Solvabilidade Estrutural | Tempo: 1,5 min (Acumulado: 9,0 / 40,0 min)

- **Na tela / O que apontar:** Figura 2.3 à esquerda (Casos A, B e C, e o diagrama de interseção da Solvabilidade Estrutural no rodapé da imagem); à direita, os dois cards de síntese formal.
- **Fala sugerida:**

> Um ponto teórico importante da Seção 2.6.5 que guia toda a nossa auditoria é que nenhuma das três classes de validade implica automaticamente as outras. A Figura 2.3 demonstra essa **tríplice dissociação** com três contraexemplos simples.
>
> No **Caso A**, as salas não se sobrepõem (`V_overlap = 0`), portanto o layout é geometricamente válido; porém, um estreitamento ou desnível na soleira rompe a malha de navegação durante a voxelização, tornando a passagem não navegável. No **Caso B**, ocorre o oposto: a geometria está limpa e o algoritmo A* encontra caminho físico na *NavMesh* entre início e fim, mas a progressão falha logicamente porque a chave continua presa após a porta trancada, gerando um *softlock*. Já no **Caso C**, o grafo lógico é perfeito como DAG, mas ao instanciar no espaço o corredor acaba colidindo ou bloqueando outra sala em ℝ³.
>
> Por isso, definimos formalmente a **Solvabilidade Estrutural** como a conjunção simultânea das três propriedades: Validade Lógica — com o grafo de dependências `G_dep` acíclico e alcance verificado —, Validade Geométrica com sobreposição nula, e Navegabilidade garantida por A* sobre a *NavMesh*. Fazemos ainda um alerta conceitual importante: solvabilidade estrutural é **pré-requisito necessário** à jogabilidade, mas não se confunde com jogabilidade plena, que envolveria balanceamento de combate, ritmo e testes com jogadores humanos.

- **Pontos-chave para não esquecer:**
  - Percorrer os três casos da Figura 2.3: Caso A (`V_overlap = 0` sem *NavMesh*), Caso B (`A*` passa, mas *softlock* lógico), Caso C (grafo bom, bloqueio geométrico em ℝ³).
  - Fórmula conceitual: `Solvabilidade Estrutural = Validade Lógica ∧ Validade Geométrica ∧ Navegabilidade`.
  - Distinguir claramente pré-requisito estrutural de jogabilidade plena.
- **Transição:** Com esse referencial formal estabelecido, podemos analisar com rigor onde estão os trabalhos relacionados e qual lacuna este TCC pretende cobrir.

---

### Slide 8 — Trabalhos Relacionados: Estado da Arte e Limitações em 3D | Tempo: 1,5 min (Acumulado: 10,5 / 40,0 min)

- **Na tela / O que apontar:** Os três cards da esquerda agrupando a evolução da literatura (Clássicos, LLMs em 2D, LLMs em 3D) e, à direita, a Figura 3.4 painel `(a)` (Feng et al., 2026) no topo e a Figura 3.6 (Xu & Verbrugge, 2025b) na base.
- **Fala sugerida:**

> Revisamos três vertentes no Capítulo 3. Métodos **clássicos** em grafos e restrições — como van der Linden e *Tanagra* — trazem garantias formais, mas dependem de regras manuais rígidas ou domínio 2D. Já **LLMs em grades 2D**, como *Word2World* e *Narrative-to-Scene*, acoplam reparo algorítmico e busca A*, porém em matrizes planas.
>
> No **espaço 3D contínuo**, vemos o dilema ilustrado à direita. Sistemas de interiores como *RoomPlanner* resolvem colisões e A* por nuvem de pontos, mas em cômodo único *offline* (~20 min), enquanto Feng e colaboradores, na Figura 3.4(a), mostram geradores textuais falhando por colisões e objetos flutuantes. *UnrealLLM* foca em terrenos abertos na UE5 sem grafo de missão. Já Xu e Verbrugge, na Unity, ou mantêm o prompt em arena única via Têmpera Simulada com apenas 25,38% de aderência relacional e 9,5% de chaves inalcançáveis (2025a), ou suportam múltiplos andares, na Figura 3.6 (2025b), movendo o LLM para bancos *offline* e usando remoção destrutiva — ainda com 3,47% irreparáveis.

- **Pontos-chave para não esquecer:**
  - Apontar as duas figuras à direita: Fig. 3.4(a) (colisões/objetos flutuantes em LayoutGPT/LayoutVLM, Feng et al., 2026) e Fig. 3.6 (pipeline multiandar *offline* + remoção destrutiva na Unity, Xu & Verbrugge, 2025b).
  - Deixar nítido o dilema no estado da arte 3D: arena única sob demanda vs. multi-salas com LLM apenas *offline* e reparo destrutivo.
- **Transição:** A tabela do próximo slide organiza essa comparação lado a lado e posiciona exatamente a proposta deste TCC.

---

### Slide 9 — Síntese Comparativa e Posicionamento deste TCC | Tempo: 1,5 min (Acumulado: 12,0 / 40,0 min)

- **Na tela / O que apontar:** Tabela comparativa no topo (baseada na Tabela 3.1 do TCC), destacando principalmente a linha final em azul claro (**Proposta deste TCC**), seguida pelos 4 cards de posicionamento na base.
- **Fala sugerida:**

> Esta tabela sintetiza o cruzamento da Tabela 3.1 do texto considerando representação, geração espacial, tratamento de colisões, *NavMesh*/lógica e controle autoral. Observe que, enquanto métodos clássicos não oferecem controle por linguagem natural e geradores 2D ficam limitados a matrizes planas, as abordagens 3D existentes ou se concentram em cômodo único *offline*, ou em terrenos sem missão, ou dependem de penalidades flexíveis em Têmpera Simulada seguidas de remoção destrutiva de objetos quando algo obstrui a passagem.
>
> É exatamente nessa interseção que este trabalho se posiciona em quatro diferenciais objetivos, destacados nos cards abaixo. Primeiro, preservamos geração **sob demanda em linguagem natural para masmorras 3D multi-salas**, dispensando bancos estáticos pré-computados. Segundo, substituímos penalidades estocásticas por **encaixe modular rígido com AABBs disjuntas** e *backtracking*, sem nenhuma remoção destrutiva de ativos. Terceiro, unificamos na mesma execução verificação causal em DAG (`G_dep`), conectividade da rota principal (`G_req`) e auditoria síncrona de ***NavMesh* com busca A*** dentro da Godot. Quarto, priorizamos a iniciativa mista do desenvolvedor entregando **cenas `.tscn` nativas e editáveis** com herança preservada dos *prefabs*.

- **Pontos-chave para não esquecer:**
  - Destacar os 4 pilares na base: (1) 3D multi-salas sob demanda; (2) garantias rígidas AABB sem remoção destrutiva; (3) DAG + *NavMesh*/A* na Godot; (4) cenas `.tscn` editáveis preservando herança.
- **Transição:** *[Checkpoint 12:00]* Fechado o referencial teórico e o posicionamento da pesquisa, entro agora no foco principal desta apresentação: a Metodologia, onde detalho o método científico, as etapas técnicas da arquitetura e o protocolo experimental.

---

## Bloco 3 — Metodologia [Foco Principal] (22,0 min)

### Slide 10 — Divisor: Metodologia de Pesquisa e Arquitetura Híbrida | Tempo: 0,5 min (Acumulado: 12,5 / 40,0 min)

- **Na tela / O que apontar:** Os três cards de navegação do Bloco 3: `1. Método em 6 Etapas`, `2. Etapas A, B e C` e `3. Protocolo Experimental`.
- **Fala sugerida:**

> Entro agora no bloco principal da defesa — slides 10 a 22 — dividido em três eixos: primeiro, o método científico em seis etapas segundo Wazlawick; segundo, o pipeline técnico das Etapas A, B e C dentro da Godot 4.x; e terceiro, a verificação algorítmica, o protocolo experimental controlado e os limites de escopo para o TCC 2.

- **Pontos-chave para não esquecer:**
  - Slide de transição rápida (30 segundos) para situar a banca nos 3 eixos dos próximos 12 slides.
- **Transição:** Começando pelo eixo científico, vamos entender como o método de pesquisa estrutura todo o desenvolvimento até a análise estatística.

---

### Slide 11 — Caracterização e Método de Pesquisa em 6 Etapas | Tempo: 1,5 min (Acumulado: 14,0 / 40,0 min)

- **Na tela / O que apontar:** Fluxograma da Figura 4.1 na parte superior (etapas 1 a 6 em sequência) e os dois cards inferiores destacando a taxonomia de Wazlawick (2014) e os dois portões de rigor pré-coleta (Etapa 2 e Etapa 4).
- **Fala sugerida:**

> Seguindo a taxonomia de Wazlawick para a Ciência da Computação, esta é uma **pesquisa aplicada**, de objetivo **descritivo-explicativo**, conduzida por meio de procedimento **experimental controlado**, com abordagem predominantemente **quantitativa** complementada por inspeção visual descritiva. Aqui vale uma distinção metodológica importante: a Figura 4.1 mostra o **método científico da pesquisa**, e não o fluxograma de execução em tempo de uso do *addon*.
>
> O método organiza a execução do TCC 2 em seis etapas encadeadas. Na Etapa 1, implementamos o catálogo modular, os validadores, a linha de base e o *batch runner*. Na Etapa 2, antes de gastar qualquer chamada à API do LLM, submetemos todas as camadas determinísticas B1, B2, C1 e C2 a uma suíte sintética *ground-truth* exigindo **100% de concordância** entre o gabarito esperado e os diagnósticos do código. Só então passamos à Etapa 3, congelando os 15 cenários e os contratos de prompt, e à Etapa 4, em que rodamos um **piloto de 12 execuções** acompanhado de auditoria visual manual no editor da Godot para calibrar limites operacionais antes de congelar o manifesto definitivo. As Etapas 5 e 6 concluem a coleta automatizada em lote e a análise estatística e visual.

- **Pontos-chave para não esquecer:**
  - Distinguir explicitamente o método de pesquisa (6 etapas, Fig. 4.1) da arquitetura de geração (Etapas A/B/C, Fig. 4.2).
  - Enfatizar os dois travamentos de qualidade: **Etapa 2** (`100%` *ground-truth* antes do LLM) e **Etapa 4** (piloto de 12 rodadas + inspeção visual antes do congelamento do manifesto).
- **Transição:** Visto o método científico, passo agora à visão macro da arquitetura híbrida que será implementada na Etapa 1.

---

### Slide 12 — Visão Geral da Arquitetura Híbrida Proposta | Tempo: 2,0 min (Acumulado: 16,0 / 40,0 min)

- **Na tela / O que apontar:** Figura 4.2 à esquerda, seguindo o fluxo vertical de cima para baixo (Prompt → Etapa A → Etapa B com arco de retorno → Etapa C dividida em C1 e C2 → Saída `.tscn` ou códigos `STATUS_*`); depois os 3 cards na direita.
- **Fala sugerida:**

> A Figura 4.2 apresenta o fluxo operacional completo do pipeline neuro-simbólico proposto dentro da Godot Engine, estruturado em três grandes etapas com estados terminais formais e auditáveis.
>
> Na **Etapa A**, o usuário fornece uma requisição em texto livre e um construtor programático monta um *prompt* em quatro camadas que proíbe explicitamente qualquer coordenada tridimensional. O LLM atua exclusivamente como planejador semântico e devolve a definição de um grafo `G = (V, E, C, λ_V, λ_E)` serializado em JSON.
>
> Esse JSON entra na **Etapa B**, puramente determinística e executada ainda sem nenhum cálculo geométrico. A Camada B1 verifica sintaxe, esquema e integridade referencial, enquanto a Camada B2 verifica seis invariantes topológicas e causais em tempo polinomial. Se qualquer erro for encontrado e o contador `k` ainda for menor que `N_max`, o pipeline devolve os diagnósticos estruturados ao LLM por meio de *state-replacement*; se o orçamento `N_max` esgotar, o processo encerra formalmente em `STATUS_LOGICAL_FAILURE` sem desperdiçar processamento 3D.
>
> Apenas os grafos integralmente aprovados em B1 e B2 avançam para a **Etapa C**. Nela, a Camada C1 posiciona salas modulares e corredores na grade 3D com verificação rígida de AABBs e *backtracking*, encerrando em `STATUS_GEOMETRIC_FAILURE` se não houver solução dentro do orçamento. Superada a geometria, a Camada C2 gera a *NavMesh* de forma síncrona e roda buscas bilaterais A*, entregando a cena `.tscn` editável somente se todas as passagens forem transitáveis, ou reportando `STATUS_NAV_FAILURE` em caso contrário.

- **Pontos-chave para não esquecer:**
  - Destacar os quatro códigos de saída bem definidos: `STATUS_API_ERROR` (transporte), `STATUS_LOGICAL_FAILURE` (B), `STATUS_GEOMETRIC_FAILURE` (C1), `STATUS_NAV_FAILURE` (C2) e saída validada `.tscn`.
  - Reforçar o princípio *fail-fast*: nada vai para a Etapa C sem passar em B1 e B2; nada vai para C2 sem passar em C1.
- **Transição:** Para concretizar esse fluxo de ponta a ponta antes de abrir cada algoritmo, vamos acompanhar o percurso do exemplo `dungeon_sample_01`.

---

### Slide 13 — Fluxo Ponta a Ponta em `dungeon_sample_01` | Tempo: 1,5 min (Acumulado: 17,5 / 40,0 min)

- **Na tela / O que apontar:** Figura 4.3 no centro, percorrendo sequencialmente os quadros numerados de `1` a `6` da esquerda para a direita / de cima para baixo, com atenção especial ao aviso de **ilustrativo** no quadro `6`.
- **Fala sugerida:**

> A Figura 4.3 permite rastrear a transformação exata dos dados do mesmo cenário `dungeon_sample_01` através dos seis quadros do nosso *pipeline*.
>
> Tudo começa no **quadro 1**, com uma requisição simples pedindo uma masmorra de cinco salas com *hub* central, ala opcional e uma dependência de mecanismo. No **quadro 2**, a Etapa A devolve apenas o grafo JSON abstrato com cinco nós e quatro arestas, sem nenhuma coordenada espacial. No **quadro 3**, a Etapa B valida que existe um início e um objetivo únicos, que as quatro arestas formam uma árvore conectada sem bloquear a rota obrigatória, que o DAG de dependências é acíclico e que o grau do *hub* não excede o catálogo.
>
> A partir do **quadro 4**, a Camada C1 assume o controle espacial: percorrendo a árvore em busca em largura, posiciona os módulos na grade de 4 metros respeitando AABBs e inserindo um corredor reto e uma curva em L sem qualquer sobreposição. No **quadro 5**, a Camada C2 assa a *NavMesh* e confirma por busca A* bilateral que é possível caminhar fisicamente da entrada até todas as salas e até o objetivo. Por fim, o **quadro 6** ilustra a cena `.tscn` final no editor da Godot — frisando novamente à banca que este quadro 6 é uma representação **ilustrativa** do artefato esperado ao executarmos o projeto no TCC 2.

- **Pontos-chave para não esquecer:**
  - Percorrer claramente a sequência `1 → 2 → 3 → 4 → 5 → 6`.
  - Deixar explícito à banca que o quadro `6` (layout 3D) é **ilustrativo**, pois estamos em defesa de Projeto (TCC 1).
- **Transição:** Agora que temos a visão completa da jornada do dado, vamos detalhar cada etapa começando pela Etapa A.

---

### Slide 14 — Etapa A: Geração Semântica via LLM e Esquema JSON | Tempo: 2,0 min (Acumulado: 19,5 / 40,0 min)

- **Na tela / O que apontar:** Card superior esquerdo (`Prompt Programático em 4 Camadas`), card inferior esquerdo (`Transporte HTTP e Inferência`) e, à direita, a Listagem 4.1 completa com o JSON de `dungeon_sample_01`.
- **Fala sugerida:**

> Na **Etapa A**, construímos o *prompt* de forma programática em quatro camadas para reduzir ambiguidade e impor o contrato estrutural ao LLM. A primeira camada define o papel do modelo como planejador lógico e proíbe explicitamente a emissão de coordenadas `(x, y, z)`, rotações ou texto fora do JSON. A segunda enumera as regras do domínio: âncoras únicas, topologia em árvore com `|E| = |V| − 1`, teto de grau `k_max`, DAG de dependências `G_dep` e integridade da rota principal `G_req`. A terceira injeta o *JSON Schema* com o vocabulário fechado de `role` (`start`, `junction`, `progression`, `optional`, `goal`), listas de condições e arestas; e a quarta recebe o pedido específico do cenário.
>
> Do ponto de vista de engenharia experimental, congelamos `temperature` em faixa baixa entre `0,1` e `0,3` e *timeout* `T_api = 60 s`. Um cuidado metodológico importante está na política HTTP: falhas transitórias de rede, *rate limit* 429 ou erros 5xx acionam até `R_api = 3` novas tentativas com *backoff* exponencial **sem consumir o orçamento `k`** da Etapa B. Caso persistam, registramos `STATUS_API_ERROR` isolado em `T_api-err`, evitando contaminar a avaliação estrutural com instabilidade de servidor.
>
> Olhando à direita na Listagem 4.1, observem que `dungeon_sample_01` declara apenas cinco nós, suas condições providas — como `cond_mechanism_a` na sala `r_trial` — e quatro arestas bidirecionais, com `r_goal` exigindo essa condição. Não há uma única coordenada métrica no arquivo inteiro.

- **Pontos-chave para não esquecer:**
  - Citar as 4 camadas do prompt e a Listagem 4.1 sem coordenadas 3D.
  - Enfatizar a separação entre retentativa de rede (`R_api = 3`, sem consumir `k`) e retentativa lógica (`k ≤ N_max`), com isolamento de `STATUS_API_ERROR` em `T_api-err`.
- **Transição:** Assim que esse JSON retorna pela API, ele é entregue imediatamente ao núcleo lógico determinístico na Etapa B.

---

### Slide 15 — Etapa B: Validação Determinística (Camadas B1 e B2) | Tempo: 2,0 min (Acumulado: 21,5 / 40,0 min)

- **Na tela / O que apontar:** Dois cards no topo (`Camada B1 · Sintaxe e Referência` e `Camada B2 · 6 Invariantes Polinomiais`) e, na base, a Figura 4.4 apontando os quatro modos de falha B2 de `(a)` a `(d)`.
- **Fala sugerida:**

> A **Etapa B** audita o JSON antes que qualquer objeto 3D seja instanciado na cena, operando em duas camadas acumulativas — ou seja, coletamos todas as violações de uma vez em vez de abortar no primeiro erro, para gerar diagnósticos ricos ao LLM.
>
> Na **Camada B1**, verificamos o *parsing* estrito do JSON, conformidade com o esquema, unicidade de identificadores em `V`, ausência de autolaços ou arestas duplicadas e coerência entre `role` e `is_optional`. Além disso, impomos o limite de complexidade `|C_active| ≤ C_max = 10` condições ativas para manter o espaço de busca de alcance tratável.
>
> Na **Camada B2**, executamos seis invariantes em tempo estritamente polinomial. Primeiro, existência de exatamente uma âncora `start` distinta de uma única âncora `goal`. Segundo, verificação por BFS e pela igualdade `|E| = |V| − 1` de que o grafo forma uma árvore conexa — o que, por teorema clássico, garante planaridade automática no plano sem precisar testar cruzamentos por Boyer–Myrvold nesta etapa. Terceiro, o subgrafo obrigatório `G_req` precisa ligar `start` a `goal` sem atravessar nós opcionais. Quarto, construímos o grafo causal `G_dep` e aplicamos o algoritmo de Kahn para garantir um DAG sem ciclos de dependência (`τ(c_a) < τ(c_b)`). Quinto, verificamos o alcance efetivo com uma BFS de ponto fixo no espaço `O((|V| + |E|) · (|C_active| + 1))`. E sexto, conferimos se o grau de cada nó cabe no teto `k_max` disponível no catálogo modular — por exemplo, até 4 conexões em junções. Na Figura 4.4 abaixo, visualizamos exatamente as quatro falhas típicas detectadas pela Camada B2: ciclo causal em `(a)`, sala opcional bloqueando a rota principal em `(b)`, desconexão ou ciclo espacial em `(c)` e excesso de conectores em `(d)`.

- **Pontos-chave para não esquecer:**
  - Enfatizar que a validação é **acumulativa** (coleta `E^(k)` completo) e **estritamente polinomial** (`|C_active| ≤ C_max = 10`, Kahn em `G_dep`, BFS de ponto fixo).
  - Citar que topologia em árvore (`|E| = |V| − 1`) assegura planaridade por teorema.
  - Apontar cada painel `(a)–(d)` da Figura 4.4.
- **Transição:** Quando qualquer um desses erros aparece na lista `E^(k)`, entra em ação o protocolo de retroalimentação descrito no Algoritmo 4.1.

---

### Slide 16 — Etapa B: *Feedback Loop* e *State-Replacement* (Algoritmo 4.1) | Tempo: 1,5 min (Acumulado: 23,0 / 40,0 min)

- **Na tela / O que apontar:** Fluxograma horizontal de 4 passos do Algoritmo 4.1 no topo, a faixa azul de *state-replacement* abaixo dele e os três cards na base (`Diagnóstico em 4 Campos`, `State-Replacement` e `Parada Binária Estrita`).
- **Fala sugerida:**

> O Algoritmo 4.1 governa o laço de retroalimentação na Etapa B quando detectamos falhas em B1 ou B2 e o orçamento `k` ainda é menor que `N_max`. Cada diagnóstico de erro gerado em `E^(k)` segue um formato determinístico em quatro campos: código formal do erro, camada de origem (`B1` ou `B2`), lista das entidades afetadas e uma mensagem acionável explicando o ajuste necessário.
>
> Em vez de acumular um histórico longo de conversação — o que inflaria os *tokens* linearmente e faria o modelo perder foco nas regras originais — adotamos a estratégia de ***state-replacement***. A cada nova iteração `k + 1`, montamos uma requisição enxuta contendo exclusivamente quatro elementos: o contrato fixo do sistema e esquema, o pedido original do cenário, a última resposta JSON `R^(k)` gerada pelo modelo e a lista precisa de diagnósticos `E^(k)`.
>
> O critério de parada no passo 4 é estritamente binário: se `E^(k)` for vazio, o grafo é aprovado (`LOGICAL_OK`) e segue para o espaço 3D; se atingir o teto `N_max ∈ [3, 5]` com erros remanescentes, encerramos em `STATUS_LOGICAL_FAILURE`, sem qualquer tentativa de aproveitamento parcial ou *best effort*.

- **Pontos-chave para não esquecer:**
  - Destacar os 4 campos do diagnóstico e a vantagem dupla do *state-replacement* (evita crescimento linear de tokens e degradação de contexto).
  - Enfatizar parada **binária** em `N_max ∈ [3, 5]` (sem *best effort*).
- **Transição:** *[Checkpoint 23:00 — Fim da Etapa B]* Aprovado o grafo lógico, chegamos enfim à Etapa C, onde o motor Godot assume por completo a geometria tridimensional, a partir de um catálogo modular controlado.

---

### Slide 17 — Etapa C: Catálogo Modular 3D (*Greybox*) e Invariantes de Grade | Tempo: 1,5 min (Acumulado: 24,5 / 40,0 min)

- **Na tela / O que apontar:** Figura 4.5 no topo — painel `(a)` mostrando a anatomia 3D de um *prefab* de sala e da curva em L em bloco cinza, e painel `(b)` mostrando a planta `XZ` sobre a grade `u_grid = 4 m` — e os 4 cards na base.
- **Fala sugerida:**

> Antes de encaixar salas no espaço, precisamos de um catálogo físico bem especificado. Trabalharemos com um conjunto compacto em formato *greybox* contendo cerca de quatro a seis cenas `PackedScene` de salas com diferentes contagens de conectores, um corredor reto `1×1`, uma curva em L `1×1` e peças de fechamento (*wall caps*), vistos na Figura 4.5.
>
> A confiabilidade determinística da Etapa C depende diretamente de quatro invariantes de modelagem adotadas nos *prefabs*. Primeiro, todo módulo respeita uma grade discreta de `u_grid = 4 m`, ocupando número inteiro de células `n_w × n_l`, com conectores `Marker3D` centrados exatamente aos `2 m` de suas faces e normais unitárias externas. Segundo, inclusive a curva em L adota planta retangular cheia na definição de volume, garantindo uma **AABB exata** sob rotações múltiplas de 90°. Terceiro, todas as aberturas e espessuras obedecem previamente ao padrão de voxelização do *Recast*: passagens com largura útil `w_pass ≥ 2,0 m` e altura `h_pass ≥ 2,4 m`, paredes com espessura `t_wall ≥ 0,40 m` e `cell_size ≤ 0,15 m`. Quarto, os *wall caps* que vedam portas não utilizadas encaixam internamente à AABB nominal da sala, evitando novas colisões ou *z-fighting*.

- **Pontos-chave para não esquecer:**
  - Enumerar claramente os itens do catálogo (~4–6 salas, corredor reto, curva L, *wall caps*) e os valores-chave: `u_grid = 4 m`, conector aos `2 m`, `w_pass ≥ 2,0 m`, `h_pass ≥ 2,4 m`, `t_wall ≥ 0,40 m`.
  - Explicar o motivo da planta retangular cheia na curva em L: manter AABB exata sob rotações de 90°.
- **Transição:** Com essas peças modulares e invariantes de grade, a Camada C1 consegue formular o posicionamento 3D como um problema exato de satisfação de restrições.

---

### Slide 18 — Etapa C (Camada C1): Encaixe Rígido, AABBs e *Backtracking* | Tempo: 2,0 min (Acumulado: 26,5 / 40,0 min)

- **Na tela / O que apontar:** À esquerda, o fluxograma da Figura 4.6 mostrando `(1)` detecção de colisão/poda levando a *backtrack*, `(2)` encaixe rígido com corredor em L nas duas quiralidades, e `(3)` árvore consolidada com *wall caps*; à direita, os cards de equações (`Algoritmo 4.2`) e poda.
- **Fala sugerida:**

> A **Camada C1**, implementada no Algoritmo 4.2, resolve o posicionamento espacial sem nenhuma heurística estocástica: tratamos o encaixe como um Problema de Satisfação de Restrições — CSP — percorrido em ordem de busca em largura (BFS) a partir de `r_start`. Como `G` já foi validado em B2 como uma árvore, cada sala nova `v` possui um único predecessor `u`, o que simplifica drasticamente o encaixe.
>
> O alinhamento de um conector de entrada com a saída do pai é resolvido em **forma fechada**: entre as quatro rotações discretas `θ_v ∈ {0°, 90°, 180°, 270°}`, escolhemos aquela cuja matriz `R_Y(θ_v)` alinha a normal local em direção exatamente oposta à normal mundial da saída, e calculamos diretamente a posição do pivô `p_v` por translação vetorial. Quando o acoplamento direto colide, o algoritmo tenta extensões por corredores retos e por curvas em L em ambas as quiralidades até o limite de `L_corr^max = 4` segmentos.
>
> A cada tentativa, exigimos disjunção estrita entre os interiores das AABBs contraídas por uma folga numérica `ε = 10⁻³ m`, impedindo qualquer *clipping* ao mesmo tempo que permite encoste perfeito nas faces. Para acelerar a busca, aplicamos ***forward checking***: um conector livre só aceita receber uma sala se sua contagem de conectores restantes `f_livre` ainda comportar as ramificações pendentes `d_pend` do grafo. Se o orçamento de retrocessos atingir `B_max = 1.000`, o algoritmo encerra em `STATUS_GEOMETRIC_FAILURE` — novamente, **sem nunca apagar salas nem relaxar colisões**. Por fim, todos os conectores não usados recebem *wall caps* antes da auditoria de navegação.

- **Pontos-chave para não esquecer:**
  - Apontar as equações da forma fechada (`R_Y(θ_v)·n_cv^loc = −n_exit^w` e `p_v = q_exit^w − R_Y(θ_v)·q_cv^loc`) e o papel da folga `ε = 10⁻³ m` (evita falso conflito por face tangente).
  - Explicar o *forward checking* (`f_livre(w) ≥ d_pend(w)`) e o limite `B_max = 1.000` → `STATUS_GEOMETRIC_FAILURE` sem remoção destrutiva.
- **Transição:** Garantido que nada se sobrepõe e que todas as passagens abertas estão geometricamente ligadas e as demais vedadas, avançamos para a Camada C2 para provar que um agente consegue realmente caminhar pela fase.

---

### Slide 19 — Etapa C (Camada C2): Auditoria Síncrona de *NavMesh* e Busca A* | Tempo: 2,0 min (Acumulado: 28,5 / 40,0 min)

- **Na tela / O que apontar:** Figura 4.7 na direita — painel `(a)` ilustrando a erosão Recast na soleira, e painel `(b)` mostrando parede entre duas salas, bloqueio de *snap* horizontal e tolerância vertical — e os dois cards na esquerda (`Algoritmo 4.3` e proteções).
- **Fala sugerida:**

> Mesmo com `V_overlap = 0` garantido por C1, o Caso A da nossa fundamentação nos lembra que colisores internos ou soleiras estreitas podem interromper a malha caminhável. Por isso, a **Camada C2**, descrita no Algoritmo 4.3, audita a navegabilidade física real dentro da Godot Engine.
>
> Primeiro, agrupamos os colisores estáticos dentro de um nó `NavigationRegion3D` e executamos `bake_navigation_mesh(false)` seguido de `NavigationServer3D.map_force_update()`. Essa combinação garante *bake* e sincronização **estritamente síncronos**, eliminando condições de corrida durante as 150 execuções automatizadas em lote. Em seguida, disparamos buscas A* bilaterais ligando `r_start` até `r_goal` e até todas as demais salas da fase.
>
> O grande cuidado algorítmico da Figura 4.7 está em evitar falsos positivos e falsos negativos na *NavMesh*. No painel `(a)`, parametrizamos o agente com raio `r_a = 0,40 m` e `cell_size ≤ 0,15 m` para assegurar uma faixa útil caminhável mínima de `0,90 m` nas passagens. No painel `(b)`, utilizamos exclusivamente as âncoras nominais **não projetadas** (`a_v^geom` em `y = 0`): isso é essencial porque, se usássemos pontos já projetados pelo servidor de navegação, o *snap* poderia "pular" uma parede caso houvesse erro. Garantimos que isso não ocorra fixando o deslocamento horizontal máximo `δ_nav^xz = 0,25 m`, estritamente menor que a espessura mínima da parede `t_wall = 0,40 m`, somado à verificação de que os pontos finais da rota pertencem à AABB esperada e respeitam a tolerância vertical `|Δy| ≤ cell_height + ε_y = 0,15 m`. Qualquer falha encerra formalmente em `STATUS_NAV_FAILURE`.

- **Pontos-chave para não esquecer:**
  - Explicar o porquê de `bake_navigation_mesh(false)` + `map_force_update()` (síncrono, sem *race condition* no *batch*).
  - Destacar os três números-chave das proteções: faixa útil ≥ `0,90 m` (`r_a = 0,40 m`), `δ_nav^xz = 0,25 m < t_wall = 0,40 m` com âncoras não projetadas e pertinência à AABB, e vertical `0,15 m`.
- **Transição:** Agora vamos ver como todo esse *pipeline* ganha vida prática como ferramenta dentro do editor da Godot e como garantimos que nosso código não tenha bugs antes de chamar o LLM.

---

### Slide 20 — Addon Minimalista na Godot 4.x e Verificação Algorítmica | Tempo: 1,5 min (Acumulado: 30,0 / 40,0 min)

- **Na tela / O que apontar:** Card esquerdo (`Addon Minimalista na Godot 4.x`, Seção 4.5.4) e card direito verde-petróleo (`Verificação Determinística · Etapa 2`, Seção 4.5.5).
- **Fala sugerida:**

> Para operacionalizar o protótipo sem desviar esforço para interface cosmética, desenvolvemos um `EditorPlugin` minimalista em GDScript composto por um *dock* enxuto — com caixa de texto para o *prompt*, botão de disparo e painel de log JSON/erros — acoplado a um *batch runner* capaz de executar toda a bateria experimental automaticamente exportando telemetria em JSON, CSV e as cenas `.tscn`.
>
> Há aqui um detalhe técnico muito importante na Godot para preservar a proposta de iniciativa mista: ao instanciar os módulos, atribuímos `owner = edited_scene_root` **apenas** ao nó contêiner e à raiz de cada `PackedScene`, nunca sobrescrevendo os subnós internos de parede, piso e colisor. Com isso, a cena salva em `.tscn` permanece leve, limpa e com a herança dos *prefabs* 100% preservada para edição manual posterior pelo *level designer*.
>
> No lado direito, reforço a **Etapa 2** do nosso método de pesquisa: antes de enviar qualquer requisição real a um LLM, todas as camadas B1, B2, C1 e C2 serão submetidas a uma suíte sintética *ground-truth* com casos positivos e casos corrompidos desenhados especificamente para cada regra — cobrindo ciclos em `G_dep`, ruptura de `G_req`, excesso de grau, as duas quiralidades em L, folga `ε`, estouro de `B_max`, erosão do *Recast* e teste de *snap* através de parede fina. O critério de aprovação é rígido: **100% de concordância**, zero falsos positivos e zero falsos negativos.

- **Pontos-chave para não esquecer:**
  - Explicar o cuidado de Godot (`owner = edited_scene_root` somente na raiz e nos `PackedScene`) preservando herança em `.tscn`.
  - Reforçar a barreira de qualidade da Etapa 2: **100% de concordância** na suíte sintética *ground-truth* antes de iniciar os experimentos com LLM.
- **Transição:** *[Checkpoint 30:00]* Com o instrumento verificado em 100%, passo agora ao desenho experimental controlado, às métricas e ao recorte de escopo para o TCC 2.

---

### Slide 21 — Protocolo Experimental, Paridade de Orçamento e Cenários | Tempo: 2,0 min (Acumulado: 32,0 / 40,0 min)

- **Na tela / O que apontar:** Os dois cards superiores contrastando o experimento primário (`k = 1`) e o estudo ablativo (`k ≤ N_max`), a barra de dimensionamento amostral (`150 rodadas + 12 piloto`) e a tabela estratificada em 3 níveis (Tabelas 4.1 e 4.2).
- **Fala sugerida:**

> Nosso protocolo experimental foi desenhado para responder com transparência às duas metades da hipótese `H₁`. Primeiro, no **Contraste Primário**, comparamos o Grupo Controle — que realiza geração direta de grafo e poses na Godot — contra o Grupo Experimental sob **orçamento rigorosamente igual de uma única chamada** ao modelo (`k = 1`), usando exatamente o mesmo LLM congelado (`M = 1`), mesma faixa de temperatura (`0,1` a `0,3`), mesmos cenários de entrada e o mesmo catálogo modular. Isso garante que eventuais diferenças venham exclusivamente da arquitetura, e não de gastar mais chamadas na IA.
>
> Segundo, conduzimos um **Estudo Ablativo pareado** dentro das 75 execuções do Grupo Experimental, comparando o desempenho já observado em `k = 1` contra o resultado final após o laço até `k ≤ N_max`, isolando exatamente quanto o *feedback loop* contribui na recuperação sintática e lógica.
>
> Como mostra a tabela abaixo, o banco experimental conta com **15 cenários estratificados** — cinco por nível de complexidade — repetidos cinco vezes em cada grupo, totalizando **150 rodadas definitivas** (`75` no Controle e `75` no Experimental), precedidas pelas **12 rodadas do piloto**. No Nível 1 testamos topologias simples de 4 a 6 salas; no Nível 2 escalamos para 7 a 10 salas com 1 a 2 dependências e ao menos uma ala opcional; e no Nível 3 estressamos o sistema com 11 a 15 salas, 2 a 3 dependências em DAG e múltiplas alas opcionais, desafiando o *forward checking*, o limite `B_max` e a *NavMesh*.

- **Pontos-chave para não esquecer:**
  - Deixar claro que a **paridade `k = 1`** evita viés a favor da arquitetura híbrida no contraste principal; a ablação mede `k ≤ N_max` separadamente.
  - Lembrar dos números da amostra: **15 cenários × 5 repetições × 2 grupos = 150 rodadas** (+ 12 de piloto), estratificados em Níveis 1, 2 e 3.
  - Explicar brevemente que no Controle, saídas válidas em B1 são instanciadas fielmente na Godot pelas poses emitidas pelo LLM e auditadas independentemente por B2, C1 e C2.
- **Transição:** Sobre essas 150 execuções, definimos uma hierarquia de métricas e testes estatísticos desenhados para evitar qualquer viés de avaliação.

---

### Slide 22 — Métricas Hierárquicas, Protocolo Estatístico e Recorte de Escopo | Tempo: 2,0 min (Acumulado: 34,0 / 40,0 min)

- **Na tela / O que apontar:** Os três cards em coluna da esquerda para a direita: `1. Métricas sobre N_exec`, `2. Estatística e Análise Visual` e `3. Escopo TCC 2 vs. Futuros`.
- **Fala sugerida:**

> Na coluna 1 apresento um cuidado metodológico essencial: todas as taxas primárias serão calculadas sobre o denominador incondicional **`N_exec`**, evitando viés de sobrevivência — ou seja, falhas iniciais em B1 contam como falhas na taxa global. Além disso, separamos duas métricas complementares: **`T_val`**, que mede a validade estrutural composta (`B1 ∧ B2 ∧ C1 ∧ C2`), e **`T_sucesso`**, que exige conjunção de validade estrutural **com** aderência objetiva ao pedido (contagem de salas, alas opcionais e dependências). A diferença `T_val − T_sucesso` será reportada à parte justamente para impedir que uma geração ignore o pedido e entregue um mapa trivial apenas para passar nas validações. Registramos ainda taxas por camada (`T_sint`, `T_log`, `T_geom`, `T_nav`), iterações `k`, consumo de *tokens*, latências por etapa (`t_A`..`t_total`, `t_bake`) e `T_api-err`.
>
> Na coluna 2, como lidaremos com proporções e contagens pequenas por estrato sem assumir normalidade, empregaremos estatística exata e não paramétrica: intervalos de confiança de Wilson a 95%, teste exato de Fisher entre os grupos em `k = 1`, teste exato de McNemar na ablação pareada — observando que `n_10 ≡ 0`, pois grafos já válidos em `k = 1` não regridem — e Mann–Whitney U para latência e *tokens*, além de inspeção visual descritiva na Godot.
>
> Na coluna 3 consolidamos o recorte realista para execução no TCC 2: mantemos o núcleo em pavimento único (`y = 0`), árvores com passagens bidirecionais (`|E| = |V| − 1`), *NavMesh* estática e `M = 1` LLM congelado. Fechamento de ciclos espaciais com teste de Boyer–Myrvold, múltiplos andares, mecânicas dinâmicas em tempo real, múltiplos LLMs e avaliação empírica com jogadores humanos ficam claramente delimitados como trabalhos futuros.

- **Pontos-chave para não esquecer:**
  - Enfatizar denominador incondicional `N_exec` (zero viés de sobrevivência) e separação `T_val` vs. `T_sucesso` (`T_val − T_sucesso` à parte).
  - Citar os quatro métodos estatísticos exatos/não paramétricos (Wilson 95%, Fisher exato, McNemar exato com `n_10 ≡ 0`, Mann–Whitney U).
  - Explicitar a fronteira honesta entre núcleo do TCC 2 e trabalhos futuros.
- **Transição:** *[Checkpoint 34:00]* Fechada toda a Metodologia, entro agora no Bloco 4 com o cronograma obrigatório de execução do TCC 2, as contribuições esperadas e o fechamento.

---

## Bloco 4 — Cronograma, Contribuições e Encerramento (6,0 min)

### Slide 23 — Cronograma de Execução do TCC 2 (M1 a M6) | Tempo: 2,5 min (Acumulado: 36,5 / 40,0 min)

- **Na tela / O que apontar:** Tabela 5.1 em formato Gantt nativo no topo, percorrendo sequencialmente as atividades `A1` a `A9` ao longo dos meses `M1` a `M6`; em seguida, apontar os dois cards inferiores com os **Marcos de Controle 1 e 2**.
- **Fala sugerida:**

> Para assegurar a exequibilidade do projeto ao longo dos seis meses do TCC 2, o Capítulo 5 organiza o trabalho em nove atividades sequenciadas na Tabela 5.1, de `M1` a `M6`.
>
> No primeiro trimestre construtivo, concentramos a engenharia de base e a verificação antes de qualquer experimento amplo. No mês **`M1`**, construímos o catálogo *greybox*, o contrato JSON e o cliente HTTP na atividade **`A1`**, enquanto iniciamos os validadores B1/B2 e o *state-replacement* em **`A2`**. Em **`M2`**, concluímos **`A2`** e iniciamos **`A3`**, implementando as camadas geométrica C1 e de navegação C2, o *dock* minimalista, o *batch runner* e a linha de base de geração direta (`k = 1`).
>
> No mês **`M3`**, finalizamos **`A3`** e executamos integralmente a atividade **`A4`**, que é a verificação com a suíte *ground-truth*. É aqui que posicionamos o nosso **Marco de Controle 1** no fim de `M3`: somente após `A1` a `A3` atingirem **100% de concordância** em `A4` liberamos o início da atividade **`A5`** (confecção dos 15 cenários, piloto de 12 rodadas e congelamento do manifesto).
>
> No segundo trimestre, **`A5`** é concluída no mês **`M4`** após os ajustes do piloto, e realizamos integralmente em **`M4`** a coleta automatizada em lote das 150 rodadas experimentais na atividade **`A6`**, iniciando logo em seguida a análise estatística e qualitativa **`A7`**. Isso fecha o **Marco de Controle 2** no fim de `M4`: com todos os dados brutos e cenas `.tscn` já coletados, reservamos os meses **`M5`** e **`M6`** inteiros para concluir **`A7`**, conduzir a redação e revisão do texto final na atividade **`A8`** (`M5–M6`) e realizar a submissão e defesa pública em **`A9`** no mês **`M6`**.

- **Pontos-chave para não esquecer:**
  - Conferir oralmente a distribuição exata da Tabela 5.1:
    - `A1`: `M1` | `A2`: `M1–M2` | `A3`: `M2–M3` | `A4`: `M3` | `A5`: `M3–M4` | `A6`: `M4` | `A7`: `M4–M5` | `A8`: `M5–M6` | `A9`: `M6`.
  - Enfatizar os dois **Marcos de Controle** como mitigação de risco: Marco 1 (fim de M3: 100% em A4 antes de rodar LLM em massa) e Marco 2 (fim de M4: 150 execuções finalizadas, deixando M5–M6 livres para estatística, redação e defesa).
- **Transição:** Cumprido esse cronograma no TCC 2, consolidamos no próximo slide as contribuições científicas e tecnológicas esperadas e os referenciais principais.

---

### Slide 24 — Contribuições Esperadas e Referências Principais | Tempo: 2,0 min (Acumulado: 38,5 / 40,0 min)

- **Na tela / O que apontar:** Os três cards superiores numerados (`1. Evidência Empírica em 3D`, `2. Protocolo Reproduzível`, `3. Addon Determinístico Godot`) e o bloco inferior com as principais referências bibliográficas.
- **Fala sugerida:**

> Ao término da execução prevista para o TCC 2, esperamos entregar três contribuições bem demarcadas. Em primeiro lugar, **evidência empírica controlada em ambiente 3D multi-salas** sobre o efeito real da dissociação neuro-simbólica entre missão e espaço, confrontada de maneira justa contra a geração direta em ℝ³ pelo mesmo modelo de linguagem. Em segundo lugar, um **protocolo experimental reproduzível**, que combina paridade estrita de orçamento em chamada única (`k = 1`), ablação pareada do laço de retroalimentação (`k ≤ N_max`) e separação transparente entre validade estrutural (`T_val`) e sucesso efetivo aderente ao pedido (`T_sucesso`). Em terceiro lugar, um **addon determinístico minimalista para a Godot 4.x**, demonstrando como garantias construtivas por AABBs e auditoria síncrona de *NavMesh*/A* entregam cenas `.tscn` editáveis sem recorrer à remoção destrutiva de ativos.
>
> Na base deste slide estão reunidos os principais pilares bibliográficos que fundamentaram cada decisão do projeto: da teoria clássica de *level design* e grafos de ação em Dormans e van der Linden, passando pelos algoritmos de colisão por AABBs em Ericson, *NavMesh* e busca A* em Snook e Hart, CSP em Russell e Norvig, e metodologia científica em Wazlawick, até as investigações recentes de PCG com LLMs em 2D e 3D — como Nasir, Sun, Xu e Verbrugge, Tang, Feng e Bandeali.

- **Pontos-chave para não esquecer:**
  - Conectar as 3 contribuições diretamente ao problema inicial (empírica em ℝ³, metodológica/protocolo e artefato aberto/addon Godot `.tscn`).
  - Citar os grupos teóricos (Dormans, van der Linden, Ericson, Snook/Hart, Russell & Norvig, Wazlawick) e os estudos recentes com LLMs (Nasir 2024, Sun 2025, Xu & Verbrugge 2025a/b, Tang 2025, Feng 2026, Bandeali 2026).
- **Transição:** Com isso, concluo a apresentação do meu Projeto de Monografia e abro espaço para as considerações da banca.

---

### Slide 25 — Encerramento e Perguntas | Tempo: 1,5 min (Acumulado: 40,0 / 40,0 min)

- **Na tela / O que apontar:** Slide final limpo com agradecimento, título do trabalho e dados de identificação.
- **Fala sugerida:**

> Gostaria de agradecer muito aos membros da banca examinadora pela leitura atenta e pela disponibilidade em avaliar este projeto, bem como ao meu orientador, professor Wagner, por todo o acompanhamento na estruturação da arquitetura e do protocolo experimental.
>
> Como mensagem final, o princípio central deste trabalho pode ser resumido em uma divisão clara de papéis: **deixar o modelo de linguagem planejar criativamente a progressão em linguagem natural e grafo lógico, enquanto a engine Godot garante determinística e construtivamente a integridade lógica, geométrica e de navegação da fase 3D**. Fico agora inteiramente à disposição da banca para dúvidas, sugestões metodológicas, recomendações de calibração para o piloto e considerações sobre o cronograma do TCC 2. Muito obrigado!

- **Pontos-chave para não esquecer:**
  - Agradecer banca e orientador com postura receptiva a sugestões de melhoria antes da execução no TCC 2.
  - Ter papel e caneta à mão para anotar todas as recomendações da banca (especialmente para a etapa de piloto `A5`).
- **Transição:** *(Encerrar e aguardar a palavra da presidência da banca.)*

---

## Preparação para Arguição da Banca (Perguntas Prováveis e Respostas-Chave)

Use esta seção como cola rápida para responder com segurança e fidelidade técnica durante a arguição:

### 1. Por que usar apenas `M = 1` modelo de LLM congelado em vez de comparar vários modelos (ex.: GPT, Claude, Gemini)?
- **Resposta-chave:** O objetivo central da hipótese `H₁` é **isolar o efeito causal da arquitetura híbrida frente à geração direta**, e não ranquear provedores comerciais de IA. Manter `M = 1` modelo congelado, com temperatura fixa em `[0,1; 0,3]` e catálogo idêntico nos dois grupos, evita multiplicar o desenho fatorial além da capacidade do cronograma semestral (`150` execuções já cobrem `15` cenários × `5` repetições × `2` grupos + `12` de piloto) e elimina variáveis de confusão entre modelos. A comparação entre diferentes famílias e tamanhos de LLMs está explicitamente prevista como **trabalho futuro** na Seção 4.7.

### 2. Por que restringir a topologia a árvores (`|E| = |V| − 1`) e pavimento único (`y = 0`) no TCC 2?
- **Resposta-chave:** Essa restrição garante **viabilidade experimental e isolamento limpo de `H₁`** no prazo de 6 meses. Topologias em árvore asseguram planaridade automática no plano `XZ` por teorema (dispensando o algoritmo de Boyer–Myrvold nesta etapa) e dão a cada sala um predecessor único na ordem BFS da Camada C1, mantendo o CSP com *backtracking* tratável sem abrir ciclos geométricos arbitrários. Ao mesmo tempo, o núcleo preserva integralmente **ramificações**, **alas opcionais** (`G_req`) e **dependências causais em DAG** (`G_dep`), que é onde ocorrem os *softlocks* clássicos. Fechamento de ciclos espaciais e múltiplos pavimentos ficam mapeados para trabalhos futuros.

### 3. Por que comparar com uma linha de base de geração direta (`k = 1`) em vez de reimplementar o sistema de Xu & Verbrugge (2025b)?
- **Resposta-chave:** Por três razões metodológicas documentadas na Seção 4.6:
  1. **Isolamento causal:** usando o mesmo LLM, catálogo e métricas de auditoria, qualquer diferença decorre unicamente da separação neuro-simbólica.
  2. **Incompatibilidade estrutural:** os sistemas 3D existentes pertencem a outros paradigmas (arena única em GLDL+SA em Xu & Verbrugge 2025a; bancos estáticos *offline* com LLM fora da execução em 2025b; cômodos únicos em `~20 min` no *RoomPlanner*; terreno aberto no *UnrealLLM*).
  3. **Viés de reimplementação:** portar arquiteturas inteiras originalmente escritas para Unity/UE5/Blender para a Godot 4.x dentro do TCC 2 introduziria bugs e vieses próprios de código que contaminariam a comparação científica.

### 4. Por que não haverá avaliação com jogadores humanos (*playtesting*) ou métricas estéticas?
- **Resposta-chave:** Porque o TCC 1/TCC 2 foca no **pré-requisito estrutural necessário** à jogabilidade — a **Solvabilidade Estrutural** (validade lógica + ausência de colisões + conectividade física na *NavMesh* via A*). Sem isso garantido, qualquer teste com humanos ou avaliação lúdica fica comprometido por *clipping* e bloqueios. Como forma de complementar as métricas automáticas sem introduzir escores subjetivos autoaplicados, conduziremos **inspeção visual descritiva** estruturada no editor da Godot sobre casos representativos de sucesso e falha dos dois grupos. Avaliação com jogadores humanos e balanceamento lúdico permanecem como trabalhos futuros (Seção 4.7).

### 5. Como evitar que o LLM "trapaceie" gerando sempre mapas mínimos e triviais para passar nas validações?
- **Resposta-chave:** Justamente pela separação estrita entre **`T_val`** (validade estrutural composta: `B1 ∧ B2 ∧ C1 ∧ C2`) e **`T_sucesso`** (`T_val ∧ Aderência estrutural ao pedido`). Para pontuar em `T_sucesso`, o grafo precisa atender à faixa de salas solicitada `[n_min, n_max]`, à presença de alas opcionais e à estrutura de dependências pedida no cenário. Casos que passarem nas checagens técnicas mas ignorarem o pedido ficam expostos explicitamente na diferença **`T_val − T_sucesso`**, sem mascarar o resultado.

### 6. Por que não remover salas conflitantes ou relaxar colisões caso `B_max = 1.000` estoure em C1?
- **Resposta-chave:** Porque remoção pós-hoc ou *soft constraints* quebram o contrato semântico com o usuário e introduzem anomalias silenciosas — como visto em Xu & Verbrugge (2025b), que ainda tiveram `3,47%` de fases irreparáveis e `1,07%` anômalas mesmo removendo objetos na Unity. Na nossa arquitetura, ou o layout atende integralmente às restrições rígidas do grafo aprovado em B e das AABBs disjuntas em C1, ou falha de forma **transparente e auditável** em `STATUS_GEOMETRIC_FAILURE` com `T_geom` contabilizado no denominador `N_exec`.

### 7. Como vocês impedem falsos positivos na *NavMesh* (caminho atravessando parede) e garantem editabilidade na Godot?
- **Resposta-chave:** São duas garantias complementares na Etapa C:
  - **Na Camada C2 (*NavMesh*):** usamos âncoras nominais **não projetadas** (`a_v^geom` em `y = 0`) e restringimos o raio de *snap* horizontal a `δ_nav^xz = 0,25 m`, estritamente menor que a espessura mínima da parede (`t_wall = 0,40 m`), somado à checagem de pertinência às AABBs das salas e tolerância vertical `0,15 m`. Além disso, executamos `bake_navigation_mesh(false)` + `NavigationServer3D.map_force_update()` de modo síncrono para evitar *race conditions*.
  - **Na Cena `.tscn`:** atribuímos `owner = edited_scene_root` apenas ao contêiner da fase e ao nó raiz de cada instância `PackedScene`, preservando integralmente a herança e a hierarquia interna dos *prefabs* para edição manual do designer.

### 8. Se a etapa de implementação ou a coleta na API atrasarem, o cronograma de 6 meses (M1–M6) aguenta?
- **Resposta-chave:** Sim, por conta dos dois **Marcos de Controle** desenhados na Tabela 5.1. O **Marco 1 (fim de M3)** trava a passagem para a API e coleta: todas as ferramentas determinísticas (`A1`–`A3`) precisam atingir **100% na suíte sintética `A4`** antes do piloto (`A5`), evitando desperdiçar tempo de M4 depurando validadores junto com chamadas ao LLM. Já o **Marco 2 (fim de M4)** conclui as 150 rodadas automatizadas via *batch runner* (`A6`), deixando **dois meses inteiros (`M5–M6`)** dedicados exclusivamente à estatística (`A7`), redação final (`A8`) e revisão/defesa (`A9`), absorvendo eventuais reexecuções pontuais se o piloto exigir recalibração.

---

## Checklist Rápido Pré-Defesa

- [ ] Conferir se o arquivo `Defesa_TCC1_Gustavo.pptx` importou corretamente no Google Slides (fontes `Arial`/`Courier New`, tabelas e imagens nítidas) — e ter cópia local em PowerPoint/PDF como plano B.
- [ ] Deixar cronômetro visível com os 6 marcos de ritmo: **`06:00` (Slide 5)** · **`12:00` (Slide 9)** · **`23:00` (Slide 16)** · **`30:00` (Slide 20)** · **`34:00` (Slide 22)** · **`40:00` (Slide 25)**.
- [ ] Lembrar nos Slides 4, 8, 13, 22 e 23: **este é um projeto de TCC 1** — nenhuma métrica de execução real existe ainda; `dungeon_sample_01` no quadro 6 da Fig. 4.3 é ilustrativo.
