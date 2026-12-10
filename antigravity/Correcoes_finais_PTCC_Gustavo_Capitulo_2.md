# Correções finais do PTCC — Capítulo 2: Fundamentação Teórica

Gustavo, o capítulo está bem organizado. Neste momento, não há necessidade de ampliar a fundamentação teórica. Faça apenas os ajustes pontuais abaixo (numeração de páginas da versão de 09/12/2026).

## Página 12 — Seção 2.1.3

- Substitua “As duas estruturas são conceitualmente independentes” por “As duas estruturas podem ser representadas separadamente”.

## Páginas 13–14 — Seção 2.2

- Substitua “reprodutibilidade, assegurada por sementes” por “reprodutibilidade, favorecida pelo controle das sementes e das condições de execução”.
- Reveja as generalizações “com tempo previsível” e “garantem apenas repetibilidade por semente”. Evite atribuir essas propriedades a todos os métodos construtivos ou estocásticos.
- Substitua “fases de jogos constituem conteúdos estritamente funcionais” por “fases de jogos precisam atender a requisitos funcionais, além dos aspectos estéticos”, conforme já solicitado na introdução.

## Página 15 — Seção 2.3

- Corrija “redes de memória de longo curto prazo”. Sugiro utilizar simplesmente “redes LSTM (*Long Short-Term Memory*)”.
- Substitua “incapacidade intrínseca de assegurar invariantes funcionais globais” por “dificuldade de assegurar invariantes funcionais globais”.
- Reveja a afirmação de que a autoatenção pondera “todos os pares de tokens em paralelo”. Nos modelos autorregressivos causais, a atenção respeita a máscara causal.

## Páginas 17–18 — Seção 2.4

- O texto anuncia “seis propriedades críticas”, mas apresenta quatro grupos de propriedades. Substitua por “quatro grupos de propriedades críticas”.
- Substitua “ausência de compartilhamento sólido indevido” por “ausência de sobreposição indevida entre volumes”.
- Substitua “alucinações espaciais decorrentes de três fatores constitutivos” por “inconsistências espaciais que podem estar relacionadas a três fatores”.

## Páginas 18–19 — Seção 2.5

- Reveja a definição de caminho e ciclo, pois a sequência apresentada também admite passeios com repetição de arestas e vértices. Confira as definições na referência utilizada.
- Substitua “relação assimétrica em dígrafos” por “relação não necessariamente simétrica em dígrafos”.
- Corrija “Contrasta-se, assim, a causalidade lógica da circulação física” para “Distingue-se, assim, a causalidade lógica da circulação física”.

## Páginas 21–22 — Seção 2.6

- Substitua “a AABB ajusta-se exatamente ao volume sólido” por “a AABB pode coincidir com o envoltório retangular do módulo”. Faça o mesmo ajuste na legenda da Figura 2.2. A caixa delimitadora não corresponde necessariamente ao volume sólido real de uma sala.
- Substitua “comparações escalares baratas” por “comparações escalares de baixo custo computacional”.

## Páginas 22–25 — Seções 2.7 e 2.8

- Substitua “preservam invariantes formais” por “permitem impor e verificar invariantes formais”.
- Na abertura da seção 2.8, deixe claro que a solvabilidade estrutural integra as três dimensões avaliadas no trabalho, evitando a impressão de que há uma quarta dimensão independente de avaliação.
- Na descrição do A*, evite afirmar que a distância euclidiana é sempre admissível. Essa propriedade depende dos custos utilizados.

## Revisão geral de escrita

- Evite construções rebuscadas ou pouco naturais, como “unidades pré-autoradas”, “paralelepípedo solidário à orientação local do objeto” e “Concerne à integridade física”. Prefira, respectivamente, “módulos previamente modelados”, “paralelepípedo alinhado à orientação do objeto” e “Refere-se à integridade física”.
- Confira a tradução dos termos técnicos e a uniformidade das siglas e dos termos em português e inglês. Evite introduzir sinônimos desnecessários para um mesmo conceito.
- Identifique nas fontes das figuras autorais aquelas elaboradas com auxílio de IA, conforme a orientação anterior.

Não é necessário acrescentar novas seções, referências ou figuras neste momento. Priorize a clareza da escrita, a correção das definições e a revisão final do texto.
