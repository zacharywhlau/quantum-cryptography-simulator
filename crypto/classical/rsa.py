"""Educational RSA implementation using small key sizes.

WARNING: This is for learning only.  Real RSA uses >= 2048-bit keys and
is vulnerable to Shor's algorithm on a sufficiently large quantum computer.
"""

from __future__ import annotations

from typing import NamedTuple

from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes


class RSAKeyPair(NamedTuple):
    public_key: rsa.RSAPublicKey
    private_key: rsa.RSAPrivateKey


def generate_keys(bits: int = 2048) -> RSAKeyPair:
    """Generate an RSA key pair.  *bits* must be >= 1024."""
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=bits)
    return RSAKeyPair(
        public_key=private_key.public_key(),
        private_key=private_key,
    )


def encrypt(plaintext: bytes, public_key: rsa.RSAPublicKey) -> bytes:
    """Encrypt *plaintext* with RSA-OAEP + SHA-256."""
    return public_key.encrypt(
        plaintext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )


def decrypt(ciphertext: bytes, private_key: rsa.RSAPrivateKey) -> bytes:
    """Decrypt *ciphertext* with RSA-OAEP + SHA-256."""
    return private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )
