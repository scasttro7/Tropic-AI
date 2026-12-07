# Fundamentos teóricos do TROPIC-AI

**Status deste documento.** São justificativas conceituais para decisões de desenho. Não são validação empírica: o que foi medido está em `EVALUATION_SUMMARY.md`. O mapeamento entre teorias e campos do framework foi escrito por uma não especialista em cada uma dessas teorias e precisa de revisão por quem as domina. Em particular, a leitura de proveniência como "índice" (abaixo) é **interpretação nossa**, não tese de Peirce.

**Sobre referências.** Duas listas ao final: (A) conferidas durante o desenvolvimento por busca; (B) literatura clássica citada de memória, em que edição, ano e página devem ser verificados antes de citar em texto acadêmico.

## 1. Peirce: três modos de inferência e a saída de um LLM

Peirce distingue abdução (propor uma hipótese que explicaria o fato), dedução (derivar consequências da hipótese) e indução (testá-las contra a experiência). Só os dois últimos elevam a confiança numa hipótese.

- **Uso no framework.** A saída de um modelo generativo é tratada como **abdução**: uma proposta plausível, não um resultado. O campo `inference_mode` registra o modo; a regra de núcleo `abduction-labeled-as-tested` sinaliza afirmações vindas de abdução que carregam status empírico sem o campo `tested_by`.
- **Limite.** A regra só vê se o campo está preenchido, não se o teste foi bom.

## 2. Peirce: tricotomia do signo e proveniência

Na tricotomia ícone, índice e símbolo, o índice se liga ao objeto por uma conexão factual (como a fumaça ao fogo); o símbolo, por convenção. Modelos de linguagem produzem símbolos com fluência; nada neles garante conexão factual com o mundo.

- **Leitura interpretativa (nossa).** Os campos `source`, `data`, `method` funcionam como a tentativa de restaurar uma conexão do tipo índice entre a frase e o objeto de que ela fala. Tratamos isso como metáfora de desenho, não como análise peirceana rigorosa.
- **Relação com a literatura sobre LLMs.** Bender e Koller (2020) argumentam que modelos treinados só com forma não aprendem significado no sentido de ligação com o mundo. Harnad (1990) formulou antes o problema do ancoramento de símbolos. O campo `anchor` e a exigência de fonte vêm dessa preocupação.

## 3. Peirce: fixação da crença e comunidade de investigação

Em "The Fixation of Belief" (1877), Peirce contrasta métodos de fixar crenças (tenacidade, autoridade, a priori) com o método científico, que submete a crença a algo externo ao indivíduo. A noção de comunidade de investigação sustenta que a correção vem do exame público e continuado.

- **Uso no framework.** Todo claim nasce em quarentena e só sai por validação humana registrada; o ledger é verificável por terceiros. Esse é o análogo operacional de "algo externo ao indivíduo": o modelo não valida o modelo.
- **Apoio empírico parcial.** Kadavath et al. (2022) mostram que modelos têm alguma capacidade de avaliar a própria correção, mas imperfeita; por isso o juiz independente e a validação humana permanecem.

## 4. Toulmin: estrutura do argumento

Toulmin descreve o argumento como dado, garantia, apoio, qualificador, refutação e conclusão. A cadeia de prova do framework (afirmação, fonte, dado, método, escala, período, incerteza, interpretação) corresponde parcialmente: dado ↔ data; método e garantia ↔ method; qualificador ↔ uncertainty. A correspondência é aproximada.

## 5. Pearl: escada da causalidade

Associação, intervenção, contrafactual. O campo `relation` (associational e outros) e as regras de causal-from-correlational aplicam essa distinção: verbo causal exige degrau compatível. Em SES, o campo `identification_strategy` registra como a causalidade foi identificada.

## 6. Popper e abdução

O critério de refutabilidade orienta a exigência de que uma afirmação tenha consequência testável (`tested_by`). É uma orientação de desenho; o framework não resolve o problema da demarcação.

## 7. Direito: hierarquia de normas e precedentes (Kelsen, Hart)

A auditoria de decisões (`legal-decision-audit`) assume que normas se organizam em níveis e que um precedente tem força que depende da categoria. Kelsen descreve a hierarquia de validade entre normas; Hart, a regra de reconhecimento que diz o que conta como direito num sistema. Daí o perfil por jurisdição (`legal/jurisdictions/BR.json`): a hierarquia e os precedentes vinculantes vêm do sistema, não do framework.

