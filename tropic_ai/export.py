"""Export a ledger to open standards so other tools can read it: W3C PROV-O as JSON-LD.

PASSO A PASSO (PT)
  Etapa 1. python -m tropic_ai export ledger.jsonl --out prov.jsonld
  Etapa 2. Cada afirmação vira uma prov:Entity; cada registro vira prov:Activity; quem registrou ou
           validou vira prov:Agent; a validação humana liga a afirmação a quem a validou.
  Etapa 3. O arquivo pode ser empacotado em um RO-Crate ou publicado junto do hash da cabeça do ledger.

LIMITS: this is a minimal mapping written by a non-specialist in semantic web standards. It carries the
claim text, declared status, domain and the hash chain; it does not encode the full chain fields as
formal ontology terms (they go in a tropic:chain literal). Have it reviewed before relying on it.
"""
from __future__ import annotations

import json
from pathlib import Path

from .ledger import Ledger

CONTEXT = {
    "prov": "http://www.w3.org/ns/prov#",
    "tropic": "https://example.org/tropic-ai#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
}


def to_prov_jsonld(ledger: Ledger) -> dict:
    graph: list[dict] = []
    agents: set[str] = set()
    for i, e in enumerate(ledger._entries()):
        agents.add(e["actor"])
        act = {"@id": f"tropic:activity/{e['hash'][:16]}", "@type": "prov:Activity",
               "tropic:eventType": e["type"], "prov:startedAtTime": e["ts"],
               "prov:wasAssociatedWith": {"@id": f"tropic:agent/{e['actor']}"},
               "tropic:entryHash": e["hash"], "tropic:prevHash": e["prev_hash"], "tropic:index": i}
        if "sig" in e:
            act["tropic:signature"] = e["sig"]; act["tropic:publicKey"] = e["pub"]
        p = e["payload"]
        if e["type"] == "claim":
            ent = {"@id": f"tropic:claim/{p['claim_id']}/{e['hash'][:16]}", "@type": "prov:Entity",
                   "tropic:claimId": p["claim_id"], "tropic:claimText": p.get("claim", ""),
                   "tropic:status": p.get("status", ""), "tropic:domain": p.get("domain", ""),
                   "tropic:chain": {k: v for k, v in p.items() if k not in ("claim_id", "claim", "status", "domain")},
                   "prov:wasGeneratedBy": {"@id": act["@id"]}}
            graph.append(ent)
        elif e["type"] == "human_validation":
            act["tropic:validatesClaim"] = p["claim_id"]
            act["tropic:note"] = p.get("note", "")
        graph.append(act)
    for a in sorted(agents):
        graph.append({"@id": f"tropic:agent/{a}", "@type": "prov:Agent", "tropic:name": a})
    return {"@context": CONTEXT, "@graph": graph}


def export(ledger_path: str | Path, out: str | Path) -> int:
    doc = to_prov_jsonld(Ledger(ledger_path))
    Path(out).write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return len(doc["@graph"])
