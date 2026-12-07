"""Export a ledger as an RO-Crate (https://www.researchobject.org/ro-crate/): a folder with
``ro-crate-metadata.json`` that describes the ledger, its PROV-O export and the skill files used,
so repositories (Zenodo, Dataverse) and workflow tools can read the package.

PASSO A PASSO (PT)
  Etapa 1. python -m tropic_ai export-crate ledger.jsonl --out pasta_crate [--skills-root guardrails] [--name "Título"]
  Etapa 2. A pasta recebe o ledger, o prov.jsonld e o ro-crate-metadata.json, com hash SHA-256 de cada arquivo.
  Etapa 3. Compacte a pasta e publique (por exemplo no Zenodo) junto do hash da cabeça do ledger.

LIMITS: a minimal RO-Crate 1.1 mapping written by a non-specialist; validate with an RO-Crate
validator before depositing. SHA-256 values use a custom property (tropic:sha256) because
schema.org has no field for them.
"""
from __future__ import annotations

import hashlib
import json
import shutil
from datetime import date
from pathlib import Path

from .export import export
from .ledger import Ledger


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def export_crate(ledger_path: str | Path, out_dir: str | Path, name: str = "TROPIC-AI evidence ledger",
                 skills_root: str | Path | None = None, license_url: str = "") -> Path:
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    led = Path(ledger_path)
    shutil.copy2(led, out / "ledger.jsonl")
    export(led, out / "prov.jsonld")
    parts = [{"@id": "ledger.jsonl", "@type": "File", "name": "Hash-chained provenance ledger",
              "encodingFormat": "application/jsonlines", "tropic:sha256": _sha(out / "ledger.jsonl")},
             {"@id": "prov.jsonld", "@type": "File", "name": "W3C PROV-O export of the ledger",
              "encodingFormat": "application/ld+json", "tropic:sha256": _sha(out / "prov.jsonld")}]
    if skills_root:
        sk = out / "skills"; sk.mkdir(exist_ok=True)
        for f in sorted(Path(skills_root).glob("*/SKILL.md")):
            dst = sk / f"{f.parent.name}.SKILL.md"; shutil.copy2(f, dst)
            parts.append({"@id": f"skills/{dst.name}", "@type": "File", "name": f"Skill: {f.parent.name}",
                          "encodingFormat": "text/markdown", "tropic:sha256": _sha(dst)})
    root = {"@id": "./", "@type": "Dataset", "name": name, "datePublished": date.today().isoformat(),
            "description": "Claims, tests and validations recorded by TROPIC-AI, with the skills used.",
            "tropic:ledgerHead": Ledger(led).head(), "hasPart": [{"@id": p["@id"]} for p in parts]}
    if license_url:
        root["license"] = {"@id": license_url}
    doc = {"@context": ["https://w3id.org/ro/crate/1.1/context", {"tropic": "https://example.org/tropic-ai#"}],
           "@graph": [{"@id": "ro-crate-metadata.json", "@type": "CreativeWork",
                       "conformsTo": {"@id": "https://w3id.org/ro/crate/1.1"}, "about": {"@id": "./"}},
                      root, *parts]}
    (out / "ro-crate-metadata.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return out
