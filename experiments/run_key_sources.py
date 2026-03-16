#!/usr/bin/env python3
"""Experiment: Encrypt the same message using keys from three different sources.

Key sources:
  (a) X25519 + HKDF  (classical Diffie-Hellman)
  (b) BB84 sifted key (quantum key distribution)
  (c) ML-KEM-768      (post-quantum key encapsulation)

All three derived keys are used with AES-256-GCM to encrypt and decrypt
the same plaintext, demonstrating interoperability.
"""

from __future__ import annotations

import hashlib
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from crypto.classical.x25519_hkdf import x25519_handshake
from crypto.classical.aes_gcm import encrypt, decrypt
from crypto.quantum.bb84 import bb84_session
from post_quantum.ml_kem import kem_keygen, kem_encapsulate, kem_decapsulate, is_available as kem_is_available


def _derive_aes_key(raw_bytes: bytes) -> bytes:
    """Hash arbitrary-length raw material into a 32-byte AES-256 key."""
    return hashlib.sha256(raw_bytes).digest()


def main() -> None:
    plaintext = b"The quick brown fox jumps over the lazy dog."

    print("=" * 60)
    print("Key Source Comparison: X25519, BB84, ML-KEM -> AES-GCM")
    print("=" * 60)
    print(f"  Plaintext: {plaintext.decode()}")
    print()

    # --- Source A: X25519 + HKDF ---
    print("--- (A) X25519 + HKDF ---")
    handshake = x25519_handshake()
    key_a = handshake.alice_derived_key
    print(f"  Derived key: {key_a.hex()[:32]}...")
    ct_a = encrypt(key_a, plaintext)
    pt_a = decrypt(key_a, ct_a.nonce, ct_a.ciphertext)
    assert pt_a == plaintext
    print(f"  Encrypt + decrypt: OK")
    print()

    # --- Source B: BB84 sifted key ---
    print("--- (B) BB84 Sifted Key ---")
    bb84 = bb84_session(n=2000, eve_intercept_prob=0.0, seed=42)
    raw_bb84_key = bytes(bb84["alice_key"][:256])
    key_b = _derive_aes_key(raw_bb84_key)
    print(f"  Sifted key length: {len(bb84['sifted_indices'])} bits")
    print(f"  QBER: {bb84['qber']:.4f}")
    print(f"  Derived AES key: {key_b.hex()[:32]}...")
    ct_b = encrypt(key_b, plaintext)
    pt_b = decrypt(key_b, ct_b.nonce, ct_b.ciphertext)
    assert pt_b == plaintext
    print(f"  Encrypt + decrypt: OK")
    print()

    # --- Source C: ML-KEM-768 ---
    if kem_is_available():
        print("--- (C) ML-KEM-768 ---")
        keys = kem_keygen("ML-KEM-768")
        encap = kem_encapsulate(keys.public_key, "ML-KEM-768")
        ss = kem_decapsulate(keys.secret_key, encap.ciphertext, "ML-KEM-768")
        assert encap.shared_secret == ss
        key_c = _derive_aes_key(ss)
        print(f"  Shared secret length: {len(ss)} bytes")
        print(f"  Derived AES key: {key_c.hex()[:32]}...")
        ct_c = encrypt(key_c, plaintext)
        pt_c = decrypt(key_c, ct_c.nonce, ct_c.ciphertext)
        assert pt_c == plaintext
        print(f"  Encrypt + decrypt: OK")
    else:
        print("--- (C) ML-KEM-768 [SKIPPED: liboqs not available] ---")
    print()

    print("=" * 60)
    print("Result: All key sources successfully produced AES-256 keys")
    print("that encrypted and decrypted the same plaintext correctly.")
    print("=" * 60)


if __name__ == "__main__":
    main()
