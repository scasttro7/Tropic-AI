"""Claim records and an append-only, hash-chained provenance ledger.

A ClaimRecord carries the TROPIC-AI traceability chain
CLAIM -> SOURCE -> DATA -> METHOD -> SCALE -> PERIOD -> UNCERTAINTY -> INTERPRETATION
plus a declared epistemic status (vocabulary of the heuristic-proof-boundary skill).

The ledger is a JSONL file. Each entry stores the SHA-256 of its own content and of the
previous entry, so any later edit of a past entry is detectable with ``Ledger.verify``.
This gives tamper evidence, not secrecy and not a trusted timestamp.

PASSO A PASSO (PT)
  Etapa 1. Crie um ClaimRecord com a afirmação, o status declarado e os campos da cadeia (fonte, dado, método...).
  Etapa 2. Abra um Ledger(caminho) e chame record_claim(registro, actor="seu-nome"). Cada linha recebe um hash que encadeia com a anterior.
  Etapa 3. Quando uma pessoa conferir a afirmação, chame record_human_validation(claim_id, validator="nome"). Sem isso a afirmação fica em quarentena.
  Etapa 4. Chame ledger.verify() para detectar alteração; ledger.head() devolve o hash final, que pode ser publicado (Release, Zenodo) para datar o registro.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Iterator, Optional


class EpistemicStatus(str, Enum):
    PROVEN = "proven"
    PROVEN_CONDITIONALLY = "proven-conditionally"
    VERIFIED_COMPUTATIONALLY = "verified-computationally"
    EMPIRICALLY_SUPPORTED = "empirically-supported"
    EMPIRICALLY_REPLICATED = "empirically-replicated"
    SUPPORTED_BY_HEURISTIC = "supported-by-heuristic"
    SUPPORTED_BY_ANALOGY = "supported-by-analogy"
    WIDELY_BELIEVED = "widely-believed"
    CONJECTURED = "conjectured"
    UNKNOWN = "unknown"
    FALSE = "false"


# Ordinal strength, used only to compare a declared status with the language of the text.
# It is a convenience ordering for linting, not a claim that the statuses form a scale.
STATUS_RANK = {
    EpistemicStatus.FALSE: 0,
    EpistemicStatus.UNKNOWN: 1,
    EpistemicStatus.CONJECTURED: 2,
    EpistemicStatus.WIDELY_BELIEVED: 3,
    EpistemicStatus.SUPPORTED_BY_ANALOGY: 4,
    EpistemicStatus.SUPPORTED_BY_HEURISTIC: 5,
    EpistemicStatus.EMPIRICALLY_SUPPORTED: 6,
    EpistemicStatus.EMPIRICALLY_REPLICATED: 7,
    EpistemicStatus.VERIFIED_COMPUTATIONALLY: 8,
    EpistemicStatus.PROVEN_CONDITIONALLY: 9,
    EpistemicStatus.PROVEN: 10,
}

CHAIN_FIELDS = ("claim", "source", "data", "method", "scale", "period", "uncertainty", "interpretation")


@dataclass
class ClaimRecord:
    claim_id: str
    claim: str
    status: EpistemicStatus
    source: str = ""
    data: str = ""
    method: str = ""
    scale: str = ""
    period: str = ""
    uncertainty: str = ""
    interpretation: str = ""
    relation: str = "unspecified"  # e.g. "associational", "causal", "structural-analogy"
    anchor: str = ""  # phrase used to find the claim in narrative text (see consistency.py)
    human_validated: bool = False
    validator: str = ""
    domain: str = "tropical"  # name of the domain pack whose chain applies (see domains.py)
    extra: dict = field(default_factory=dict)  # domain-specific chain fields, e.g. {"db_version": "..."}

    def get_field(self, name: str) -> str:
        """Value of a core field or of a domain-specific one stored in ``extra``."""
        if name in self.__dataclass_fields__ and name != "extra":
            return str(getattr(self, name))
        return str(self.extra.get(name, ""))

    def missing_fields(self, profile=None) -> list[str]:
        """Required chain fields that are empty. An incomplete chain is reported, never silently filled.

        ``profile`` is a ``domains.DomainProfile``; without it the tropical chain is used.
        """
        required = profile.required_fields if profile is not None else CHAIN_FIELDS
        return [f for f in required if not self.get_field(f).strip()]

    def to_dict(self) -> dict:
        d = asdict(self)
        d["status"] = self.status.value
        return d

    @classmethod
    def from_dict(cls, d: dict) -> "ClaimRecord":
        d = dict(d)
        d["status"] = EpistemicStatus(d["status"])
        return cls(**d)


def _canonical(obj: dict) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def _digest(body: dict) -> str:
    return hashlib.sha256(_canonical(body).encode("utf-8")).hexdigest()


GENESIS = "0" * 64


class Ledger:
    """Append-only JSONL ledger with a SHA-256 hash chain."""

    def __init__(self, path: str | Path, signer=None):
        self.path = Path(path)
        self.signer = signer  # optional signing.Signer; entries are then Ed25519-signed

    def _entries(self) -> Iterator[dict]:
        if not self.path.exists():
            return
        with self.path.open(encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line:
                    yield json.loads(line)

    def _last_hash(self) -> str:
        last = GENESIS
        for e in self._entries():
            last = e["hash"]
        return last

    def append(self, event_type: str, payload: dict, actor: str, ts: Optional[str] = None) -> dict:
        body = {
            "type": event_type,
            "actor": actor,
            "ts": ts or datetime.now(timezone.utc).isoformat(),
            "payload": payload,
            "prev_hash": self._last_hash(),
        }
        entry = {**body, "hash": _digest(body)}
        if self.signer is not None:
            entry["pub"] = self.signer.public_hex
            entry["sig"] = self.signer.sign(entry["hash"])
        with self.path.open("a", encoding="utf-8") as fh:
            fh.write(_canonical(entry) + "\n")
        return entry

    def record_claim(self, rec: ClaimRecord, actor: str, ts: Optional[str] = None) -> dict:
        return self.append("claim", rec.to_dict(), actor, ts)

    def record_human_validation(self, claim_id: str, validator: str, note: str = "", ts: Optional[str] = None) -> dict:
        """A person signs off on a claim. Validation is its own event, never an edit of the claim."""
        return self.append("human_validation", {"claim_id": claim_id, "note": note}, validator, ts)

    def head(self) -> str:
        """Hash of the latest entry. Publishing it somewhere dated (a release, a DOI record)
        anchors the whole ledger in time, which the signature alone does not do."""
        return self._last_hash()

    def verify(self, require_signatures: bool = False,
               trusted_keys: Optional[set] = None) -> tuple[bool, Optional[int]]:
        """Return (True, None) if the chain is intact, else (False, index_of_first_bad_entry).

        Signed entries are always checked. ``require_signatures`` also rejects unsigned entries;
        ``trusted_keys`` (hex public keys) rejects entries signed by any other key.
        """
        from .signing import verify_signature
        prev = GENESIS
        for i, e in enumerate(self._entries()):
            body = {k: e[k] for k in ("type", "actor", "ts", "payload", "prev_hash")}
            if e["prev_hash"] != prev or e["hash"] != _digest(body):
                return False, i
            if "sig" in e:
                if not verify_signature(e.get("pub", ""), e["hash"], e["sig"]):
                    return False, i
                if trusted_keys is not None and e["pub"] not in trusted_keys:
                    return False, i
            elif require_signatures or trusted_keys is not None:
                return False, i
            prev = e["hash"]
        return True, None

    def claims(self) -> dict[str, ClaimRecord]:
        """Latest record per claim_id, with human_validated set only by a validation event."""
        out: dict[str, ClaimRecord] = {}
        for e in self._entries():
            if e["type"] == "claim":
                rec = ClaimRecord.from_dict(e["payload"])
                rec.human_validated = False
                rec.validator = ""
                out[rec.claim_id] = rec
            elif e["type"] == "human_validation":
                cid = e["payload"]["claim_id"]
                if cid in out:
                    out[cid].human_validated = True
                    out[cid].validator = e["actor"]
        return out
