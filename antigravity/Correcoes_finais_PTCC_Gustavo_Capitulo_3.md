# Correções finais do PTCC — Capítulo 3: Trabalhos Relacionados

Gustavo, faça os seguintes ajustes pontuais, além da revisão de escrita já encaminhada. Não é necessário acrescentar trabalhos relacionados ou alterar a estrutura do capítulo.

| Página | Trecho ou aspecto | Correção sugerida |
|---|---|---|
| 27 | Classificação em três categorias metodológicas | Introduza com “Para organizar os trabalhos relacionados, foram adotadas três categorias”. |
| 28 | “eliminando impasses lógicos (deadlocks) por construção” | Delimite a garantia às regras e condições do método citado. |
| 30–31 | “coautoria” entre projetista e sistema | Substitua por “colaboração”. |
| 31 | “comprovaram que a utilidade prática de geradores procedurais depende de dois pilares” | Substitua por “identificaram dois aspectos importantes para a utilização de geradores procedurais”. |
| 32 | “a geração assistida por LLMs atinge consistência apenas quando ancorada por verificadores algorítmicos rigorosos” | Substitua por “Nos trabalhos analisados, a validação algorítmica contribui para a consistência do conteúdo gerado”. |
| 35 | “A necessidade dessas restrições externas foi confirmada formalmente” | Se a referência apresenta avaliação experimental, substitua por “A importância dessas restrições foi evidenciada experimentalmente”. |
| 38 | “contraponto direto à instanciação modular livre de colisões proposta neste trabalho” | Substitua por “Esse resultado motiva a adoção de mecanismos de prevenção de colisões na proposta deste trabalho”. |
| 39 | “A cena externa exibida na Figura 3.7 comprova” | Substitua “comprova” por “ilustra”. |
| 40 | “garantias matemáticas indiscutíveis” | Substitua por “garantias formais, nas condições consideradas”. |
| 41 | Tabela 3.1 — linha da proposta do TCC | Identifique a linha como “Proposta deste TCC (características previstas)”. Evite apresentar resultados ainda não avaliados. |
| 42 | “gerados em tempo interativo na Godot Engine” | Substitua por “gerados sob demanda na Godot Engine”, pois o tempo ainda não foi medido. |

## Seção 3.4 — Síntese comparativa

Simplifique os títulos abaixo e evite apresentar diferenças de escopo como deficiências dos trabalhos relacionados.

| Página | Título atual | Sugestão |
|---|---|---|
| 40 | Rigidez sintática clássica versus flexibilidade semântica de LLMs | Representação formal e interpretação de linguagem natural |
| 40 | Restrição bidimensional versus espaço contínuo tridimensional | Geração de ambientes 2D e 3D |
| 40 | Isolamento de recintos versus topologia modular multi-salas | Geração de cômodos individuais e ambientes com múltiplas salas |
| 42 | Inviabilidade de prompts sob demanda versus bancos estáticos | Geração sob demanda e utilização de bancos de dados |
| 42 | Solucionadores estocásticos com reparo destrutivo versus instanciação modular construtiva | Otimização estocástica e construção modular determinística |
| 42 | Dispersão procedural em áreas abertas versus validação de progressão lógica e NavMesh em masmorras | Geração de ambientes externos e internos |

## Página 43 — Encerramento

Sugestão de substituição do último parágrafo:

> A análise dos trabalhos relacionados motivou a proposta de uma arquitetura híbrida que combina a interpretação de solicitações em linguagem natural por LLMs com algoritmos determinísticos de construção e validação de layouts tridimensionais. A abordagem será implementada e avaliada na Godot Engine, buscando investigar sua contribuição para a geração de fases modulares que atendam a restrições lógicas, geométricas e de navegabilidade.
