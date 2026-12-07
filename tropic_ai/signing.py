"""Ed25519 signing for ledger entries.

What a signature gives you: the entry was produced by the holder of a given private key and
was not altered afterwards. What it does NOT give you: a trusted time. For time, publish the
ledger head hash (``Ledger.head()``) somewhere that dates it, such as a tagged release or a
Zenodo record, or use an RFC 3161 / OpenTimestamps service.

Needs the optional ``cryptography`` package (``pip install tropic-ai[sign]``).

PASSO A PASSO (PT)
  Etapa 1. pip install tropic-ai[sign] (instala a biblioteca cryptography, opcional).
  Etapa 2. python -m tropic_ai keygen minha.key cria a chave privada (arquivo só seu; nunca suba ao GitHub, o .gitignore já ignora *.key).
  Etapa 3. Signer.load("minha.key") e passe a Ledger(caminho, signer=...): cada entrada passa a ser assinada.
  Etapa 4. Ledger.verify(require_signatures=True, trusted_keys=[...]) confere assinaturas.
"""
from __future__ import annotations

import os
from pathlib import Path


def _crypto():
    try:
        from cryptography.hazmat.primitives.asymmetric import ed25519
        from cryptography.hazmat.primitives import serialization
    except ImportError as exc:  # pragma: no cover
        raise ImportError("signing needs the 'cryptography' package: pip install tropic-ai[sign]") from exc
    return ed25519, serialization


class Signer:
    def __init__(self, private_key):
        self._key = private_key
        ed, ser = _crypto()
        self.public_hex = private_key.public_key().public_bytes(
            ser.Encoding.Raw, ser.PublicFormat.Raw).hex()

    @classmethod
    def generate(cls) -> "Signer":
        ed, _ = _crypto()
        return cls(ed.Ed25519PrivateKey.generate())

    @classmethod
    def load(cls, path: str | Path) -> "Signer":
        ed, _ = _crypto()
        raw = bytes.fromhex(Path(path).read_text().strip())
        return cls(ed.Ed25519PrivateKey.from_private_bytes(raw))

    def save(self, path: str | Path) -> None:
        """Write the private key (hex) with owner-only permissions. Never commit this file."""
        _, ser = _crypto()
        raw = self._key.private_bytes(ser.Encoding.Raw, ser.PrivateFormat.Raw, ser.NoEncryption())
        p = Path(path)
        fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w") as fh:
            fh.write(raw.hex() + "\n")

    def sign(self, message_hex: str) -> str:
        return self._key.sign(message_hex.encode("ascii")).hex()


def verify_signature(public_hex: str, message_hex: str, signature_hex: str) -> bool:
    ed, _ = _crypto()
    try:
        ed.Ed25519PublicKey.from_public_bytes(bytes.fromhex(public_hex)).verify(
            bytes.fromhex(signature_hex), message_hex.encode("ascii"))
        return True
    except Exception:
        return False
