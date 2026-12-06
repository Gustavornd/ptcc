# Parecer de orientação – Projeto de TCC

**Aluno:** Gustavo Rafael  
**Referência metodológica:** Wazlawick (2014)

---

## 1. Problema de pesquisa

Das cinco questões de pesquisa apresentadas, as quatro primeiras estão mais relacionadas à construção da solução computacional. A quinta é a que melhor representa o problema científico do seu trabalho. Sugiro utilizá-la como base para a reformulação da questão central de pesquisa.

## 2. Objetivo geral

O objetivo geral precisa deixar mais claro o que você pretende investigar, e não apenas o que pretende desenvolver. Por exemplo:

> *Investigar se a utilização de uma arquitetura híbrida, que combina LLMs e algoritmos determinísticos, aumenta a proporção de layouts de fases 3D que satisfazem simultaneamente restrições lógicas, geométricas e de navegabilidade, quando comparada à geração direta por LLMs.*

## 3. Objetivos específicos

Reveja a seção 6.3.3 do livro de Wazlawick. Os objetivos específicos não devem ser confundidos com as etapas do método de pesquisa.

Definir o esquema JSON, implementar os algoritmos de validação e integrar a solução à Godot, por exemplo, são atividades necessárias para atingir os objetivos do trabalho.

Como exemplos de objetivos específicos, você poderia considerar:

- Comparar as taxas de validade lógica, geométrica e de navegabilidade dos layouts produzidos pelas duas abordagens;
- Verificar a contribuição do mecanismo de retroalimentação na redução das falhas de geração;
- Investigar a influência da complexidade estrutural das fases sobre o desempenho das abordagens;
- Comparar a aderência às solicitações do usuário, o tempo de geração e o consumo de tokens.

## 4. Hipótese e justificativa

Você apresenta a hipótese de pesquisa na seção 4.5. Sugiro explicitá-la na introdução, justificando, com base nos trabalhos relacionados, por que acredita que a arquitetura híbrida poderá apresentar resultados melhores.

Observe a diferença entre justificar a relevância do tema e justificar a hipótese de pesquisa (seção 6.6 de Wazlawick).

## 5. Metodologia

Você detalhou muito bem o funcionamento da arquitetura proposta. Entretanto, senti falta de uma visão geral das etapas do método de pesquisa.

Sugiro iniciar esse capítulo com um fluxograma que contemple as etapas necessárias para atingir o objetivo geral, tais como:

- Especificação e implementação das abordagens;
- Verificação dos algoritmos implementados;
- Planejamento experimental;
- Realização de um experimento piloto;
- Execução dos experimentos;
- Coleta e análise dos resultados.

Observe que a Figura 10 representa o funcionamento da solução proposta, e não o método de pesquisa como um todo.

## 6. Avaliação experimental

Alguns pontos precisam ser revistos ou esclarecidos:

- Por que comparar a arquitetura proposta apenas com a geração direta por LLMs, considerando que existem outras abordagens híbridas apresentadas nos trabalhos relacionados?
- Como garantir uma comparação adequada, considerando que uma abordagem pode realizar mais chamadas ao LLM do que a outra?
- Como verificar se os algoritmos responsáveis pela validação dos layouts estão funcionando corretamente?
- Um layout válido, mas que não atende às características solicitadas pelo usuário, deve ser considerado um sucesso?
- A validação da progressão lógica e da navegabilidade permite afirmar que a fase é efetivamente jogável?

Sugiro também explicitar as variáveis independentes, dependentes e controladas do experimento e rever a necessidade de utilizar todos os testes estatísticos apresentados.

## 7. Delimitação e viabilidade do trabalho

Minha maior preocupação é com a quantidade e a complexidade dos algoritmos que você pretende implementar no TCC 2.

É importante definir quais funcionalidades são realmente necessárias para investigar a hipótese de pesquisa e quais podem ser deixadas como trabalhos futuros. Precisamos garantir que haja tempo suficiente não apenas para a implementação da solução, mas também para a realização dos experimentos e a análise dos resultados.

