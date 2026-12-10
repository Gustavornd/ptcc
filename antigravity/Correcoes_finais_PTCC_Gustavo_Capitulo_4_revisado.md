# Correções finais do PTCC — Capítulo 4: Metodologia

Gustavo, você contemplou as principais orientações anteriores: visão geral do método de pesquisa, justificativa da linha de base, controle das tentativas do LLM, verificação dos algoritmos, distinção entre validade e aderência, delimitação da jogabilidade e redução do escopo. Mantenha essas decisões. Nesta etapa, concentre-se na clareza do protocolo e nos pontos que precisará explicar à banca. Não amplie a proposta nem acrescente experimentos.

## 1. Correções indispensáveis

| Página | Trecho ou localização | Correção solicitada |
|---|---|---|
| 45 | “identificar os fatores determinantes das falhas estruturais sob H1” | Substitua por “comparar o desempenho das abordagens quanto às falhas estruturais”. |
| 53, 69–70 | Paridade de chamadas ao LLM | Esclareça que k representa o número de tentativas lógicas, não necessariamente o total de requisições HTTP. As retentativas de transporte devem ser registradas separadamente. |
| 69 | “isolamento causal rigoroso” e “exclusivamente” | Substitua por “comparação controlada das duas arquiteturas, mantendo o modelo, as solicitações e o catálogo modular constantes”. |
| 70 | “isolando sem viés de orçamento o ganho causal” | Substitua por “permitindo comparar as arquiteturas com o mesmo número de tentativas lógicas”. Isso não significa igualdade de tokens, tempo ou custo. |
| 70 | “Estudo ablativo do laço de retroalimentação” | Use “Avaliação do processo iterativo de retroalimentação”. O contraste mede a recuperação de grafos inicialmente inválidos após novas tentativas com feedback, e não o efeito isolado do diagnóstico. |
| 74 | Tabela 4.2 — exemplos de prompts | Exija exatamente 5, 8 e 13 salas nos exemplos respectivos. No nível 2, exija as duas salas opcionais solicitadas; no nível 3, confira as duas junções principais e as duas alas independentes. As faixas de salas servem para classificar a complexidade, não para substituir os requisitos específicos do prompt. |
| 74–76 | Definição de aderência e de sucesso efetivo | Confira os requisitos de cada prompt a partir de critérios definidos antes do experimento, e não apenas a faixa de complexidade ou os metadados produzidos pelo LLM. A conjunção entre validade e aderência deve ocorrer sobre os indicadores de cada execução, não sobre a taxa agregada Tval. |
| 75 | Protocolo estatístico | Simplifique conforme a orientação abaixo. |
| 76 | Denominadores das métricas | Explicite que Nexec exclui erros de transporte. Informe também a proporção de sucessos sobre todas as execuções iniciadas, utilizando os registros já previstos. Nas taxas de C1/C2, diferencie falhas observadas de etapas não alcançadas. |
| 77 | “Ptotal = 15 × 5 = 150 execuções” | Corrija para “Ptotal = 15 cenários; Ntotal = 2 × 15 × 5 = 150 execuções”. |
| 78–79 | “superando simultaneamente” e “Lacuna Superada nos Trabalhos Relacionados” | Use “buscando lidar com” e, se mantiver a tabela, “Lacuna abordada pela proposta”. Não antecipe resultados. |

### Página 75 — análise estatística

Não é necessário manter vários testes estatísticos apenas para dar maior formalidade ao trabalho. As 150 execuções correspondem a 15 cenários, com cinco repetições em cada abordagem. O aluno deve conseguir explicar essa estrutura e o que cada análise demonstra.

Sugestão de redação para simplificar a seção:

> A análise comparará as taxas de validade estrutural e de sucesso efetivo das duas abordagens em cada cenário, considerando as cinco repetições por grupo. Os resultados serão sintetizados para os 15 cenários e para os três níveis de complexidade. Serão apresentadas também as estatísticas descritivas do tempo de execução e do consumo de tokens. A avaliação do processo iterativo de retroalimentação considerará o número e a proporção de grafos inicialmente inválidos que forem recuperados após novas tentativas, bem como o custo adicional desse processo.

Priorize o sucesso efetivo como métrica principal, pois contempla simultaneamente validade e aderência. Mantenha a validade estrutural e as demais métricas como complementares. Caso mantenha testes inferenciais, considere a estrutura de repetições por cenário e justifique suas hipóteses; não trate as 150 execuções como 150 cenários independentes. Se optar pela análise descritiva, retire da hipótese expressões que impliquem significância estatística e atualize a Figura 4.1 e o cronograma. Não é necessário definir novos experimentos.

## 2. Reduzir a densidade das tabelas e dos quadros

| Página | Elemento | Correção solicitada |
|---|---|---|
| 71 | Quadro de variáveis | Mantenha as três categorias: independentes (abordagem/regime e complexidade), dependentes (validade, aderência, custo e tempo) e controladas (modelo, parâmetros, catálogo, navegação e ambiente). Retire as definições repetidas nas tabelas seguintes. |
| 72 | Tabela 4.1 — parâmetros de controle | Mantenha os parâmetros e os valores previstos, necessários à reprodução do experimento. Reduza a última coluna a justificativas essenciais ou elimine-a, preservando no texto as justificativas que não aparecem em outro lugar. |
| 74 | Tabela 4.2 — prompts | Mantenha a tabela. Corrija os alvos conforme o item 1 e deixe os critérios objetivos, fáceis de localizar. |
| 76 | Tabela 4.3 — métricas | Mantenha as métricas necessárias e suas definições operacionais, incluindo denominadores e distinção entre taxas globais e condicionais. Retire descrições de APIs, tolerâncias e procedimentos já explicados nas seções técnicas. Utilize três colunas: métrica/símbolo, forma de cálculo e unidade. |
| 77 | Quadro de escopo | Mantenha a distinção entre o que será desenvolvido e o que ficará para trabalhos futuros. Retire códigos de erro, nomes de funções e formalizações já apresentadas. |
| 79 | Tabela 4.4 — rastreabilidade | Retire a tabela se as justificativas essenciais estiverem preservadas nos parágrafos da seção 4.8. Não há necessidade de repetir todas as referências e decisões técnicas. Simplifique o encerramento. |

