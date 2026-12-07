# Guia do código, por etapas

Cada módulo de `tropic_ai/` começa com um bloco "PASSO A PASSO (PT)". Este guia junta tudo na ordem de uso.

1. **Instalar:** `pip install -e .` (assinatura opcional: `pip install -e .[sign]`).
2. **Ver os pacotes:** `python -m tropic_ai domains`.
3. **Registrar afirmações:** `ledger.py` (ClaimRecord, Ledger).
4. **Checar sem modelo:** `python -m tropic_ai check ledger.jsonl --domain legal` (regras, consistência, escala e período, fontes). Use `--shadow` para só registrar avisos.
5. **Validar por pessoa:** `record_human_validation`; o que não foi validado fica em quarentena (`governance.py`).
6. **Assinar (opcional):** `keygen` e `signing.py`.
7. **Auditar um documento com skills:** `audit.py` (modelo pago ou local gratuito).
8. **Medir as skills:** `evals.py` (run) e `judge.py` (score, report, compare, human-sample, agreement), conforme `docs/EXPERIMENT_01_PROTOCOL.md`.
9. **Criar um pacote novo:** `domains.py` (etapa 4) e `docs/DOMAINS.md`.
10. **Versão no navegador:** `docs/web/index.html`; ao mudar regras em Python, atualize `docs/web/tropic.js` e rode `PYTHONPATH=. python scripts/build_web.py` e os testes.

Teste tudo: `python -m pytest -q`.
