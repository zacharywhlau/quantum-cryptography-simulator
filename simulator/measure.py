"""Measurement operations with probabilistic collapse."""

from __future__ import annotations

import numpy as np

from simulator.state import QuantumState


def measure_all(state: QuantumState, rng: np.random.Generator) -> tuple[int, ...]:
    """Measure all qubits, collapsing the state to a basis state.

    Returns a tuple of bit values (qubit 0 first, qubit n-1 last).
    """
    probs = state.get_probabilities()
    outcome = int(rng.choice(len(probs), p=probs))

    state.amplitudes[:] = 0.0
    state.amplitudes[outcome] = 1.0

    return tuple((outcome >> q) & 1 for q in range(state.n_qubits))


def measure_qubit(state: QuantumState, qubit: int, rng: np.random.Generator) -> int:
    """Measure a single qubit, collapsing only that qubit's subspace.

    Returns 0 or 1.  The state is updated in place: amplitudes
    inconsistent with the outcome are zeroed and the remainder
    renormalised.
    """
    if not 0 <= qubit < state.n_qubits:
        raise ValueError(
            f"qubit index {qubit} out of range for {state.n_qubits}-qubit system"
        )

    amps = state.amplitudes
    n = len(amps)
    mask = 1 << qubit

    prob0 = 0.0
    for i in range(n):
        if not (i & mask):
            prob0 += abs(amps[i]) ** 2

    result = 0 if rng.random() < prob0 else 1

    for i in range(n):
        bit_val = (i >> qubit) & 1
        if bit_val != result:
            amps[i] = 0.0

    norm = np.sqrt(np.sum(np.abs(amps) ** 2))
    if norm > 0:
        amps /= norm

    return result
