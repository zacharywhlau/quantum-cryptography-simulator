"""ML-DSA (Module-Lattice Digital Signature Algorithm) via liboqs.

Formerly known as Dilithium.  Provides post-quantum digital signatures at
NIST security levels 2 (ML-DSA-44), 3 (ML-DSA-65), and 5 (ML-DSA-87).

Requires the liboqs native C library and liboqs-python wrapper.
"""

from __future__ import annotations

from typing import NamedTuple


class SigKeyPair(NamedTuple):
    public_key: bytes
    secret_key: bytes


def _import_oqs():
    """Lazily import oqs, returning the module or raising RuntimeError."""
    try:
        import oqs
        return oqs
    except (ImportError, RuntimeError, SystemExit, OSError) as exc:
        raise RuntimeError(
            "liboqs is not installed or could not be loaded. "
            "Install with: pip install liboqs-python "
            "and ensure the liboqs native C library is on your library path."
        ) from exc


def is_available() -> bool:
    """Return True if the liboqs backend is usable."""
    try:
        _import_oqs()
        return True
    except RuntimeError:
        return False


def sig_keygen(name: str = "ML-DSA-65") -> SigKeyPair:
    """Generate an ML-DSA key pair."""
    oqs = _import_oqs()
    with oqs.Signature(name) as sig:
        pk = sig.generate_keypair()
        sk = sig.export_secret_key()
    return SigKeyPair(public_key=pk, secret_key=sk)


def sig_sign(secret_key: bytes, message: bytes, name: str = "ML-DSA-65") -> bytes:
    """Sign *message* with ML-DSA."""
    oqs = _import_oqs()
    with oqs.Signature(name, secret_key) as sig:
        signature = sig.sign(message)
    return signature


def sig_verify(
    public_key: bytes,
    message: bytes,
    signature: bytes,
    name: str = "ML-DSA-65",
) -> bool:
    """Verify an ML-DSA signature. Returns True if valid, False otherwise."""
    oqs = _import_oqs()
    with oqs.Signature(name) as sig:
        return sig.verify(message, signature, public_key)
