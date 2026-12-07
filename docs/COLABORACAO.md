# Como apresentar o TROPIC-AI a profissionais de cada área e pedir testes

## Princípio
Você não está pedindo que as pessoas "aprovem" o projeto. Você está pedindo **uma revisão crítica e um teste pequeno**, com crédito, de algo que ainda é experimental. Pessoas ocupadas respondem a pedidos **curtos, específicos e honestos sobre os limites**.

## O pacote que você envia (sempre o mesmo)
1. O **Dossiê** em PDF (PT ou EN), que conta a história, o que queremos e onde pode ser útil.
2. O **pacote da área** da pessoa (a pasta `tropic_ai/domain_packs/<area>/`, com `SKILL.md`, `profile.json` e `evals/evals.json`), ou só o link do GitHub.
3. O **guia de teste de uma página** (`docs/TESTING_GUIDE_1PAGE.md`) e a planilha de pontuação (`docs/scoring_sheet_template.csv`).

## Os três níveis de pedido (deixe a pessoa escolher)
| Nível | Tempo | O que a pessoa faz |
|---|---|---|
| 1. Olhar crítico | ~1 h | Lê o `profile.json` e o `SKILL.md` do seu pacote e responde cinco perguntas (ver guia). |
| 2. Teste cego | 2 a 4 h | Roda os 6 casos com o modelo que quiser, com e sem a skill, e pontua às cegas as assertivas. |
| 3. Casos e coautoria | variável | Contribui com casos reais ou adversariais; coautoria de um relatório de avaliação segundo a taxonomia CRediT. |

## Como contar a história em um parágrafo (adapte)
> Estou no doutorado (PPGCASA/UFAM, Manaus). Na minha tese, o assistente de IA tratava duas fontes de evidência como contraditórias antes de perguntar o que cada uma mede. Transformei isso em auditorias estruturadas e depois em um conjunto aberto de ferramentas: cada afirmação leva sua cadeia de evidência e um status epistêmico, um registro assinado guarda quem afirmou o quê, e nada irreversível passa sem validação humana. Funciona offline, é gratuito e não decide nada: mostra onde a justificativa não sustenta a afirmação. Para a sua área escrevi um pacote **experimental**, que não foi revisado por especialistas. É aí que preciso de você.

## O que dizer e o que não dizer
- **Diga:** é experimental; foi escrito por uma não especialista na sua área; há um indício preliminar para uma única skill, pontuado pela própria autora; quero que o pacote seja desafiado; os resultados, inclusive os nulos, serão publicados.
- **Não diga:** que é "melhor que" qualquer outro sistema (o Semiotron, por exemplo, tem código fechado e não dá para comparar); que "garante" correção; que serve para decidir caso jurídico, clínico ou regulatório.
- **Conhecimento tradicional:** se a pessoa trabalha com plantas medicinais ou comunidades, peça **revisão ética** e deixe claro que o pacote apenas registra se a base de consentimento e repartição de benefícios foi documentada; ele não a estabelece. Você nunca trabalhou com povos indígenas; não sugira o contrário. Ribeirinhas, sim.

## Quem procurar, por área (tipos de pessoa; você escolhe os nomes)
- **Bioinformática:** pesquisadores(as) que publicam análises de expressão, genômica ou GWAS; núcleos de bioinformática de universidades e institutos.
- **Biologia molecular/celular:** pesquisadores(as) de bancada em laboratórios de biologia celular e molecular, pós-doutorandos(as).
- **Jurídico:** professores(as) de direito ambiental, direito digital ou metodologia da pesquisa jurídica; advogados(as) que já atuaram contra citações inventadas por IA.
- **Produtos naturais e fármacos:** grupos de química de produtos naturais e farmacognosia (UFAM, INPA, outras universidades) **e** alguém de acesso e repartição de benefícios ou ética em etnofarmacologia.
- **Floresta tropical/socioecologia:** colegas do PPGCASA, grupos de monitoramento participativo, colaboradores na África Central e no Sudeste Asiático (para as regras em francês e indonésio).
- **Metodologia de IA:** o SemIA/ECA-USP (contato institucional primeiro; a Concept Note depois da resposta).
Pergunte também a cada pessoa se ela **indica outra** da área.

