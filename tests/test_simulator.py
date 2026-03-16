"""Tests for the quantum state-vector simulator."""

from __future__ import annotations

import math
from collections import Counter

import numpy as np
import pytest

from simulator.state import QuantumState
from simulator.gates import apply_h, apply_x, apply_z, apply_cnot
from simulator.measure import measure_all, measure_qubit


class TestQuantumState:
    def test_init_one_qubit(self):
        qs = QuantumState(1)
        assert qs.n_qubits == 1
        assert len(qs.amplitudes) == 2
        np.testing.assert_allclose(qs.amplitudes, [1, 0])

    def test_init_two_qubit(self):
        qs = QuantumState(2)
        assert qs.n_qubits == 2
        assert len(qs.amplitudes) == 4
        np.testing.assert_allclose(qs.amplitudes, [1, 0, 0, 0])

    def test_invalid_n_qubits(self):
        with pytest.raises(ValueError, match="n_qubits must be >= 1"):
            QuantumState(0)

    def test_copy_is_independent(self, one_qubit):
        copy = one_qubit.copy()
        apply_x(copy, 0)
        np.testing.assert_allclose(one_qubit.amplitudes, [1, 0])
        np.testing.assert_allclose(copy.amplitudes, [0, 1])

    def test_set_state_valid(self, one_qubit):
        one_qubit.set_state(np.array([0, 1], dtype=np.complex128))
        np.testing.assert_allclose(one_qubit.amplitudes, [0, 1])

    def test_set_state_wrong_length(self, one_qubit):
        with pytest.raises(ValueError, match="Expected length"):
            one_qubit.set_state(np.array([1, 0, 0, 0], dtype=np.complex128))

    def test_set_state_not_normalised(self, one_qubit):
        with pytest.raises(ValueError, match="not normalised"):
            one_qubit.set_state(np.array([1, 1], dtype=np.complex128))

    def test_get_probabilities(self, one_qubit):
        apply_h(one_qubit, 0)
        probs = one_qubit.get_probabilities()
        np.testing.assert_allclose(probs, [0.5, 0.5], atol=1e-12)

    def test_repr_shows_nonzero(self, one_qubit):
        r = repr(one_qubit)
        assert "|0>" in r


class TestGates:
    def test_h_on_zero(self, one_qubit):
        apply_h(one_qubit, 0)
        expected = np.array([1 / math.sqrt(2), 1 / math.sqrt(2)])
        np.testing.assert_allclose(one_qubit.amplitudes, expected, atol=1e-12)

    def test_x_on_zero(self, one_qubit):
        apply_x(one_qubit, 0)
        np.testing.assert_allclose(one_qubit.amplitudes, [0, 1], atol=1e-12)

    def test_x_on_one(self, one_qubit):
        apply_x(one_qubit, 0)  # now |1>
        apply_x(one_qubit, 0)  # back to |0>
        np.testing.assert_allclose(one_qubit.amplitudes, [1, 0], atol=1e-12)

    def test_z_on_zero(self, one_qubit):
        """Z|0> = |0> (phase flip only affects |1>)."""
        apply_z(one_qubit, 0)
        np.testing.assert_allclose(one_qubit.amplitudes, [1, 0], atol=1e-12)

    def test_z_on_one(self, one_qubit):
        """Z|1> = -|1>."""
        apply_x(one_qubit, 0)  # |1>
        apply_z(one_qubit, 0)  # -|1>
        np.testing.assert_allclose(one_qubit.amplitudes, [0, -1], atol=1e-12)

    def test_h_twice_is_identity(self, one_qubit):
        apply_h(one_qubit, 0)
        apply_h(one_qubit, 0)
        np.testing.assert_allclose(one_qubit.amplitudes, [1, 0], atol=1e-12)

    def test_cnot_no_flip_control_zero(self, two_qubit):
        """CNOT with control=0 in |0>: nothing happens."""
        apply_cnot(two_qubit, control=0, target=1)
        np.testing.assert_allclose(two_qubit.amplitudes, [1, 0, 0, 0], atol=1e-12)

    def test_cnot_flip_control_one(self, two_qubit):
        """Set qubit 0 to |1>, then CNOT -> |11>."""
        apply_x(two_qubit, 0)  # |01> (qubit 0 = 1)
        apply_cnot(two_qubit, control=0, target=1)  # -> |11>
        np.testing.assert_allclose(two_qubit.amplitudes, [0, 0, 0, 1], atol=1e-12)

    def test_cnot_control_equals_target_raises(self, two_qubit):
        with pytest.raises(ValueError, match="control and target must differ"):
            apply_cnot(two_qubit, 0, 0)

    def test_invalid_qubit_index(self, one_qubit):
        with pytest.raises(ValueError, match="out of range"):
            apply_h(one_qubit, 1)
        with pytest.raises(ValueError, match="out of range"):
            apply_x(one_qubit, -1)

    def test_bell_state(self, two_qubit):
        """H on qubit 0 then CNOT(0,1) -> Bell state (|00> + |11>)/sqrt(2)."""
        apply_h(two_qubit, 0)
        apply_cnot(two_qubit, 0, 1)
        expected = np.array([1 / math.sqrt(2), 0, 0, 1 / math.sqrt(2)])
        np.testing.assert_allclose(two_qubit.amplitudes, expected, atol=1e-12)


class TestMeasurement:
    def test_measure_all_deterministic(self, one_qubit, rng):
        """Measuring |0> always gives 0."""
        result = measure_all(one_qubit, rng)
        assert result == (0,)

    def test_measure_all_collapses(self, one_qubit, rng):
        apply_h(one_qubit, 0)
        result = measure_all(one_qubit, rng)
        assert result in [(0,), (1,)]
        np.testing.assert_allclose(
            one_qubit.get_probabilities()[result[0]], 1.0, atol=1e-12
        )

    def test_bell_state_correlations(self, rng):
        """Bell state should only produce (0,0) or (1,1)."""
        counts = Counter()
        for _ in range(1000):
            qs = QuantumState(2)
            apply_h(qs, 0)
            apply_cnot(qs, 0, 1)
            outcome = measure_all(qs, rng)
            counts[outcome] += 1

        assert set(counts.keys()) <= {(0, 0), (1, 1)}
        assert counts[(0, 0)] > 350
        assert counts[(1, 1)] > 350

    def test_measure_qubit_plus_state_statistics(self, rng):
        """|+> should give roughly 50/50."""
        zeros = 0
        n_trials = 2000
        for _ in range(n_trials):
            qs = QuantumState(1)
            apply_h(qs, 0)
            result = measure_qubit(qs, 0, rng)
            if result == 0:
                zeros += 1
        ratio = zeros / n_trials
        assert 0.40 < ratio < 0.60, f"ratio was {ratio}"

    def test_measure_qubit_invalid_index(self, one_qubit, rng):
        with pytest.raises(ValueError, match="out of range"):
            measure_qubit(one_qubit, 5, rng)

    def test_measure_qubit_collapses_subspace(self, rng):
        """After measuring qubit 0 in a 2-qubit system, probabilities are consistent."""
        qs = QuantumState(2)
        apply_h(qs, 0)
        apply_h(qs, 1)
        result = measure_qubit(qs, 0, rng)
        probs = qs.get_probabilities()
        assert np.isclose(sum(probs), 1.0, atol=1e-12)
        for i in range(4):
            bit0 = i & 1
            if bit0 != result:
                assert np.isclose(probs[i], 0.0, atol=1e-12)