- **Brasil.** O art. 927 do CPC enumera pronunciamentos que juízes e tribunais observarão (controle concentrado do STF, súmulas vinculantes, IAC, IRDR e recursos repetitivos, súmulas do STF e do STJ conforme a matéria, orientação do plenário ou órgão especial). Esse inciso foi **conferido** durante o desenvolvimento; a redação vigente deve ser reconferida na fonte oficial.
- **Limite.** O perfil BR não foi revisado por jurista. Outras jurisdições precisam do `TEMPLATE.json` preenchido por quem as conhece. O framework nunca prevê resultado nem dá parecer.

## 8. Representações sociais e percepção comunitária

Moscovici (teoria das representações sociais), Jodelet (formas de estudar e distinguir processos de formação) e Abric (teoria do núcleo central: elementos centrais e periféricos) fundamentam a regra 3 da skill `ses-source-integration`: uma representação descreve como um grupo entende algo, não a prevalência nem o estado do ambiente. A separação conteúdo, estrutura e distribuição vem dessa tradição.

## 9. Sistemas socioecológicos e múltiplas bases de evidência

Ostrom (2009) propõe um quadro com componentes aninhados (sistema de recursos, unidades de recurso, governança, usuários e outros), usado aqui só como vocabulário de cobertura (`ses_coverage`), não como teoria prescritiva. Tengö et al. (2014) defendem uma abordagem de múltiplas bases de evidência, em que conhecimentos locais e indígenas são bases próprias, avaliadas por seus critérios, e não versões fracas do dado científico. Isso orienta a regra 2 da skill e o campo `participation_record`.

## 10. Objetos de fronteira e ciência pós-normal

Star e Griesemer (1989) descrevem objetos de fronteira que permitem cooperação entre comunidades com visões distintas; Funtowicz e Ravetz propõem ciência pós-normal para contextos de incerteza alta e decisões urgentes. Inspiram a skill de ponte entre disciplinas e a insistência em declarar incerteza. Citar com verificação da edição.

## 11. IA generativa e confiança

Calibração de redes (Guo et al., 2017) e riscos de grandes modelos de linguagem (Bender, Gebru et al., 2021) sustentam a postura de não tomar a confiança expressa do modelo como evidência.

## 12. O que estes fundamentos não são

- Não provam que o framework funciona. A medição é separada e limitada (um modelo, uma skill, avaliada pela autora).
- Não substituem revisão por especialistas de cada teoria.
- Não implicam superioridade sobre outras iniciativas. Sobre o Semiotron (USP/SemIA), só sabemos o que consta em notícia pública sobre o uso da semiótica; a diferença que buscamos é de desenho (aberto, gratuito, offline, multidomínio, auditável), a ser demonstrada, não afirmada.

## Referências

**(A) Conferidas por busca durante o desenvolvimento**
- Tengö, M. et al. (2014). Connecting diverse knowledge systems for enhanced ecosystem governance: the multiple evidence base approach. *Ambio*.
- Ostrom, E. (2009). A general framework for analyzing sustainability of social-ecological systems. *Science*, 325.
- Bender, E. M.; Koller, A. (2020). Climbing towards NLU: on meaning, form, and understanding in the age of data. *ACL*.
- Kadavath, S. et al. (2022). Language models (mostly) know what they know. *arXiv*.
- Peirce, C. S. (1877). The fixation of belief. *Popular Science Monthly*.
- Brasil. Código de Processo Civil (Lei 13.105/2015), art. 927, incisos I a V (reconferir redação vigente).

**(B) Clássicas, de memória: verificar antes de citar**
- Peirce, C. S.: textos sobre abdução, dedução, indução e tricotomia do signo (*Collected Papers*; *The Essential Peirce*).
- Toulmin, S. (1958). *The Uses of Argument*.
- Pearl, J. (2009). *Causality*; Pearl e Mackenzie (2018), *The Book of Why*.
- Popper, K. (1959). *The Logic of Scientific Discovery*.
- Kelsen, H. *Teoria Pura do Direito*; Hart, H. L. A. (1961). *The Concept of Law*.
- Moscovici, S. (1961/1976). *La psychanalyse, son image et son public*; Jodelet, D. (1989), *Les représentations sociales*; Abric, J.-C. (1994), *Pratiques sociales et représentations*.
- Star, S. L.; Griesemer, J. R. (1989). Institutional ecology, 'translations' and boundary objects. *Social Studies of Science*.
- Funtowicz, S.; Ravetz, J. (1993). Science for the post-normal age. *Futures*.
- Harnad, S. (1990). The symbol grounding problem. *Physica D*.
- Guo, C. et al. (2017). On calibration of modern neural networks. *ICML*.
- Bender, E. M.; Gebru, T. et al. (2021). On the dangers of stochastic parrots. *FAccT*.
