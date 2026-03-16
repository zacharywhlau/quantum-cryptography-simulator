# Phase 9: Building the Quantum Simulator

**Estimated time:** 15–20 hours

## Objective

Build a classical program that faithfully tracks the state of an *n*-qubit quantum register as a vector of complex numbers, and apply quantum gates and measurement to it. By the end of this phase you will have a working simulator that can run the BB84 protocol entirely on your laptop.

## Prerequisites

- **Phase 0** — vectors, matrices, complex numbers, NumPy basics.
- **Phase 3** — qubit states, Dirac notation, single-qubit gates (H, X, Z), multi-qubit tensor products.
- **Phase 5** — BB84 protocol flow (basis choice, qubit preparation, measurement, sifting).
- **Phase 8** — Python environment set up with NumPy installed.

---

## Key Terms Glossary

| Term | Definition |
|------|-----------|
| **State vector simulator** | A classical program that stores all 2^*n* complex amplitudes of an *n*-qubit system and updates them when gates are applied. It gives exact results (no sampling noise) but requires memory that doubles with each added qubit. |
| **In-place update** | Modifying the amplitude array directly — entry by entry — instead of constructing the full 2^*n* × 2^*n* unitary matrix and multiplying. This saves both memory and time. |
| **Amplitude pair** | Two entries in the state vector that a single-qubit gate mixes together. For a gate on qubit *q*, every amplitude whose binary index has a 0 in position *q* is paired with the amplitude whose index is the same except for a 1 in position *q*. |
| **Bit masking** | Using binary (bitwise) tricks to identify which amplitude pairs correspond to a given qubit. For example, the expression `i & (1 << q)` tests whether bit *q* of index *i* is set. |
| **Collapse and renormalise** | What happens after measurement: all amplitudes corresponding to outcomes that did *not* occur are set to zero, and the remaining amplitudes are rescaled so that their squared magnitudes again sum to 1. |
| **Qubit index** | An integer from 0 to *n − 1* that identifies which qubit in the register a gate or measurement targets. In this project qubit 0 is the *least-significant bit* of the state-vector index. |

---

## 1. Why Build Your Own Simulator?

There are production-grade simulators — Qiskit Aer [2], QuTiP, Stim — so why write one from scratch?

First, understanding *how* the state vector is stored and updated demystifies quantum computing. When you see a Hadamard gate applied, you will know exactly which numbers changed and why. Second, for the BB84 protocol we only need single-qubit operations and measurement on one qubit at a time, so a lightweight custom simulator is more transparent than importing a full framework. Third, building the simulator yourself reinforces the linear-algebra foundations from Phase 0 and Phase 3; every gate application is just a carefully organised matrix–vector multiplication [1].

Think of the simulator as a flight simulator for quantum circuits: it does not actually fly, but it reproduces the physics faithfully enough to train the pilot.

---

## 2. The State Vector Representation

An *n*-qubit quantum system lives in a vector space of dimension 2^*n*. That means we need an array of 2^*n* complex numbers (called *amplitudes*) to describe the system completely.

We label each entry with a binary string of length *n*. For two qubits the labels are 00, 01, 10, 11 — equivalently the integers 0, 1, 2, 3. The standard initial state is "all qubits in |0⟩," which in vector form is:

$$
|\psi\rangle = |00\rangle = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix}
$$

Only the first entry (index 0, binary 00) is 1; the rest are 0. Recall from Phase 3 that the squared magnitude of each amplitude gives the probability of measuring that outcome. Here, |1|² = 1 for outcome 00 and |0|² = 0 for all others, so measuring gives 00 with certainty.

### The `QuantumState` class

The file `simulator/state.py` contains the data structure. It holds two things: the number of qubits *n*, and a NumPy array of 2^*n* complex-128 values.