## Modelos de e-mail (curtos; anexe o Dossiê e o pacote)
### A. Bioinformática
**Assunto:** Pedido de revisão crítica de 1 h: regras de auditoria para análises de bioinformática (experimental)
Olá, [nome],
Sou doutoranda em Ciências Ambientais na UFAM (Manaus) e desenvolvo um conjunto aberto e gratuito de verificações para raciocínio científico assistido por IA. Escrevi um pacote **experimental** para bioinformática (significância sem correção para múltiplos testes, resultados sem versões, referência ou semente, função por homologia tratada como validada). Eu **não** sou bioinformata e ele não foi revisado por ninguém da área.
Você toparia, em cerca de 1 hora, ler as regras e dizer o que está errado, ingênuo ou faltando? Se quiser ir além, há 6 casos de teste para rodar com e sem a skill e pontuar às cegas. Anexo o dossiê, o pacote e um guia de uma página. Todos os resultados, inclusive os nulos, serão publicados, com seu crédito se desejar.
Obrigada, Sabrina Castro da Silva · sabrina.castro@ufam.edu.br · github.com/scasttro7/tropic-ai

### B. Biologia molecular
**Assunto:** Pedido de revisão crítica: inferência de mecanismo em biologia molecular (pacote experimental de auditoria de IA)
Olá, [nome],
[mesmo parágrafo de abertura] O pacote experimental para biologia molecular trata da escada da evidência (associação, necessidade, suficiência, resgate, mecanismo direto), controles e réplicas, validação de reagentes e saltos de linhagem celular para organismo. Foi escrito por uma não especialista. Pode me dizer, em cerca de 1 hora, onde está errado ou ingênuo? [restante igual]

### C. Jurídico
**Assunto:** Pedido de revisão crítica: auditoria de autoridades e citações em textos gerados por IA (experimental, sem aconselhamento jurídico)
Olá, [nome],
[mesmo parágrafo de abertura] O pacote jurídico verifica se cada autoridade tem fonte verificável (sem fonte, fica **não verificada**, nunca "falsa"), vigência, hierarquia e jurisdição, e se *obiter dictum* ou doutrina é tratado como vinculante. **Não dá aconselhamento jurídico** e foi escrito por não jurista. Poderia revisar, em cerca de 1 hora, e dizer se a lógica é adequada à sua jurisdição? [restante igual]

### D. Produtos naturais e descoberta de fármacos
**Assunto:** Pedido de revisão crítica: pacote de auditoria para descoberta de fármacos em biodiversidade tropical (experimental)
Olá, [nome],
[mesmo parágrafo de abertura] O pacote verifica a escada uso tradicional, extrato, composto isolado, alvo e pré-clínico; voucher e identificação botânica; atribuição de atividade a composto sem fracionamento; contra-triagem de compostos promíscuos; e se o acesso, o consentimento e a repartição de benefícios estão documentados. Escrevi como não especialista. Poderia apontar o que está errado ou faltando? Se for da sua área, gostaria também de uma segunda opinião sobre a parte ética. [restante igual]

### E. Florestas tropicais (colegas e colaboradores internacionais)
Use o Dossiê em inglês e a versão do pedido da seção A, trocando o pacote. Para colegas francófonos e de Kalimantan, peça especificamente que testem as regras em francês e indonésio.

## Depois que a pessoa aceita
1. Combine o prazo e o nível (1, 2 ou 3).
2. Pergunte se pode citar o nome e a instituição na lista de revisores (`REVIEWERS.md`); **só cite com autorização**.
3. Guarde as respostas **sem editá-las**; mudanças no pacote entram em nova versão, com a crítica registrada no `CHANGELOG.md`.
4. Agradeça publicamente no repositório e no relatório; ofereça a coautoria conforme a contribuição.
