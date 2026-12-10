# Correções finais do PTCC — Capítulo 1: Introdução

**Aluno:** Gustavo Rafael Nunes Durães  
**Referência:** páginas da versão comentada do PTCC.

## 1.1 Contextualização e Motivação

### Página 1
- Substitua “Sob a ótica estrutural” por “Sob a óptica estrutural”.

### Página 2
- Substitua “Importa destacar que” por “Destaca-se que”.
- A afirmação de que “gramáticas de grafos e solucionadores formais garantem coerência lógica” é muito forte. Use algo como: “Gramáticas de grafos e solucionadores formais permitem impor restrições de coerência lógica”. Ajuste a continuidade da frase.

### Página 3
- Substitua “fases de jogos são artefatos estritamente funcionais” por algo como “fases de jogos são artefatos que precisam atender a requisitos funcionais, além dos aspectos estéticos”. Reveja também o início da frase para evitar contradição.
- Substitua “anulando o ganho de produtividade esperado da automação” por “podendo comprometer o ganho de produtividade esperado da automação”.

## 1.2 Problema de Pesquisa

### Página 4
- Antes de apresentar a questão de pesquisa, sugiro acrescentar uma frase que sintetize a lacuna identificada. Por exemplo:

  > Nesse contexto, permanece a necessidade de investigar abordagens capazes de transformar solicitações em linguagem natural em layouts tridimensionais de múltiplas salas, considerando conjuntamente restrições de progressão lógica, organização geométrica, navegabilidade e aderência à intenção do projetista.

## 1.3 Hipótese de Pesquisa e Justificativa

### Páginas 4–5
- A hipótese está correta quanto à sua intenção, mas ficou muito extensa e carregada de detalhes de implementação. Sugiro dividi-la em duas hipóteses, por exemplo:

  - **H1:** A utilização de uma arquitetura híbrida, que separa a geração lógica da construção espacial determinística, aumenta a proporção de layouts 3D estruturalmente válidos e aderentes às solicitações do usuário, quando comparada à geração direta por LLMs sob o mesmo número de chamadas ao modelo.
  - **H2:** A utilização de um mecanismo de retroalimentação iterativa permite reduzir a incidência de falhas sintáticas, topológicas e lógicas nos grafos de progressão gerados pelo LLM.

- Caso mantenha a expressão “nos domínios lógico, geométrico e navegacional”, prefira “quanto à lógica, à geometria e à navegabilidade”.

### Página 6
- Substitua “Eficácia comprovada da separação neuro-simbólica” por “Evidências favoráveis à separação neuro-simbólica”.
- Substitua “Vantagem das restrições rígidas construtivas sobre penalidades flexíveis” por “Potenciais vantagens das restrições rígidas construtivas”.
- Tenha cuidado para não apresentar como demonstrado aquilo que ainda constitui objeto da investigação.

## 1.4 Objetivos

### Página 7
- **Objetivo geral:** ficou muito bom. Pode mantê-lo.
- **Objetivo específico 2:** retire a palavra “isolada”, pois o experimento não separa o efeito do feedback do efeito das chamadas adicionais ao LLM. Retire também a expressão matemática `k = 1 versus k ≤ Nmax`, deixando esse detalhamento para a metodologia.
- **Objetivo específico 3:** mantenha o objetivo, mas deixe claro que será investigada a complexidade global dos cenários, e não a influência isolada de cada característica estrutural.

## 1.5 Delimitação do Escopo

### Página 8
- A linguagem está excessivamente técnica para uma introdução. Deixe para a seção 4.7 os seguintes detalhes: a expressão matemática que caracteriza uma árvore, as notações Gdep e Greq, o algoritmo Boyer–Myrvold e as notações matemáticas relativas à quantidade de modelos e aos parâmetros experimentais. Preserve o recorte e as limitações da pesquisa, mas utilize uma redação mais acessível.
- Substitua “Para assegurar a exequibilidade experimental” por “Para garantir a viabilidade dos experimentos”.
- Substitua “estabelece-se um perfil enxuto de escopo” por “delimita-se o escopo do trabalho”. Ajuste a frase completa.

## 1.6 Uso de Ferramentas de Inteligência Artificial

### Páginas 8–9
- Reduza a declaração para dois parágrafos, seguindo o modelo que encaminhei anteriormente.
- Esclareça se a IA participou apenas da formatação dos algoritmos e das equações ou também de sua concepção.
- Diferencie as verificações já realizadas daquelas que ainda serão executadas durante o TCC 2.
- Nas figuras autorais produzidas com auxílio de IA, identifique essa utilização. Exemplo: “Fonte: Elaborado pelo autor com auxílio de inteligência artificial (2026)”.
- Se mantiver as expressões “No que tange à redação” e “No plano tipográfico”, substitua-as por “Quanto à redação” e “Na formatação do texto”, respectivamente.

## 1.7 Organização do Trabalho

### Página 9
- Seja mais objetivo. Não é necessário listar praticamente todos os conceitos da fundamentação teórica ou todas as subseções da metodologia. Basta informar brevemente a finalidade de cada capítulo.