```python
import numpy as np

class QuantumState:
    """Tracks the full 2^n amplitude vector of an n-qubit register."""

    def __init__(self, n_qubits: int) -> None:
        self.n_qubits = n_qubits
        self.amplitudes = np.zeros(1 << n_qubits, dtype=np.complex128)
        self.amplitudes[0] = 1.0  # |0...0⟩

    def copy(self) -> "QuantumState":
        clone = QuantumState.__new__(QuantumState)
        clone.n_qubits = self.n_qubits
        clone.amplitudes = self.amplitudes.copy()
        return clone

    def set_state(self, amplitudes: np.ndarray) -> None:
        if amplitudes.shape != (1 << self.n_qubits,):
            raise ValueError("Length must equal 2^n_qubits")
        self.amplitudes = amplitudes.astype(np.complex128)

    def get_probabilities(self) -> np.ndarray:
        return np.abs(self.amplitudes) ** 2

    def __repr__(self) -> str:
        lines = []
        for i, a in enumerate(self.amplitudes):
            label = format(i, f"0{self.n_qubits}b")
            lines.append(f"|{label}⟩: {a:.6f}")
        return "\n".join(lines)
```

The expression `1 << n_qubits` is a bit-shift that computes 2^*n* without importing `math.pow`. This is a common Python idiom for powers of two.

---

## 3. Applying Gates In-Place

### The problem with full matrices

A single-qubit gate is a 2×2 matrix. But the state vector for an *n*-qubit system has 2^*n* entries. The "textbook" approach is to build the full 2^*n* × 2^*n* unitary (using tensor products with identity matrices) and multiply. For *n* = 20, that matrix has over **one trillion** entries — far too large to store.

### The in-place strategy

Instead, we note that a single-qubit gate only ever mixes **pairs** of amplitudes. Specifically, a gate on qubit *q* pairs every index *i* that has a 0 in bit position *q* with the index *i* | (1 << *q*) that has a 1 in that position. We loop over all such pairs and apply the 2×2 matrix to each pair independently.

The symbol `|` here is the bitwise OR operator, and `1 << q` shifts the number 1 left by *q* positions, producing a value with only bit *q* set (for example, if *q* = 2, then `1 << 2` = 4, which is 100 in binary). Together, `i | (1 << q)` gives us the index that differs from *i* only in bit *q* being 1.

### Pseudocode

```
for each state-vector index i from 0 to 2^n − 1:
    if bit q of i is 0:                    # i & (1 << q) == 0
        j = i with bit q flipped to 1      # j = i | (1 << q)
        new_amp_i = gate[0,0]*amp[i] + gate[0,1]*amp[j]
        new_amp_j = gate[1,0]*amp[i] + gate[1,1]*amp[j]
        amp[i] = new_amp_i
        amp[j] = new_amp_j
```

This visits every amplitude exactly once and uses only the 2×2 gate — no large matrix is ever built.

### Implementation in `simulator/gates.py`

```python
import numpy as np
from simulator.state import QuantumState

_H = np.array([[1, 1], [1, -1]], dtype=np.complex128) / np.sqrt(2)
_X = np.array([[0, 1], [1, 0]], dtype=np.complex128)
_Z = np.array([[1, 0], [0, -1]], dtype=np.complex128)


def _apply_single_qubit_gate(
    state: QuantumState, qubit: int, gate: np.ndarray
) -> None:
    if not 0 <= qubit < state.n_qubits:
        raise IndexError(
            f"Qubit {qubit} out of range for {state.n_qubits}-qubit state"
        )
    n = len(state.amplitudes)
    bit = 1 << qubit
    for i in range(n):
        if i & bit == 0:
            j = i | bit
            a_i = state.amplitudes[i]
            a_j = state.amplitudes[j]
            state.amplitudes[i] = gate[0, 0] * a_i + gate[0, 1] * a_j
            state.amplitudes[j] = gate[1, 0] * a_i + gate[1, 1] * a_j


def apply_h(state: QuantumState, qubit: int) -> None:
    """Apply the Hadamard gate to the given qubit."""
    _apply_single_qubit_gate(state, qubit, _H)


def apply_x(state: QuantumState, qubit: int) -> None:
    """Apply the Pauli-X (NOT) gate to the given qubit."""
    _apply_single_qubit_gate(state, qubit, _X)


def apply_z(state: QuantumState, qubit: int) -> None:
    """Apply the Pauli-Z gate to the given qubit."""
    _apply_single_qubit_gate(state, qubit, _Z)


def apply_cnot(
    state: QuantumState, control: int, target: int
) -> None:
    """Apply the CNOT gate: flip target qubit when control qubit is |1⟩."""
    if control == target:
        raise ValueError("Control and target must differ")
    for q in (control, target):
        if not 0 <= q < state.n_qubits:
            raise IndexError(
                f"Qubit {q} out of range for {state.n_qubits}-qubit state"
            )
    n = len(state.amplitudes)
    ctrl_bit = 1 << control
    tgt_bit = 1 << target
    for i in range(n):
        if (i & ctrl_bit) and not (i & tgt_bit):
            j = i | tgt_bit
            state.amplitudes[i], state.amplitudes[j] = (
                state.amplitudes[j],
                state.amplitudes[i],
            )
```

