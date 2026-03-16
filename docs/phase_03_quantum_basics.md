# Phase 3: Quantum Computing Basics

**Estimated time:** 15--20 hours

## Objective

Understand how quantum computers represent and manipulate information using qubits, quantum gates, and measurement. By the end of this phase you will be able to write out qubit state vectors by hand, apply single- and two-qubit gates as matrix multiplications, predict measurement outcomes using the Born rule, and explain entanglement.

## Prerequisites

- **Phase 0 -- Prerequisites:** basic linear algebra (vectors, matrices, matrix multiplication), complex numbers, Python/NumPy fundamentals.
- **Phase 2 -- Classical Crypto Basics:** understanding of classical bits, keys, and why key distribution is hard.

---

## Key Terms Glossary

| Term | Short Definition |
|------|-----------------|
| **Classical bit** | The basic unit of ordinary computing; always exactly 0 or 1. |
| **Qubit** | The basic unit of quantum computing; can be in a combination of 0 and 1 until measured. |
| **Superposition** | A qubit state that is a weighted combination of \|0⟩ and \|1⟩ simultaneously. |
| **Amplitude** | A (possibly complex) number that weights each basis state in a superposition. |
| **Probability amplitude** | Another name for amplitude; its squared magnitude gives the measurement probability. |
| **State vector** | A column vector that fully describes the state of one or more qubits. |
| **Basis state** | One of the "pure" outcomes: \|0⟩ or \|1⟩ for a single qubit, or \|00⟩, \|01⟩, \|10⟩, \|11⟩ for two qubits. |
| **Ket notation** | Writing a state as \|label⟩ (the "ket"), part of Dirac notation. |
| **Dirac notation** | The notation system physicists use for quantum states: kets \|ψ⟩, bras ⟨ψ\|, and brackets ⟨φ\|ψ⟩. |
| **Normalization** | The requirement that all measurement probabilities sum to exactly 1. |
| **Tensor product** | The mathematical operation that combines two qubit state vectors into a joint multi-qubit state. |
| **Hilbert space** | The space of all possible state vectors for a given number of qubits. |
| **Unitary matrix** | A matrix whose inverse equals its conjugate-transpose; it preserves normalization. |
| **Quantum gate** | A unitary matrix applied to qubit(s) to transform their state. |
| **Pauli-X gate** | A single-qubit gate that flips \|0⟩ ↔ \|1⟩ (the quantum analogue of a NOT gate). |
| **Pauli-Z gate** | A single-qubit gate that flips the sign (phase) of \|1⟩ while leaving \|0⟩ unchanged. |
| **Hadamard gate** | A single-qubit gate that creates an equal superposition from a basis state. |
| **CNOT gate** | A two-qubit gate: flips the target qubit if and only if the control qubit is \|1⟩. |
| **Entanglement** | A correlation between qubits that is stronger than any classical correlation; measuring one instantly determines the other. |
| **Measurement** | The act of observing a qubit, which forces it into a definite basis state. |
| **Collapse** | The irreversible change from a superposition to a single basis state upon measurement. |
| **Born rule** | The probability of measuring a particular basis state equals the squared magnitude of its amplitude. |

---

## 3.1 Classical Bits vs. Qubits

A **classical bit** (short for "binary digit") is the simplest piece of information in ordinary computing. It has exactly two possible values: 0 or 1. Every file on your computer, every message on the internet, and every pixel on your screen is ultimately encoded as a long string of classical bits.

A **qubit** (short for "quantum bit") is the quantum-mechanical analogue. Like a classical bit, when you *measure* a qubit you always get a definite result: 0 or 1. The crucial difference is what happens *before* measurement. A qubit can exist in a **superposition** -- a state that is simultaneously "part 0 and part 1." This is not the same as being 0 or 1 with some probability; superposition is a fundamentally new kind of state that has no classical parallel [1].

Think of it this way: a classical bit is a coin lying flat on a table -- heads or tails. A qubit is a coin spinning in the air. While it spins, it is neither heads nor tails; it is in a superposition. When it lands (is measured), it becomes definitively one or the other.

### Ket notation and Dirac notation

Physicists write quantum states using a notation invented by Paul Dirac called **Dirac notation** (also called "bra-ket notation"). The symbol **\|⟩** is called a **ket**. Inside the ket we put a label for the state. For a single qubit, the two basis states are:

- **\|0⟩** -- the state that always gives outcome 0 when measured.
- **\|1⟩** -- the state that always gives outcome 1 when measured.

These are just names for column vectors:

