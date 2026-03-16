"""Tests for classical cryptography modules."""

from __future__ import annotations

import os

import pytest

from crypto.classical.rsa import generate_keys, encrypt, decrypt
from crypto.classical.x25519_hkdf import x25519_handshake
from crypto.classical import aes_gcm


class TestAESGCM:
    def test_encrypt_decrypt_round_trip(self):
        key = os.urandom(32)
        plaintext = b"hello quantum world"
        result = aes_gcm.encrypt(key, plaintext)
        recovered = aes_gcm.decrypt(key, result.nonce, result.ciphertext)
        assert recovered == plaintext

    def test_encrypt_decrypt_with_aad(self):
        key = os.urandom(32)
        plaintext = b"authenticated message"
        aad = b"metadata"
        result = aes_gcm.encrypt(key, plaintext, aad=aad)
        recovered = aes_gcm.decrypt(key, result.nonce, result.ciphertext, aad=aad)
        assert recovered == plaintext

    def test_empty_plaintext(self):
        key = os.urandom(32)
        result = aes_gcm.encrypt(key, b"")
        recovered = aes_gcm.decrypt(key, result.nonce, result.ciphertext)
        assert recovered == b""

    def test_wrong_key_raises(self):
        key = os.urandom(32)
        wrong_key = os.urandom(32)
        result = aes_gcm.encrypt(key, b"secret")
        with pytest.raises(Exception):
            aes_gcm.decrypt(wrong_key, result.nonce, result.ciphertext)

    def test_wrong_aad_raises(self):
        key = os.urandom(32)
        result = aes_gcm.encrypt(key, b"secret", aad=b"correct")
        with pytest.raises(Exception):
            aes_gcm.decrypt(key, result.nonce, result.ciphertext, aad=b"wrong")

    def test_different_key_sizes(self):
        for key_len in (16, 24, 32):
            key = os.urandom(key_len)
            result = aes_gcm.encrypt(key, b"test")
            assert aes_gcm.decrypt(key, result.nonce, result.ciphertext) == b"test"


class TestRSA:
    def test_encrypt_decrypt_round_trip(self):
        keys = generate_keys(bits=2048)
        plaintext = b"RSA test message"
        ct = encrypt(plaintext, keys.public_key)
        recovered = decrypt(ct, keys.private_key)
        assert recovered == plaintext

    def test_small_key(self):
        keys = generate_keys(bits=1024)
        plaintext = b"tiny"
        ct = encrypt(plaintext, keys.public_key)
        recovered = decrypt(ct, keys.private_key)
        assert recovered == plaintext

    def test_decrypt_with_wrong_key_raises(self):
        keys1 = generate_keys(bits=2048)
        keys2 = generate_keys(bits=2048)
        ct = encrypt(b"secret", keys1.public_key)
        with pytest.raises(Exception):
            decrypt(ct, keys2.private_key)


class TestX25519:
    def test_both_sides_derive_same_key(self):
        result = x25519_handshake()
        assert len(result.alice_derived_key) == 32
        assert result.alice_derived_key == result.bob_derived_key

    def test_different_sessions_produce_different_keys(self):
        r1 = x25519_handshake()
        r2 = x25519_handshake()
        assert r1.alice_derived_key != r2.alice_derived_key

    def test_custom_key_length(self):
        result = x25519_handshake(key_length=16)
        assert len(result.alice_derived_key) == 16
        assert result.alice_derived_key == result.bob_derived_key
