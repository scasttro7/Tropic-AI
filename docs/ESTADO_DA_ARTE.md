# Estado da arte, lacunas e manutenção do TROPIC-AI

Levantamento feito em 07/12/2026 por busca na web, **limitado** (poucas consultas, sem acesso a código não público, sem busca sistemática em bases acadêmicas). Trate como mapa inicial e refaça a busca antes de citar em artigo. Os preprints abaixo não foram avaliados por mim quanto à qualidade.

## 1. Semiotron (USP/SemIA)

Fonte: Jornal da USP, "USP registra o Semiotron, programa que obriga a IA a justificar o que afirma" (matéria sobre o registro no INPI em 17/11/2026).

O que a matéria diz:
- Programa do grupo SemIA (ECA-USP) que examina afirmações de sistemas de IA e pode vetá-las, registrando as razões.
- Pode atuar como supervisor durante o treino de uma rede neural ou como auditor das respostas de um modelo treinado; roda ao lado do sistema, sem reescrever seu código.
- Cada veto ou aceitação é registrado com justificativa, em registro assinado digitalmente e só de acréscimo; experimentos são pré-registrados com hash e carimbo de tempo; decisões irreversíveis ficam em quarentena até aprovação humana.
- Base teórica: Peirce (método científico, abdução, comunidade de investigação). Regra de parada chamada "semiostase".
- Resultados preliminares, **não publicados**: numa rede pequena, 75% menos erros "evitáveis", ao custo de 80 a 94 vezes mais computação. Código e demonstrador **não** estão públicos. Registro cobre código em Python e JavaScript.
- A matéria se baseia sobretudo em declarações dos autores.

O que isso significa para nós:
- **Desenho convergente.** Registro assinado de acréscimo, pré-registro, quarentena e base peirceana aparecem nos dois. Não podemos reivindicar novidade nesses elementos, nem comparar desempenho sem acesso ao código.
- **Níveis diferentes.** Pelo que a matéria descreve, o Semiotron atua sobre redes neurais (treino e respostas). O TROPIC-AI atua no nível de texto e afirmações, com qualquer modelo, inclusive fechado. São potencialmente complementares.
- **Onde podemos nos diferenciar de forma defensável:** aberto e gratuito; roda sem nenhum modelo para as checagens mecânicas e com modelo local para o resto; custo computacional baixo (texto, não treino); pacotes de domínio com rótulo de maturidade; várias línguas; avaliação com juiz independente e protocolo pré-registrado; integração de fontes sociais e comunitárias.
- **Ideias que podemos aproveitar** (como conceitos, sem copiar código que não vimos): o ciclo hipótese, consequências e teste (já temos `inference_mode` e `tested_by`); regra de parada ou "orçamento de afirmação" (limitar quanto se afirma ao que há de suporte); exigir tentativa de refutação, já que a matéria relata que uma máquina que só busca confirmação acumulou mais crenças falsas; comunidades de verificadores (ver Mareforma abaixo).

## 2. Trabalhos parecidos encontrados

| Trabalho | O que faz | Relação com o TROPIC-AI |
|---|---|---|
| **Mareforma** (PyPI, MIT, alfa v0.4.0) | Grafo local de afirmações de agentes de IA; classes INFERRED, ANALYTICAL, DERIVED; sinal de "independência efetiva" (modelos, dados e assinantes distintos); assinatura, log público opcional; exportação PROV-O, RO-Crate | Mais próximo. Não menciona pacotes de domínio nem idiomas. Ideia a adotar: contar verificadores independentes. |
| **CiteCheck, CiteAudit, DeepSciVerify** (arXiv 2026) | Detectam citações alucinadas e verificam se a fonte sustenta a afirmação | Complementares: nós registramos e auditamos o raciocínio, eles checam referências. Lacuna nossa: não verificamos referências. |
| **"From Fluent to Verifiable"** (arXiv 2602.13855) | Propõe auditabilidade por afirmação, com métricas de cobertura e solidez da proveniência | Convergente com nossa cadeia de prova; podemos adotar suas métricas. |
| **Verificação com abstenção** (arXiv 2602.14189) | Decompõe afirmações e escolhe apoiar, refutar ou se abster | Convergente com a quarentena. |
| **PaperTrail** (CHI 2026) | Interface afirmação-evidência para perguntas sobre literatura | Foco em interface. |
| **Epires; GROUNDING.md** | Governança de pesquisa automatizada; regras de campo mantidas por comunidade no contexto do agente | O GROUNDING.md é próximo da ideia de pacote de domínio. |
| **Nanopublicações, PROV-O, RO-Crate, PROV-K** | Padrões para afirmações, proveniência e empacotamento | Devemos exportar para eles (começamos com PROV-O). |
| **Estudos de alucinação jurídica (Stanford RegLab/HAI)** | Modelos e até ferramentas jurídicas com RAG alucinam em parte relevante das consultas; avaliação pré-registrada | Mostra a necessidade da auditoria jurídica e valida o desenho de avaliação pré-registrada. |