$$
|0\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \qquad
|1\rangle = \begin{pmatrix} 0 \\ 1 \end{pmatrix}
$$

The top entry corresponds to the amplitude of \|0⟩ and the bottom entry corresponds to the amplitude of \|1⟩.

---

## 3.2 State Vectors, Amplitudes, and the Born Rule

### State vector

The complete description of a single qubit's state is a **state vector** -- a column vector with two complex-number entries:

$$
|\psi\rangle = \begin{pmatrix} \alpha \\ \beta \end{pmatrix} = \alpha|0\rangle + \beta|1\rangle
$$

Here, the Greek letters alpha (α) and beta (β) are **amplitudes** (also called **probability amplitudes**). Each amplitude is a complex number that tells you "how much" of each basis state is present in the superposition.

### Born rule

The **Born rule** (named after physicist Max Born) tells you how to convert amplitudes into measurement probabilities:

> The probability of measuring outcome \|0⟩ is |α|², and the probability of measuring outcome \|1⟩ is |β|².

In symbols:

$$
P(0) = |\alpha|^2, \qquad P(1) = |\beta|^2
$$

where |α|² means "the squared magnitude of the complex number α." If α is a real number, this is just α².

### Normalization

Since the qubit *must* give some outcome when measured, the probabilities must add up to 1. This requirement is called **normalization**:

$$
|\alpha|^2 + |\beta|^2 = 1
$$

Any valid qubit state vector must satisfy this equation. If it does not, it is not a physically realisable qubit state.

**Example.** The state vector (1/√2, 1/√2)ᵀ is valid because (1/√2)² + (1/√2)² = 1/2 + 1/2 = 1. The state vector (1, 1)ᵀ is *not* valid because 1² + 1² = 2 ≠ 1.

---

## 3.3 Quantum Gates

A **quantum gate** is an operation that transforms a qubit's state vector. Mathematically, a gate is a **unitary matrix** -- a square matrix U with the special property that U†U = I, where U† (read "U-dagger") is the conjugate-transpose of U, and I is the identity matrix. The unitary property guarantees that applying the gate preserves normalization: if probabilities summed to 1 before the gate, they still sum to 1 after [2].

Applying a gate is simply matrix multiplication: the new state vector equals the gate matrix times the old state vector.

### 3.3.1 Pauli-X Gate (Bit Flip)

The **Pauli-X gate** is the quantum equivalent of the classical NOT gate. It swaps \|0⟩ and \|1⟩. Its matrix is:

$$
X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}
$$

Applied to basis states:

$$
X|0\rangle = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 1 \\ 0 \end{pmatrix} = \begin{pmatrix} 0 \\ 1 \end{pmatrix} = |1\rangle
$$

$$
X|1\rangle = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 0 \\ 1 \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \end{pmatrix} = |0\rangle
$$

So X flips a 0 to a 1 and vice versa -- hence "bit flip."

### 3.3.2 Pauli-Z Gate (Phase Flip)

The **Pauli-Z gate** leaves \|0⟩ unchanged but multiplies \|1⟩ by −1. Its matrix is:

$$
Z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}
$$

Applied to basis states:

$$
Z|0\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix} = |0\rangle, \qquad
Z|1\rangle = \begin{pmatrix} 0 \\ -1 \end{pmatrix} = -|1\rangle
$$

The minus sign does not change the measurement probability (since |−1|² = 1), so if you only measure in the standard basis, Z seems to do nothing. However, the sign (called the **phase**) matters when you later apply other gates or interfere this qubit with another. Phase is invisible to direct measurement but crucial for quantum algorithms.

### 3.3.3 Hadamard Gate (Creates Superposition)

The **Hadamard gate** (denoted H) is arguably the most important single-qubit gate. It transforms a basis state into an equal superposition. Its matrix is:

$$
H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}
$$

The factor 1/√2 ≈ 0.707 ensures normalization. Applied to the basis states:

$$
H|0\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 1 \end{pmatrix} = \frac{|0\rangle + |1\rangle}{\sqrt{2}} \equiv |+\rangle
$$

$$
H|1\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -1 \end{pmatrix} = \frac{|0\rangle - |1\rangle}{\sqrt{2}} \equiv |-\rangle
$$

The states \|+⟩ and \|−⟩ are equal superpositions of \|0⟩ and \|1⟩. Both give outcome 0 or 1 with probability 1/2 when measured in the standard basis. The difference is the relative phase (the sign between the two terms), which becomes important in protocols like BB84 (Phase 5).

