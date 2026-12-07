"""Mechanical scale and period check for evidence about to be combined (tropical pack, general use).

Given claims that a document integrates, flag pairs whose declared SCALE or PERIOD are not
commensurable, unless a bridge is declared in ``extra["bridge"]``.

LIMITS: it reads the declared strings, not the data. Numeric scales ("30 m", "1 km") and a
small ordinal vocabulary are understood; anything else is reported as "unparsed" rather than
guessed. It cannot tell whether a stated bridge is adequate, only that one was stated. The
evidence-commensurability skill does the reasoning; this is the cheap first pass.

PASSO A PASSO (PT)
  Etapa 1. Preencha scale e period em cada afirmação a ser combinada.
  Etapa 2. check_integration(claims) compara pares: escalas que diferem 100x ou mais, níveis organizacionais distantes, períodos sem sobreposição.
  Etapa 3. Se houver ponte declarada (extra["bridge"]), a skill evidence-commensurability decide se ela se sustenta.
"""
from __future__ import annotations

import re
from itertools import combinations
from typing import Iterable, Optional

from .consistency import Finding
from .ledger import ClaimRecord

_UNITS = {"mm": 1e-3, "cm": 1e-2, "m": 1.0, "km": 1e3, "ha": 1e2, "km2": 1e3, "km²": 1e3, "m2": 1.0, "m²": 1.0}
# Ordinal organisational levels (pt/en). Gap >= 2 levels is flagged.
_ORDINAL = [
    ("individual", "indivíduo", "individuo", "respondent"),
    ("household", "domicílio", "domicilio", "família", "familia"),
    ("community", "comunidade", "village"),
    ("territory", "território", "territorio", "reserve", "reserva"),
    ("municipality", "município", "municipio"),
    ("state", "estado", "region", "região", "regiao"),
    ("biome", "bioma", "basin", "bacia"),
    ("global", "planet", "planeta"),
]
NUMERIC_RATIO = 100.0
ORDINAL_GAP = 2


def parse_scale(text: str) -> Optional[tuple]:
    """Return ("num", metres) or ("ord", level_index) or None if not understood."""
    t = text.strip().lower()
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*(km2|km²|km|ha|mm|cm|m2|m²|m)\b", t)
    if m:
        return ("num", float(m.group(1).replace(",", ".")) * _UNITS[m.group(2)])
    for i, names in enumerate(_ORDINAL):
        if any(re.search(rf"(?<!\w){re.escape(n)}(?!\w)", t) for n in names):
            return ("ord", i)
    return None


def parse_period(text: str) -> Optional[tuple]:
    """Return (start_year, end_year) from '2019', '2015-2020' or '2015 a 2020'."""
    ys = [int(y) for y in re.findall(r"(?<!\d)((?:19|20)\d{2})(?!\d)", text)]
    if not ys:
        return None
    return (min(ys), max(ys))


def check_integration(claims: Iterable[ClaimRecord]) -> list[Finding]:
    out: list[Finding] = []
    claims = list(claims)
    for a, b in combinations(claims, 2):
        pid = f"{a.claim_id}|{b.claim_id}"
        bridged = bool(a.extra.get("bridge") or b.extra.get("bridge"))
        note = " A bridge is declared; the evidence-commensurability skill must judge it." if bridged else ""
        sa, sb = parse_scale(a.scale), parse_scale(b.scale)
        if a.scale.strip() and b.scale.strip() and (sa is None or sb is None):
            out.append(Finding(pid, "scale-unparsed", f"{a.scale} / {b.scale}",
                               "scale not understood by the parser; compare it by hand."))
        elif sa and sb:
            if sa[0] == sb[0] == "num" and max(sa[1], sb[1]) / max(min(sa[1], sb[1]), 1e-12) >= NUMERIC_RATIO:
                out.append(Finding(pid, "scale-mismatch", f"{a.scale} / {b.scale}",
                                   f"scales differ by >= {NUMERIC_RATIO:g}x.{note}"))
            elif sa[0] == sb[0] == "ord" and abs(sa[1] - sb[1]) >= ORDINAL_GAP:
                out.append(Finding(pid, "scale-mismatch", f"{a.scale} / {b.scale}",
                                   f"organisational levels {abs(sa[1] - sb[1])} steps apart.{note}"))
            elif sa[0] != sb[0]:
                out.append(Finding(pid, "scale-unparsed", f"{a.scale} / {b.scale}",
                                   "one scale is numeric and the other ordinal; compare by hand."))
        pa, pb = parse_period(a.period), parse_period(b.period)
        if pa and pb and (pa[1] < pb[0] or pb[1] < pa[0]):
            gap = max(pb[0] - pa[1], pa[0] - pb[1])
            out.append(Finding(pid, "period-mismatch", f"{a.period} / {b.period}",
                               f"periods do not overlap (gap {gap} years).{note}"))
    return out