The CNOT (Controlled-NOT) gate only acts when the control qubit is |1⟩. In that case it flips the target qubit — which amounts to swapping two amplitudes. We restrict the loop to indices where the control bit is 1 and the target bit is 0, then swap each with its partner where the target bit is 1.

---

## 4. Measurement: Collapse and Renormalise

Measurement in quantum mechanics is irreversible. When you measure a qubit, you get a classical bit (0 or 1), and the state vector **collapses** so that only outcomes consistent with the result survive. The surviving amplitudes must then be **renormalised** — rescaled so that their squared magnitudes sum back to 1.

Think of it like this: before measurement, probability is spread across many possibilities. Measurement is like opening a box and seeing a definite result. Afterwards, all the probability must concentrate on outcomes that agree with what you saw.

### Measuring a single qubit

To measure qubit *q*:

1. **Compute p₀**, the total probability of getting 0: sum |amplitude|² over all indices where bit *q* is 0.
2. **Draw a random number** *r* uniformly from [0, 1). If *r* < *p₀*, the outcome is 0; otherwise 1.
3. **Collapse**: set to zero every amplitude whose bit *q* disagrees with the outcome.
4. **Renormalise**: divide all surviving amplitudes by √*p*, where *p* is the total probability of the outcome that occurred.

### Implementation in `simulator/measure.py`

```python
import numpy as np
from simulator.state import QuantumState


def measure_qubit(
    state: QuantumState, qubit: int, rng: np.random.Generator
) -> int:
    """Measure a single qubit, collapsing the state in place. Returns 0 or 1."""
    if not 0 <= qubit < state.n_qubits:
        raise IndexError(
            f"Qubit {qubit} out of range for {state.n_qubits}-qubit state"
        )
    bit = 1 << qubit
    prob_zero = sum(
        abs(state.amplitudes[i]) ** 2
        for i in range(len(state.amplitudes))
        if i & bit == 0
    )
    outcome = 0 if rng.random() < prob_zero else 1
    norm_sq = 0.0
    for i in range(len(state.amplitudes)):
        bit_val = (i >> qubit) & 1
        if bit_val != outcome:
            state.amplitudes[i] = 0.0
        else:
            norm_sq += abs(state.amplitudes[i]) ** 2
    state.amplitudes /= np.sqrt(norm_sq)
    return outcome


def measure_all(
    state: QuantumState, rng: np.random.Generator
) -> list[int]:
    """Measure every qubit from qubit 0 to qubit n-1, returning a list of bits."""
    return [measure_qubit(state, q, rng) for q in range(state.n_qubits)]
```

The `rng` parameter is a NumPy random number generator (created via `np.random.default_rng(seed)`). By accepting it as an argument rather than using a global random state, the simulator stays deterministic when given the same seed — essential for reproducible tests.

---

## 5. Worked Example: Hadamard on Qubit 0 in a 2-Qubit System

This walkthrough ties together state vectors, bit masking, amplitude pairs, and the in-place update. We start with a 2-qubit register in state |00⟩ and apply the Hadamard gate to qubit 0.

### Step 1 — Initial state vector

A 2-qubit system has 2² = 4 amplitudes, indexed by the binary labels 00, 01, 10, 11:

$$
|\psi_{\text{before}}\rangle = \begin{pmatrix} \alpha_{00} \\ \alpha_{01} \\ \alpha_{10} \\ \alpha_{11} \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix}
$$

The subscript on each amplitude matches the binary index. All probability is on |00⟩.

### Step 2 — Identify the amplitude pairs for qubit 0