Não reduza o tamanho da fonte para acomodar mais conteúdo. É preferível uma tabela curta ou dividida em duas partes a uma página inteira de texto muito pequeno.

## 3. Legibilidade das figuras

Não refaça todas as figuras. Priorize as que serão utilizadas para explicar a proposta à banca.

| Página | Figura | Correção solicitada |
|---|---|---|
| 47 | 4.1 — Método de pesquisa | Deixe somente os nomes das seis etapas e o retorno para calibração. Retire a lista de algoritmos e testes estatísticos dos blocos. |
| 49 | 4.2 — Arquitetura | Destaque as etapas A, B e C, a validação, o retorno ao LLM e os caminhos de sucesso/falha. Retire dos blocos as equações e códigos de erro que já estão explicados no texto. |
| 50 | 4.3 — Transformação das representações | Preserve o exemplo que conecta requisição, grafo, validação e layout. Priorize a visualização das representações em vez de repetir todas as verificações. Identifique o resultado como ilustrativo. |
| 57, 60, 63, 66 | 4.4 a 4.7 — Figuras técnicas | Confira se rótulos, símbolos e anotações são legíveis em A4. Simplifique somente onde necessário, retirando textos e equações repetidos. Na Figura 4.6, corrija a condição de colisão: deve representar a interseção não vazia dos interiores de duas AABBs distintas, não o interior de uma única caixa. |

Confira o PDF em tamanho de impressão A4, sem depender de zoom. Como orientação prática, procure usar textos internos de 10 a 12 pontos, evitando tamanhos inferiores a 9 pontos. Identifique as figuras elaboradas com auxílio de IA, quando aplicável.

## 4. Pequenos ajustes técnicos e de escrita

| Página | Trecho | Correção sugerida |
|---|---|---|
| 45 | arcabouço técnico delineado | estrutura técnica proposta |
| 47, 55 | árvore definida apenas por quantidade de arestas; conectividade fraca | Indique que a árvore é conexa e tem \|E\| = \|V\| − 1; use “conectividade”, pois o grafo é não direcionado. |
| 48, 65 | cozimento síncrono | geração síncrona da malha de navegação (bake) |
| 52 | impedindo que o modelo emita coordenadas numéricas | estabelecendo que campos espaciais não previstos serão rejeitados na validação (confira se B1 os rejeita). |
| 53–54 | delimitadores espúrios; não vacuidade | delimitadores indevidos; conjuntos não vazios |
| 54 | maximizar o poder corretivo | facilitar a correção |
| 56 | descrição determinística acionável | descrição objetiva que oriente a correção |
| 62 | ausência de sobreposição sólida além da tolerância ε | Esclareça a tolerância efetiva quando ambas as caixas são contraídas; evite afirmar que o limite é ε sem demonstrá-lo. |
| 62 | instalações obstruintes | objetos que bloqueiam a passagem |
| 67–68 | 100% de concordância nos testes | Deixe explícito que a meta se refere aos casos da suíte de verificação, e não à prova de ausência de erros para qualquer entrada. |
| 69–70 | variáveis espúrias de implementação | diferenças de implementação que poderiam interferir na comparação |
| 71–73 | tempo de parede; modelo congelado; manifesto congelado | tempo real decorrido; versão fixa do modelo; configuração experimental fixada |
| 73 | conformidade basal; estressar progressivamente | conformidade básica; avaliar sob complexidade crescente |
| 77–78 | funcionalidades podadas; endereça lacunas | funcionalidades excluídas do escopo; aborda lacunas |

## 5. Antes de finalizar: o que você precisa saber explicar à banca

Use as perguntas abaixo para conferir se o texto e a apresentação estão coerentes. Não acrescente uma nova seção ao TCC para respondê-las.

- Qual é a hipótese e o que diferencia a arquitetura híbrida da geração direta? Por que a geração direta foi escolhida como referência?
- Como um mesmo pedido passa pelas etapas A, B e C? Explique com um exemplo simples, incluindo uma falha lógica, uma colisão e um problema de navegabilidade.
- Como será garantida uma comparação adequada? O que significa uma tentativa lógica, e o que a comparação com feedback permite concluir?
- Como os validadores serão verificados? Qual a diferença entre validar um layout, atender ao prompt e demonstrar jogabilidade?
- Por que 15 cenários, cinco repetições por abordagem e três níveis de complexidade? Como as métricas serão calculadas e os resultados comparados?
- O que será implementado no próximo semestre, o que ficará de fora e por que o cronograma é viável?

Confira se as equações e pseudocódigos que permanecerem no texto correspondem ao método que pretende implementar e que consegue explicar. Se houve auxílio de IA em sua elaboração, declare-o adequadamente e verifique o conteúdo. Não é necessário incluir novas formalizações.

**Prioridade para a entrega:** finalize primeiro o item 1, depois reduza as tabelas e confira as figuras 4.1–4.3. Faça os demais ajustes pontuais sem ampliar o escopo. Reserve tempo para preparar a apresentação.