## 2b. Levantamento ampliado (Brasil, EUA, China, Alemanha, Anthropic, OpenAI)

Busca de 07/12/2026, ainda limitada a resultados web e resumos; nenhum artigo foi lido na íntegra. Verificar cada item antes de citar.

**Laboratórios de IA**
- **OpenAI (set/2025), "Why language models hallucinate":** argumenta que treino e avaliação premiam o palpite em vez de reconhecer incerteza; sugere penalizar erros confiantes e dar crédito à abstenção. Implicação: um framework externo precisa medir erro confiante e abstenção, não só acerto.
- **Anthropic (Kadavath et al., 2022), "Language models (mostly) know what they know":** modelos maiores são bem calibrados em formatos de múltipla escolha e conseguem estimar a probabilidade de acerto da própria resposta; a calibração piora em tipos novos de pergunta. Implicação: autoavaliação ajuda, mas não substitui verificador independente nem humano.
- Há também benchmarks recentes de honestidade epistêmica (por exemplo EHQ-3000, preprint) que medem restrição e calibração.

**EUA e autores diversos (preprints, 2025-2026)**
- **Popper** (Huang, Jin, Li, Li, Candès, Leskovec; ICML 2025): agentes projetam e executam testes de falsificação sequenciais com controle de erro tipo I; relata desempenho comparável a cientistas em hipóteses biológicas complexas. É o vizinho técnico mais próximo da nossa ideia de refutação, mas atua com dados e testes estatísticos automatizados, não sobre documentos e afirmações de domínios diversos.
- **"AI scientists produce results without reasoning scientifically"** (Ríos-García et al., 2026): em mais de 25 mil execuções de agentes, evidência foi ignorada em 68% dos traços e revisão de crença guiada por refutação ocorreu em 26%; o modelo-base explica muito mais do comportamento que o arcabouço. Implicação forte: auditar o processo de raciocínio, não só o resultado, e não depender de "scaffolding" sozinho. Nossa abordagem de registrar testes e refutações vai nessa direção, mas **não** muda o raciocínio do modelo.
- **FalsifyBench** (2026): modelos que testam fora da hipótese atual (teste negativo) superam os que só buscam confirmação.
- **Hypothesis Evolution Protocol** (Takahara e Mizoguchi, 2026): torna explícito e auditável o ciclo hipótese, teste, evidência e atualização de crença em agentes (testado em materiais). Próximo do nosso ciclo; o resumo não lista campos nem limites.
- **Survey "verification gap"** (2026): aponta a distância entre geração e verificação em agentes cientistas.
- **Stanford RegLab/HAI (direito):** alucinação jurídica em modelos gerais e em ferramentas com RAG; avaliação pré-registrada.

**China**
- **ScienceOne 100 (CAS, abr/2026):** conjunto de modelos de linguagem por disciplina mais um modelo científico de base, com fluxos automatizados. O diretor do CNIC declarou que integrar dados científicos do mundo físico ao treino ajuda a suprimir alucinações e que expor dados e fórmulas por trás do raciocínio aumenta a credibilidade.
- **SciHorizon (CNIC/CAS):** benchmark de prontidão de dados e modelos para IA para ciência.
- **The Innovation (2026), revisão com 94 instituições:** separa três níveis de evidência (desempenho em benchmark, concordância com a ciência aceita, validação prospectiva ou experimental), afirmando que só o terceiro estabelece que um resultado é ciência e não pontuação. Também descreve "alucinação física". Boa estrutura para nossos níveis de status.
- **Literatura em chinês:** artigo de 2026 sobre alucinação em IA para ciência propõe mecanismos de verificação de consistência lógica e governança conjunta; levantamento de métodos de detecção de alucinação (NUDT); avaliação de 37 modelos chineses e americanos (HKU). Lacuna provável: pouca coisa sobre integração de conhecimento local e comunitário (a verificar).

**Alemanha e Europa**
- Equipe Bochum-Dortmund (periódico Topoi, 2025) definiu seis dimensões de confiabilidade de IA e avaliou que sistemas atuais falham na maioria; DFKI trabalha com IA confiável e garantias; projeto DFG em Passau sobre "alucinações morais". O Conselho da UE aprovou em maio de 2025 conclusões rumo a uma estratégia de IA na ciência.
- Lacuna provável: foco em confiança geral e regulação (AI Act), não em auditoria epistêmica por afirmação com pacotes de domínio.

**Brasil**
- **Semiotron (USP/SemIA):** ver seção 1.
- **Recod.ai (Unicamp):** verificação de imagens sintéticas e desinformação; **ICMC-USP:** chatbot de checagem de fatos no WhatsApp; **ITS Rio:** estudo de recomendações de voto por IAs em 2026; **Pesquisa FAPESP:** matérias sobre referências inventadas e alucinações na cobertura científica. Ênfase em desinformação e checagem, menos em raciocínio científico e proveniência por afirmação.

