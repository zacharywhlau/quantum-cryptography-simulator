"""X25519 Diffie-Hellman key exchange with HKDF key derivation."""

from __future__ import annotations

from typing import NamedTuple

from cryptography.hazmat.primitives.asymmetric.x25519 import (
    X25519PrivateKey,
    X25519PublicKey,
)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes


class HandshakeResult(NamedTuple):
    alice_derived_key: bytes
    bob_derived_key: bytes


def x25519_handshake(
    info: bytes = b"quantum-crypto-session",
    key_length: int = 32,
) -> HandshakeResult:
    """Simulate a complete X25519 + HKDF key agreement.

    Both parties generate ephemeral X25519 keys, exchange public keys,
    compute a shared secret, then derive a symmetric key via HKDF-SHA256.

    Returns derived keys for both sides (they should be identical).
    """
    alice_private = X25519PrivateKey.generate()
    bob_private = X25519PrivateKey.generate()

    alice_shared = alice_private.exchange(bob_private.public_key())
    bob_shared = bob_private.exchange(alice_private.public_key())

    def _derive(shared_secret: bytes) -> bytes:
        return HKDF(
            algorithm=hashes.SHA256(),
            length=key_length,
            salt=None,
            info=info,
        ).derive(shared_secret)

    return HandshakeResult(
        alice_derived_key=_derive(alice_shared),
        bob_derived_key=_derive(bob_shared),
    )