## 8. Utilização de recursos visuais

Senti falta de mais informações visuais ao longo do trabalho, principalmente na introdução. O texto apresenta muitos conceitos técnicos e abstratos, e acredito que exemplos visuais ajudariam o leitor a compreender melhor o tema, o problema de pesquisa e a ideia da solução proposta, antes de entrar nos detalhes dos algoritmos.

### 8.1. Introdução

Sugiro incluir, à medida que os assuntos forem apresentados no texto:

- **Contextualização do tema:** imagens de fases de jogos 3D, mostrando a organização das salas, dos corredores e dos caminhos de progressão. Apresente também exemplos de fases geradas proceduralmente, para que o leitor compreenda o que se pretende automatizar.
- **Problema de pesquisa:** uma figura que exemplifique os três tipos de inconsistências abordados no trabalho. Por exemplo: salas sobrepostas (problema geométrico), uma passagem obstruída que impede o acesso ao objetivo (problema de navegabilidade) e uma chave localizada atrás da própria porta que deveria abrir (problema lógico). Se possível, utilize exemplos documentados na literatura ou obtidos em testes preliminares.
- **Ideia da solução:** um diagrama simplificado comparando a geração direta por LLMs com a abordagem híbrida proposta. Mostre, por exemplo, como uma mesma descrição em linguagem natural pode ser transformada em um grafo de progressão e, posteriormente, em um layout 3D por meio de algoritmos determinísticos. Identifique as etapas de validação, sem entrar ainda nos detalhes da implementação.

### 8.2. Fundamentação teórica e trabalhos relacionados

- Ao explicar a representação por grafos, procure utilizar um mesmo exemplo de fase, mostrando seu grafo de progressão, sua planta e sua representação tridimensional. Isso ajudará o leitor a compreender a relação entre a organização lógica e a organização espacial.
- Nos trabalhos relacionados, inclua imagens dos resultados obtidos pelos autores, principalmente nos estudos mais próximos da sua proposta. Explore essas imagens no texto, destacando o que cada abordagem produz e quais limitações são efetivamente identificadas pelos estudos.

### 8.3. Metodologia

Além do fluxograma do método de pesquisa mencionado no item 5, procure utilizar exemplos esquemáticos que mostrem como as diferentes representações se relacionam ao longo da arquitetura. Por exemplo: requisição em linguagem natural → grafo de progressão → validação lógica → posicionamento de salas e corredores → validação geométrica e de navegabilidade → layout 3D.

Você já apresenta figuras técnicas nesse capítulo. Aproveite-as e, sempre que possível, utilize um mesmo exemplo de fase para explicar as diferentes etapas, facilitando a compreensão do fluxo completo.

### 8.4. Cuidados na utilização das figuras

- Faça referência a cada figura no texto e explique o que o leitor deve observar nela.
- Identifique a fonte das imagens retiradas ou adaptadas de outros trabalhos, conforme as normas adotadas pelo curso.
- Diferencie exemplos ilustrativos, resultados de outros autores, resultados preliminares e resultados esperados da sua proposta. Não apresente uma ilustração da solução como se fosse um resultado já obtido.

A ideia não é simplesmente aumentar a quantidade de figuras, mas utilizá-las para complementar a argumentação e facilitar a compreensão do trabalho. Dê prioridade às figuras da introdução, pois é nesse momento que o leitor precisa entender o problema e a motivação da sua pesquisa.

---

## Considerações finais

De maneira geral, gostei da evolução do trabalho. Neste momento, não vejo necessidade de ampliar a fundamentação teórica ou acrescentar novas funcionalidades à arquitetura. Gostaria que você se concentrasse na revisão dos aspectos metodológicos apontados, principalmente na coerência entre problema, hipótese, objetivos e método de pesquisa. Gostaria também que revisasse a apresentação visual do trabalho, dando especial atenção à introdução e à utilização de figuras que ajudem a explicar o problema e a solução proposta.
