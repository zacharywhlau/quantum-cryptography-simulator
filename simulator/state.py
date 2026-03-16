from __future__ import annotations

import numpy as np


class QuantumState:
    """State-vector representation of an n-qubit quantum register.

    The state is stored as a 1-D complex128 array of length 2^n.
    Index 0 corresponds to |00...0>, index 2^n - 1 to |11...1>.
    """

    __slots__ = ("n_qubits", "amplitudes")

    def __init__(self, n_qubits: int) -> None:
        if n_qubits < 1:
            raise ValueError(f"n_qubits must be >= 1, got {n_qubits}")
        self.n_qubits: int = n_qubits
        self.amplitudes: np.ndarray = np.zeros(1 << n_qubits, dtype=np.complex128)
        self.amplitudes[0] = 1.0  # |00...0>

    def copy(self) -> QuantumState:
        """Return an independent deep copy."""
        new = QuantumState.__new__(QuantumState)
        new.n_qubits = self.n_qubits
        new.amplitudes = self.amplitudes.copy()
        return new

    def set_state(self, amplitudes: np.ndarray) -> None:
        """Overwrite the state vector (must have correct length and be normalised)."""
        amplitudes = np.asarray(amplitudes, dtype=np.complex128)
        if amplitudes.shape != (1 << self.n_qubits,):
            raise ValueError(
                f"Expected length {1 << self.n_qubits}, got {amplitudes.shape}"
            )
        norm = np.sum(np.abs(amplitudes) ** 2)
        if not np.isclose(norm, 1.0):
            raise ValueError(f"State not normalised (norm={norm:.6f})")
        self.amplitudes = amplitudes

    def get_probabilities(self) -> np.ndarray:
        """Return measurement probabilities for each computational basis state."""
        return np.abs(self.amplitudes) ** 2

    def __repr__(self) -> str:
        parts: list[str] = []
        for idx, amp in enumerate(self.amplitudes):
            if np.abs(amp) > 1e-10:
                label = format(idx, f"0{self.n_qubits}b")
                parts.append(f"({amp.real:+.4f}{amp.imag:+.4f}j)|{label}>")
        return " + ".join(parts) if parts else "(zero state)"
