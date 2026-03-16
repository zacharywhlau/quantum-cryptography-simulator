"""In-place quantum gate operations on a QuantumState.

Gates iterate over amplitude pairs rather than constructing the full
2^n x 2^n unitary matrix.  This keeps memory usage at O(2^n) instead
of O(4^n).
"""

from __future__ import annotations

import math

import numpy as np

from simulator.state import QuantumState

_SQRT2_INV = 1.0 / math.sqrt(2.0)


def _validate_qubit(state: QuantumState, qubit: int) -> None:
    if not 0 <= qubit < state.n_qubits:
        raise ValueError(
            f"qubit index {qubit} out of range for {state.n_qubits}-qubit system"
        )


def _amplitude_pairs(n_qubits: int, qubit: int):
    """Yield (i0, i1) pairs that differ only in bit *qubit*.

    i0 has bit `qubit` == 0, i1 has bit `qubit` == 1.
    """
    step = 1 << qubit
    for block_start in range(0, 1 << n_qubits, step << 1):
        for i in range(block_start, block_start + step):
            yield i, i + step


def apply_x(state: QuantumState, qubit: int) -> None:
    """Pauli-X (bit flip): swap |0> <-> |1> amplitudes."""
    _validate_qubit(state, qubit)
    amps = state.amplitudes
    for i0, i1 in _amplitude_pairs(state.n_qubits, qubit):
        amps[i0], amps[i1] = amps[i1], amps[i0]


def apply_z(state: QuantumState, qubit: int) -> None:
    """Pauli-Z (phase flip): negate the |1> amplitude."""
    _validate_qubit(state, qubit)
    amps = state.amplitudes
    for i0, i1 in _amplitude_pairs(state.n_qubits, qubit):
        amps[i1] = -amps[i1]


def apply_h(state: QuantumState, qubit: int) -> None:
    """Hadamard gate: |0> -> |+>, |1> -> |->."""
    _validate_qubit(state, qubit)
    amps = state.amplitudes
    for i0, i1 in _amplitude_pairs(state.n_qubits, qubit):
        a0, a1 = amps[i0], amps[i1]
        amps[i0] = _SQRT2_INV * (a0 + a1)
        amps[i1] = _SQRT2_INV * (a0 - a1)


def apply_cnot(state: QuantumState, control: int, target: int) -> None:
    """Controlled-NOT: flip target bit when control bit is 1."""
    _validate_qubit(state, control)
    _validate_qubit(state, target)
    if control == target:
        raise ValueError("control and target must differ")
    amps = state.amplitudes
    target_step = 1 << target
    for i0, i1 in _amplitude_pairs(state.n_qubits, target):
        if i0 & (1 << control):
            amps[i0], amps[i1] = amps[i1], amps[i0]
        elif i1 & (1 << control):
            amps[i0], amps[i1] = amps[i1], amps[i0]