Qubit 0 is the least-significant bit. Its bit mask is `1 << 0` = 1 (binary: 01). We need pairs of indices that differ only in this bit:

| Index *i* (binary) | Bit 0 value | Partner *j* = *i* \| 1 |
|---------------------|-------------|------------------------|
| 0 (00) | 0 | 1 (01) |
| 2 (10) | 0 | 3 (11) |

So the two amplitude pairs are (α₀₀, α₀₁) and (α₁₀, α₁₁).

### Step 3 — Apply the Hadamard matrix to each pair

Recall from Phase 3 that the Hadamard gate is:

$$
H = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}
$$

**Pair 1** — indices 0 and 1 (amplitudes α₀₀ = 1, α₀₁ = 0):

$$
\begin{pmatrix} \alpha'_{00} \\ \alpha'_{01} \end{pmatrix}
= \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}
\begin{pmatrix} 1 \\ 0 \end{pmatrix}
= \frac{1}{\sqrt{2}} \begin{pmatrix} 1 \\ 1 \end{pmatrix}
= \begin{pmatrix} 0.7071 \\ 0.7071 \end{pmatrix}
$$

**Pair 2** — indices 2 and 3 (amplitudes α₁₀ = 0, α₁₁ = 0):

$$
\begin{pmatrix} \alpha'_{10} \\ \alpha'_{11} \end{pmatrix}
= \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}
\begin{pmatrix} 0 \\ 0 \end{pmatrix}
= \begin{pmatrix} 0 \\ 0 \end{pmatrix}
$$

This pair is unchanged because both inputs are zero.

### Step 4 — Resulting state vector

$$
|\psi_{\text{after}}\rangle = \begin{pmatrix} 1/\sqrt{2} \\ 1/\sqrt{2} \\ 0 \\ 0 \end{pmatrix}
$$

In Dirac notation this is (1/√2)(|00⟩ + |01⟩). Qubit 0 is now in an equal superposition of 0 and 1, while qubit 1 remains |0⟩. Measuring qubit 0 gives 0 or 1 each with probability |(1/√2)|² = 0.5.

### Step 5 — Verify with code

```python
from simulator.state import QuantumState
from simulator.gates import apply_h

qs = QuantumState(n_qubits=2)
print("Before H on qubit 0:")
print(qs)
# |00⟩: 1.000000+0.000000j
# |01⟩: 0.000000+0.000000j
# |10⟩: 0.000000+0.000000j
# |11⟩: 0.000000+0.000000j

apply_h(qs, qubit=0)
print("\nAfter H on qubit 0:")
print(qs)
# |00⟩: 0.707107+0.000000j
# |01⟩: 0.707107+0.000000j
# |10⟩: 0.000000+0.000000j
# |11⟩: 0.000000+0.000000j
```

---

## 6. How Bit Masking Works (In Detail)

Binary bit manipulation is central to the simulator, and it can feel unfamiliar. This section gives a more thorough explanation.

Every integer has a binary representation. For a 3-qubit system, index 5 is 101 in binary. We label the bits from right to left, starting at 0:

```
bit position:   2   1   0
binary of 5:    1   0   1
```

The expression `1 << q` produces a number with only bit *q* set. For *q* = 1: `1 << 1` = 2, which is 010 in binary.

The expression `i & mask` (bitwise AND) is non-zero if and only if bit *q* of *i* is 1. So `i & (1 << q) == 0` tests whether qubit *q* is in the |0⟩ branch for index *i*.

The expression `i | mask` (bitwise OR) sets bit *q* to 1 regardless of its current value. If *i* already has that bit at 0, `i | mask` gives us the partner index that differs only in qubit *q*.

These three operations — shift, AND-test, OR-set — are all we need to iterate over amplitude pairs for any qubit in any register size [1].

---

## 7. Scaling Considerations

The state vector for *n* qubits requires 2^*n* complex-128 values. Each `complex128` takes 16 bytes, so:

| Qubits | Amplitudes | Memory |
|--------|-----------|--------|
| 10 | 1 024 | 16 KB |
| 15 | 32 768 | 512 KB |
| 20 | 1 048 576 | 16 MB |
| 25 | 33 554 432 | 512 MB |
| 30 | 1 073 741 824 | 16 GB |

