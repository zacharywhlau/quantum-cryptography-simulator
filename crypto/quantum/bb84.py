"""BB84 Quantum Key Distribution protocol using the custom simulator.

Bases:
  Z (rectilinear / computational): |0>, |1>
  X (diagonal / Hadamard):         |+>, |->

Encoding:
  bit=0, basis=Z -> |0>        bit=0, basis=X -> |+>
  bit=1, basis=Z -> |1>        bit=1, basis=X -> |->
"""

from __future__ import annotations

from typing import TypedDict

import numpy as np

from simulator.state import QuantumState
from simulator.gates import apply_h, apply_x
from simulator.measure import measure_qubit

Z_BASIS = 0
X_BASIS = 1


def prepare_bb84_state(bit: int, basis: int) -> QuantumState:
    """Prepare a single-qubit BB84 state for the given bit and basis."""
    qs = QuantumState(1)
    if bit == 1:
        apply_x(qs, 0)
    if basis == X_BASIS:
        apply_h(qs, 0)
    return qs


def measure_bb84_state(
    state: QuantumState,
    basis: int,
    rng: np.random.Generator,
) -> int:
    """Measure a BB84 state in the given basis, returning 0 or 1."""
    if basis == X_BASIS:
        apply_h(state, 0)
    return measure_qubit(state, 0, rng)


class BB84Result(TypedDict):
    n_bits: int
    alice_bits: list[int]
    alice_bases: list[int]
    bob_bases: list[int]
    bob_raw_bits: list[int]
    sifted_indices: list[int]
    alice_key: list[int]
    bob_key: list[int]
    qber: float


def bb84_session(
    n: int = 1000,
    eve_intercept_prob: float = 0.0,
    seed: int | None = None,
) -> BB84Result:
    """Run a complete BB84 key-distribution session.

    Parameters
    ----------
    n : int
        Number of qubits Alice sends.
    eve_intercept_prob : float
        Probability that Eve intercepts each qubit (0.0 = no Eve, 1.0 = full).
    seed : int or None
        Seed for reproducibility.

    Returns a dict with raw bits, sifted key, and QBER.
    """
    rng = np.random.default_rng(seed)

    alice_bits = [int(rng.integers(0, 2)) for _ in range(n)]
    alice_bases = [int(rng.integers(0, 2)) for _ in range(n)]
    bob_bases = [int(rng.integers(0, 2)) for _ in range(n)]

    bob_raw_bits: list[int] = []

    for i in range(n):
        state = prepare_bb84_state(alice_bits[i], alice_bases[i])

        if eve_intercept_prob > 0 and rng.random() < eve_intercept_prob:
            eve_basis = int(rng.integers(0, 2))
            eve_result = measure_bb84_state(state, eve_basis, rng)
            state = prepare_bb84_state(eve_result, eve_basis)

        bob_result = measure_bb84_state(state, bob_bases[i], rng)
        bob_raw_bits.append(bob_result)

    sifted_indices = [i for i in range(n) if alice_bases[i] == bob_bases[i]]
    alice_key = [alice_bits[i] for i in sifted_indices]
    bob_key = [bob_raw_bits[i] for i in sifted_indices]

    if len(sifted_indices) > 0:
        errors = sum(a != b for a, b in zip(alice_key, bob_key))
        qber = errors / len(sifted_indices)
    else:
        qber = 0.0

    return BB84Result(
        n_bits=n,
        alice_bits=alice_bits,
        alice_bases=alice_bases,
        bob_bases=bob_bases,
        bob_raw_bits=bob_raw_bits,
        sifted_indices=sifted_indices,
        alice_key=alice_key,
        bob_key=bob_key,
        qber=qber,
    )
