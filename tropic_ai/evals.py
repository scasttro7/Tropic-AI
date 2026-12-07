"""Generate responses for the benchmark cases under three conditions (CLI: python -m tropic_ai run).

Conditions follow the ablation design in docs/EVALUATION_SUMMARY.md:
  A  no additional instruction
  B  a single constitutional rule (you must supply it with --rule)
  C  the full SKILL.md as system prompt

Scoring lives in judge.py (separate judge model, human agreement).

This module only GENERATES responses and stores them as JSONL. It does not score them.
Scoring must be done by an evaluator who did not design the skill (see
guardrails/external-testing/PROTOCOL.md). Pass any ``complete(system, prompt) -> str``
callable; ``anthropic_completer`` is provided for convenience.

PASSO A PASSO (PT)
  Etapa 1. load_cases(pasta) lê evals/evals.json do pacote ou da skill.
  Etapa 2. python -m tropic_ai run PASTA --condition A|B|C --model M --out respostas.jsonl gera respostas sem skill (A), com uma regra (B) ou com o SKILL.md completo (C).
  Etapa 3. Repita para cada condição e depois use "score" (juiz separado).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Callable, Optional

Completer = Callable[[Optional[str], str], str]
CONDITIONS = ("A", "B", "C")


def load_cases(skill_dir: str | Path) -> list[dict]:
    path = Path(skill_dir) / "evals" / "evals.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    cases = data["evals"] if isinstance(data, dict) and "evals" in data else data
    for c in cases:
        if "id" not in c or "prompt" not in c:
            raise ValueError(f"{path}: every case needs 'id' and 'prompt'")
    return cases


def system_prompt(condition: str, skill_dir: str | Path, rule: Optional[str] = None) -> Optional[str]:
    if condition == "A":
        return None
    if condition == "B":
        if not rule:
            raise ValueError("condition B needs a constitutional rule (--rule)")
        return rule
    if condition == "C":
        return (Path(skill_dir) / "SKILL.md").read_text(encoding="utf-8")
    raise ValueError(f"unknown condition {condition!r}")


def run(skill_dir: str | Path, condition: str, complete: Completer, out: str | Path,
        rule: Optional[str] = None, runs: int = 1, limit: Optional[int] = None, model: str = "") -> int:
    """Write one JSONL line per (case, run). Returns the number of lines written."""
    system = system_prompt(condition, skill_dir, rule)
    cases = load_cases(skill_dir)[:limit]
    n = 0
    with Path(out).open("a", encoding="utf-8") as fh:
        for case in cases:
            for r in range(1, runs + 1):
                response = complete(system, case["prompt"])
                fh.write(json.dumps({"skill": Path(skill_dir).name, "case_id": case["id"],
                                     "condition": condition, "run": r, "model": model, "response": response},
                                    ensure_ascii=False) + "\n")
                n += 1
    return n


def anthropic_completer(model: str, max_tokens: int = 2000) -> Completer:
    """Completer using the Anthropic API. Needs the ``anthropic`` package and ANTHROPIC_API_KEY."""
    import anthropic  # imported lazily so the rest of the package has no dependency

    client = anthropic.Anthropic()

    def complete(system: Optional[str], prompt: str) -> str:
        kwargs = {"model": model, "max_tokens": max_tokens,
                  "messages": [{"role": "user", "content": prompt}]}
        if system:
            kwargs["system"] = system
        msg = client.messages.create(**kwargs)
        return "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")

    return complete


def openai_compatible_completer(model: str, base_url: str = "http://localhost:11434/v1",
                                api_key_env: str = "OPENAI_API_KEY", max_tokens: int = 2000,
                                timeout: float = 300.0) -> Completer:
    """Completer for any server that speaks the OpenAI chat-completions format.

    Works with local models at no cost (Ollama: http://localhost:11434/v1, LM Studio, llama.cpp
    server, vLLM) and with any hosted provider that offers a compatible endpoint. Uses only the
    standard library, so there is nothing to install. The key is read from the environment
    variable ``api_key_env`` if it is set; local servers usually need none.
    """
    import json as _json
    import os
    import urllib.request

    url = base_url.rstrip("/") + "/chat/completions"
    key = os.environ.get(api_key_env, "")

    def complete(system: Optional[str], prompt: str) -> str:
        messages = ([{"role": "system", "content": system}] if system else []) + [
            {"role": "user", "content": prompt}]
        body = _json.dumps({"model": model, "messages": messages, "max_tokens": max_tokens}).encode()
        headers = {"Content-Type": "application/json"}
        if key:
            headers["Authorization"] = f"Bearer {key}"
        req = urllib.request.Request(url, data=body, headers=headers, method="POST")
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = _json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"] or ""

    return complete


def make_completer(provider: str, model: str, base_url: Optional[str] = None) -> Completer:
    if provider == "anthropic":
        return anthropic_completer(model)
    if provider == "openai-compatible":
        return openai_compatible_completer(model, base_url or "http://localhost:11434/v1")
    raise ValueError(f"unknown provider {provider!r}")
