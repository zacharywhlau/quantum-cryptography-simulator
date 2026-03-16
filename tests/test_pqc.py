"""Tests for post-quantum cryptography modules (ML-KEM, ML-DSA).

These tests require liboqs to be installed. They are automatically
skipped if the library is not available.
"""

from __future__ import annotations

import pytest

from post_quantum import ml_kem, ml_dsa


def _oqs_available() -> bool:
    """Check availability without triggering slow install attempts."""
    try:
        import oqs  # noqa: F401
        return True
    except (ImportError, RuntimeError, SystemExit, OSError):
        return False


requires_liboqs = pytest.mark.skipif(
    not _oqs_available(),
    reason="liboqs native library not installed",
)


@requires_liboqs
class TestMLKEM:
    def test_keygen_produces_keys(self):
        keys = ml_kem.kem_keygen("ML-KEM-768")
        assert len(keys.public_key) > 0
        assert len(keys.secret_key) > 0

    def test_encapsulate_decapsulate_roundtrip(self):
        keys = ml_kem.kem_keygen("ML-KEM-768")
        result = ml_kem.kem_encapsulate(keys.public_key, "ML-KEM-768")
        recovered = ml_kem.kem_decapsulate(keys.secret_key, result.ciphertext, "ML-KEM-768")
        assert result.shared_secret == recovered

    def test_different_sessions_different_secrets(self):
        keys = ml_kem.kem_keygen("ML-KEM-768")
        r1 = ml_kem.kem_encapsulate(keys.public_key, "ML-KEM-768")
        r2 = ml_kem.kem_encapsulate(keys.public_key, "ML-KEM-768")
        assert r1.shared_secret != r2.shared_secret

    def test_wrong_secret_key_fails(self):
        keys1 = ml_kem.kem_keygen("ML-KEM-768")
        keys2 = ml_kem.kem_keygen("ML-KEM-768")
        result = ml_kem.kem_encapsulate(keys1.public_key, "ML-KEM-768")
        recovered = ml_kem.kem_decapsulate(keys2.secret_key, result.ciphertext, "ML-KEM-768")
        assert result.shared_secret != recovered


@requires_liboqs
class TestMLDSA:
    def test_keygen_produces_keys(self):
        keys = ml_dsa.sig_keygen("ML-DSA-65")
        assert len(keys.public_key) > 0
        assert len(keys.secret_key) > 0

    def test_sign_verify_roundtrip(self):
        keys = ml_dsa.sig_keygen("ML-DSA-65")
        message = b"post-quantum message"
        signature = ml_dsa.sig_sign(keys.secret_key, message, "ML-DSA-65")
        assert ml_dsa.sig_verify(keys.public_key, message, signature, "ML-DSA-65")

    def test_wrong_message_fails(self):
        keys = ml_dsa.sig_keygen("ML-DSA-65")
        signature = ml_dsa.sig_sign(keys.secret_key, b"correct message", "ML-DSA-65")
        assert not ml_dsa.sig_verify(keys.public_key, b"wrong message", signature, "ML-DSA-65")

    def test_wrong_key_fails(self):
        keys1 = ml_dsa.sig_keygen("ML-DSA-65")
        keys2 = ml_dsa.sig_keygen("ML-DSA-65")
        signature = ml_dsa.sig_sign(keys1.secret_key, b"test", "ML-DSA-65")
        assert not ml_dsa.sig_verify(keys2.public_key, b"test", signature, "ML-DSA-65")


class TestAvailability:
    def test_is_available_returns_bool(self):
        assert isinstance(ml_kem.is_available(), bool)
        assert isinstance(ml_dsa.is_available(), bool)

    def test_unavailable_raises_clear_error(self):
        if _oqs_available():
            pytest.skip("liboqs is available, cannot test unavailable path")
        with pytest.raises(RuntimeError, match="liboqs is not installed"):
            ml_kem.kem_keygen()
