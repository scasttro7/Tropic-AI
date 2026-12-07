"""Command line: python -m tropic_ai <run|score|report|compare|human-sample|agreement|audit> ...

PASSO A PASSO (PT)
  Sem modelo (grátis): domains | check LEDGER --domain D | ledger CAMINHO | keygen ARQUIVO.
  Com modelo: run -> score -> report/compare -> human-sample -> agreement; e audit para auditar um documento.
  Todos aceitam --provider openai-compatible --base-url http://localhost:11434/v1 para modelos locais gratuitos.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Optional

from . import evals, judge
from .audit import render_audit_report, run_audit
from .ledger import ClaimRecord, Ledger


def _add_provider(sp) -> None:
    sp.add_argument("--provider", choices=["anthropic", "openai-compatible"], default="anthropic",
                    help="openai-compatible covers Ollama and other local or hosted servers")
    sp.add_argument("--base-url", help="for openai-compatible; default http://localhost:11434/v1 (Ollama)")


def main(argv: Optional[list[str]] = None) -> None:
    p = argparse.ArgumentParser(prog="tropic_ai")
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run", help="generate responses for benchmark cases")
    r.add_argument("skill_dir"); r.add_argument("--condition", choices=evals.CONDITIONS, required=True)
    r.add_argument("--model", required=True); r.add_argument("--rule"); r.add_argument("--runs", type=int, default=1)
    r.add_argument("--limit", type=int); r.add_argument("--out", required=True); _add_provider(r)

    s = sub.add_parser("score", help="score responses with a separate judge model")
    s.add_argument("responses"); s.add_argument("--skills-root", default="guardrails")
    s.add_argument("--judge-model", required=True); s.add_argument("--out", required=True)
    s.add_argument("--allow-same-judge", action="store_true"); _add_provider(s)

    g = sub.add_parser("report", help="aggregate judged responses into a table")
    g.add_argument("judged"); g.add_argument("--human-csv")

    c = sub.add_parser("compare", help="paired difference between two conditions, per case")
    c.add_argument("judged"); c.add_argument("--skill", required=True)
    c.add_argument("--x", required=True); c.add_argument("--y", required=True)

    h = sub.add_parser("human-sample", help="export a blind sample for human scoring")
    h.add_argument("judged"); h.add_argument("--skills-root", default="guardrails")
    h.add_argument("-k", type=int, default=20); h.add_argument("--out", required=True)

    a = sub.add_parser("agreement", help="judge vs human agreement (Cohen's kappa)")
    a.add_argument("judged"); a.add_argument("human_csv")

    u = sub.add_parser("audit", help="run the guardrail skills in order on a document")
    u.add_argument("document"); u.add_argument("--skills-root", default="guardrails")
    u.add_argument("--model", required=True); u.add_argument("--ledger", required=True)
    u.add_argument("--skills", nargs="*"); u.add_argument("--claims", help="JSON list of ClaimRecord dicts")
    u.add_argument("--report", required=True); u.add_argument("--domain", default=None); _add_provider(u)

    iq = sub.add_parser("inquiry", help="inquiry cycle report: tests, refutations, assertion ceiling per claim")
    iq.add_argument("ledger")

    er = sub.add_parser("eval-record", help="record a skill evaluation (model, date, skill hash, effect) in a registry")
    er.add_argument("judged"); er.add_argument("--skill", required=True); er.add_argument("--skills-root", default="guardrails")
    er.add_argument("--model", required=True); er.add_argument("--judge", required=True)
    er.add_argument("--registry", required=True); er.add_argument("--kappa", type=float)

    ss = sub.add_parser("skill-status", help="measured effect of each skill per model, from the registry")
    ss.add_argument("registry")

    ec = sub.add_parser("export-crate", help="export a ledger as an RO-Crate folder")
    ec.add_argument("ledger"); ec.add_argument("--out", required=True); ec.add_argument("--skills-root")
    ec.add_argument("--name", default="TROPIC-AI evidence ledger")

    ex = sub.add_parser("export", help="export a ledger as W3C PROV-O JSON-LD")
    ex.add_argument("ledger"); ex.add_argument("--out", required=True)

    sub.add_parser("domains", help="list domain packs and their maturity")

    k = sub.add_parser("keygen", help="create an Ed25519 signing key (keep the file private)")
    k.add_argument("path")

    ch = sub.add_parser("check", help="mechanical checks and quarantine report for a ledger (no model needed)")
    ch.add_argument("ledger"); ch.add_argument("--domain", required=True)
    ch.add_argument("--budget", action="store_true", help="also apply the assertion budget (inquiry cycle)")
    ch.add_argument("--narrative"); ch.add_argument("--shadow", action="store_true",
                    help="write advisories to the ledger and never fail")
    ch.add_argument("--key", help="signing key file, to sign the shadow advisory")

    lv = sub.add_parser("ledger", help="verify a ledger or print its head hash")
    lv.add_argument("path"); lv.add_argument("--require-signatures", action="store_true")

    x = p.parse_args(argv)
    if x.cmd == "run":
        n = evals.run(x.skill_dir, x.condition, evals.make_completer(x.provider, x.model, x.base_url), x.out, x.rule,
                      x.runs, x.limit, model=x.model)
        print(f"wrote {n} responses to {x.out}")
    elif x.cmd == "score":
        n = judge.judge_responses(x.responses, x.skills_root, evals.make_completer(x.provider, x.judge_model, x.base_url),
                                  x.out, x.judge_model, x.allow_same_judge)
        print(f"judged {n} responses into {x.out}")
    elif x.cmd == "report":
        rows = judge.read_jsonl(x.judged)
        ag = judge.agreement(rows, x.human_csv) if x.human_csv else None
        print(judge.render_report(judge.aggregate(rows), ag))
    elif x.cmd == "compare":
        print(json.dumps(judge.paired_difference(judge.read_jsonl(x.judged), x.skill, x.x, x.y)))
    elif x.cmd == "human-sample":
        n = judge.export_human_sample(judge.read_jsonl(x.judged), x.skills_root, x.k, x.out)
        print(f"exported {n} rows to {x.out}; fill human_met with a JSON list of true/false per assertion")
    elif x.cmd == "agreement":
        print(json.dumps(judge.agreement(judge.read_jsonl(x.judged), x.human_csv)))
    elif x.cmd == "domains":
        from .domains import list_domains, load_profile
        for n in list_domains():
            pr = load_profile(n)
            print(f"{n:36} {pr.maturity:18} review:{pr.review_status():10} {pr.title}")
    elif x.cmd == "eval-record":
        from .registry import record_evaluation
        sd = Path(x.skills_root) / x.skill
        e = record_evaluation(Ledger(x.registry), judge.read_jsonl(x.judged), x.skill, sd, x.model, x.judge, human_kappa=x.kappa)
        print(f"recorded: effect={e['payload']['effect']} n_cases={e['payload']['n_cases']}")
    elif x.cmd == "skill-status":
        from .registry import skill_status
        for r in skill_status(Ledger(x.registry)):
            print(f"{r['skill']:32} {r['model']:28} {r['effect']:20} diff={r['mean_diff']} ci95={r['ci95']} ({r['ts'][:10]})")
    elif x.cmd == "export-crate":
        from .rocrate import export_crate
        print(f"crate written to {export_crate(x.ledger, x.out, x.name, x.skills_root)}")
    elif x.cmd == "inquiry":
        from .inquiry import inquiry_report
        rep = inquiry_report(Ledger(x.ledger))
        for r in rep["claims"]:
            print(f"{r['claim_id']}: declared={r['declared']} ceiling={r['ceiling']} tests={r['tests']} "
                  f"(falsifying {r['falsifying']}, confirming {r['confirming']}) independent={r['independent_verifiers']} "
                  f"flags={','.join(r['flags']) or '-'}")
        print(f"over-assertion rate: {rep['over_assertion_rate']}")
    elif x.cmd == "export":
        from .export import export
        n = export(x.ledger, x.out)
        print(f"wrote {n} PROV-O nodes to {x.out}")
    elif x.cmd == "keygen":
        from .signing import Signer
        sg = Signer.generate(); sg.save(x.path)
        print(f"key written to {x.path} (mode 600). Public key: {sg.public_hex}\nNever commit the key file.")
    elif x.cmd == "check":
        from .domains import load_profile
        from .governance import quarantine_report, shadow_review
        from .signing import Signer
        prof = load_profile(x.domain)
        led = Ledger(x.ledger, Signer.load(x.key) if x.key else None)
        text = Path(x.narrative).read_text(encoding="utf-8") if x.narrative else ""
        if prof.is_unreviewed:
            print(f"NOTE: pack '{prof.name}' is {prof.maturity}: rules not reviewed by a domain expert.")
        if x.shadow:
            fs = shadow_review(led, prof, text)
            print(f"shadow mode: {len(fs)} advisories written to the ledger; nothing was blocked.")
        for cid, reasons in quarantine_report(led, prof, text, budget=x.budget).items():
            print(f"{cid}: " + ("CLEAR" if not reasons else "QUARANTINED"))
            for r in reasons:
                print(f"   - {r}")
    elif x.cmd == "ledger":
        ok, bad = Ledger(x.path).verify(require_signatures=x.require_signatures)
        print(f"intact: {ok}" + (f" (first bad entry: {bad})" if not ok else ""))
        print(f"head: {Ledger(x.path).head()}")
    elif x.cmd == "audit":
        claims = [ClaimRecord.from_dict(c) for c in json.loads(Path(x.claims).read_text())] if x.claims else None
        res = run_audit(Path(x.document).read_text(encoding="utf-8"), x.skills_root,
                        evals.make_completer(x.provider, x.model, x.base_url), Ledger(x.ledger), x.model, x.skills, claims, domain=x.domain)
        Path(x.report).write_text(render_audit_report(res), encoding="utf-8")
        ok, bad = Ledger(x.ledger).verify()
        print(f"audit written to {x.report}; ledger intact: {ok}")
