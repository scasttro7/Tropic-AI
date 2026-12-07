# Roteiro do artigo sobre o TROPIC-AI

**Status:** esqueleto para discussão. Não há resultados empíricos suficientes para um artigo de desempenho; hoje o que se sustenta é um **artigo de sistema e de posicionamento** (arquitetura, protocolo de avaliação pré-registrado e mapa de lacunas). Escolha da revista fica para depois da revisão de literatura e do Experimento 01.

## 1. Opções de enquadramento (decidir com a orientadora)
| Enquadramento | Pede | Risco |
|---|---|---|
| **Artigo de sistema/ferramenta** (software e arquitetura, com avaliação limitada e honesta) | código aberto, DOI, testes, exemplos | revisores pedirem avaliação maior |
| **Artigo de posicionamento/perspectiva** (lacunas, matriz comparativa, agenda) | revisão sistemática bem feita | parecer opinativo sem dados |
| **Artigo empírico** (Experimento 01 com juiz independente e humanos) | resultados do experimento, concordância com humanos | depende de tempo e de pessoas revisoras |

Recomendação: publicar o repositório com DOI e submeter primeiro um artigo de sistema com a matriz comparativa; reservar o empírico para depois do Experimento 01.

## 2. Estrutura proposta
1. **Introdução:** problema (alucinação, afirmações sem suporte em ciência assistida por IA), por que importa no Sul Global e em domínios com conhecimento comunitário e jurisdições distintas.
2. **Trabalhos relacionados** (matriz abaixo): verificação de citações, proveniência por afirmação, agentes cientistas e falsificação, alucinação jurídica, Semiotron e Mareforma.
3. **Fundamentos:** Peirce (abdução, dedução, indução), Popper, Toulmin, Pearl; ver `docs/FUNDAMENTOS_TEORICOS.md`.
4. **Arquitetura:** ClaimRecord e vocabulário de status; ledger com hash e assinatura; quarentena e `gate`; modo sombra; ciclo de investigação e teto de afirmação; pacotes de domínio e jurisdição; exportação PROV-O e RO-Crate; registro de avaliações por modelo.
5. **Pacotes e skills:** descrição e rótulos de maturidade.
6. **Avaliação:** protocolo do Experimento 01 (pré-registrado), juiz independente, concordância com humanos; resultados preliminares com limites.
7. **Discussão:** o que o sistema não faz (não torna o modelo mais científico; não verifica a verdade), riscos de falsa segurança, obsolescência e manutenção.
8. **Limitações e ética:** pacotes não revisados, listas de línguas por não nativa, soberania de dados.
9. **Disponibilidade:** repositório, licença, DOI.

## 3. Protocolo da revisão de literatura (fazer antes de escrever a matriz)
Estilo PRISMA simplificado; registrar tudo para reprodutibilidade.
- **Bases:** Google Scholar, Scopus ou Web of Science (via CAPES), arXiv, ACL Anthology, SSRN, SciELO e base chinesa (CNKI) para literatura em chinês; repositórios de código (GitHub, PyPI) para ferramentas.
- **Janela:** 2019 a dezembro de 2026, mais clássicos teóricos.
- **Strings (exemplos, adaptar por língua):** "claim-level provenance" AND (LLM OR "language model"); "epistemic" AND "AI scientist"; "falsification" AND "LLM agents"; "hallucination" AND (legal OR scientific); "social-ecological" AND "AI"; "traditional knowledge" AND "AI governance"; "citation hallucination"; "assertion calibration" OR "abstention".
- **Critérios:** inclui trabalhos que verifiquem, auditem ou limitem afirmações geradas por IA em contexto científico ou jurídico; exclui os que tratam só de desempenho de modelo.
- **Registro:** número de achados por base, duplicatas, triagem por título, resumo e texto, motivos de exclusão. Duas pessoas na triagem de uma amostra, para medir concordância.
- **Extração:** nível de atuação (treino, resposta, afirmação, documento), código aberto, custo, línguas, domínios, avaliação publicada, mecanismos (assinatura, quarentena, falsificação, teto), padrões abertos.

## 4. Matriz comparativa (rascunho, a ser verificado)
Legenda: **S** sim segundo a fonte consultada; **N** não segundo a fonte; **?** não consta ou não verificado; **I** implementado no TROPIC-AI (não implica validação de desempenho). Todas as colunas de terceiros vêm de resumos e notícias; **verificar na fonte primária antes de publicar.**

| Critério | TROPIC-AI | Semiotron (notícia da USP) | Mareforma (PyPI) | Popper (resumo arXiv) | CiteCheck e similares (arXiv) | HEP (resumo arXiv) |
|---|---|---|---|---|---|---|
| Nível de atuação | afirmações e documentos | treino de rede e respostas | afirmações de agentes | hipóteses com dados | citações | ciclo de agente |
| Código aberto e gratuito | I | N (não público) | S (MIT) | ? | ? | ? |
| Funciona offline com modelo local | I (não testado com modelo real) | ? | parcial | ? | ? | ? |
| Registro assinado e encadeado | I | S | S | ? | ? | ? |
| Quarentena com aprovação humana | I | S | parcial | ? | ? | ? |
| Ciclo hipótese, consequência, teste | I | S | ? | S (falsificação) | N | S |
| Teste falsificador versus confirmatório | I | S (relatado) | ? | S | N | ? |
| Teto de afirmação pelas evidências | I (convenção proposta) | ? | ? | ? | N | ? |
| Verificadores independentes contados | I | ? | S | ? | ? | ? |
| Pacotes de domínio com maturidade | I | ? | ? | ? | ? | ? |
| Perfis de jurisdição | I (só BR com conteúdo) | ? | ? | ? | ? | ? |
| Fontes comunitárias e representações sociais | I | ? | ? | ? | ? | ? |
| Ética e soberania de dados | I | ? | ? | ? | ? | ? |
| Várias línguas | I (8, listas curtas) | ? | ? | ? | ? | ? |
| Exporta padrões abertos | I (PROV-O, RO-Crate mínimos) | ? | S (PROV-O, RO-Crate) | ? | ? | ? |
| Verificação de referências | N | ? | parcial (DOI) | ? | S | ? |
| Resultados publicados | N (limitados) | N (preliminares, inéditos) | ? | S | S | ? |

Pontos a defender no texto, **somente** se a revisão confirmar: (i) combinação de afirmação, domínio, jurisdição, fontes comunitárias e ética em um arcabouço aberto; (ii) teto de afirmação como controle externo; (iii) manutenção por modelo e por data de revisão. Pontos que **não** podemos defender: superioridade de desempenho; originalidade de registro assinado, quarentena ou pré-registro.

## 5. Avaliação mínima para sustentar o artigo de sistema
- Executar as condições A, B e C do Experimento 01 em pelo menos dois modelos (um local gratuito) e registrar no registro de avaliações.
- Medir concordância do juiz com duas pessoas especialistas em uma amostra.
- Comparar o teto de afirmação com um baseline simples (pedir cautela ao modelo) em casos reais.
- Relatar tudo, inclusive resultados nulos.

## 6. Depois
- Escolher a revista (sistema, IA para ciência, ciência aberta, ou ciências ambientais com foco em IA), conferir escopo, taxas e política de IA da revista.
- Preprint com DOI do repositório; carta de submissão com declaração de uso de IA.
- Declarar limites, conflitos e o papel de assistência por IA na construção do software.
