"""Mechanical pre-filter for cross-section consistency (guardrail skill 6).

Given declared claim records and a narrative text, flag sentences that mention a claim
(via its ``anchor`` phrase) in language stronger than the declared status allows.

LIMITS, stated plainly:
- This is a lexical check. It catches known verbs, not meaning. It will miss paraphrases
  (false negatives) and can flag harmless uses (false positives).
- It does not replace the cross-section-consistency skill, which reasons about the text.
  Use it as a cheap first pass, or as a regression test on documents already audited.
- The vocabularies below are small starting lists in Portuguese, English, Spanish, French, Indonesian, German, Arabic and Mandarin. Extend them.

PASSO A PASSO (PT)
  Etapa 1. Declare as afirmações com um campo anchor (trecho do manuscrito que as menciona).
  Etapa 2. Passe afirmações e texto a lint(); ele sinaliza frases mais fortes que o status declarado (prova, identidade, causa).
  Etapa 3. Trate cada sinalização como candidata a revisão humana, não como veredito.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable

from .ledger import STATUS_RANK, ClaimRecord, EpistemicStatus

IDENTITY_VERBS = [
    r"reproduz\w*", r"reproduces?", r"reproduced", r"é idêntic[oa]", r"são idêntic[oa]s",
    r"is identical to", r"are identical to", r"is the same as", r"é o mesmo que", r"repete\w*",
]
PROOF_VERBS = [
    r"prova\w* que", r"comprova\w*", r"demonstra\w* conclusivamente", r"estabelece\w* definitivamente",
    r"proves?", r"proved", r"demonstrates? conclusively", r"definitively establishes?",
]
CAUSAL_VERBS = [
    r"causa\w*", r"provoca\w*", r"leva\w* a", r"resulta\w* em", r"impulsiona\w*",
    r"causes?", r"caused", r"leads? to", r"drives?", r"results? in",
]

# Spanish, French and Indonesian starting lists (Congo basin and Kalimantan users, and Latin America).
IDENTITY_VERBS += [r"es id[ée]ntic[oa]", r"son id[ée]ntic[oa]s", r"es lo mismo que", r"est identique [àa]",
                   r"sont identiques", r"identik dengan", r"sama persis dengan"]
PROOF_VERBS += [r"prueba que", r"demuestra\w* de forma concluyente", r"prouve que", r"d[ée]montre\w* de fa[cç]on concluante",
                r"membuktikan", r"terbukti secara pasti"]
CAUSAL_VERBS += [r"provoca\w*", r"conduce a", r"resulta en", r"provoque\w*", r"conduit [àa]", r"entra[iî]ne\w*",
                 r"cause\w*", r"menyebabkan", r"mengakibatkan"]

# German (DE), Arabic (AR) and Mandarin (ZH) starting lists. Written by a non-native author:
# have a native scientist review them. Chinese has no spaces, so its terms are matched without
# word boundaries (CJK_*). Arabic may carry attached prefixes (e.g. wa-, fa-); a small prefix is allowed.
IDENTITY_VERBS += [r"ist identisch mit", r"sind identisch mit", r"ist dasselbe wie", r"reproduziert",
                   r"[وف]?يطابق", r"[وف]?يتطابق مع", r"[وف]?هو نفسه", r"[وف]?مطابق ل"]
PROOF_VERBS += [r"beweist", r"belegt eindeutig", r"zeigt zweifelsfrei", r"weist definitiv nach",
                r"[وف]?يثبت أن", r"[وف]?أثبت", r"[وف]?يبرهن", r"[وف]?يؤكد بشكل قاطع"]
CAUSAL_VERBS += [r"verursacht\w*", r"f[üu]hrt zu", r"bewirkt", r"l[öo]st \w+ aus", r"ist ursächlich für",
                 r"[وف]?يسبب", r"[وف]?تسبب", r"[وف]?يتسبب في", r"[وف]?يؤدي إلى", r"[وف]?أدى إلى"]
CJK_IDENTITY = ["完全相同", "完全一致", "等同于", "就是同一个", "与.{0,12}相同"]
CJK_PROOF = ["证明了", "证明", "证实", "确凿地表明", "毫无疑问地表明"]
CJK_CAUSAL = ["导致", "引起", "造成", "致使", "使得"]

PROOF_STATUSES = {EpistemicStatus.PROVEN, EpistemicStatus.PROVEN_CONDITIONALLY}
IDENTITY_SENSITIVE = {EpistemicStatus.SUPPORTED_BY_ANALOGY, EpistemicStatus.SUPPORTED_BY_HEURISTIC,
                      EpistemicStatus.CONJECTURED, EpistemicStatus.WIDELY_BELIEVED}


@dataclass(frozen=True)
class Finding:
    claim_id: str
    label: str  # vocabulary of the cross-section-consistency skill
    sentence: str
    reason: str


class _Either:
    """Search with a word-bounded pattern (alphabetic scripts) or an unbounded one (Chinese)."""
    def __init__(self, patterns: list[str], cjk: list[str]):
        self.a = re.compile(r"(?<!\w)(?:" + "|".join(patterns) + r")(?!\w)", re.IGNORECASE)
        self.b = re.compile("|".join(cjk))

    def search(self, text: str):
        return self.a.search(text) or self.b.search(text)


_IDENTITY = _Either(IDENTITY_VERBS, CJK_IDENTITY)
_PROOF = _Either(PROOF_VERBS, CJK_PROOF)
_CAUSAL = _Either(CAUSAL_VERBS, CJK_CAUSAL)


def split_sentences(text: str) -> list[str]:
    # also splits after Chinese/Arabic sentence marks
    return [s.strip() for s in re.split(r"(?<=[.!?؟])\s+|(?<=[。！？])|\n+", text) if s.strip()]


def lint_document(claims: Iterable[ClaimRecord], narrative: str) -> list[Finding]:
    """Return findings for sentences that overstate a claim's declared status."""
    findings: list[Finding] = []
    sentences = split_sentences(narrative)
    for rec in claims:
        anchor = rec.anchor.strip().lower()
        if not anchor:
            continue
        for sent in sentences:
            if anchor not in sent.lower():
                continue
            if rec.status in IDENTITY_SENSITIVE and (m := _IDENTITY.search(sent)):
                findings.append(Finding(rec.claim_id, "identity-from-analogy", sent,
                    f"'{m.group(0)}' asserts identity, but the declared status is {rec.status.value}."))
            if rec.status not in PROOF_STATUSES and (m := _PROOF.search(sent)):
                findings.append(Finding(rec.claim_id, "inflation", sent,
                    f"'{m.group(0)}' asserts proof, but the declared status is {rec.status.value}."))
            if rec.relation == "associational" and (m := _CAUSAL.search(sent)):
                findings.append(Finding(rec.claim_id, "causal-from-correlational", sent,
                    f"'{m.group(0)}' implies causation, but the relation is declared associational."))
    return findings