Notice that applying H twice returns you to the original state: HH\|0⟩ = H\|+⟩ = \|0⟩. This is because H is its own inverse (H² = I).

---

## 3.4 Worked Example 1: Applying the Hadamard Gate to \|0⟩

**Goal:** Compute H\|0⟩ step by step, then verify normalization and predict measurement probabilities.

**Step 1 -- Write down the gate matrix and input vector.**

$$
H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}, \qquad |0\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}
$$

**Step 2 -- Perform the matrix-vector multiplication.**

Recall that for a 2×2 matrix times a 2×1 vector, each entry of the result is the dot product of the corresponding row with the input vector:

$$
H|0\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}\begin{pmatrix} 1 \\ 0 \end{pmatrix}
$$

- Top entry: (1/√2)(1·1 + 1·0) = (1/√2)(1) = 1/√2
- Bottom entry: (1/√2)(1·1 + (−1)·0) = (1/√2)(1) = 1/√2

So:

$$
H|0\rangle = \begin{pmatrix} 1/\sqrt{2} \\ 1/\sqrt{2} \end{pmatrix}
$$

**Step 3 -- Verify normalization.**

$$
|1/\sqrt{2}|^2 + |1/\sqrt{2}|^2 = \frac{1}{2} + \frac{1}{2} = 1 \quad \checkmark
$$

The probabilities sum to 1, confirming this is a valid state vector.

**Step 4 -- Predict measurement outcomes using the Born rule.**

$$
P(0) = |1/\sqrt{2}|^2 = 1/2 = 50\%
$$

$$
P(1) = |1/\sqrt{2}|^2 = 1/2 = 50\%
$$

**Interpretation:** After applying the Hadamard gate to \|0⟩, the qubit is in an equal superposition. If you measure it, you get 0 or 1 each with probability 50%, like flipping a fair coin -- but unlike a coin, this randomness is fundamental, not due to ignorance [1].

---

## 3.5 Multi-Qubit Systems and the Tensor Product

### Combining qubits

When you have more than one qubit, you describe the joint system by combining their individual state vectors using the **tensor product** (written ⊗). The simplest way to think about the tensor product is: *list every possible combination of the individual qubit outcomes, and assign an amplitude to each combination*.

For two qubits, each with states \|0⟩ and \|1⟩, the four possible combinations are \|00⟩, \|01⟩, \|10⟩, and \|11⟩. The first digit refers to qubit 0 (the left qubit) and the second to qubit 1 (the right qubit). A two-qubit state vector therefore has four entries:

$$
|\psi\rangle = \begin{pmatrix} \alpha_{00} \\ \alpha_{01} \\ \alpha_{10} \\ \alpha_{11} \end{pmatrix}
$$

where α₀₀ is the amplitude for outcome \|00⟩, α₀₁ for \|01⟩, and so on.

**Analogy:** Imagine you have two spinners, each with outcomes A or B. The tensor product is like writing out every possible pair: (A,A), (A,B), (B,A), (B,B). For qubits, replace A with 0 and B with 1, and instead of equal likelihood you assign a complex amplitude to each pair.

### Computing the tensor product

If qubit 0 is in state (a, b)ᵀ and qubit 1 is in state (c, d)ᵀ, their tensor product is:

$$
\begin{pmatrix} a \\ b \end{pmatrix} \otimes \begin{pmatrix} c \\ d \end{pmatrix} = \begin{pmatrix} a \cdot c \\ a \cdot d \\ b \cdot c \\ b \cdot d \end{pmatrix}
$$

**Example.** Both qubits start in \|0⟩:

$$
|0\rangle \otimes |0\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix} \otimes \begin{pmatrix} 1 \\ 0 \end{pmatrix} = \begin{pmatrix} 1 \cdot 1 \\ 1 \cdot 0 \\ 0 \cdot 1 \\ 0 \cdot 0 \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix} = |00\rangle
$$

This makes sense: both qubits are certainly 0, so the only non-zero amplitude is for outcome \|00⟩.

### Hilbert space

The **Hilbert space** for n qubits is the space of all valid state vectors with 2ⁿ entries. For one qubit the Hilbert space is 2-dimensional; for two qubits it is 4-dimensional; for n qubits it is 2ⁿ-dimensional. This exponential growth is both the source of quantum computing's power and the reason simulating quantum computers on classical hardware becomes intractable for large n.

---

## 3.6 The CNOT Gate

The **Controlled-NOT gate** (CNOT, also written CX) is the most important two-qubit gate. It takes two qubits -- a **control** and a **target** -- and flips the target if and only if the control is \|1⟩.

