"""ML-KEM (Module-Lattice Key Encapsulation Mechanism) via liboqs.

Formerly known as Kyber.  Provides post-quantum key encapsulation at
NIST security levels 1 (ML-KEM-512), 3 (ML-KEM-768), and 5 (ML-KEM-1024).

Requires the liboqs native C library and liboqs-python wrapper.
Install: ``pip install liboqs-python`` and ``brew install liboqs`` (macOS)
         or build liboqs from source with BUILD_SHARED_LIBS=ON.
"""

from __future__ import annotations

from typing import NamedTuple


class KEMKeyPair(NamedTuple):
    public_key: bytes
    secret_key: bytes


class EncapsulationResult(NamedTuple):
    ciphertext: bytes
    shared_secret: bytes


def _import_oqs():
    """Lazily import oqs, returning the module or raising RuntimeError."""
    try:
        import oqs
        return oqs
    except (ImportError, RuntimeError, SystemExit, OSError) as exc:
        raise RuntimeError(
            "liboqs is not installed or could not be loaded. "
            "Install with: pip install liboqs-python "
            "and ensure the liboqs native C library is on your library path. "
            "On macOS: brew install liboqs (may need BUILD_SHARED_LIBS=ON)."
        ) from exc


def is_available() -> bool:
    """Return True if the liboqs backend is usable."""
    try:
        _import_oqs()
        return True
    except RuntimeError:
        return False


def kem_keygen(name: str = "ML-KEM-768") -> KEMKeyPair:
    """Generate an ML-KEM key pair.

    Parameters
    ----------
    name : str
        Algorithm name (e.g. "ML-KEM-512", "ML-KEM-768", "ML-KEM-1024").
    """
    oqs = _import_oqs()
    with oqs.KeyEncapsulation(name) as kem:
        pk = kem.generate_keypair()
        sk = kem.export_secret_key()
    return KEMKeyPair(public_key=pk, secret_key=sk)


def kem_encapsulate(public_key: bytes, name: str = "ML-KEM-768") -> EncapsulationResult:
    """Encapsulate: produce a ciphertext and shared secret from a public key."""
    oqs = _import_oqs()
    with oqs.KeyEncapsulation(name) as kem:
        ct, ss = kem.encap_secret(public_key)
    return EncapsulationResult(ciphertext=ct, shared_secret=ss)


def kem_decapsulate(
    secret_key: bytes,
    ciphertext: bytes,
    name: str = "ML-KEM-768",
) -> bytes:
    """Decapsulate: recover the shared secret from ciphertext + secret key."""
    oqs = _import_oqs()
    with oqs.KeyEncapsulation(name, secret_key) as kem:
        ss = kem.decap_secret(ciphertext)
    return ss