For BB84, we only ever need a 1-qubit register (2 amplitudes, 32 bytes). Even educational demonstrations rarely exceed 10 qubits, so our pure-Python loop is fast enough. Production simulators like Qiskit Aer [2] use C/C++ backends and vectorised operations to push the boundary to 30+ qubits on a single machine.

---

## 8. Testing the Simulator

Tests live in `tests/` and use pytest (set up in Phase 8). Good initial tests include:

- **Initialisation**: a fresh `QuantumState(n)` should have amplitude 1 at index 0 and 0 elsewhere.
- **Hadamard round-trip**: applying H twice to the same qubit should return the state to its original form (H² = I).
- **X gate**: applying X to qubit *q* of |0...0⟩ should put all probability on the index with bit *q* set.
- **Measurement probabilities**: after H on qubit 0, measuring many times should give roughly 50/50 outcomes.
- **Normalisation**: after any operation (including measurement), probabilities should sum to 1 within floating-point tolerance.

```python
import numpy as np
from simulator.state import QuantumState
from simulator.gates import apply_h, apply_x
from simulator.measure import measure_qubit

def test_hadamard_round_trip():
    qs = QuantumState(1)
    apply_h(qs, 0)
    apply_h(qs, 0)
    np.testing.assert_allclose(qs.amplitudes, [1, 0], atol=1e-12)

def test_x_gate_flips():
    qs = QuantumState(2)
    apply_x(qs, 1)
    assert qs.get_probabilities()[2] == 1.0  # index 2 = binary 10

def test_measurement_statistics():
    rng = np.random.default_rng(42)
    counts = {0: 0, 1: 0}
    for _ in range(10_000):
        qs = QuantumState(1)
        apply_h(qs, 0)
        counts[measure_qubit(qs, 0, rng)] += 1
    assert 4500 < counts[0] < 5500
```

---

## Self-Check Questions

1. **Memory scaling**: How many bytes of memory does a 12-qubit state vector require if each amplitude is stored as a `complex128` (16 bytes)?

2. **Amplitude pairs**: In a 3-qubit system (8 amplitudes, indices 0–7), list all the amplitude pairs for a gate on qubit 1. (Hint: qubit 1 has bit mask `1 << 1` = 2.)

3. **Hadamard on |1⟩**: Starting from a 1-qubit state |1⟩ (amplitudes = [0, 1]), apply the Hadamard matrix by hand. What is the resulting state vector? What probabilities would you observe?

4. **Collapse**: Suppose a 2-qubit state is (1/2)|00⟩ + (1/2)|01⟩ + (1/2)|10⟩ + (1/2)|11⟩. You measure qubit 0 and get outcome 1. Write the collapsed, renormalised state vector.

5. **CNOT**: Starting from |10⟩ (amplitudes = [0, 0, 1, 0] for a 2-qubit system), apply CNOT with control = 1, target = 0. What is the output state? Why?

---

## References

- [1] S. Diehl, "Classical and Quantum Computing." https://www.stephendiehl.com/posts/classical_quantum/ — A clear walkthrough of state-vector simulation from first principles, covering amplitude indexing, gate application, and measurement.
- [2] Qiskit Aer Simulator Methods. https://qiskit.github.io/qiskit-aer/stubs/qiskit_aer.AerSimulator.html — Documentation for Qiskit Aer's `statevector` simulation method, useful as a reference implementation to compare against.
- [3] M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information*, Cambridge University Press. (Chapter 4 covers quantum circuits and the universality of gate sets.)

---

## Related Code

| File | Purpose |
|------|---------|
| [`simulator/state.py`](../simulator/state.py) | `QuantumState` class — amplitude storage, initialisation, probabilities |
| [`simulator/gates.py`](../simulator/gates.py) | H, X, Z, CNOT gate implementations (in-place) |
| [`simulator/measure.py`](../simulator/measure.py) | Single-qubit and full-register measurement with collapse |
| [`tests/conftest.py`](../tests/conftest.py) | Shared test fixtures |

---

*Previous phase: [Phase 8 — Python Stack Setup](phase_08_python_stack.md)*
*Next phase: [Phase 10 — Implementing Crypto Methods](phase_10_implementing_crypto.md)*
