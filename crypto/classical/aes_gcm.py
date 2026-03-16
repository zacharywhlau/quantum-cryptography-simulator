"""AES-GCM authenticated encryption and decryption."""

from __future__ import annotations

import os
from typing import NamedTuple

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


class AESGCMCiphertext(NamedTuple):
    nonce: bytes
    ciphertext: bytes


def encrypt(
    key: bytes,
    plaintext: bytes,
    aad: bytes | None = None,
) -> AESGCMCiphertext:
    """Encrypt *plaintext* with AES-GCM using a random 12-byte nonce.

    *key* must be 16, 24, or 32 bytes (AES-128, AES-192, AES-256).
    *aad* is optional additional authenticated data.
    """
    nonce = os.urandom(12)
    aesgcm = AESGCM(key)
    ct = aesgcm.encrypt(nonce, plaintext, aad)
    return AESGCMCiphertext(nonce=nonce, ciphertext=ct)


def decrypt(
    key: bytes,
    nonce: bytes,
    ciphertext: bytes,
    aad: bytes | None = None,
) -> bytes:
    """Decrypt *ciphertext* with AES-GCM.

    Raises ``cryptography.exceptions.InvalidTag`` if the key, nonce,
    ciphertext, or AAD don't match.
    """
    aesgcm = AESGCM(key)
    return aesgcm.decrypt(nonce, ciphertext, aad)