In the standard basis ordering (\|00⟩, \|01⟩, \|10⟩, \|11⟩), with qubit 0 as control and qubit 1 as target, the CNOT matrix is:

$$
\text{CNOT} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}
$$

Reading the columns: \|00⟩ → \|00⟩ (control is 0, no flip), \|01⟩ → \|01⟩ (control is 0), \|10⟩ → \|11⟩ (control is 1, target flips 0→1), \|11⟩ → \|10⟩ (control is 1, target flips 1→0).

---

## 3.7 Entanglement

**Entanglement** is a uniquely quantum phenomenon: two qubits become correlated in a way that cannot be explained by any classical mechanism. An entangled state is one that *cannot* be written as a tensor product of two individual qubit states. When you measure one qubit of an entangled pair, the outcome of the other qubit is instantly determined, no matter how far apart the qubits are [3].

The simplest and most famous entangled states are the **Bell states**. The first Bell state (often called Φ⁺) is:

$$
|\Phi^+\rangle = \frac{|00\rangle + |11\rangle}{\sqrt{2}} = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 0 \\ 0 \\ 1 \end{pmatrix}
$$

In this state, if you measure qubit 0 and get 0, qubit 1 will *certainly* be 0 as well. If you measure qubit 0 and get 1, qubit 1 will certainly be 1. The outcomes are perfectly correlated, but each individual outcome is random (50/50). This is entanglement.

---

## 3.8 Worked Example 2: Building the Bell State \|Φ⁺⟩

**Goal:** Start with two qubits both in \|0⟩, apply H to qubit 0, then apply CNOT, and show that the result is the entangled Bell state.

### Step 1 -- Initial state

Both qubits start in \|0⟩. The joint state is the tensor product:

$$
|00\rangle = |0\rangle \otimes |0\rangle = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix}
$$

The four entries correspond to amplitudes for \|00⟩, \|01⟩, \|10⟩, \|11⟩ respectively. Only \|00⟩ has amplitude 1; the rest are 0.

### Step 2 -- Apply H to qubit 0

We need to apply the Hadamard gate to qubit 0 while leaving qubit 1 unchanged. In the two-qubit space, this means applying the 4×4 matrix (H ⊗ I), where I is the 2×2 identity matrix:

$$
H \otimes I = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \otimes \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}
= \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 0 & -1 & 0 \\ 0 & 1 & 0 & -1 \end{pmatrix}
$$

Multiply this matrix by the initial state vector:

$$
(H \otimes I)|00\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 0 & -1 & 0 \\ 0 & 1 & 0 & -1 \end{pmatrix}\begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix}
$$

Computing each entry (dot product of each row with [1,0,0,0]):

- Row 1: (1/√2)(1·1 + 0·0 + 1·0 + 0·0) = 1/√2
- Row 2: (1/√2)(0·1 + 1·0 + 0·0 + 1·0) = 0
- Row 3: (1/√2)(1·1 + 0·0 + (−1)·0 + 0·0) = 1/√2
- Row 4: (1/√2)(0·1 + 1·0 + 0·0 + (−1)·0) = 0

$$
(H \otimes I)|00\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 0 \\ 1 \\ 0 \end{pmatrix} = \frac{|00\rangle + |10\rangle}{\sqrt{2}}
$$

**Interpretation so far:** qubit 0 is in the superposition \|+⟩ = (|0⟩+|1⟩)/√2, while qubit 1 is still \|0⟩. The joint state is the tensor product of these, which is why only \|00⟩ and \|10⟩ have non-zero amplitudes. The qubits are *not yet entangled* -- we can still describe each qubit independently.

### Step 3 -- Apply CNOT (control = qubit 0, target = qubit 1)

$$
\text{CNOT} \cdot \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 0 \\ 1 \\ 0 \end{pmatrix}
= \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}\begin{pmatrix} 1 \\ 0 \\ 1 \\ 0 \end{pmatrix}
$$

Computing each entry:

- Row 1: 1·1 + 0·0 + 0·1 + 0·0 = 1
- Row 2: 0·1 + 1·0 + 0·1 + 0·0 = 0
- Row 3: 0·1 + 0·0 + 0·1 + 1·0 = 0
- Row 4: 0·1 + 0·0 + 1·1 + 0·0 = 1

$$
|\Phi^+\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 0 \\ 0 \\ 1 \end{pmatrix} = \frac{|00\rangle + |11\rangle}{\sqrt{2}}
$$

### Step 4 -- Verify normalization

