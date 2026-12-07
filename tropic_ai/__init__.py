"""TROPIC-AI utilities: provenance ledger, mechanical consistency lint, eval runner.

These are small, deterministic helpers that support the guardrail skills in
``guardrails/``. They do not replace the skills and they are not the wider
AI-for-Science evidence-integration pipeline, which is still a proposal.
"""
from .ledger import ClaimRecord, EpistemicStatus, Ledger, STATUS_RANK
from .consistency import Finding, lint_document
from .domains import DomainProfile, list_domains, load_profile
from .governance import Quarantined, gate, quarantine_report, shadow_review

__all__ = ["ClaimRecord", "EpistemicStatus", "Ledger", "STATUS_RANK", "Finding", "lint_document",
           "DomainProfile", "list_domains", "load_profile", "Quarantined", "gate", "quarantine_report",
           "shadow_review"]
__version__ = "0.8.0"
