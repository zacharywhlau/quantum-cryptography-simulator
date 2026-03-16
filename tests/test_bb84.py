"""Tests for the BB84 QKD protocol."""

from __future__ import annotations

import numpy as np
import pytest

from crypto.quantum.bb84 import (
    prepare_bb84_state,
    measure_bb84_state,
    bb84_session,
    Z_BASIS,
    X_BASIS,
)


class TestPrepareAndMeasure:
    def test_z_basis_bit0_measured_in_z(self):
        rng = np.random.default_rng(0)
        state = prepare_bb84_state(0, Z_BASIS)
        assert measure_bb84_state(state, Z_BASIS, rng) == 0

    def test_z_basis_bit1_measured_in_z(self):
        rng = np.random.default_rng(0)
        state = prepare_bb84_state(1, Z_BASIS)
        assert measure_bb84_state(state, Z_BASIS, rng) == 1

    def test_x_basis_bit0_measured_in_x(self):
        rng = np.random.default_rng(0)
        state = prepare_bb84_state(0, X_BASIS)
        assert measure_bb84_state(state, X_BASIS, rng) == 0

    def test_x_basis_bit1_measured_in_x(self):
        rng = np.random.default_rng(0)
        state = prepare_bb84_state(1, X_BASIS)
        assert measure_bb84_state(state, X_BASIS, rng) == 1

    def test_wrong_basis_gives_random(self):
        """Measuring in the wrong basis should give ~50/50."""
        rng = np.random.default_rng(42)
        results = []
        for _ in range(1000):
            state = prepare_bb84_state(0, Z_BASIS)
            results.append(measure_bb84_state(state, X_BASIS, rng))
        ratio = sum(results) / len(results)
        assert 0.40 < ratio < 0.60, f"ratio was {ratio}"


class TestBB84Session:
    def test_no_eve_qber_zero(self):
        result = bb84_session(n=2000, eve_intercept_prob=0.0, seed=42)
        assert result["qber"] == 0.0
        assert result["alice_key"] == result["bob_key"]
        assert len(result["sifted_indices"]) > 0

    def test_full_eve_qber_around_25_percent(self):
        result = bb84_session(n=2000, eve_intercept_prob=1.0, seed=42)
        assert 0.15 <= result["qber"] <= 0.35, f"QBER was {result['qber']}"

    def test_sifted_key_length_approximately_half(self):
        result = bb84_session(n=2000, eve_intercept_prob=0.0, seed=42)
        sifted_len = len(result["sifted_indices"])
        assert 800 < sifted_len < 1200, f"sifted length was {sifted_len}"

    def test_deterministic_with_seed(self):
        r1 = bb84_session(n=500, eve_intercept_prob=0.5, seed=123)
        r2 = bb84_session(n=500, eve_intercept_prob=0.5, seed=123)
        assert r1["alice_key"] == r2["alice_key"]
        assert r1["bob_key"] == r2["bob_key"]
        assert r1["qber"] == r2["qber"]

    def test_partial_eve_intermediate_qber(self):
        result = bb84_session(n=2000, eve_intercept_prob=0.5, seed=42)
        assert 0.05 <= result["qber"] <= 0.20, f"QBER was {result['qber']}"