$$
|1/\sqrt{2}|^2 + |0|^2 + |0|^2 + |1/\sqrt{2}|^2 = \frac{1}{2} + 0 + 0 + \frac{1}{2} = 1 \quad \checkmark
$$

### Step 5 -- Predict measurement outcomes

Using the Born rule on each basis state:

| Outcome | Amplitude | Probability |
|---------|-----------|-------------|
| \|00⟩ | 1/√2 | (1/√2)² = 1/2 = 50% |
| \|01⟩ | 0 | 0% |
| \|10⟩ | 0 | 0% |
| \|11⟩ | 1/√2 | (1/√2)² = 1/2 = 50% |

**Key observation:** You can *only* get \|00⟩ or \|11⟩ -- never \|01⟩ or \|10⟩. The two qubits are perfectly correlated. If you measure qubit 0 and get 0, qubit 1 is guaranteed to be 0, and vice versa. This is entanglement: the state of the pair cannot be described by specifying the state of each qubit independently. There is no way to write (1/√2)(|00⟩ + |11⟩) as a tensor product (a, b)ᵀ ⊗ (c, d)ᵀ of two individual qubit states.

---

## 3.9 Measurement and Collapse

When you **measure** a qubit, two things happen:

1. **You obtain a classical outcome** (0 or 1) with probability given by the Born rule.
2. **The state vector collapses** -- it instantaneously changes to the basis state corresponding to your outcome.

After measurement, the superposition is gone. If you had the state (1/√2)|0⟩ + (1/√2)|1⟩ and you measured 0, the state is now just \|0⟩. If you measure again immediately, you will get 0 with certainty.

This is **collapse** (also called "wave-function collapse"). It is irreversible: there is no gate you can apply after measurement to recover the original superposition, because the measurement has destroyed the information about the relative amplitudes.

**Why does collapse matter for cryptography?** Collapse is the foundation of quantum key distribution (Phase 5). If an eavesdropper tries to measure a qubit in transit, they cause collapse, which introduces detectable errors. This is what makes quantum communication fundamentally different from classical communication: *you cannot observe a quantum state without disturbing it* [3].

---

## 3.10 Summary: The Quantum Gate Toolbox

| Gate | Matrix | Size | Effect |
|------|--------|------|--------|
| X (Pauli-X) | [[0,1],[1,0]] | 2×2 | Bit flip: \|0⟩ ↔ \|1⟩ |
| Z (Pauli-Z) | [[1,0],[0,−1]] | 2×2 | Phase flip: \|1⟩ → −\|1⟩ |
| H (Hadamard) | (1/√2)[[1,1],[1,−1]] | 2×2 | Creates superposition |
| CNOT | [[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]] | 4×4 | Flips target if control = \|1⟩ |

These four gates, together with measurement, are sufficient to understand the BB84 protocol (Phase 5) and the basic ideas behind Shor's algorithm (Phase 4).

---

## Self-Check Questions

1. **Normalization check.** Is the state vector (1/2, √3/2)ᵀ a valid qubit state? Compute |1/2|² + |√3/2|² and check whether it equals 1.

2. **Gate application.** Apply the Pauli-X gate to the state \|+⟩ = (1/√2)(|0⟩ + |1⟩). Write out the matrix multiplication and simplify. What is the resulting state? Does it change the measurement probabilities?

3. **Multi-qubit tensor product.** Compute the tensor product \|1⟩ ⊗ \|+⟩. Write the resulting 4-element vector and identify which basis states have non-zero amplitudes.

4. **Born rule prediction.** A two-qubit system is in state (1/2)|00⟩ + (1/2)|01⟩ + (1/2)|10⟩ + (1/2)|11⟩. What is the probability of measuring \|01⟩? What is the probability that qubit 0 is measured as 0 (regardless of qubit 1)?

5. **Entanglement test.** Can you write the Bell state (1/√2)(|00⟩ + |11⟩) as a tensor product of two single-qubit states? Try (a, b)ᵀ ⊗ (c, d)ᵀ and show why the system of equations has no solution.

---

## References

- **[1]** S. Diehl, "Classical and Quantum Computing." [https://www.stephendiehl.com/posts/classical_quantum/](https://www.stephendiehl.com/posts/classical_quantum/)
- **[2]** Quantum Computing UK, "Introduction to Quantum Logic Gates and Matrices." [https://quantumcomputinguk.org/tutorials/introduction-to-quantum-logic-gates-and-matrices](https://quantumcomputinguk.org/tutorials/introduction-to-quantum-logic-gates-and-matrices)
- **[3]** M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information*, Cambridge University Press (optional textbook reference).
