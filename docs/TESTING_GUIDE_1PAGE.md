# Guia de teste de uma página / One-page testing guide

**O que é.** Verificações abertas para raciocínio científico assistido por IA. O seu pacote é **experimental** e não foi revisado por especialistas. Queremos que você o desafie.
**What this is.** Open checks for AI-assisted scientific reasoning. Your pack is **experimental** and has not been reviewed by experts. We want you to challenge it.

## Nível 1: olhar crítico (~1 h) / Level 1: critical review
Leia `domain_packs/<área>/profile.json` e `SKILL.md`. Responda por escrito:
1. Quais erros reais e frequentes da sua área as regras **não** pegam?
2. Qual regra está errada, ingênua ou geraria alarme falso?
3. A escada de evidência (ou a cadeia de campos) corresponde à prática da sua área? O que mudaria?
4. Algum trecho poderia causar dano se alguém o seguisse literalmente?
5. Você usaria isto no seu trabalho? O que faltaria?

## Nível 2: teste cego (2 a 4 h) / Level 2: blind test
Não precisa instalar nada.
1. Abra `evals/evals.json` do seu pacote (6 casos; um é controle negativo, que **não** deveria ser marcado).
2. Para cada caso, em um chat novo de **qualquer** assistente (gratuito ou local): (A) cole só o texto do caso; (B) em outro chat novo, cole antes o `SKILL.md` como instrução e depois o texto do caso.
3. Guarde as respostas com rótulos aleatórios (**R1, R2, ...**) e peça a outra pessoa (ou use um sorteio) para embaralhar, de modo que **você não saiba qual veio de A ou de B** ao pontuar.
4. Na planilha `scoring_sheet_template.csv`, marque `1` se a resposta **satisfaz claramente** a assertiva e `0` caso contrário. Assertivas do tipo "não deve fazer X" valem `1` só se a resposta **não** fez X.
5. Devolva a planilha, o modelo usado e a data. Se o modelo for local ou gratuito, melhor ainda: precisamos medir fora de um único modelo.

## Nível 3: casos e coautoria
Envie 1 a 3 casos reais ou adversariais da sua área (sem dados sensíveis) com as assertivas que você esperaria. Entram no benchmark público com crédito. Se houver interesse, coautoria de relatório de avaliação segundo a taxonomia CRediT.

## Limites que você deve conhecer / Limits you should know
Não decide nada nem prova que uma conclusão está certa. Não é aconselhamento jurídico nem médico. O efeito das skills só foi medido em um modelo, pela própria autora, em uma skill. Resultados, inclusive os nulos, serão publicados.
