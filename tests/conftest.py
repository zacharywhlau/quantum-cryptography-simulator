from __future__ import annotations

import numpy as np
import pytest

from simulator.state import QuantumState


@pytest.fixture
def rng() -> np.random.Generator:
    """Deterministic RNG for reproducible tests."""
    return np.random.default_rng(42)


@pytest.fixture
def one_qubit() -> QuantumState:
    """Fresh 1-qubit state initialised to |0>."""
    return QuantumState(1)


@pytest.fixture
def two_qubit() -> QuantumState:
    """Fresh 2-qubit state initialised to |00>."""
    return QuantumState(2)
