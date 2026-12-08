# Plano de Correções e Melhorias — Projeto de TCC (06/12/2026)

**Trabalho:** *Geração de Layouts de Fases 3D Assistida por Modelos de Linguagem de Grande Porte*  
**Discente:** Gustavo Rafael Nunes Durães  
**Orientador:** Prof. Wagner Ferreira de Barros  
**Documento-base de auditoria:** [`Revisao_Metodologia_Wazlawick_e_Referencias_06_12_2026.md`](file:///home/gus/Documentos/ptcc/antigravity/Revisao_Metodologia_Wazlawick_e_Referencias_06_12_2026.md)  
**Diretrizes prévias consideradas:** [`Orientacoes_PTCC_Dez2026.md`](file:///home/gus/Documentos/ptcc/antigravity/Orientacoes_PTCC_Dez2026.md) e WAZLAWICK (2014, 2ª ed.)  
**Diretório-alvo futuro:** [`modelo_latex_TCC/`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC) (**nenhum arquivo foi modificado nesta etapa de planejamento**)  
**Data do plano:** 06/12/2026  
**Status:** 🟡 **Aguardando revisão e aprovação das decisões em aberto (Seção 1) antes da execução**

> [!IMPORTANT]
> **Premissas invioláveis deste plano:**
> 1. **Zero edições em `modelo_latex_TCC/` nesta etapa:** Este documento consolida o plano completo para validação prévia do autor e do orientador antes de qualquer alteração no LaTeX, na bibliografia ou nas figuras.
> 2. **Melhorias cirúrgicas, sem reescrever o TCC:** Preserva-se integralmente a arquitetura do projeto, o núcleo científico já consolidado e a estrutura em 4 capítulos; todas as intervenções são pontuais, rastreáveis linha a linha e organizadas em 3 ondas de prioridade.
> 3. **Recorte temático preservado (grafo lógico sem contradições + instanciação 3D):** Mantém-se estritamente o princípio de que o TCC trata da geração e validação de grafos lógicos sem contradições acoplados à construção espacial 3D, **não** de um sistema voltado a chaves e portas (mantendo-as apenas como exemplo ilustrativo rotulado na Fig. 2c e no relato fiel dos dados de `xu2025constraint`).
> 4. **Verificação direta sobre os fontes atuais e prototipagem isolada (`pdflatex`/`biber`):** Todas as referências de linha, chaves BibTeX, fórmulas e acoplamentos cruzados abaixo foram conferidos diretamente nos 6 arquivos atuais de [`modelo_latex_TCC/`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC) e na imagem [`fig_intro_contextualizacao.png`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/figuras/fig_intro_contextualizacao.png). Além disso, todas as novas/alteradas entradas BibTeX foram testadas em compilação isolada (fora de `modelo_latex_TCC/`) com o `biblatex-abnt` + Biber 2.19 do ambiente, e todas as coordenadas TikZ propostas para as Figuras 4, 14, 16, 18b e 20b foram compiladas e inspecionadas visualmente em PNG — revelando e resolvendo previamente acoplamentos críticos: (i) a caixa `E6` da **Figura 14** ([`metodologia.tex:L45`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L45)) e [`metodologia.tex:L22`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L22), que ainda referem testes exatos / `McNemar` / `Mann--Whitney U`; (ii) a **equivalência algébrica** $T_{\text{nav}} \equiv T_{\text{val}}$ no funil sequencial simétrico; (iii) o comportamento real do `biblatex-abnt` local (que ignora `bookauthor` em `@incollection`, exigindo `@inbook` + inclusão de `inbook` em [`main.tex:L70`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/main.tex#L70) para evitar `P.` maiúsculo); e (iv) o piso estatístico $p_{\min} = 2/2^5 = 0{,}0625 > 0{,}05$ do teste de Wilcoxon pareado bicaudal dentro de cada estrato individual ($P_c = 5$).

---

## Resumo Executivo do Escopo

| Onda | Foco Principal | Itens Cobertos | Arquivos Impactados |
|---|---|---|---|
| **Onda 1 — 🔴 Prioridade Crítica** | Rigor metodológico/estatístico (M1–M4), 8 blocos críticos de sustentação de citações (C1–C8) e erros factuais/normativos em `referencias.bib` (B1–B3) | 4 🔴 metodológicos + 8 blocos 🔴 de citações (10 obras) + 3 🔴 em `.bib` | `referencias.bib`, `main.tex`, `introducao.tex`, `fundamentacao.tex`, `trabalhos_relacionados.tex`, `metodologia.tex` |
| **Onda 2 — 🟠 Ajustes Metodológicos e Citações Moderadas** | Taxonomia Wazlawick, justificativa da Godot (e desacoplamento do Objetivo Geral), equidade do Controle/$M=1$, elementos ausentes de PTCC, 15 blocos moderados de citação (CM1–CM15), metadados `.bib` + novas referências (B4–B7) e reparos internos (Alg. 3 $\sqrt{2}$, Fig. 6, OE4) | 6 🟠 metodológicos + 15 blocos 🟠 de citações (21 obras) + 4 🟠 em `.bib` | Todos os 6 arquivos de `modelo_latex_TCC/` |
| **Onda 3 — 🔵 Polimentos Científicos, Diagramas e Higiene** | Voz impessoal no *Abstract*, regra p. 112d de Wazlawick (2.8.1–2.8.2), correções visuais em 5 diagramas TikZ (Figs. 4, 14, 16, 18b, 20b), edição da Fig. 1 (`fig_intro_contextualizacao.png`), tom de PTCC na Tabela 1, quebra de períodos > 75 palavras, moderação estilística, limpeza de siglas de uso único, ABNT `title`/`subtitle` e substituição do PDF local trocado de Khalifa | 8 🔵 de forma/diagramas + 5 🔵 de `.bib`/acervo | Todos os 6 arquivos de `modelo_latex_TCC/`, `figuras/fig_intro_contextualizacao.png`, `Novas Referencias/Khalifa_et_al_2020_PCGRL.pdf` |

---

## 1. Decisões em Aberto para Validação do Autor / Orientador

Antes de iniciar as edições em [`modelo_latex_TCC/`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC), valide os **8 pontos de decisão** abaixo (cada item apresenta uma **opção recomendada** para aprovação rápida):

| ID | Tema da Decisão | Opção Recomendada | Alternativa | Impacto Principal |
|---|---|---|---|---|
| **D1** | **Confundimento causal no OE2** (retentativa cega *best-of-$N_{\max}$* vs. diagnóstico $\mathcal{E}^{(k)}$) | **D1-A (Recomendada):** Reformular OE2, $H_1$ e Seção 4.6.1 para medir o *ganho conjunto do ciclo iterativo de validação e retroalimentação* ($k=1 \to k \le N_{\max}$), registrar a ausência de retentativa cega em *Ameaças à Validade* e substituir McNemar por taxa condicional de recuperação $T_{\text{rec}}$ com IC de Wilson de 95% + ganho absoluto $\Delta T_{\text{log}}$ + histograma de extinção de erros por iteração. | **D1-B:** Manter a hipótese de isolamento causal dos diagnósticos $\mathcal{E}^{(k)}$ e adicionar no TCC 2 uma mini-ablação pareada de retentativa cega (mesmo $N_{\max}$, sem $\mathcal{E}^{(k)}$) apenas sobre o subconjunto de execuções que falharem em $k=1$ (neste contraste simétrico, McNemar exato ou Wilcoxon pareado volta a ser válido, pois $n_{10} \ge 0$). | `introducao.tex:L123, L202`, `metodologia.tex:L22, L45, L1039, L1199`, `main.tex:L404, L416` |
| **D2** | **Identificação do modelo LLM congelado ($M = 1$)** na Tabela 2 | **D2-A (Recomendada):** Informar já na Tabela 2 o modelo candidato concreto (ex.: `gpt-4o-mini` / `gpt-4.1-mini` / `gemini-2.5-flash` / modelo local via Ollama — **confirmar qual modelo será usado**) + estimativa de custo de API e critério de congelamento de *snapshot* pós-piloto. | **D2-B:** Não fixar nome comercial no PTCC, mas explicitar na Tabela 2 os critérios objetivos de seleção (*JSON mode* nativo, *snapshot* datado imutável, contexto mínimo e teto orçamentário para 150–450 chamadas + piloto). | `metodologia.tex:L1101`, `introducao.tex:L217` |
| **D3** | **Cronograma de Execução do TCC 2** no Projeto de TCC | **D3-A (Recomendada se previsto pelo IFNMG):** Incluir uma tabela compacta de cronograma (16 semanas / 4 meses) mapeada diretamente às 6 etapas da Figura 14 ao final do Capítulo 4. | **D3-B:** Omitir o cronograma caso o regulamento de PTCC do IFNMG – Campus Montes Claros o dispense ou o exija apenas em formulário separado. | `metodologia.tex` (nova subseção compacta ou quadro ao final da Seção 4.1/4.8) |
| **D4** | **Refinamento do Título do TCC** (Wazlawick, Cap. 8.4) e plural "Modelos" ($M=1$) | **D4-A (Conservadora — menor atrito burocrático):** Manter o título já registrado com o orientador (*"Geração de Layouts de Fases 3D Assistida por Modelos de Linguagem de Grande Porte"*), registrando explicitamente na Delimitação e em Ameaças à Validade que o experimento instancia $M=1$ modelo congelado. | **D4-B (Mais fiel a Wazlawick Cap. 8.4 — requer aval do orientador):** Tornar a contribuição explícita no título, p.ex.: *"Arquitetura Híbrida Neuro-Simbólica para Geração e Validação Determinística de Layouts de Fases 3D Assistida por LLM"*. | `main.tex:L254, L261` |
| **D5** | **Termos panorâmicos de uso único no Cap. 2 (`CoT`, `RLHF`, `RAG`, `VAE` e demais 11 siglas de uso único)** | **D5-A (Recomendada — cirúrgica):** Manter menções panorâmicas por extenso sem criar sigla na Lista de Abreviaturas (reduzindo a lista de 49 para 34 siglas); em [`fundamentacao.tex:L80`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L80), restringir a frase ao que `brown2020language` e `Gallotta_2024` efetivamente sustentam (pré-treinamento em larga escala, *in-context learning zero/few-shot* e geração aumentada por recuperação, retirando *instruction tuning*, `RLHF` e `CoT` que não retornam no Cap. 4). | **D5-B:** Manter *instruction tuning*, *aprendizado por reforço com feedback humano* e *cadeia de pensamento* por extenso em [`fundamentacao.tex:L80`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L80) (sem criar siglas de uso único na Lista) e acrescentar suas referências canônicas verificadas (`wei2022chain`, `ouyang2022training`) em `referencias.bib`. | `main.tex:L442-L492`, `fundamentacao.tex:L48-L49, L67, L80, L317`, `trabalhos_relacionados.tex:L58`, `metodologia.tex:L1005`, `referencias.bib` |
| **D6** | **Edição da imagem `fig_intro_contextualizacao.png` (Figura 1)** | **D6-A (Recomendada):** Editar a faixa superior da imagem para trocar `(Hammer/L4D2)` $\to$ `(Left 4 Dead 2)` e `(sem chaves)` $\to$ `(sem regras lógicas)`, removendo `chaves` de [`introducao.tex:L15`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L15) (alinhado ao recorte do projeto). | **D6-B:** Manter a imagem original inalterada e corrigir apenas o texto em [`introducao.tex:L15`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L15) (menos recomendado: preserva `(sem chaves)` e `(Hammer/L4D2)` visíveis na figura). | `figuras/fig_intro_contextualizacao.png`, `introducao.tex:L15` |
| **D7** | **Amplitude do polimento estilístico na Onda 3** (frases longas, advérbios, negritos e 18 subseções de parágrafo único) | **D7-A (Recomendada — equilíbrio):** Aplicar todos os reparos objetivos (Abstract, 2.8.1–2.8.2, 5 diagramas TikZ, Fig. 1, Tabela 1, `referencias.bib`) + quebrar os períodos > 75 palavras mais críticos (~15 piores, a começar pelos de ~209, ~126, ~125 e ~120 palavras) + moderar declarações absolutas (`comprovaram`, `comprovando`, `comprova`, `indiscutíveis`, `jamais`) e excesso de advérbios/negrito corrido, mantendo intacta a numeração das subseções do Cap. 2 para não alterar referências cruzadas nem alongar o trabalho. | **D7-B (Máxima conformidade Cap. 8.12):** Além de D7-A, consolidar microsubseções contíguas de parágrafo único em [`fundamentacao.tex`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex) (ex.: fundir 2.8.1–2.8.4 ou desdobrar em 2 parágrafos) e quebrar todas as 34 frases > 75 palavras. | Todos os `.tex` (principalmente `fundamentacao.tex` e `metodologia.tex`) |
| **D8** | **Chaves BibTeX divergentes** (`sun2024roomplanner`, `walton2020evaluating`, `her2025zeroshot3dmapgeneration`) | **D8-A (Recomendada — risco zero de regressão):** Manter as 3 chaves internas como estão (não aparecem no PDF; apenas os metadados corretos `2025`, `2022` e `Lim` são impressos). | **D8-B:** Renomear para `sun2025roomplanner`, `walton2022evaluating` e `lim2025zeroshot3dmapgeneration` em `.bib` e em todas as 42 ocorrências nos `.tex` (25 + 8 + 9). | `referencias.bib` + 4 `.tex` (se D8-B) |

---

## 2. Especificações Técnicas das 4 Correções Metodológicas Críticas (Onda 1)

Para assegurar coerência matemática absoluta entre **Resumo/Abstract**, **Introdução ($H_1$, OE1–OE4)**, **Figura 14 (E6)**, **Quadro de Variáveis**, **Tabela 3**, **Tabela 4** e **Seção 4.6.6**, fixam-se previamente as quatro especificações operacionais abaixo:

### Spec M1 — Confundimento no OE2 e Substituição do Teste de McNemar Degenerado
- **Problema:** Com $\text{temperature} \in [0{,}1;\, 0{,}3]$, repetir até $N_{\max}=5$ chamadas **sem diagnóstico** (*best-of-$N_{\max}$*) já aumenta a chance acumulada de sucesso ($1 - (1 - p)^5$). Ademais, como $n_{10} \equiv 0$ por construção do protocolo (sucessos em $k=1$ não voltam ao laço), o teste de McNemar rejeita $H_0$ trivialmente assim que $n_{01} \ge 6$, medindo apenas se ocorreram $\ge 6$ recuperações absolutas, sem quantificar a eficácia proporcional.
- **Especificação adotada (sob D1-A):**
  1. **Escopo honesto em $H_1$, OE2 e Seção 4.6.1:** declarar que o contraste `Experimental (k = 1)` vs. `Experimental (k <= N_max)` quantifica o **ganho operacional conjunto do ciclo iterativo de validação e retroalimentação estruturada** na Etapa B (e registrar em *Ameaças à Validade* que o isolamento estrito entre o conteúdo de $\mathcal{E}^{(k)}$ e o efeito de retentativa cega *best-of-$N_{\max}$* permanece fora do orçamento principal — ou, sob **D1-B**, será aferido em mini-ablação pareada dedicada sobre as falhas em $k=1$, onde McNemar exato ou Wilcoxon pareado é válido por admitir $n_{10} \ge 0$).
  2. **Substituição estatística de McNemar:** substituir o teste de McNemar pela **taxa condicional de recuperação de falhas na Etapa B ($B1 \land B2$) a partir de $k=1$**:
     $$T_{\text{rec}} = \frac{n_{01}}{n_{00} + n_{01}} \quad \text{(definida quando } n_{00} + n_{01} > 0\text{; caso } n_{00} + n_{01} = 0\text{, registra-se N/A)},$$
     em que $n_{01}$ é o número de execuções reprovadas na Etapa B (B1 ou B2) em $k=1$ que obtêm aprovação em B1 $\land$ B2 até $k \le N_{\max}$ e $n_{00} + n_{01}$ é o total de falhas sintáticas/lógicas em $k=1$. Reporta-se $T_{\text{rec}}$ acompanhada de **intervalo de confiança de Wilson de 95%** \cite{wilson1927probable} (ressalvando caráter descritivo/condicional sob agrupamento por cenário), do **ganho absoluto incondicional** $\Delta T_{\text{log}} = T_{\text{log}}^{(\text{final})} - T_{\text{log}}^{(1)} = n_{01}/N_{\text{exec}}$ (bem como o reflexo líquido em $T_{\text{val}}$ e $T_{\text{sucesso}}$), da mediana/IQR de iterações até convergência e da **matriz/histograma de extinção por código de erro** entre $k$ e $k+1$ (comprovando se o erro reportado em $\mathcal{E}^{(k)}$ desaparece especificamente em $k+1$).

### Spec M2 — Eliminação da Pseudorreplicação, Declaração de $\alpha$, Controle de Multiplicidade e Análise por Estrato (OE3)
- **Problema:** As 75 execuções por grupo derivam de $R = 5$ repetições correlacionadas sobre apenas $P_{\text{total}} = 15$ cenários compartilhados entre Controle e Experimental. Aplicar Fisher e Mann–Whitney U sobre $n = 75$ viola independência (pseudorreplicação), descarta o pareamento por cenário e realiza dezenas de testes sem declarar $\alpha$ nem controle de taxa de erro familiar (FWER). Adicionalmente, dentro de cada estrato individual há apenas $P_c = 5$ cenários, impondo piso exato $p_{\min} = 2/2^5 = 0{,}0625 > 0{,}05$ para Wilcoxon pareado bicaudal.
- **Especificação adotada (Seção 4.6.6, `metodologia.tex:L22`, Fig. 14 E6, Resumo/Abstract):**
  1. **Nível de significância e hierarquia confirmatória:** fixar explicitamente $\alpha = 0{,}05$ (bicaudal). Designar como **testes confirmatórios primários** de $H_1$ exclusivamente os **dois contrastes globais em orçamento igual ($k = 1$)**: Controle ($k=1$) versus Experimental ($k=1$) para **$T_{\text{val}}^{(1)}$** e **$T_{\text{sucesso}}^{(1)}$**, ajustados pelo procedimento sequencial de **Holm–Bonferroni** \cite{holm1979simple} ($\alpha_1 = 0{,}025$, $\alpha_2 = 0{,}05$). Todos os demais contrastes (camadas isoladas $T_{\text{sint}}, T_{\text{log}}, T_{\text{geom}}, T_{\text{ader}}$, pós-laço $k \le N_{\max}$, latências, *tokens* e desdobramentos por estrato Níveis 1–3) são formalmente classificados como **análises secundárias exploratórias**.
  2. **Teste primário livre de pseudorreplicação (unidade = cenário $i \in \{1,\dots,15\}$):** agregar as $R=5$ repetições em cada cenário-base $i$ obtendo a proporção empírica $\hat{p}_{i,\text{Ctrl}}$ e $\hat{p}_{i,\text{Exp}}$ (ou mediana por cenário $\tilde{y}_{i,\text{Ctrl}}, \tilde{y}_{i,\text{Exp}}$ para latências e *tokens*), aplicando o **teste exato de postos sinalizados de Wilcoxon pareado** \cite{barbetta2008estatistica} sobre os 15 pares $(\hat{p}_{i,\text{Ctrl}}, \hat{p}_{i,\text{Exp}})$ (com $P_{\text{total}}=15$, o menor valor-$p$ bicaudal exato é $2/2^{15} \approx 6{,}1 \times 10^{-5} \ll 0{,}025$, oferecendo poder adequado ao ajuste de Holm–Bonferroni) — eliminando pseudorreplicação e preservando o bloqueio natural por *prompt* (substituindo Mann–Whitney U não pareado em latência e *tokens*).
  3. **Estratificação por complexidade (OE3) e análises complementares:** explicitar que, em cada estrato isolado ($P_c = 5$ cenários), o teste de Wilcoxon bicaudal possui piso exato $p_{\min} = 2/2^5 = 0{,}0625 > 0{,}05$; portanto, os desdobramentos por estrato são reportados descritivamente (taxas, diferenças pareadas $\Delta_i = \hat{p}_{i,\text{Exp}} - \hat{p}_{i,\text{Ctrl}}$ e ICs *bootstrap* reamostrados por cenário) e, para inferência condicional exploratória sobre os 5 cenários fixos do estrato ($n=25$/grupo), via **teste de Cochran–Mantel–Haenszel (CMH)** estratificado por cenário $i$. Para avaliar o gradiente ordinal de complexidade do **OE3** (Nível 1 $\to$ 2 $\to$ 3 sobre os 15 cenários independentes), prevê-se correlação de postos de **Spearman** (ou teste de Kruskal–Wallis / Jonckheere–Terpstra) entre o estrato ordinal $c \in \{1,2,3\}$ e o desempenho por cenário $\hat{p}_i$ (e a vantagem pareada $\Delta_i$). Mantém-se o **teste exato de Fisher** apenas como referência exploratória de tabela $2\times 2$ agregada, e ressalva-se que os ICs de Wilson de 95% \cite{wilson1927probable} sobre $n=75$ pressupõem permutabilidade entre repetições (complementados por IC *bootstrap* por *cluster*/cenário para $T_{\text{val}}$ e $T_{\text{sucesso}}$).

### Spec M3 — Formalização Operacional Determinística de `Aderência estrutural` ($T_{\text{sucesso}}$)
- **Problema:** Diferentemente de B1, B2, C1 e C2, `Aderência estrutural` está definida apenas verbalmente, sem regra algorítmica para contar "alas opcionais independentes", "dependências paralelas vs. encadeadas" ou "duas junções principais" (Tabela 3).
- **Especificação adotada (Seção 4.6.6, Quadro de Variáveis e Tabela 3):** cada cenário $p \in \{1, \dots, 15\}$ do manifesto congelado associa uma tupla formal auditável automaticamente sobre qualquer grafo sintaticamente válido em B1, $\mathcal{A}_p = ([n_{\min}^{(p)}, n_{\max}^{(p)}],\, [w_{\min}^{(p)}, w_{\max}^{(p)}],\, v_{\text{opt},\min}^{(p)},\, [c_{\min}^{(p)}, c_{\max}^{(p)}],\, [h_{\min}^{(p)}, h_{\max}^{(p)}],\, j_{\min}^{(p)})$, sendo $\text{Aderência}(G, p) = P_1 \land P_2 \land P_3 \land P_4$:
  - **($P_1$) Contagem de salas:** $n_{\min}^{(p)} \le |V| \le n_{\max}^{(p)}$;
  - **($P_2$) Alas opcionais independentes:** seja $V_{\text{opt}} = \{v \in V : \text{is\_optional}(v)\}$ e $W_{\text{opt}}(G) = \text{cc}(G[V_{\text{opt}}])$ o número de componentes conexas do subgrafo induzido pelas salas opcionais; exige-se $w_{\min}^{(p)} \le W_{\text{opt}}(G) \le w_{\max}^{(p)}$ e $|V_{\text{opt}}| \ge v_{\text{opt},\min}^{(p)}$ (Nível 1: $W_{\text{opt}} \in [0, 0],\, v_{\text{opt},\min}=0$; Nível 2: $W_{\text{opt}} \ge 1$ com $v_{\text{opt},\min}$ compatível com o *prompt*, ex. $v_{\text{opt},\min}=2$ no exemplo da Tabela 3; Nível 3: $W_{\text{opt}} \ge 2$);
  - **($P_3$) Cardinalidade e estrutura causal em $G_{\text{dep}}$:** exige-se $c_{\min}^{(p)} \le |\mathcal{C}_{\text{active}}| \le c_{\max}^{(p)}$. Para a altura causal $h(G_{\text{dep}})$ (número de vértices no caminho orientado mais longo em $G_{\text{dep}}$): se $|\mathcal{C}_{\text{active}}| = 0$, define-se $h(G_{\text{dep}}) = 0$; se $|\mathcal{C}_{\text{active}}| > 0$, exige-se âncora $v_{\text{start}}$ única (ausência de `ERR_INVALID_ANCHORS`, necessária para construir $\text{Reach}(G_{\text{base}}, v_{\text{start}})$ sobre grafos avaliados apenas em B1) e aciclicidade de $G_{\text{dep}}$ (caso contrário, $P_3 = \text{falso}$), verificando então $h_{\min}^{(p)} \le h(G_{\text{dep}}) \le h_{\max}^{(p)}$. Em particular:
    - $h = 0$: sem dependências ativas (Nível 1 com 0 dependências);
    - $h = 1$: dependências estritamente paralelas sem precedência mútua ($E_{\text{dep}} = \emptyset$, ex. Nível 1 com 1 dependência e Nível 2 com *"2 dependências paralelas"*, $[c_{\min}, c_{\max}]=[2,2],\, [h_{\min}, h_{\max}]=[1,1]$);
    - $2 \le h \le |\mathcal{C}_{\text{active}}| - 1$ (ex. $h = 2$ para $|\mathcal{C}_{\text{active}}| = 3$ no exemplo do Nível 3 *"3 condições encadeadas e paralelas"*): garante matematicamente **tanto** ao menos um encadeamento causal ($h \ge 2 \implies E_{\text{dep}} \neq \emptyset$) **quanto** ao menos duas condições paralelas/incomparáveis (pois $h < |\mathcal{C}_{\text{active}}|$ implica largura de anticadeia $\ge 2$ pelo teorema de Mirsky);
    - $h = |\mathcal{C}_{\text{active}}| \ge 2$: encadeamento estritamente sequencial (ordem total).
  - **($P_4$) Bifurcações/junções estruturais:** $|\{v \in V : d(v) \ge 3\}| \ge j_{\min}^{(p)}$ (Nível 1: $j_{\min} = 0$; Nível 2: $j_{\min} = 1$; Nível 3: $j_{\min} = 2$ — critério puramente topológico independente de flutuações de rótulo `role`).

### Spec M4 — Simetria Operacional de Apuração entre Grupo Controle e Grupo Experimental
- **Problema:** No Experimental (`metodologia.tex:L480`, Fig. 15), o funil é estritamente encadeado ($\text{B1} \to \text{B2} \to \text{C1} \to \text{C2}$), ao passo que no Controle (`L1030`) C1 e C2 são auditados mesmo após falha em B2 (ou C1), criando denominadores/conjuntos assimétricos para $T_{\text{geom}}$ e $T_{\text{nav}}$; adicionalmente, $T_{\text{ader}}$ (`L1181`) mistura aderência com validade lógica B2, e $T_{\text{sint}}$ não separa erros de grafo dos erros de poses/$\theta_i$ no Controle.
- **Especificação adotada (`metodologia.tex:L480, L1030, L1070-L1071, L1177-L1184, L1195`):**
  1. **Funil cumulativo primário 100% simétrico nos dois grupos (denominador $N_{\text{exec}}$):**
     - $T_{\text{sint}} = P(\text{B1})$ — com desagregação diagnóstica no Controle em falhas do núcleo do grafo (`ERR_B1_GRAPH`) versus falhas de poses/$\theta_i$/corredores (`ERR_B1_SPATIAL_POSE`);
     - $T_{\text{log}} = P(\text{B1} \land \text{B2})$;
     - $T_{\text{geom}} = P(\text{B1} \land \text{B2} \land \text{C1})$ (com taxa condicional descritiva $T_{\text{geom}}^{\text{cond}} = P(\text{C1} \mid \text{B1}\land\text{B2})$);
     - $T_{\text{val}} = P(\text{B1} \land \text{B2} \land \text{C1} \land \text{C2})$ *(explicitando no Quadro de Variáveis `L1070`, Tabela 4 `L1184` e `L1195` que, no funil sequencial simétrico, a aprovação incondicional até C2 coincide algebricamente com a taxa composta $T_{\text{nav}} \equiv T_{\text{val}}$ — eliminando duplicidade na lista de métricas incondicionais —, enquanto o desempenho isolado de C2 sobre cenas já construídas é aferido pela taxa condicional $T_{\text{nav}}^{\text{cond}} = P(\text{C2} \mid \text{B1}\land\text{B2}\land\text{C1})$)*.
  2. **Diagnósticos auxiliares desacoplados no Grupo Controle (sem distorcer o contraste OE1):** manter a auditoria independente de C1 e C2 sobre todas as saídas B1-válidas do Controle (mesmo reprovadas em B2) como **métricas diagnósticas auxiliares explicitamente distintas**: $T_{\text{geom}}^{\text{diag}} = P(\text{B1} \land \text{C1})$ e $T_{\text{nav}}^{\text{diag}} = P(\text{B1} \land \text{âncoras} \land \text{C2})$, revelando falhas geométricas e de *NavMesh* do Controle mesmo quando a lógica B2 falha, sem contaminar a comparação simétrica camada a camada.
  3. **Desacoplamento limpo de $T_{\text{ader}}$:** definir $T_{\text{ader}} = P(\text{B1} \land \text{Aderência})$ sobre $N_{\text{exec}}$ (e $T_{\text{ader}}^{\text{cond}} = P(\text{Aderência} \mid \text{B1})$), avaliando os 4 predicados $P_1\text{--}P_4$ sobre qualquer grafo legível em B1 — separando de fato aderência de validade lógica B2, já que a conjunção plena é medida por $T_{\text{sucesso}} = P(\text{B1} \land \text{B2} \land \text{C1} \land \text{C2} \land \text{Aderência})$.

---

## 3. Plano Detalhado de Alterações por Arquivo

### 3.1 [`modelo_latex_TCC/referencias.bib`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib)

#### Onda 1 — 🔴 Correções Prioritárias de Metadados e ABNT
1. **[B1 🔴] Corrigir título errado em `smith2011answer` ([`L368`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib#L368)):**
   - **Atual:** `title = {Answer Set Programming for Procedural Content Generation: A Survey},`
   - **Novo:** `title = {Answer Set Programming for Procedural Content Generation: A Design Space Approach},`
2. **[B2 🔴] Atualizar `feng2026repurposing3dgenerativemodel` ([`L109-L118`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib#L109-L118)) para publicação no CVPR 2026 com os 7 autores (incluindo `Chunchao Guo`), local/editora (`Denver, CO, USA` / `IEEE/CVF`, evitando `[S.l.: s.n.]` no `biblatex-abnt`) e páginas oficiais `3231--3243`:**
   ```bibtex
   @inproceedings{feng2026repurposing3dgenerativemodel,
   	title={Repurposing 3{D} Generative Model for Autoregressive Layout Generation},
   	author={Feng, Haoran and Niu, Yifan and Huang, Zehuan and Sun, Yang-Tian and Guo, Chunchao and Peng, Yuxin and Sheng, Lu},
   	booktitle={Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)},
   	publisher={IEEE/CVF},
   	address={Denver, CO, USA},
   	pages={3231--3243},
   	year={2026},
   	url={https://openaccess.thecvf.com/content/CVPR2026/html/Feng_Repurposing_3D_Generative_Model_for_Autoregressive_Layout_Generation_CVPR_2026_paper.html},
   	urldate={2026-12-06}
   }
   ```
3. **[B3 🔴] Regularizar `url` e `urldate` nas 12 entradas com URL (ABNT NBR 6023:2018):**
   - **Remover `url` redundante** nas entradas que possuem `doi` oficial: `tang2025unrealllm` ([`L49`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib#L49)), `xu2025databasedrivenframework3dlevel` ([`L106`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib#L106)) e `maleki2024procedural` ([`L267`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib#L267), após inclusão do DOI oficial em B6).
   - **Adicionar `urldate = {2026-12-06}`** nas 9 entradas restantes com `url`: `sun2024roomplanner` (`L61`), `chen2025narrative` (`L90`), `feng2026repurposing3dgenerativemodel` (`L116`, já acima), `hu2024scenecraft` (`L132`), `her2025zeroshot3dmapgeneration` (`L142`), `yang2026codeasroomgenerating3drooms` (`L153`), `nasir2024word2worldgeneratingstoriesworlds` (`L164`), `vaswani2017attention` (`L409`) e `brown2020language` (`L421`).

#### Onda 2 — 🟠 Metadados Complementares e Novas Referências Essenciais
4. **[B4 🟠] Corrigir hibridismo *Early Access* em `Gallotta_2024` ([`L168-L178`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib#L168-L178)):**
   - Verificação externa confirmou que o DOI `10.1109/TG.2024.3461510` é indexado como *Early Access* (paginação `1--18`, sem atribuição confirmada de fascículo físico `v. 16, n. 4`). Remover `volume={16}` e `number={4}` e adicionar `note={Early Access}` (ou atualizar com volume/fascículo/páginas definitivas se o autor conferir no IEEE Xplore no momento da execução).
5. **[B5 🟠] Padronizar `pcgbook` e `shaker2016constructive` ([`L234-L253`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib#L234-L253)) conforme a edição Springer verificada em `pcg_book.pdf` (pp. 1, 4–6):**
   - Remover o subtítulo do rascunho web (`: A Textbook and an Overview of Current Research`) em ambos os registros, mantendo o título oficial `Procedural Content Generation in Games`;
   - Alterar o tipo de `shaker2016constructive` de `@incollection` para **`@inbook`** e trocar `editor={Shaker, Noor and Togelius, Julian and Nelson, Mark J.}` por **`bookauthor={Shaker, Noor and Togelius, Julian and Nelson, Mark J.}`** (testado em compilação real com o `biblatex-abnt` local: `@incollection` ignora silenciosamente `bookauthor` e omite os autores do livro após `In:`, enquanto `@inbook` + `bookauthor` imprime corretamente `In: SHAKER, N.; TOGELIUS, J.; NELSON, M. J. Procedural Content Generation in Games.`, em 100% de consonância com `pcgbook` — exigindo também incluir `inbook` em [`main.tex:L70`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/main.tex#L70) para manter `p.` minúsculo).
6. **[B6 🟠] Completar DOIs, números e identificadores faltantes:**
   - `maleki2024procedural` ([`L255-L268`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib#L255-L268)): adicionar `number = {1}` e `doi = {10.1609/aiide.v20i1.31877}` (removendo `url` do arXiv);
   - `garcez2023neurosymbolic` ([`L515-L523`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib#L515-L523)): adicionar `number = {11}`;
   - `chen2025narrative` ([`L78-L91`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib#L78-L91)): apontar `url = {https://ceur-ws.org/Vol-4090/}` (mantendo `eprint={2509.04481}` ou indicando o volume CEUR-WS oficial) + `urldate = {2026-12-06}`;
   - `todd2023level` ([`L1-L13`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib#L1-L13)): adicionar `articleno = {70}` (para uniformidade de metadados `.bib` com `xu2025constraint` e `dormans2010`; verificado que o `biblatex-abnt` imprime `p. 1–8` sem conflito).
7. **[B7 🟠] Adicionar 8 novas referências verificadas (e testadas sob `biblatex-abnt` + Biber 2.19) para técnicas, algoritmos, ferramentas e estatística centrais do TCC:**
   ```bibtex
   @book{diestel2017graph,
   	author = {Diestel, Reinhard},
   	title = {Graph Theory},
   	edition = {5},
   	series = {Graduate Texts in Mathematics},
   	volume = {173},
   	publisher = {Springer},
   	address = {Berlin; Heidelberg},
   	year = {2017},
   	isbn = {978-3-662-53621-6},
   	doi = {10.1007/978-3-662-53622-3}
   }

   @article{kahn1962topological,
   	author = {Kahn, Arthur B.},
   	title = {Topological Sorting of Large Networks},
   	journal = {Communications of the ACM},
   	volume = {5},
   	number = {11},
   	pages = {558--562},
   	year = {1962},
   	doi = {10.1145/368996.369025}
   }

   @article{boyer2004cutting,
   	author = {Boyer, John M. and Myrvold, Wendy J.},
   	title = {On the Cutting Edge: Simplified {$O(n)$} Planarity by Edge Addition},
   	journal = {Journal of Graph Algorithms and Applications},
   	volume = {8},
   	number = {3},
   	pages = {241--273},
   	year = {2004},
   	doi = {10.7155/jgaa.00091}
   }

   @book{barbetta2008estatistica,
   	author = {Barbetta, Pedro Alberto and Reis, Marcelo Menezes and Bornia, Antonio Cezar},
   	title = {Estat{\'\i}stica para Cursos de Engenharia e Inform{\'a}tica},
   	edition = {2},
   	address = {S{\~a}o Paulo},
   	publisher = {Atlas},
   	year = {2008}
   }

   @article{wilson1927probable,
   	author = {Wilson, Edwin B.},
   	title = {Probable Inference, the Law of Succession, and Statistical Inference},
   	journal = {Journal of the American Statistical Association},
   	volume = {22},
   	number = {158},
   	pages = {209--212},
   	year = {1927},
   	doi = {10.1080/01621459.1927.10502953}
   }

   @article{holm1979simple,
   	author = {Holm, Sture},
   	title = {A Simple Sequentially Rejective Multiple Test Procedure},
   	journal = {Scandinavian Journal of Statistics},
   	volume = {6},
   	number = {2},
   	pages = {65--70},
   	year = {1979},
   	doi = {10.2307/4615733}
   }

   @online{godot2024docs,
   	author = {{Godot Engine Contributors}},
   	title = {Godot Engine Documentation},
   	subtitle = {3{D} Navigation Overview and {NavigationServer3D}},
   	year = {2024},
   	url = {https://docs.godotengine.org/en/stable/classes/class_navigationserver3d.html},
   	urldate = {2026-12-06}
   }

   @online{mononen2009recast,
   	author = {Mononen, Mikko},
   	title = {Recast Navigation},
   	subtitle = {Navigation-mesh Toolset for Games},
   	year = {2009},
   	url = {https://github.com/recastnavigation/recastnavigation},
   	urldate = {2026-12-06}
   }
   ```
   *(Condicional à **Decisão D5-B**: adicionar também `wei2022chain` — Wei et al., NeurIPS 2022, v. 35, p. 24824–24837 — e `ouyang2022training` — Ouyang et al., NeurIPS 2022, v. 35, p. 27730–27744 — apenas se o autor optar por manter CoT e RLHF/instruction tuning em `fundamentacao.tex:L80`.)*

#### Onda 3 — 🔵 Polimentos ABNT NBR 6023:2018
8. **[B8 🔵] Separar `title` e `subtitle` nas 6 entradas restantes onde o `biblatex-abnt` negrita o subtítulo** (`bandeali2026generative` `L316`, `her2025zeroshot3dmapgeneration` `L136`, `nasir2024word2worldgeneratingstoriesworlds` `L158`, `russell2021artificial` `L486`, `sun2024roomplanner` `L55`, `yang2026codeasroomgenerating3drooms` `L147`; nota: `pcgbook` e `shaker2016constructive` já perdem o subtítulo em B5, e `feng2026...` torna-se `@inproceedings` em B2).
9. **[B8 🔵] Ajustes editoriais pontuais:**
   - `vaswani2017attention` ([`L403-L404`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib#L403-L404)): trocar `booktitle` para `{Advances in Neural Information Processing Systems (NIPS 2017)}` (removendo o `30` duplicado e corrigindo `NeurIPS 2017` $\to$ `NIPS 2017`);
   - `brown2020language` ([`L415-L416`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib#L415-L416)): trocar `booktitle` para `{Advances in Neural Information Processing Systems (NeurIPS 2020)}` (removendo o `33` duplicado);
   - `ericson2004realtime` ([`L480`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib#L480)): atualizar `year = {2005}` (ano de *copyright* Elsevier/Morgan Kaufmann);
   - `araujo2018geracao` ([`L295`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/referencias.bib#L295)): corrigir para `Aranha, Eduardo Henrique da Silva`.
   - *(Condicional à **Decisão D8-B**: renomear chaves `sun2024roomplanner`, `walton2020evaluating` e `her2025zeroshot3dmapgeneration`.)*

---

### 3.2 [`modelo_latex_TCC/main.tex`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/main.tex)

| Onda | ID | Linhas | Alteração Proposta |
|---|---|---|---|
| **Onda 1** | M1, M2, M5 | [`L404`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/main.tex#L404), [`L416`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/main.tex#L416) | Sincronizar **Resumo** e **Abstract** com as revisões metodológicas: (i) substituir `"testes estatísticos exatos"` / `"exact statistical tests"` por `"testes estatísticos não paramétricos pareados por cenário"` / `"scenario-paired non-parametric statistical tests"`; (ii) alinhar a menção ao laço de retroalimentação conforme **D1**; (iii) mencionar que o experimento avalia um modelo congelado ($M=1$) na Godot 4.x; e (iv) quebrar a 3ª frase do Resumo (~76 palavras) em dois períodos claros. |
| **Onda 2** | B5 | [`L70`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/main.tex#L70) | Estender `\DeclareFieldFormat[inproceedings,incollection]{pages}{p.\addnbspace #1}` para `\DeclareFieldFormat[inproceedings,incollection,inbook]{pages}{p.\addnbspace #1}`, garantindo `p. 31–55` em minúscula após a conversão de `shaker2016constructive` para `@inbook` (verificado em compilação real). |
| **Onda 3** | F1 | [`L416`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/main.tex#L416) | Eliminar 1ª pessoa no *Abstract* (Wazlawick, Cap. 8.12, p. 109): trocar **`We hypothesize that`** por **`It is hypothesized that`** (ou **`This study hypothesizes that`**). |
| **Onda 3** | M9 | [`L442-L492`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/main.tex#L442-L492) | Sob **D5-A**, remover da Lista de Abreviaturas e Siglas as **15 siglas de uso único** que serão grafadas por extenso no texto (`ASP`, `CoT`, `CSV`, `FI-2pop`, `GAN`, `MCTS`, `PCA`, `PCGRL`, `PSO`, `RAG`, `RLHF`, `SAT`, `SMT`, `VAE`, `WFC`), enxugando a lista de 49 para 34 siglas efetivamente recorrentes (mantendo ordem alfabética estrita). |
| **Onda 3** | F3 (D4) | [`L254`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/main.tex#L254), [`L261`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/main.tex#L261) | *(Condicional à **Decisão D4-B**)* Atualizar `\titulo{...}` e `pdftitle={...}` caso o orientador aprove o título refinado. |

---

### 3.3 [`modelo_latex_TCC/introducao.tex`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex)

#### Onda 1 — 🔴 Citações Críticas e Núcleo Científico ($H_1$ / OE2)
1. **[C1 🔴] [`L28`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L28):** Remover `wang2026designerlyloop` da afirmação de que LLMs passaram a ser investigados para geração de níveis (mantendo `\cite{Gallotta_2024, maleki2024procedural}`).
2. **[C3 🔴] [`L109`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L109):** Separar `hu2024scenecraft` do rótulo restrito `"arranjo de mobília em cômodos únicos"`: reformular para *"sistemas de síntese de cenas 3D guiadas por LLMs concentram-se na composição estática de cômodos internos ou cenas de domínio aberto para renderização offline \cite{ocal2024sceneteller, hu2024scenecraft, sun2024roomplanner, yang2026codeasroomgenerating3drooms}"*.
3. **[M1, M2 🔴] [`L123`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L123) ($H_1$):** (i) Sob **D1-A**, ajustar o trecho final de *"sendo a incidência residual de falhas lógicas reduzida adicionalmente pelo laço determinístico de retroalimentação ($k \le N_{\max}$)"* para *"com recuperação adicional de falhas lógicas pelo ciclo iterativo de validação e retroalimentação ($k \le N_{\max}$)"*; (ii) quebrar $H_1$ (~113 palavras) em duas frases claras para legibilidade.
4. **[C2 🔴, CM12 🟠] [`L181`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L181):**
   - Separar `todd2023level` de $\mathbb{R}^3$ (ex.: *"sofrem deriva numérica e perda de consistência tanto em grades 2D \cite{todd2023level} quanto no espaço contínuo $\mathbb{R}^3$ \cite{Gallotta_2024, sun2024roomplanner}"*);
   - Reformular `xu2025constraint`: trocar *"uma queda drástica de 82,36\% de precisão em especificações isoladas para apenas \textbf{25,38\%} de correspondência nas restrições espaciais relacionais"* por *"uma queda de 82,36\% de estabilidade estrutural (\textit{Match Rate}) na definição de objetos isolados para \textbf{25,38\%} nas restrições espaciais relacionais no GPT-4o-mini sobre cinco cenários abertos (em contraste com 54,30\%--80,71\% no cenário-base curado, conforme o modelo avaliado)"*.
5. **[C5 🔴, CM3 🟠, CM5 🟠] [`L182`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L182):**
   - Trocar `\textbf{Eficácia comprovada...}` por `\textbf{Evidências favoráveis à separação neuro-simbólica:}` (Wazlawick, p. 108);
   - Separar `chen2025narrative` (delegação da síntese física em 2D) de `nasir2024word2worldgeneratingstoriesworlds` (reparo algorítmico pós-geração e verificação $A^*$);
   - Corrigir a contradição de `tang2025unrealllm`: trocar *"e no posicionamento interno 3D \cite{sun2024roomplanner, tang2025unrealllm}"* por *"na composição de interiores 3D \cite{sun2024roomplanner} e na geração procedural de ambientes externos na Unreal Engine 5 \cite{tang2025unrealllm}"*;
   - Calibrar `her2025zeroshot3dmapgeneration`: trocar *"corrigem violações pontuais em poucas iterações"* por *"elevam a taxa de sucesso já em ciclos curtos de refinamento (avaliados em ciclo único por \textcite{her2025zeroshot3dmapgeneration})"*.
6. **[CM1 🟠] [`L183`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L183):** Corrigir `\textcite[p.~7]{xu2025databasedrivenframework3dlevel}` para **`\textcite[p.~373]{xu2025databasedrivenframework3dlevel}`**.
7. **[M1 🔴] [`L202`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L202) (OE2):** Sob **D1-A**, substituir *"Verificar a contribuição isolada do mecanismo determinístico de retroalimentação ($k = 1$ versus $k \le N_{\max}$)..."* por *"Quantificar a taxa de recuperação de falhas sintáticas, topológicas e lógicas obtida pelo ciclo iterativo de validação e retroalimentação ($k = 1$ versus $k \le N_{\max}$) durante a síntese dos grafos de progressão;"*.

#### Onda 2 — 🟠 Alinhamento de Objetivos, Citações Moderadas e Elementos de Wazlawick
8. **[CM9 🟠] [`L35`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L35):** Ajustar a citação para que `Gallotta_2024` sustente as limitações gerais de LLMs em jogos/geração e `sun2024roomplanner, feng2026repurposing3dgenerativemodel` sustentem especificamente as restrições espaciais contínuas em 3D.
9. **[M6 🟠, M5 🟠] [`L194`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L194) (Objetivo Geral):** Remover `"na \textit{engine} Godot"` do Objetivo Geral (mantendo-o agnóstico de motor, conforme Wazlawick Cap. 6.3.2 e [`Orientacoes_PTCC_Dez2026.md:L16`](file:///home/gus/Documentos/ptcc/antigravity/Orientacoes_PTCC_Dez2026.md#L16)), e ajustar `"por LLMs"` para `"por um LLM"` (ou explicitar o escopo $M=1$ logo abaixo na Delimitação).
10. **[M10 🟠] [`L204`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L204) (OE4):** Enxugar a cláusula procedimental final: encerrar em *"...e o consumo de \textit{tokens} entre as abordagens avaliadas, caracterizando qualitativamente os padrões recorrentes de sucesso e falha estrutural."*
11. **[B7 🟠, M5 🟠] [`L216-L217`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L216-L217):** Citar `\cite{boyer2004cutting}` ao mencionar `Boyer--Myrvold` (`L216`), e explicitar em `L217` que as conclusões empíricas circunscrevem-se ao modelo congelado avaliado ($M = 1$).
12. **[M8 🟠] Inserir *Resultados Esperados* e *Resumo do Método* no Cap. 1 (antes/em [`L222-L226`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L222-L226)):**
    - Inserir 1 parágrafo conciso de **Resultados Esperados** (subseção 1.4.3 ou ao final da Seção 1.4, distinguindo-os dos objetivos segundo Wazlawick Cap. 6.7, p. 68–69: o que muda na prática e na literatura caso $H_1$ seja corroborada ou refutada);
    - Na Seção 1.6 (`L226`), acrescentar 1 parágrafo curto (3–4 linhas) sintetizando o **método experimental** (15 cenários estratificados em 3 níveis, $R=5$ repetições, contraste em orçamento igual $k=1$ e análise pareada por cenário) antes do roteiro dos capítulos (Wazlawick, Cap. 8.6, p. 101).

#### Onda 3 — 🔵 Polimento Científico e Alinhamento da Figura 1
13. **[F8 🔵, CM1 🟠] [`L15`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L15):** Trocar *"importado no editor Hammer do jogo Left 4 Dead 2"* por *"executado no jogo Left 4 Dead 2 (exportado via editor Hammer)"* e trocar *"semântica de missão, chaves ou dependências lógicas"* por *"semântica de missão ou dependências lógicas"* (removendo a palavra `chaves`).
14. **[F4, F5 🔵] [`L28, L37, L126, L181-L183`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/introducao.tex#L37):** Quebrar os períodos > 75 palavras (`L37` ~127 palavras, `L126` ~99 palavras, `L183` ~76 palavras) em sentenças concisas e moderar advérbios enfáticos (`estritamente`, `sistematicamente`, `substancialmente`, `integralmente`).

---

### 3.4 [`modelo_latex_TCC/fundamentacao.tex`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex)

#### Onda 1 — 🔴 Citações Críticas
1. **[C8 🔴] [`L69`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L69):** Remover `maleki2024procedural` de `data scarcity`, mantendo `\cite{summerville2018procedural}` para escassez de dados e associando `maleki2024procedural` à necessidade de validação externa / tendências híbridas.
2. **[C1 🔴] [`L85`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L85):** Enquadrar `wang2026designerlyloop` sem atribuí-lo à literatura de PCG: *"refinamento colaborativo da intenção estrutural do designer em jogos \cite{bandeali2026generative}, em consonância com evidências de alinhamento humano--IA por raciocínio externalizado na área de interação humano-computador \cite{wang2026designerlyloop}"*.
3. **[C5 🔴, CM1 🟠] [`L94`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L94):** Desvincular `tang2025unrealllm` e `xu2025databasedrivenframework3dlevel` de `JSON Schema`: *"o formato JSON consolidou-se na síntese 3D assistida por LLMs pela interoperabilidade nativa com motores de jogos \cite{tang2025unrealllm, xu2025databasedrivenframework3dlevel}, admitindo adicionalmente validação contratual estrita por meio de esquemas formais (\textit{JSON Schema})."*
4. **[C7 🔴] [`L133, L139`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L139):** Em `L133` manter `\cite{cormen2009introduction}` para definição geral/caminhos/DAG/conectividade/alcançabilidade e, especificamente no item **Planaridade** (`L139`), citar **`\cite{diestel2017graph}`** (em vez de deixar sob `cormen2009introduction`).
5. **[C8 🔴] [`L395`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L395):** Restringir `\cite{pcgbook, maleki2024procedural}` à abertura geral de controle de qualidade em PCG (sem atribuir `backtracking` especificamente a `maleki2024procedural`, deixando `backtracking` ancorado em `\cite{tanagra, russell2021artificial}`).

#### Onda 2 — 🟠 Imprecisões Moderadas de Citação e Consistência Conceitual
6. **[CM10 🟠] [`L48`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L48):** Reposicionar citações na lista de meta-heurísticas: algoritmos genéticos \cite{togelius2011search, araujo2018geracao}, têmpera simulada e otimização por enxame de partículas \cite{togelius2011search, maleki2024procedural}, e busca em árvore de Monte Carlo \cite{maleki2024procedural}.
7. **[CM11 🟠] [`L67`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L67):** Ancorar *Autoencoders Variacionais* em `\cite{maleki2024procedural}` (ou citar apenas *Autoencoders* sob `\cite{summerville2018procedural}`).
8. **[CM9 🟠, CM14 🟠] [`L80`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L80):** Sob **D5-A**, reformular para o que `brown2020language` e `Gallotta_2024` sustentam no corpo do texto: *"Após pré-treinamento em larga escala, esses modelos exibem aprendizado em contexto (\textit{zero-shot}/\textit{few-shot}) \cite{brown2020language}, podendo ser combinados a técnicas de recuperação externa de contexto (como geração aumentada por recuperação) em aplicações de jogos \cite{Gallotta_2024}."* (Sob **D5-B**, manter CoT/RLHF citando `wei2022chain` e `ouyang2022training`.)
9. **[CM14 🟠] [`L91`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L91):** Deslocar `regmi2025system` para fora da alegação específica de ambiguidade sintática (manter `\cite{xu2025constraint}` para ambiguidade e citar `regmi2025system` apenas onde trata de representações estruturadas para leitura de cena).
10. **[F5 🔵 / Consistência] [`L105`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L105):** Corrigir *"destacam-se seis propriedades críticas"* para *"destacam-se quatro pares de propriedades críticas"* (ou *"oito propriedades críticas organizadas em quatro eixos"*).
11. **[CM9 🟠] [`L121`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L121):** Ancorar as alucinações gerais em `\cite{Gallotta_2024}` e os três fatores geométricos específicos em 3D em `\cite{sun2024roomplanner, feng2026repurposing3dgenerativemodel}`.
12. **[CM6 🟠, M9 🟠] [`L150, L152, L407`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L150) e Figura 6 ([`L468, L482`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L468)):**
    - Em `L150`, manter `dormans2010` para grafos de progressão/pré-requisitos e atribuir a formalização em DAG/ordenação topológica a `\cite{cormen2009introduction, kahn1962topological}`;
    - Em `L152` e `L407`, atribuir espaço de estados $S$ a `\cite{russell2021artificial}` (não a `dormans2010`) e acrescentar 1 frase curta sinalizando que *softlocks* irreversíveis em $S$ e ciclos espaciais aplicam-se a grafos gerais/unidirecionais, enquanto o recorte em árvores bidirecionais adotado no Cap. 4 reduz a verificação a ponto fixo polinomial;
    - Na **Figura 6** ([`L468`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L468) e [`L482`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L482)): ajustar Caso B para `"Ciclo em $G_{\text{dep}}$ ou impasse lógico."` e Caso C para `"Grafo lógico e progressão válidos."` (alinhando o diagrama ao recorte do Cap. 4).
13. **[CM7 🟠, CM8 🟠, CM14 🟠] [`L307, L323, L412, L431`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L307):**
    - `L307`: separar corretamente: blocos compostos (*chunks*) e particionamento \cite{shaker2016constructive}; módulos pré-fabricados (*prefabs*) de salas \cite{linden2014dungeons}; colisores físicos \cite{ericson2004realtime}; metadados semânticos \cite{regmi2025system}; acoplamento ortogonal entre módulos adjacentes por conectores de passagem \cite{linden2013designing} (sem atribuir *voxels* nem formulação vetorial de *sockets*/normais a `linden2013designing`/`linden2014dungeons`/`shaker2016constructive`);
    - `L323`: citar `linden2013designing` apenas para alinhamento de conectores em grade ortogonal (sem atribuir-lhe normais vetoriais);
    - `L412`: atribuir AABBs e OBBs exclusivamente a `\cite{ericson2004realtime}` e *octrees*/particionamento espacial a `\cite{shaker2016constructive}`;
    - `L431`: atribuir menções à *NavMesh* a `\cite{snook2000simplified, xu2025databasedrivenframework3dlevel}` (sem atribuir *NavMesh* a `linden2014dungeons`).
14. **[CM11 🟠] [`L386`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L386):** Trocar `\cite{tanagra, xu2025constraint}` por `\cite{russell2021artificial, xu2025constraint}` para a taxonomia *hard/soft constraints*.
15. **[CM14 🟠, B7 🟠] [`L417`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L417):** Distinguir o conceito original de *NavMesh* (`\textcite{snook2000simplified}`) dos parâmetros cinemáticos de voxelização e do *funnel algorithm* presentes em implementações modernas como o *Recast/Detour* `\cite{mononen2009recast, godot2024docs}` (sem parênteses externos redundantes em torno de `\cite`).

#### Onda 3 — 🔵 Regra p. 112d de Wazlawick, Correção Visual da Figura 4, Siglas e Estilo
16. **[F2 🔵] [`L407`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L407) e [`L412`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L412):** Inserir sujeito explícito (Wazlawick, Cap. 8.12, p. 112, item *d*):
    - `L407`: **`Refere-se à integridade...`** $\to$ **`A validade lógica e estrutural refere-se à integridade...`**;
    - `L412`: **`Concerne à integridade...`** $\to$ **`A validade geométrica concerne à integridade...`**.
17. **[F7 🔵] Corrigir 2 colisões visuais na Figura 4 ([`L173-L186, L234, L286`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/fundamentacao.tex#L173-L186)) — coordenadas validadas visualmente em renderização PNG isolada:**
    - **Painel (a) (`L174-L178`):** Centralizar verticalmente os 5 vértices em `GT` `(1.15, 3.86)`, `GG` `(4.55, 3.86)`, `GH` `(2.88, 2.84)`, `GS` `(1.15, 1.82)` e `GA` `(4.55, 1.82)` — garantindo folga limpa tanto acima (`provê c_1` livre do título `(a) Grafo de Progressão (G)`) quanto abaixo (`optional` sob `r_alcove` totalmente livre do rodapé `5 nós, 4 arestas (|E|=|V|-1)`).
    - **Painel (c) (`L234, L286`):** Deslocar o escopo isométrico 0,45 cm à esquerda (`shift={(14.45, 3.35)}`) e encurtar o deslocamento da seta de `LA` em `L286` para `++(0.42, 0.28)` — mantendo `r_alcove` confortavelmente dentro da moldura direita (`x < 17.6 < 18.0`) sem aproximar `r_trial` ou `r_hub` da borda esquerda (`x > 12.5 > 12.1`).
18. **[M9 🟠, F4, F5, F6 🔵] Limpeza de siglas únicas e estilo:** Sob **D5-A**, remover a definição de siglas para os 13 termos de uso único no Cap. 2 (`L48`: PSO, MCTS; `L49`: ASP, SMT, WFC; `L67`: PCA, VAE, GAN, PCGRL; `L80`: RLHF, CoT, RAG; `L317`: SAT); quebrar `L67` (~77 palavras) e `L123` (~90 palavras); corrigir maiúsculas indevidas em nomes comuns (*Algoritmos Genéticos*, *Têmpera Simulada*, *Malha de Navegação*) e moderar `severamente`/`estritamente`. *(Sob **D7-B**, consolidar microsubseções contíguas de parágrafo único.)*

---

### 3.5 [`modelo_latex_TCC/trabalhos_relacionados.tex`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/trabalhos_relacionados.tex)

#### Onda 1 — 🔴 Citações Críticas
1. **[C6 🔴] [`L73`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/trabalhos_relacionados.tex#L73):** Reescrever com fidelidade aos dois originais:
   - *Proposta:* *"No debate sobre ferramentas de iniciativa mista, \textcite{lai2020towards} sistematizam três pilares para adoção na indústria --- controle autoral do designer, integração ao processo criativo e encaixe nos fluxos de trabalho existentes ---, enquanto o estudo empírico triplo-cego com usuários conduzido por \textcite{walton2020evaluating} evidencia que a percepção de agência e de colaboração útil condiciona a aceitação prática da coautoria assistida por IA."* (Remove a falsa atribuição de "estudo empírico" a Lai et al., de "desenvolvedores da indústria" exclusivamente a Walton et al., de `comprovaram` e de "garantias formais de navegabilidade".)
2. **[C8 🔴, CM9 🟠, C3/C4 🔴] [`L13`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/trabalhos_relacionados.tex#L13) e [`L106`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/trabalhos_relacionados.tex#L106):** Em `L106`, trocar `\cite{Gallotta_2024, maleki2024procedural}` (ausentes de *spatial grounding* 3D) por `\cite{sun2024roomplanner, feng2026repurposing3dgenerativemodel}` (mantendo `Gallotta_2024` apenas se associado ao desafio geral de *grounding* em jogos); adicionalmente, tanto em `L13` quanto em `L106`, ampliar *"síntese de mobília(s) em cômodos residenciais isolados/internos"* para *"síntese de cenas 3D estáticas (cômodos internos individuais ou ambientes de domínio aberto)"*, mantendo coerência com `C3` (*SceneCraft*) e `C4` (*LaviGen*).
3. **[C3 🔴, C4 🔴] [`L111, L113, L130, L215, L235`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/trabalhos_relacionados.tex#L113):** Corrigir a caracterização do *SceneCraft* (`hu2024scenecraft`) e do *LaviGen* (`feng2026repurposing3dgenerativemodel`) em todas as ocorrências:
   - Em `L111`: ampliar o rótulo do eixo para *"síntese de cenas 3D estáticas (cômodos internos individuais ou ambientes de domínio aberto) para modelagem e renderização"*;
   - Em `L113` e `L215` (Tabela 1): especificar que o *SceneCraft* gera **cenas estáticas de domínio aberto** (incluindo interiores e exteriores) via *scripts* Python no Blender decompostos em subcenas, permanecendo alheio a topologias modulares jogáveis multi-salas, *NavMesh* e progressão lógica;
   - Em `L130`: desfazer a generalização indevida *"todas elas circunscrevem-se a um único cômodo residencial isolado e a processos custosos de renderização offline (~20~min...)"*, distinguindo o escopo de domínio aberto no Blender (*SceneCraft*), a inferência rápida de 24,3~s em difusão 3D nativa para cômodos únicos residenciais/comerciais (*LaviGen*) e a renderização *offline* custosa (~20~min/cômodo no *RoomPlanner*), enfatizando que nenhum deles produz masmorras modulares jogáveis multi-salas com *NavMesh* e progressão lógica em motor de jogos;
   - Em `L235`: aplicar a mesma distinção limpa entre *SceneTeller*/*RoomPlanner*/*LaviGen* e *SceneCraft*, removendo `feng2026repurposing3dgenerativemodel` da afirmação de *"elevados tempos de processamento gráfico offline"*.
4. **[C4 🔴] [`L115`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/trabalhos_relacionados.tex#L115):**
   - Ajustar `(\textit{Semantic: Yes})` / `(\textit{Physical: No})` para os símbolos literais da Fig. 1 de `Haoran_Feng.pdf` em modo matemático válido: **`($\checkmark$~\textit{Semantic})`** e **`($\times$~\textit{Physical})`** (verificado em compilação real sob `abntex2` + `amssymb`; omitir `$...$` causaria erro `! Missing $ inserted`).
5. **[C2 🔴] [`L137, L217, L237`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/trabalhos_relacionados.tex#L137):** Reformular `82,36%` e `25,38%` em `xu2025constraint` para o significado real (*Avg Match Rate* = estabilidade/correspondência estrutural entre repetições no GPT-4o-mini sobre cinco cenários abertos, frente a 54,30%–80,71% no cenário-base curado, não "taxa de erro" ou "baixa aderência" genérica; manter intacto o dado exato de **9,5% / 950 em 10.000** chaves/objetivos inalcançáveis!).
6. **[C1 🔴] [`L187`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/trabalhos_relacionados.tex#L187):** Enquadrar `wang2026designerlyloop` sem atribuí-lo à indústria de jogos nem a ativos 3D: *"Complementarmente, no domínio de interação humano-computador e design criativo assistido por LLMs, \textcite{wang2026designerlyloop} observaram que externalizar o raciocínio do modelo em representações diagramáticas transparentes e curáveis amplia o alinhamento com a intenção humana."*

#### Onda 2 — 🟠 Imprecisões Moderadas de Citação
7. **[CM12 🟠, CM9 🟠] [`L82`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/trabalhos_relacionados.tex#L82):** Calibrar a discussão de `todd2023level` e `Gallotta_2024`: registrar que GPT-2/GPT-3 ajustados sobre grandes bases atingem boa jogabilidade em *Sokoban*, porém **não oferecem garantias formais de solvabilidade** e degradam fortemente sob conjuntos de treino reduzidos (especialmente GPT-2, enquanto GPT-3 tolera melhor dados escassos) ou restrições globais complexas — substituindo `comprovando` por `indicando`.
8. **[CM13 🟠] [`L113`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/trabalhos_relacionados.tex#L113):** Em `ocal2024sceneteller`, trocar *"induz a severas sobreposições volumétricas e penetração em paredes"* por *"registra elevadas taxas de violação de limites perimetrais (Out-Of-Bound de 56,78\% na configuração principal) e risco qualitativo de sobreposição entre caixas delimitadoras"*.
9. **[CM4 🟠] [`L115, L239`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/trabalhos_relacionados.tex#L115):**
   - `L115`: reconhecer que o planejador LLM do *RoomPlanner* fornece seleção semântica, regras simbólicas e estimativa inicial de centros candidatos, posteriormente refinados por DFS e otimização com $R_{\text{coll}}$ e $R_{\text{reach}}$;
   - `L239`: trocar *"após o limite de iterações no RoomPlanner"* por *"após o limite de tempo de 30~s do processo iterativo no RoomPlanner"*.
10. **[CM1 🟠] [`L163`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/trabalhos_relacionados.tex#L163):** Corrigir `\cite[p.~7]{xu2025databasedrivenframework3dlevel}` para **`\cite[p.~373]{xu2025databasedrivenframework3dlevel}`**.
11. **[CM2 🟠] [`L187`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/trabalhos_relacionados.tex#L187):** Trocar *"Em estudos com projetistas de fases, \textcite{bandeali2026generative} identificou..."* por *"Em revisão de escopo e estudo autoetnográfico sobre o fluxo de trabalho de designers de fases iniciantes, \textcite{bandeali2026generative} identificou..."*.

#### Onda 3 — 🔵 Padronização da Tabela 1, Estilo Científico e Siglas
12. **[B8 🔵, F8 🔵] Tabela 1 ([`L212-L220`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/trabalhos_relacionados.tex#L212-L220)):**
    - Substituir nomes manuais + `\cite*{...}` em `L213-L219` por `\textcite{...}` (uniformizando com `L212`);
    - Na última linha (`L220`), alterar `"Garantias construtivas de não sobreposição via AABBs (sem colisões)"` para tom de proposta de PTCC: `"Instanciação construtiva planejada com checagem de AABBs (sem remoção destrutiva)"`.
13. **[M9 🟠, F4, F5 🔵] [`L58, L97, L113, L115, L137, L163, L185, L194, L231, L233, L239, L241`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/trabalhos_relacionados.tex#L231):** Remover a sigla única `FI-2pop` (`L58`, sob D5-A); quebrar os períodos > 75 palavras (especialmente `L241` ~125 palavras, `L137`, `L163`, `L115`); moderar declarações absolutas e advérbios (`comprova` `L185` $\to$ `evidencia`/`ilustra`, `indiscutíveis` `L231`, `sucesso comprovado` `L233`, `drasticamente` `L97`, `sistematicamente` `L115`, `totalmente` `L214`, `substancialmente` `L185`) e corrigir maiúsculas indevidas (*Autômatos Celulares*, *Malhas de Navegação*, *Têmpera Simulada*).

---

### 3.6 [`modelo_latex_TCC/metodologia.tex`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex)

#### Onda 1 — 🔴 Rigor Metodológico/Estatístico (Specs M1–M4) e Citações Críticas
1. **[C8 🔴] [`L13`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L13):** Remover `pcgbook` e `maleki2024procedural` da associação a *tokens* e latência de LLMs (restritos à avaliação quantitativa de geradores procedurais; para o protocolo de classificação, aplicar também o item 9 abaixo da Onda 2 na mesma linha).
2. **[M1, M2 🔴] [`L22`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L22) e [`L45`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L45) (Etapa 6 e Figura 14, caixa `E6`):**
   - Em `L22`: substituir *"inferência estatística exata e não paramétrica"* por *"inferência estatística não paramétrica pareada por cenário"*;
   - Em `L45` (caixa `E6`): atualizar de `Estatística (Wilson, Fisher, McNemar, Mann--Whitney U) e inspeção descritiva` para **`Estatística (Wilcoxon pareado, Holm--Bonferroni, Wilson/$T_{\text{rec}}$) e inspeção descritiva`** (mantendo 100% de sincronia com a Seção 4.6.6 e com o Resumo/Abstract!).
3. **[C7 🔴] [`L358`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L358) e [`L367`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L367):**
   - Em `L358`: substituir `\cite{cormen2009introduction}` no teorema de planaridade ($K_5, K_{3,3}$) por **`\cite{diestel2017graph}`** (mantendo `cormen2009introduction` para BFS);
   - Em `L367`: substituir `\cite{cormen2009introduction}` na ordenação topológica de Kahn por **`\cite{kahn1962topological}`** (mantendo `cormen2009introduction` para BFS $O(|V|+|E|)$ e `dormans2010` para causalidade de progressão, sem sobreatribuir DAG a Dormans).
4. **[C1 🔴] [`L1005`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1005):** Remover `wang2026designerlyloop` da preservação de editabilidade `.tscn` (manter `\cite{lai2020towards, bandeali2026generative}`).
5. **[M4 🔴] [`L480`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L480) e [`L1030`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1030):** Harmonizar o protocolo de apuração segundo a **Spec M4**: deixar explícito em `L1030` que as taxas primárias $T_{\text{geom}}$ e $T_{\text{val}}$ seguem o mesmo funil cumulativo do Experimental ($P(\text{B1}\land\text{B2}\land\text{C1})$ e $P(\text{B1}\land\text{B2}\land\text{C1}\land\text{C2})$), sendo a auditoria C1/C2 sobre saídas Controle reprovadas em B2 registrada como **diagnóstico auxiliar independente** ($T_{\text{geom}}^{\text{diag}}, T_{\text{nav}}^{\text{diag}}$), e que falhas em B1 do Controle são desagregadas em grafo vs. poses/$\theta_i$.
6. **[C3 🔴, C4 🔴] [`L1034`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1034):** Corrigir o agrupamento errôneo de *SceneCraft* e *LaviGen*:
   - Separar *SceneCraft* (`hu2024scenecraft`, cenas estáticas de domínio aberto para renderização *offline* no Blender), *RoomPlanner* (`sun2024roomplanner`, cômodo residencial único em ~20 min *offline*) e *LaviGen* (`feng2026repurposing3dgenerativemodel`, difusão 3D nativa em ~24,3 s para mobiliário em cômodo único, sem grafo de progressão nem montagem modular em motor de jogos) — **e quebrar este período de ~214 palavras em 3 ou 4 frases claras**.
7. **[M1, M2, M3, M4 🔴] [`L1039`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1039), [`L1068-L1074`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1068-L1074) (Quadro de Variáveis), [`L1158`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1158), [`L1177-L1184`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1177-L1184) (Tabela 4) e [`L1195-L1201`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1195-L1201):**
   - Aplicar integralmente as **Specs M1, M2, M3 e M4**:
     - Em `L1039`: reformular o contraste ablativo conforme **D1**;
     - No Quadro de Variáveis (`L1070-L1071`) e na Seção 4.6.6 (`L1158`): (i) alinhar `L1070` à equivalência $T_{\text{nav}} \equiv T_{\text{val}}$ no funil simétrico (sem duplicar $T_{\text{nav}}$ como incondicional separada, preservando $T_{\text{nav}}^{\text{cond}}$ e os diagnósticos auxiliares $T_{\text{geom}}^{\text{diag}}/T_{\text{nav}}^{\text{diag}}$ no Controle); (ii) incluir o bloco formal dos **4 predicados booleanos determinísticos ($P_1\text{--}P_4$)** de `Aderência estrutural` sobre a tupla $\mathcal{A}_p$ (incluindo condição de âncora única para $G_{\text{dep}}$ em grafos B1 e intervalos de altura $h(G_{\text{dep}})$ por estrato, e atualizar a coluna "Alvos Estruturais Auditados" da Tabela 3 `L1137-L1139` para refletir $W_{\text{opt}}$, $|V_{\text{opt}}|$, $|\mathcal{C}_{\text{active}}|$, $h(G_{\text{dep}})$ e $d(v) \ge 3$);
     - Na Tabela 4 (`L1177-L1184`): harmonizar $T_{\text{geom}} = P(\text{B1}\land\text{B2}\land\text{C1})$, registrar explicitamente $T_{\text{nav}} \equiv T_{\text{val}}$ no funil simétrico preservando $T_{\text{nav}}^{\text{cond}}$, incluir $T_{\text{geom}}^{\text{diag}}/T_{\text{nav}}^{\text{diag}}$ no Controle, incluir $T_{\text{rec}}$ (`N/A` se $n_{00}+n_{01}=0$) e $\Delta T_{\text{log}}$ na linha do laço iterativo (`L1182`), desacoplar $T_{\text{ader}} = P(\text{B1}\land\text{Aderência})$ (`L1181`) e indicar desagregação de B1 no Controle (`L1179`);
     - Na Seção 4.6.6 (`L1195-L1201`): atualizar a lista de métricas incondicionais em `L1195` (removendo $T_{\text{nav}}$ redundante com $T_{\text{val}}$), declarar $\alpha = 0{,}05$, política confirmatória com **Holm–Bonferroni** \cite{holm1979simple} sobre $T_{\text{val}}^{(1)}$ e $T_{\text{sucesso}}^{(1)}$, **Wilcoxon pareado** sobre os 15 cenários \cite{barbetta2008estatistica} (para proporções, latências e *tokens*), explicitar o piso $p_{\min}=0{,}0625$ dentro de cada estrato ($P_c=5$) adotando **CMH** estratificado por cenário + análise descritiva/*bootstrap* por estrato e **Spearman/Kruskal–Wallis** para o gradiente ordinal do OE3, **taxa condicional $T_{\text{rec}}$ + IC Wilson 95%** \cite{wilson1927probable} (substituindo McNemar sob D1-A), ressalva de agrupamento nos ICs de Wilson (+ *bootstrap* por cenário) e Fisher apenas exploratório.
8. **[C1, C2, C6, C7, C8 🔴] [`L1122`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1122) e Tabela 5 ([`L1263, L1264, L1265, L1267`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1263-L1267)):**
   - `L1122`: remover `pcgbook` e `brown2020language` da frase de variância estocástica de LLMs com $R=5$ (deixar `Gallotta_2024` para estocasticidade de LLMs e `wazlawick2014metodologia`/`barbetta2008estatistica` para replicação experimental);
   - `L1263` (Tabela 5): trocar `\cite{cormen2009introduction}` por `\cite{diestel2017graph}` em árvores planares; remover `\cite{wang2026designerlyloop, xu2025constraint}` de "explosão combinatória e risco de cruzamentos em grafos não restritos" (ancorar em `\cite{linden2013designing, dormans2010}` para planarização/cruzamentos e `\cite{xu2025constraint}` apenas se associado à ambiguidade/restrições relacionais);
   - `L1264` (Tabela 5): acrescentar `\cite{kahn1962topological}` junto a `cormen2009introduction`;
   - `L1265` (Tabela 5): ajustar `hu2024scenecraft` (não reduzir a "cômodo único", e sim *"cenas estáticas offline"*);
   - `L1267` (Tabela 5): remover `\cite{walton2020evaluating, maleki2024procedural}` de *"comparações sem paridade de chamadas ao LLM ou sem separação entre validade e aderência"* (deixar como síntese metodológica da lacuna observada nos estudos com LLMs do Cap. 3 e ancorar a iniciativa mista/controle autoral em `lai2020towards, walton2020evaluating, bandeali2026generative`).

#### Onda 2 — 🟠 Alinhamento Metodológico Wazlawick, Justificativas e Reparos Técnicos
9. **[M7 🟠] [`L13`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L13) (Seção 4.1):** Reescrever a classificação atribuída a Wazlawick com precisão: enquadrar o estudo, segundo `\textcite[Capítulos~2, 4 e~5]{wazlawick2014metodologia}`, como **trabalho original** (Cap. 4.1) no âmbito da **ciência aplicada** (Cap. 2.3), de caráter **explicativo** (Cap. 4.2), conduzido por **pesquisa experimental controlada** (Cap. 4.3 — registrando explicitamente a revisão bibliográfica como pré-requisito conceitual, e não etapa do método, Cap. 6.4) no estilo **"apresentação de algo presumivelmente melhor"** (Cap. 5.3), operacionalizado com métricas quantitativas automatizadas e inspeção visual descritiva complementar.
10. **[M10 🟠] [`L819-L832`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L819-L832) e [`L1150`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1150):** Registrar explicitamente (no parágrafo da Camada C1 ou no Piloto `L1150`) o monitoramento do fator de ramificação do Algoritmo 2 ($L_{\text{corr}}^{\max} = 4$ nas duas quiralidades) para calibrar no piloto o teto $B_{\max}$ e, se necessário, aplicar ordenação/limite local de tentativas por vértice para impedir esgotamento prematuro em folhas de Nível 3.
11. **[CM4 🟠] [`L692`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L692):** Trocar *"após o limite de iterações \cite{sun2024roomplanner}"* por *"após o limite de tempo de 30~s do processo iterativo \cite{sun2024roomplanner}"*.
12. **[M10 🟠] [`L978`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L978) (Algoritmo 3, Linha 1):** Corrigir `\text{cell\_size} \ge \delta_{\text{nav}}^{xz}` para **`\sqrt{2}\cdot\text{cell\_size} \ge \delta_{\text{nav}}^{xz}`**, alinhando o pseudocódigo à invariante forte declarada em `L531` e `L866`.
13. **[M6 🟠, B7 🟠] [`L1003`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1003) (Seção 4.5.4):** Inserir 1 parágrafo objetivo **justificando a escolha da Godot Engine 4.x** frente a Unity (`xu2025constraint`, `xu2025databasedrivenframework3dlevel`) e Unreal Engine 5 (`tang2025unrealllm`): código aberto sob licença MIT (favorecendo reprodutibilidade científica e ausência de restrições de licenciamento), baixo peso computacional para execução em lote (*batch runner*), suporte nativo e síncrono ao *Recast/Detour* via `NavigationRegion3D`/`NavigationServer3D` \cite{godot2024docs, mononen2009recast} e preservação modular de herança em cenas empacotadas (`PackedScene`), reforçando que os algoritmos são especificados de forma agnóstica de motor.
14. **[CM15 🟠] [`L1010`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1010):** Ajustar a citação a `wazlawick2014metodologia` para que sustente o princípio geral de objetividade e confiabilidade dos instrumentos de medição (Cap. 3.4), sem atribuir ao livro a técnica específica de suíte sintética *ground-truth*.
15. **[M5 🟠] [`L1030`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1030) e [`L1101`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1101):**
    - Em `L1030`: explicitar **paridade de engenharia de *prompt*** no Grupo Controle (se *few-shot* for habilitado no Experimental, o Controle receberá demonstração *few-shot* simétrica com exemplo geométrico válido sobre a grade $u_{\text{grid}} = 4\text{ m}$ e explicação clara das rotações discretas $\theta_i$, evitando configuração em desvantagem artificial — Wazlawick, Cap. 5.3, p. 33);
    - Em `L1101` (Tabela 2): registrar o modelo candidato $M=1$ planejado (ou critério objetivo + estimativa de chamadas/custo, conforme **D2**).
16. **[B7 🟠] [`L1232`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1232) e [`L1262`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L1262):** Citar `\cite{boyer2004cutting}` em `L1232` junto a *Boyer--Myrvold*; em `L1262` (Tabela 5), desvincular `Gallotta_2024` da ancoragem espacial especificamente em $\mathbb{R}^3$ (manter para limitações gerais de *grounding* e `sun2024roomplanner, feng2026repurposing3dgenerativemodel` para $\mathbb{R}^3$).
17. **[M8 🟠] Inserir *Ameaças à Validade e Mitigações* (e *Cronograma* condicional a D3):**
    - Adicionar subseção curta (ex.: Seção 4.7.1 ou quadro compacto em Seção 4.7) classificando **Validade Interna** (ausência de retentativa cega *best-of-$N_{\max}$* sob D1-A; paridade de *prompt* no Controle; risco de esgotamento de $B_{\max}$), **Validade de Constructo** (15 *prompts* autorais; validade estrutural estática $\neq$ jogabilidade experiencial plena; desagregação de B1 no Controle) e **Validade Externa** ($M = 1$ modelo congelado, topologia em árvore de 1 pavimento, catálogo *greybox* compacto), cada qual com sua estratégia de mitigação;
    - *(Condicional à **Decisão D3-A**)* Inserir tabela concisa de **Cronograma do TCC 2** (16 semanas) mapeada às Etapas 1–6 da Figura 14.

#### Onda 3 — 🔵 Correções Visuais em 4 Diagramas TikZ, Estilo Científico e Siglas
18. **[F7 🔵] Corrigir 4 diagramas TikZ em `metodologia.tex` (coordenadas validadas visualmente em renderização PNG isolada):**
    - **Figura 14 ([`L33-L56`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L33-L56)):** Aumentar `minimum height=3.05cm` em `stBox` e `stOk`, deslocar o `y` da Fileira 2 (`E4`–`E6`) de `0.6` para `0.25` e ajustar o cotovelo `E3 -> E4` (`L50`) de `++(0, -0.68)` para `++(0, -0.50)` (garantindo caixas de altura 100% idêntica nas duas fileiras, setas horizontais estritamente retas entre `E1->E2->E3` e `E4->E5->E6`, além da atualização da caixa `E6` na Onda 1);
    - **Figura 16 ([`L197-L238`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L197-L238)):** Aumentar `minimum height=4.45cm` em `repBox`, deslocar o `y` da Fileira 2 (`R4`–`R6`) de `-0.65` para `-1.35` e ajustar o cotovelo `R3 -> R4` (`L235`) de `++(0, -1.00)` para `++(0, -0.50)` (uniformizando a altura de todas as 6 caixas — inclusive `R1` e `R5` — com setas horizontais perfeitamente niveladas e respiro vertical de 1,00 cm);
    - **Figura 18b ([`L624, L639`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L624)):** Preservar os pontos verdes de pivô em suas coordenadas geométricas exatas `(1.32, 0.66)` e `(4.62, 1.98)` e reposicionar os rótulos de texto ao redor deles — em `r_hub`, colocar `\texttt{r\_hub}` em `(1.32, 1.00)` e `($2\times 1$ células)` em `(1.32, 0.30)`; em `r_alcove`, colocar `\texttt{r\_alcove}` em `(4.62, 2.34)` e `($1\times 1$)` em `(4.62, 1.60)`;
    - **Figura 20b ([`L925`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/metodologia.tex#L925)):** Deslocar o subtítulo `1. Snap horizontal em parede fina...` de `y = 5.75` para `y = 5.58`, eliminando o toque nos descendentes do título `(b)` (`L922`) mantendo `0.33cm` acima da caixa em `y = 5.25`.
19. **[M9 🟠, F4, F5 🔵] Limpeza estilística pontual:**
    - Remover a sigla de uso único `CSV` (`L1005`, escrevendo *arquivos JSON e valores separados por vírgula* ou `*.csv` sem entrada na Lista de Siglas, sob D5-A);
    - Quebrar os períodos > 75 palavras mais críticos (`L6` ~126 palavras, `L260` ~115, `L346` ~103, `L535` ~120, `L668` ~99, `L854` ~100, `L1030` 2 períodos >100, `L1034` ~209 — já tratado na Onda 1);
    - Trocar `jamais` (`L280, L532, L1005`) por `não`, moderar `estritamente`/`exclusivamente`/`integralmente`/`rigorosamente` e converter `\textbf{...}` excessivos em meio de parágrafo (`L69, L260, L692, L858`) para `\textit{...}` ou texto simples (Wazlawick/Hexsel, p. 112a).

---

### 3.7 Ativos Visuais e Acervo Local (Fora dos `.tex`)

| Onda | ID | Arquivo | Ação Proposta |
|---|---|---|---|
| **Onda 3** | F8 (D6-A) | [`modelo_latex_TCC/figuras/fig_intro_contextualizacao.png`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/figuras/fig_intro_contextualizacao.png) | Editar apenas a faixa de títulos superior da imagem composta (via script Python/Pillow ou editor vetorial mantendo resolução original), substituindo `(Hammer/L4D2)` $\to$ `(Left 4 Dead 2)` no painel (a) e `(sem chaves)` $\to$ `(sem regras lógicas)` no painel (b), sem alterar as imagens inferiores. |
| **Onda 3** | B8 | [`Novas Referencias/Khalifa_et_al_2020_PCGRL.pdf`](file:///home/gus/Documentos/ptcc/Novas%20Referencias/Khalifa_et_al_2020_PCGRL.pdf) | Substituir o arquivo atual (que contém um artigo de física, `arXiv:2001.09200v2`) pelo PDF verdadeiro de Khalifa et al. (2020), *PCGRL: Procedural Content Generation via Reinforcement Learning* (`arXiv:2001.09212` / AIIDE 2020). |

---

## 4. Sequência de Execução e Dependências (Após Aprovação)

```text
[Pré-requisito] Validação de D1–D8 pelo Autor / Orientador
        │
        ▼
[Onda 1 — Fundação Crítica]
  1.1 referencias.bib (B1–B3 + chaves novas necessárias em Onda 1: diestel2017graph, kahn1962topological, barbetta2008estatistica, wilson1927probable, holm1979simple)
  1.2 introducao.tex + fundamentacao.tex + trabalhos_relacionados.tex + metodologia.tex + main.tex (Specs M1–M4 + C1–C8)
  ──► Checkpoint 1: pdflatex + ./biber + pdflatex + pdflatex (0 erros / 0 undefined citations)
        │
        ▼
[Onda 2 — Completude Metodológica e Citações Moderadas]
  2.1 referencias.bib + main.tex:L70 (B4–B7: Gallotta, pcgbook/shaker @inbook + inbook em L70, DOIs, boyer2004cutting, godot2024docs, mononen2009recast)
  2.2 introducao.tex (Objetivo Geral, OE4, Resultados Esperados, síntese do método em 1.6, citações moderadas)
  2.3 fundamentacao.tex + trabalhos_relacionados.tex (CM1–CM14, Fig. 6, contagem L105)
  2.4 metodologia.tex (Seção 4.1 Wazlawick, justificativa Godot, paridade Controle, M=1, Alg. 3 √2, Ameaças à Validade, Cronograma se D3-A)
  ──► Checkpoint 2: pdflatex + ./biber + pdflatex + pdflatex (0 erros / 0 warnings)
        │
        ▼
[Onda 3 — Polimento Científico, Diagramas e Higiene]
  3.1 referencias.bib (B8: title/subtitle ABNT, NIPS 2017, volumes, Ericson 2005, Araújo)
  3.2 Diagramas TikZ (Figs. 4, 14, 16, 18b, 20b) + fig_intro_contextualizacao.png (D6-A) + PDF local de Khalifa
  3.3 Polimento de estilo (Abstract impessoal, 2.8.1–2.8.2, Tabela 1 \textcite/tom PTCC, frases > 75 palavras, advérbios/negrito, Lista de Siglas D5-A)
  ──► Checkpoint 3 (Final): Compilação completa + Auditoria Python + Inspeção Visual de PDF/PNGs
```

---

## 5. Estratégia de Verificação e Critérios de Aceitação (Pós-Execução)

Quando o plano for aprovado e executado, a validação deverá cumprir integralmente os **quatro níveis de verificação** abaixo, utilizando as ferramentas já confirmadas no ambiente (`/usr/bin/pdflatex`, [`modelo_latex_TCC/biber`](file:///home/gus/Documentos/ptcc/modelo_latex_TCC/biber) — *wrapper* local do Biber 2.19, também disponível no `PATH` via `/home/gus/.gemini/antigravity/bin/biber` —, `/usr/bin/pdftoppm`, `/usr/bin/pdfinfo`, `python3` + `pymupdf`):

### 5.1 Compilação LaTeX/Biber Limpa (Critério Bloqueante)
Executar em `modelo_latex_TCC/`:
```bash
pdflatex -interaction=nonstopmode main.tex && \
./biber main && \
pdflatex -interaction=nonstopmode main.tex && \
pdflatex -interaction=nonstopmode main.tex
```
**Critérios de aprovação:**
- Código de saída `0` em todos os 4 passos;
- `0` erros e `0` avisos de citação indefinida (`Citation ... undefined`), referência quebrada (`Reference ... undefined`) ou aviso no `main.blg` (`WARN` / `ERROR`);
- Conferência de `Overfull \hbox` em `main.log` (nenhum estouro visual > 5 pt em tabelas, quadros ou cabeçalhos).

### 5.2 Auditoria Automatizada de Consistência Textual, Bibliográfica e de Siglas (Script Python)
Executar bateria automatizada de checagens sobre os `.tex`, `referencias.bib` e `main.pdf`:
1. **Integridade de referências:** 100% das chaves de `referencias.bib` citadas no texto (0 órfãs, 0 indefinidas); `0` entradas com `url` sem `urldate`; `0` ocorrências de `[S.l.: s.n.]` ou `P. 31` (maiúsculo) nas páginas de Referências de `main.pdf`.
2. **Regressões proibidas (devem retornar 0 ocorrências):**
   - `We hypothesize` em `main.tex`;
   - `Refere-se` / `Concerne` iniciando as Seções 2.8.1 e 2.8.2 em `fundamentacao.tex`;
   - `McNemar` em `metodologia.tex` (inclusive Fig. 14 `E6`, caso **D1-A**);
   - `p.~7` / `p. 7` associado a `xu2025databasedrivenframework3dlevel`;
   - `A Survey` em `smith2011answer`;
   - `A Textbook and an Overview of Current Research` em `referencias.bib`;
   - `posicionamento interno` associado a `tang2025unrealllm`;
   - `LaviGen` associado a `20~min` ou `20 min`;
   - `chave` / `chaves` fora dos contextos legitimados (exemplo ilustrativo na Fig. 2c, relato factual `9,5%` de `xu2025constraint`, exclusão explícita de escopo `chaves de inventário` em `metodologia.tex:L1235` e compostos lexicais `Palavras-chave` / `elementos-chave`);
   - `na \textit{engine} Godot` dentro do Objetivo Geral (`introducao.tex:L194`);
   - `\text{cell\_size} \ge \delta` sem `\sqrt{2}` no Algoritmo 3 Linha 1.
3. **Siglas:** 100% das siglas em `\begin{siglas}` presentes no corpo textual em ordem alfabética estrita, expandidas na primeira ocorrência e (sob D5-A) sem siglas de uso único.
4. **Métricas de estilo:** verificar redução drástica de períodos > 75 palavras (especialmente eliminação de todos os períodos > 100 palavras), remoção das declarações absolutas (`comprovaram`, `comprovando`, `comprova` em `trabalhos_relacionados.tex:L185`, `indiscutíveis`, `jamais`) e contagem correta de propriedades em `fundamentacao.tex:L105`.

### 5.3 Inspeção Visual Direta do PDF Compilado (`pdftoppm` + Leitura de Imagens)
Renderizar em 150–200 DPI e inspecionar visualmente todas as páginas afetadas de `main.pdf`:
- **Figuras alteradas:** **Fig. 1** (`(Left 4 Dead 2)` e `(sem regras lógicas)` legíveis), **Fig. 4** (`provê c_1` livre do título `(a)`, `optional` livre do rodapé e `r_alcove` totalmente contido em `(c)`), **Fig. 6** (Casos B e C alinhados ao recorte em árvore), **Fig. 14** (caixas alinhadas, setas retas e caixa `E6` atualizada), **Fig. 16** (caixas alinhadas e setas retas), **Fig. 18b** (pivôs verdes visíveis sem tocar nos rótulos de `r_hub` e `r_alcove`) e **Fig. 20b** (respiro limpo entre título e subtítulo `1.`);
- **Tabelas e Quadros alterados:** **Tabela 1** (`\textcite` uniforme e última linha em tom PTCC), **Quadro de Variáveis**, **Tabela 2**, **Tabela 3**, **Tabela 4**, **Tabela 5** e novos quadros (*Ameaças à Validade* / *Cronograma* se D3-A);
- **Páginas de Referências (pp. finais):** verificar formatação ABNT NBR 6023:2018 — negrito apenas no título principal (sem subtítulo em negrito), `Acesso em: 6 dez. 2026.` em todas as URLs, `SMITH; MATEAS` com título correto, `FENG et al.` (CVPR 2026, 7 autores, `Denver, CO, USA: IEEE/CVF`, sem `[S.l.: s.n.]`), `GALLOTTA et al.` sem hibridismo de fascículo e `SHAKER; TOGELIUS; NELSON` consistente entre livro (`pcgbook`) e capítulo (`@inbook` com `In: SHAKER, N.; TOGELIUS, J.; NELSON, M. J.` e `p. 31–55`).

### 5.4 Verificação do Acervo Local
- Confirmar que [`Novas Referencias/Khalifa_et_al_2020_PCGRL.pdf`](file:///home/gus/Documentos/ptcc/Novas%20Referencias/Khalifa_et_al_2020_PCGRL.pdf) corresponde ao artigo *PCGRL: Procedural Content Generation via Reinforcement Learning* (Khalifa et al., 2020).

---

## 6. Matriz Completa de Rastreabilidade (Revisão 06/12/2026 $\leftrightarrow$ Plano)

| Categoria na Revisão | IDs no Plano | Cobertura | Onda |
|---|---|---|---|
| **Seção 2.2 — Críticos Metodológicos (4 🔴)** | M1 (OE2/McNemar), M2 (Pseudorreplicação/$\alpha$/Holm/OE3), M3 (`Aderência`), M4 (Simetria $T_{\text{geom}}/T_{\text{nav}}/T_{\text{sint}}/T_{\text{ader}}$) | **4 / 4 (100%)** | Onda 1 |
| **Seção 2.2 — Moderados Metodológicos (6 🟠)** | M5 (*Baseline*/$M=1$), M6 (Godot/Obj. Geral), M7 (Seção 4.1 Wazlawick), M8 (Resultados Esperados/Método/Ameaças/Cronograma), M9 (Resíduos $S$/Siglas), M10 (Alg. 3 $\sqrt{2}$, Alg. 2 piloto, OE4, equilíbrio TCC 2) | **6 / 6 (100%)** | Onda 2 (e limpeza siglas Onda 3) |
| **Seção 2.3 — Forma Científica e Figuras (8 🔵)** | F1 (*Abstract*), F2 (2.8.1–2.8.2 p. 112d), F3 (Título D4), F4 (Frases > 75 palavras), F5 (Advérbios/absolutos/negrito/maiúsculas/L105), F6 (18 subseções D7), F7 (Figs. 4, 14, 16, 18b, 20b), F8 (Fig. 1 + Tabela 1 PTCC) | **8 / 8 (100%)** | Onda 3 (L105 em Onda 2) |
| **Seção 3.2 — Citações Críticas (8 blocos / 10 obras 🔴)** | C1 (`wang2026`), C2 (`xu2025constraint`), C3 (`hu2024scenecraft`), C4 (`feng2026`), C5 (`tang2025unrealllm`), C6 (`lai2020`+`walton2020`), C7 (`cormen2009`), C8 (`pcgbook`+`maleki2024`) | **8 / 8 blocos — 10 / 10 obras (100%)** | Onda 1 |
| **Seção 3.3 — Citações Moderadas (15 blocos / 21 obras 🟠)** | CM1 (`xu2025databasedriven`), CM2 (`bandeali2026`), CM3 (`nasir2024`), CM4 (`sun2024`), CM5 (`her2025`), CM6 (`dormans2010`), CM7 (`linden2013`), CM8 (`linden2014`+`shaker2016`), CM9 (`Gallotta_2024`), CM10 (`araujo2018`+`togelius2011`), CM11 (`summerville2018`+`tanagra`), CM12 (`todd2023`), CM13 (`ocal2024`), CM14 (`brown2020`+`ericson2004`+`snook2000`+`regmi2025`), CM15 (`wazlawick2014`) | **15 / 15 blocos — 21 / 21 obras (100%)** | Onda 2 |
| **Seção 3.4 — `referencias.bib` e Acervo (3 🔴 + 4 🟠 + 5 🔵)** | B1 (`smith2011answer`), B2 (`feng2026` CVPR 2026), B3 (12 `urldate`/URLs), B4 (`Gallotta_2024`), B5 (`pcgbook`/`shaker2016` `@inbook`), B6 (DOIs/nº/páginas), B7 (8 novas referências), B8 (subtítulos ABNT, NIPS/volumes, Ericson 2005, Araújo, Tabela 1 `\textcite`, chaves D8, PDF Khalifa) | **12 / 12 itens (100%)** | Ondas 1, 2 e 3 |