## 2c. O que isso muda no TROPIC-AI

1. **Refutação e teto de afirmação agora existem no código** (`inquiry.py`): consequências, testes confirmatórios versus falsificadores, refutação não resolvida, contagem de verificadores independentes e teto de status por evidência registrada. É uma convenção proposta, não escala validada.
2. **Ir além do que vimos:** (a) tudo acontece no nível da afirmação e do documento, em qualquer domínio e língua, com modelo local gratuito; (b) o teto de força é aplicado à quarentena e ao `gate`; (c) testes só valem depois da última versão da afirmação; (d) exportação em padrão aberto; (e) pacotes de domínio e jurisdição; (f) integração de fontes comunitárias e consentimento.
3. **Limite honesto:** nada disso muda o raciocínio interno do modelo (o achado de Ríos-García et al. sugere que isso exige treino). O TROPIC-AI audita e limita o que se afirma; não torna o modelo mais científico.
4. **Próximos passos de pesquisa:** medir se o teto reduz erro de afirmação em casos reais (Experimento 01 ampliado); comparar com baselines simples (pedir ao modelo para ser cauteloso); ligar a verificadores externos de citação; adotar a escala de três níveis de evidência da revisão chinesa como eixo adicional.

## 3. Lacunas que podemos preencher (com a ressalva de que a busca foi limitada)

1. **Domínio e jurisdição.** O que encontrei é majoritariamente genérico. Pacotes por área, com rótulo de maturidade e revisores, e perfis por jurisdição ainda são raros.
2. **Sistemas socioecológicos e conhecimento comunitário.** Não encontrei ferramenta que audite integração de fontes biofísicas e sociais, representações sociais e registro de participação.
3. **Ética, consentimento e soberania de dados** como checagem documental (CARE, Nagoya, consentimento coletivo).
4. **Línguas e Sul Global.** Verbos e regras em português, inglês, espanhol, francês, indonésio, alemão, árabe e mandarim; foco em bacias tropicais.
5. **Gratuito e offline.** Qualquer modelo local compatível; checagens mecânicas sem modelo; versão de navegador sem servidor.
6. **Honestidade sobre maturidade.** Rótulos experimental e avaliado-limitado, e protocolo de avaliação com juiz independente e concordância com humanos.

## 4. Lacunas nossas (a assumir)

- Sem verificação de referências (usar CiteCheck ou similares em conjunto, ou criar skill).
- Sem exportação RO-Crate e nanopublicação (PROV-O mínimo existe).
- Sem contagem de verificadores independentes (ideia do Mareforma).
- Avaliação empírica ainda limitada (um modelo, uma skill, pontuação pela própria autora).
- Pacotes novos não revisados por especialistas; listas de línguas escritas por não nativa.

## 5. Como evitar a obsolescência

Separar o que muda devagar do que muda rápido.

**Estável (investir aqui):**
- Vocabulário epistêmico (status, relações, cadeia de prova), o ledger e as checagens determinísticas: não dependem de nenhum modelo.
- Fundamentos teóricos e perfis por domínio e jurisdição, que são conhecimento humano revisável.
- Exportação para padrões abertos (PROV-O, depois RO-Crate).

**Volátil (tratar como substituível):**
- Prompts e skills em texto: modelos novos podem tornar parte delas desnecessária ou até prejudicial.

**Práticas:**
1. **Reavaliar a cada modelo novo.** Rodar o benchmark nas condições A, B e C e registrar modelo, data e versão da skill (hash). Já existe o executor; falta a rotina.
2. **Critério de aposentadoria.** Se a condição C deixar de superar A com intervalo que exclua zero, marcar a skill como "sem efeito medido neste modelo" em vez de mantê-la por inércia.
3. **Manter o que o fornecedor de modelos não fará:** perfis de jurisdição, governança comunitária, trilha de auditoria independente, validação humana.
4. **Versionar tudo:** SemVer, CHANGELOG, DOI do Zenodo por versão, rótulos de maturidade.
5. **Comunidade de revisores** por pacote, com data da última revisão. Pacote sem revisão em 12 meses vira "desatualizado".
6. **Não competir com o que as plataformas incorporam** (por exemplo, citações verificadas): integrar e auditar por cima.
7. **Roteiro técnico próximo:** contagem de verificadores independentes; tentativa de refutação registrada (`falsification_attempt`); exportação RO-Crate; métricas de cobertura e solidez de proveniência; skill de verificação de referências; rotina de reavaliação.

## 6. Limites desta análise

Busca curta; matéria de jornal sobre o Semiotron baseada nas declarações dos autores; sem acesso ao código; preprints sem avaliação minha. Antes de qualquer afirmação de originalidade em artigo, fazer revisão sistemática da literatura.
