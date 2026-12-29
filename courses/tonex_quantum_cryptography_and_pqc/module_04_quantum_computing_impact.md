# Module 4: Quantum Computing and Cryptographic Implications

**Course:** Quantum Cryptography and Post-Quantum Cryptology Training (Tonex)
**Estimated study time:** 3–4 hours
**Prerequisites assumed:** None — every concept is explained from first principles.

---

## Learning Objectives

After completing this module you will be able to:

- **Explain** how a quantum computer processes information using qubits, quantum gates, and quantum circuits.
- **Describe** Shor's algorithm at a conceptual level and articulate why it breaks RSA, Diffie-Hellman, and elliptic-curve cryptography.
- **Describe** Grover's algorithm and calculate its impact on the effective security level of symmetric ciphers such as AES.
- **Assess** which families of cryptographic algorithms survive a large-scale quantum computer and which do not.
- **Outline** practical strategies — increased key sizes, post-quantum algorithm migration, hybrid schemes, and crypto agility — that organisations can adopt today.

---

## Key Terms Glossary

| Term | Plain-English Definition |
|------|--------------------------|
| **Quantum computer** | A computer that stores and manipulates information using quantum-mechanical phenomena (superposition and entanglement) instead of ordinary electrical voltages representing 0 or 1. |
| **Quantum circuit** | A sequence of quantum gates applied to a set of qubits, analogous to a circuit diagram in classical electronics. The circuit is read left-to-right: each column is one time step. |
| **Quantum gate** | A basic operation on one or more qubits that changes their quantum state. It is the quantum equivalent of a classical logic gate (AND, OR, NOT). Every quantum gate is *reversible* — you can always undo it. |
| **Gate model** | The most common model of quantum computation, where a calculation is expressed as a sequence of quantum gates acting on qubits, followed by a measurement. |
| **Universal gate set** | A small collection of quantum gates from which *any* quantum computation can be built, just as NAND gates alone can build any classical circuit. A common universal set is {Hadamard, T, CNOT}. |
| **Hadamard gate (H)** | A single-qubit gate that puts a qubit into an equal superposition of 0 and 1. If the qubit starts as \|0⟩, the Hadamard gate produces (1/√2)(\|0⟩ + \|1⟩). Think of it as flipping a perfectly fair quantum coin. |
| **CNOT gate** | A two-qubit gate: "Controlled NOT." It flips the second qubit (the *target*) if and only if the first qubit (the *control*) is 1. It is the standard way to create entanglement between two qubits. |
| **Quantum parallelism** | The phenomenon whereby a quantum computer can evaluate a function on many inputs *simultaneously* by preparing the input register in a superposition of all possible values. A single circuit evaluation touches all 2^n input combinations at once. |
| **Quantum Fourier Transform (QFT)** | The quantum analogue of the classical Discrete Fourier Transform. It converts a quantum state from the "time" basis into the "frequency" basis, revealing periodic patterns. QFT is the key sub-routine inside Shor's algorithm. |
| **Period finding** | The mathematical problem of determining the smallest positive integer *r* such that f(x) = f(x + r) for a given function f. Shor's algorithm converts the hard problems of factoring and discrete logarithms into period-finding problems. |
| **Shor's algorithm** | A quantum algorithm (Peter Shor, 1994) that factors large integers and computes discrete logarithms in *polynomial* time, rendering RSA, Diffie-Hellman, and elliptic-curve cryptography insecure. |
| **Polynomial time** | An algorithm runs in polynomial time if its running time grows as n^k for some fixed k, where n is the input size. Example: sorting a list of n items takes roughly n·log(n) steps. Polynomial-time algorithms are considered *efficient*. |
| **Exponential time** | An algorithm runs in exponential time if its running time grows as k^n. Example: trying every possible key of length n bits takes 2^n steps. Exponential-time algorithms become impractical for large inputs. |
| **Factoring** | Decomposing a composite integer N into its prime factors. For example, 15 = 3 × 5. No known *classical* algorithm can factor large numbers in polynomial time; the best classical method (General Number Field Sieve) is sub-exponential but still impractical for 2048-bit numbers. |
| **Discrete logarithm** | Given a group element g and a value h = g^x, find the exponent x. The security of Diffie-Hellman key exchange and elliptic-curve cryptography depends on the assumed hardness of this problem. |
| **Grover's algorithm** | A quantum algorithm (Lov Grover, 1996) that searches an unstructured list of N items in roughly √N steps instead of the classical N steps. It provides a *quadratic* speedup, not an exponential one. |
| **Oracle** | In algorithm theory, an oracle is a "black box" function that answers a specific yes/no question in one step. In Grover's algorithm, the oracle marks the correct answer by flipping the phase of the corresponding quantum state. |
| **Amplitude amplification** | A quantum technique that increases the probability of measuring the correct answer while decreasing the probability of wrong answers. Grover's algorithm is the most famous application of amplitude amplification. |
| **Quadratic speedup** | A speedup that reduces the number of steps from N to roughly √N. This is significant but far less dramatic than an *exponential* speedup (from 2^n to n^k). |
| **Brute-force search** | Trying every possible candidate until the correct one is found. For a key of n bits, brute-force requires up to 2^n attempts. |
| **Bits of security** | A measure of cryptographic strength: a scheme offers *b* bits of security if the best known attack requires roughly 2^b operations. AES-256 offers 256 bits of security against classical attacks, but only 128 bits against Grover's algorithm. |
| **Logical qubit** | An error-corrected qubit that behaves as an ideal, noise-free qubit. It is built from many noisy *physical* qubits using quantum error correction codes. |
| **Physical qubit** | A single real-world qubit implemented in hardware (e.g., a superconducting circuit, a trapped ion, or a photon). Physical qubits are noisy and error-prone. |
| **Quantum error correction** | A family of techniques that protect quantum information from noise by encoding one logical qubit across many physical qubits. Errors are detected and corrected without collapsing the quantum state. |
| **Surface code** | The most widely studied quantum error correction code. It arranges physical qubits in a two-dimensional grid and uses nearest-neighbour interactions, making it well suited to superconducting hardware. The surface code typically requires ~1,000 physical qubits per logical qubit at current noise levels. |
| **T-gate count** | The number of T-gates (a specific non-Clifford gate) required by a quantum circuit. T-gates are the most expensive gates to implement fault-tolerantly, so the T-gate count is a key metric for estimating the real cost of a quantum algorithm. |
| **Resource estimation** | The process of calculating how many logical qubits, physical qubits, and gate operations a quantum algorithm needs to solve a specific problem at a specific size — for example, factoring a 2048-bit RSA modulus. |
| **Q-Day** | The hypothetical future date on which a quantum computer becomes powerful enough to break widely deployed public-key cryptography (RSA-2048, ECDSA-256, etc.) in a practical time frame. |
| **Crypto agility** | Designing software and protocols so that cryptographic algorithms can be swapped out quickly and cheaply, without re-architecting the entire system. Crypto agility is the single most important engineering practice for surviving Q-Day. |
| **Hybrid cryptography** | Using *two* cryptographic algorithms in parallel — typically one classical (e.g., ECDH) and one post-quantum (e.g., ML-KEM) — so that the system remains secure as long as *at least one* of the two algorithms is unbroken. |
| **Algorithm substitution** | Replacing one cryptographic algorithm with another inside an existing protocol or system. A crypto-agile architecture makes algorithm substitution straightforward; a brittle one makes it a multi-year project. |

---

## 4.1 Quantum Computing Basics

### 4.1.1 From Bits to Qubits

A classical computer stores information as **bits**. Each bit is either 0 or 1 — like a light switch that is either off or on. A classical processor manipulates bits using **logic gates** (AND, OR, NOT) wired together into circuits.

A quantum computer replaces bits with **qubits**. A qubit can be 0, or 1, or — crucially — a *superposition* of both at the same time. Imagine a coin spinning in the air: it is neither heads nor tails until it lands. While spinning, it has some probability of landing heads and some probability of landing tails. A qubit in superposition is similar: it carries amplitudes for both 0 and 1 simultaneously [1].

When you *measure* a qubit, the superposition collapses and you get a definite 0 or 1. The trick in quantum computing is to orchestrate the qubits so that the measurement at the end yields the answer you want with high probability.

### 4.1.2 The Gate Model of Quantum Computing

The dominant framework for quantum computation is the **gate model**. In this model, a computation proceeds in three phases:

1. **Initialisation.** Set all qubits to the state |0⟩.
2. **Gate application.** Apply a sequence of quantum gates to the qubits. Each gate is a small, reversible transformation — rotating the qubit's state on a mathematical sphere (the Bloch sphere).
3. **Measurement.** Read out the qubits to obtain classical bits as the answer.

The sequence of gates is drawn as a **quantum circuit**, read from left to right. Each horizontal line represents one qubit; each box or symbol on the line represents a gate.

A small set of gates is enough to build *any* quantum algorithm. Such a set is called a **universal gate set**. The most common choice is:

- **Hadamard gate (H):** Creates an equal superposition. Applied to |0⟩, it produces (|0⟩ + |1⟩)/√2.
- **T gate:** Adds a phase rotation of π/4 to the |1⟩ component.
- **CNOT gate (Controlled-NOT):** A two-qubit gate that flips the target qubit when the control qubit is |1⟩. This is the primary gate for creating entanglement.

With just these three gates, you can approximate any quantum operation to arbitrary precision [1].

### 4.1.3 Quantum Parallelism

Suppose you have a function f that takes an n-bit input and produces an output. Classically, evaluating f on all 2^n inputs requires 2^n separate calls.

On a quantum computer, you can prepare all n input qubits in superposition using Hadamard gates. The resulting quantum state is an equal superposition of all 2^n possible inputs. You then pass this superposition through a quantum circuit that computes f. After a single pass, the quantum state encodes f(x) for *every* x simultaneously. This is **quantum parallelism** [1].

There is a catch: you cannot simply read out all 2^n results. Measurement collapses the state to a single outcome. The art of quantum algorithm design lies in structuring the computation so that *interference* (constructive and destructive) steers the measurement toward the useful answer. Shor's algorithm and Grover's algorithm are the two landmark examples of this art.

Think of it this way: quantum parallelism is like whispering a question into a concert hall full of people who all answer at once. You hear a roar of noise — useless on its own. But if you can arrange the acoustics so that wrong answers cancel each other out and the right answer resonates, the correct response booms back at you. That acoustic engineering is the quantum algorithm.

---

## 4.2 Shor's Algorithm

### 4.2.1 What Problem Does Shor's Algorithm Solve?

In 1994, mathematician Peter Shor showed that a quantum computer can solve two problems in **polynomial time** that are believed to be intractable for classical computers [2]:

1. **Integer factorisation:** Given a composite number N, find its prime factors. For example, factor 15 into 3 × 5.
2. **Discrete logarithm:** Given g and h = g^x mod p, find x.

The security of the following widely deployed cryptosystems rests on the assumed *classical* hardness of these problems:

| Cryptosystem | Hard Problem | Broken by Shor? |
|-------------|-------------|-----------------|
| RSA (encryption & signatures) | Integer factorisation | Yes |
| Diffie-Hellman (key exchange) | Discrete logarithm | Yes |
| ECDH / ECDSA / Ed25519 | Elliptic-curve discrete logarithm | Yes |
| DSA | Discrete logarithm | Yes |

Shor's algorithm does not merely speed these attacks up by a constant factor. It changes the *complexity class*: from exponential (or sub-exponential) time to polynomial time. For RSA-2048, the best classical factoring algorithm (General Number Field Sieve) would take billions of years on current hardware. Shor's algorithm, running on a sufficiently large quantum computer, could do it in hours [2][4].

### 4.2.2 High-Level Flow

Shor's algorithm has two parts — one classical, one quantum.

**Classical part (runs on an ordinary computer):**

1. Pick a random integer *a* where 1 < a < N.
2. Compute gcd(a, N). If the result is greater than 1, you have found a factor — you are done (lucky guess).
3. Otherwise, define the function f(x) = a^x mod N. This function is **periodic**: there exists a smallest positive integer *r* (the *period* or *order*) such that a^r ≡ 1 (mod N), meaning f(x) = f(x + r) for all x.
4. Once you know the period *r*:
   - If *r* is odd, go back to step 1 and pick a new *a*.
   - If *r* is even, compute gcd(a^(r/2) − 1, N) and gcd(a^(r/2) + 1, N). With high probability, at least one of these gives a non-trivial factor of N.

The hard step is **finding the period *r***. Classically, this takes exponential time for large N. This is exactly the step that the quantum computer accelerates.

**Quantum part (period finding):**

1. Prepare two quantum registers. The first holds the input *x* in superposition; the second will hold f(x) = a^x mod N.
2. Apply Hadamard gates to the first register, creating a uniform superposition of all x values from 0 to some large power of 2.
3. Compute f(x) = a^x mod N using a reversible quantum circuit, writing the result into the second register.
4. Apply the **Quantum Fourier Transform (QFT)** to the first register. The QFT is the quantum analogue of the classical discrete Fourier transform. It converts the periodic structure of f into sharp peaks in the frequency domain.
5. Measure the first register. The measurement result is (approximately) a multiple of 2^n / r, where 2^n is the size of the register.
6. Use classical continued-fraction expansion to extract *r* from the measurement result.

The entire quantum circuit runs in time polynomial in log(N) — that is, polynomial in the number of digits of N [2].

### 4.2.3 Why This Breaks RSA and ECC

**RSA** relies on the fact that, given a large modulus N = p × q (product of two large primes), no classical algorithm can efficiently recover p and q. Shor's algorithm factors N in polynomial time, immediately revealing the private key.

**Diffie-Hellman and DSA** rely on the hardness of the discrete logarithm problem in the multiplicative group of integers modulo a prime. Shor's algorithm solves discrete logarithms in polynomial time, so both schemes collapse.

**Elliptic-curve cryptography (ECDH, ECDSA, Ed25519)** relies on the hardness of the elliptic-curve discrete logarithm problem. Shor's algorithm generalises to elliptic-curve groups, and in fact ECC is *more* vulnerable than RSA in a specific sense: the best classical attacks on ECC are already fully exponential (unlike the sub-exponential GNFS for RSA), so the quantum speedup over classical is even more dramatic. An ECC key that would take 2^128 classical steps to break would take only a few thousand logical qubits and polynomial time to break with Shor's algorithm [2][4].

The bottom line: **every public-key cryptosystem in widespread use today is broken by a sufficiently large quantum computer running Shor's algorithm**. There is no "double the key size" mitigation for these schemes — the attack is polynomial, so increasing key size merely adds a polynomial cost to the attacker.

---

## 4.3 Grover's Algorithm

### 4.3.1 What Problem Does Grover's Algorithm Solve?

In 1996, Lov Grover published a quantum algorithm for **unstructured search** [3]. The problem: you have a list of N items, exactly one of which is "marked" (the correct answer). Classically, you must check items one by one, requiring on average N/2 checks and at worst N checks.

Grover's algorithm finds the marked item in approximately **√N** steps. For a search space of 2^128 items (e.g., all possible 128-bit keys), Grover's algorithm needs about 2^64 steps instead of 2^128. This is a **quadratic speedup** — impressive, but far less devastating than Shor's *exponential* speedup.

### 4.3.2 How It Works: Oracle and Amplitude Amplification

Grover's algorithm uses two key ingredients:

**1. The Oracle**

An oracle is a quantum subroutine that recognises the correct answer. You give it a candidate and it answers "yes" or "no" by flipping the *phase* (the sign of the amplitude) of the correct state. Importantly, the oracle does not reveal the answer directly — it merely tags it. Think of the oracle as a teacher who can mark a test paper (correct or incorrect) but does not tell you the answers in advance.

In the context of key search, the oracle takes a candidate key, encrypts a known plaintext, and checks whether the ciphertext matches the known ciphertext. If it matches, the oracle flips the phase.

**2. Amplitude Amplification**

After the oracle has tagged the correct answer with a negative phase, Grover's algorithm applies a sequence of operations called the **Grover diffusion operator**. This operator reflects all amplitudes around their mean value. The combined effect of the oracle followed by the diffusion operator is to *increase* the amplitude of the correct answer and *decrease* the amplitudes of all wrong answers.

Each application of (oracle + diffusion) is called a **Grover iteration**. After approximately (π/4)·√N iterations, the amplitude of the correct answer is close to 1, and measuring the qubits yields the correct answer with high probability [3].

An analogy: imagine a flat swimming pool with tiny waves. One spot (the correct answer) has a small bump upward. The oracle presses that bump downward (flips its phase). The diffusion operator then reflects everything about the average water level, which has the effect of turning that dip into a tall peak. After a few rounds, the peak is so tall that it is the overwhelmingly likely measurement outcome.

### 4.3.3 Quadratic, Not Exponential

It is critical to understand that Grover's speedup is *quadratic*, not exponential. Consider the distinction:

| Speedup Type | Classical | Quantum | Example |
|-------------|-----------|---------|---------|
| **Quadratic** (Grover) | 2^128 steps | 2^64 steps | Brute-forcing AES-128 |
| **Exponential** (Shor) | 2^1024 steps (approximately) | ~1024^3 steps | Factoring RSA-2048 |

A quadratic speedup is significant — it halves the *exponent* — but it does not change the fundamental nature of the problem from intractable to easy. Exponential speedup, as Shor provides, does.

This distinction is precisely why symmetric-key cryptography can survive the quantum era with a simple key-size increase, while public-key cryptography based on factoring and discrete logarithms cannot.

---

## 4.4 Impact on Symmetric Key Cryptography

### 4.4.1 Grover's Attack on Block Ciphers

Grover's algorithm is the most relevant quantum threat to symmetric ciphers such as AES. To apply Grover's algorithm to key recovery, the attacker:

1. Obtains a known (plaintext, ciphertext) pair.
2. Builds a Grover oracle that, given a candidate key *k*, encrypts the known plaintext under *k* and checks whether the result matches the known ciphertext.
3. Runs Grover's algorithm over the space of all possible keys.

For a key of length *n* bits, the search space has N = 2^n entries. Grover's algorithm finds the key in approximately (π/4)·√(2^n) = (π/4)·2^(n/2) oracle calls [3]. In security terms, **Grover's algorithm halves the effective bit-security of any symmetric cipher**.

| Cipher | Key Length | Classical Security | Post-Quantum Security (Grover) |
|--------|------------|-------------------|-------------------------------|
| AES-128 | 128 bits | 128-bit | **64-bit** — insecure |
| AES-192 | 192 bits | 192-bit | **96-bit** — marginal |
| AES-256 | 256 bits | 256-bit | **128-bit** — secure |
| ChaCha20 | 256 bits | 256-bit | **128-bit** — secure |

A 64-bit security level is considered completely inadequate by modern standards — it is brute-forceable by classical supercomputers, let alone a quantum machine. A 128-bit security level, on the other hand, remains far beyond any foreseeable attack.

### 4.4.2 Mitigation: Double the Key Size

The remedy is straightforward: **use 256-bit keys**. AES-256 is already widely supported and deployed. Under Grover's attack, AES-256 provides 128 bits of security — the same level that AES-128 provides today against classical attacks. For most applications, this means that the existing cipher (AES) is fine; only the key length needs to increase [5].

This is a remarkably gentle migration compared to the upheaval required for public-key cryptography. In many systems, switching from AES-128 to AES-256 is a configuration change, not a protocol redesign.

### 4.4.3 Caveats

There are practical reasons why Grover's attack is even less threatening than the table above suggests:

- **Circuit depth.** Each Grover iteration requires a full AES encryption circuit implemented as a sequence of quantum gates. AES has 10–14 rounds of complex operations (SubBytes, ShiftRows, MixColumns, AddRoundKey), each of which must be implemented reversibly in quantum gates. The resulting quantum circuit is enormous.
- **Parallelism does not help as much.** Unlike classical brute-force, Grover's algorithm does not parallelise well. Running *k* copies of Grover in parallel gives only a √k improvement, not a factor-of-*k* improvement [3].
- **Error correction overhead.** Each logical qubit needs ~1,000 physical qubits with current error correction techniques. A Grover attack on AES-128 would need thousands of logical qubits and an astronomical number of T-gates.

For these reasons, most cryptographers consider Grover's attack on AES-256 to be a *theoretical* concern rather than a near-term practical threat. Nevertheless, the conservative posture is to mandate 256-bit keys, and this is exactly what the NSA's CNSA 2.0 guidance recommends [5].

---

## 4.5 Impact on Public Key Cryptography

### 4.5.1 Total Collapse

Unlike symmetric cryptography, where Grover's algorithm merely halves the effective key length, Shor's algorithm delivers a *qualitative* change: it converts problems that are classically intractable (factoring, discrete logarithm) into problems solvable in polynomial time.

The practical consequence is stark. Every public-key algorithm in mainstream use today is completely broken:

| Algorithm | Use Case | Based On | Status After Shor |
|-----------|----------|----------|-------------------|
| RSA-2048 | Encryption, signatures | Integer factorisation | **Broken** |
| RSA-4096 | Encryption, signatures | Integer factorisation | **Broken** |
| DH-2048 | Key exchange | Discrete logarithm | **Broken** |
| ECDH (P-256, P-384) | Key exchange | EC discrete logarithm | **Broken** |
| ECDSA (P-256, P-384) | Digital signatures | EC discrete logarithm | **Broken** |
| Ed25519 / Ed448 | Digital signatures | EC discrete logarithm | **Broken** |

### 4.5.2 Why "Double the Key" Does Not Work

For symmetric ciphers, doubling the key size restores security because Grover's speedup is only quadratic. For public-key schemes, the attack is *polynomial*, so increasing the key size only increases the attacker's work *polynomially* — they can simply run Shor's algorithm a little longer. To regain meaningful security against Shor, you would need keys so astronomically large that the scheme becomes impractical [2].

Consider RSA as a concrete example. Shor's algorithm factors an n-bit modulus in roughly O(n^2 · log(n) · log(log(n))) quantum gate operations. If you double the modulus from 2048 bits to 4096 bits, the quantum attacker's work roughly quadruples — a trivial increase. To force the quantum attacker to do 2^128 operations, you would need an RSA modulus of roughly 2^128 bits, which is a number with about 10^37 digits. Storing such a key would require more atoms than exist in the observable universe. Clearly, this is not a viable defence.

### 4.5.3 The Urgent Need to Switch Algorithm Families

Because no practical key-size increase can save RSA, DH, or ECC from Shor's algorithm, the only viable defence is to **replace these algorithms entirely** with new algorithms whose underlying mathematical problems are believed to be hard for both classical and quantum computers. This is the essence of **post-quantum cryptography (PQC)**, covered in detail in Module 3.

The main families of quantum-resistant algorithms are:

- **Lattice-based** (e.g., ML-KEM, ML-DSA) — based on the hardness of problems like Learning With Errors (LWE) in high-dimensional lattices.
- **Hash-based** (e.g., SPHINCS+, XMSS) — based on the security of hash functions, which are minimally affected by quantum computers.
- **Code-based** (e.g., Classic McEliece) — based on the hardness of decoding random linear codes.
- **Multivariate polynomial** — based on the hardness of solving systems of multivariate quadratic equations.

NIST completed its initial PQC standardisation in 2024, selecting ML-KEM (for key encapsulation) and ML-DSA (for digital signatures) as the primary standards, with SLH-DSA (SPHINCS+) as a hash-based backup [5].

---

## 4.6 How Many Qubits Are Needed?

### 4.6.1 Resource Estimation for Breaking RSA-2048

The question "When will quantum computers break RSA?" reduces to a hardware engineering question: how many qubits, and of what quality, are needed to run Shor's algorithm on a 2048-bit modulus?

The most detailed public analysis is by Gidney and Ekerå (2021), who designed an optimised quantum circuit for factoring RSA-2048 [4]. Their key findings:

| Metric | Value |
|--------|-------|
| Logical qubits required | ~4,000 |
| Physical qubits (surface code, error rate 10^−3) | ~20 million |
| T-gate count | ~2.7 × 10^11 (270 billion) |
| Runtime (at 1 μs cycle time) | ~8 hours |

The numbers are sobering in both directions. On one hand, 8 hours is shockingly fast — an RSA-2048 key broken before lunch. On the other hand, 20 million physical qubits is orders of magnitude beyond today's hardware.

### 4.6.2 Logical vs. Physical Qubits

A **physical qubit** is a single hardware element — a superconducting circuit, a trapped ion, a photon, etc. Physical qubits are noisy: they lose their quantum state (decohere) and accumulate errors.

A **logical qubit** is a *virtual* qubit built from many physical qubits using **quantum error correction**. The most practical scheme studied today is the **surface code**, which arranges physical qubits in a two-dimensional grid. Errors are detected by measuring "syndrome" qubits around each data qubit. The number of physical qubits per logical qubit depends on the physical error rate:

| Physical Error Rate | Physical Qubits per Logical Qubit (approx.) |
|--------------------|----------------------------------------------|
| 10^−3 (current best) | ~1,000–5,000 |
| 10^−4 (near-future target) | ~500–1,000 |
| 10^−6 (long-term goal) | ~100–200 |

The Gidney–Ekerå estimate of ~20 million physical qubits assumes an error rate of about 10^−3. If error rates improve, the physical qubit count drops substantially — but even at 10^−4, you still need millions of physical qubits [4].

### 4.6.3 Current Hardware Status (2025–2026)

As of early 2026, the largest quantum processors have on the order of 1,000–1,200 physical qubits (e.g., IBM's Condor processor at 1,121 qubits, Atom Computing's 1,225 neutral-atom qubits). However:

- These qubits have error rates of roughly 10^−3 to 10^−2 for two-qubit gates.
- No processor has demonstrated more than a handful of *logical* qubits with full error correction.
- The gap between ~1,000 noisy physical qubits and ~20 million error-corrected physical qubits is roughly four orders of magnitude — a factor of 20,000.

### 4.6.4 Timeline Estimates

Predicting when a cryptographically relevant quantum computer (CRQC) will exist is notoriously difficult. Expert opinions span a wide range:

| Source | Estimated Year for CRQC |
|--------|------------------------|
| Optimistic industry projections | 2030–2035 |
| Moderate consensus | 2035–2045 |
| Conservative / sceptical | 2050+ or never |
| NSA / CNSA 2.0 guidance | Prepare now; transition by 2035 [5] |

The uncertainty is enormous, but the cryptographic community has converged on a pragmatic stance: **start migrating now**. Even if a CRQC is 15–20 years away, the migration itself will take 10–15 years for large enterprises and government systems. And data encrypted today can be recorded by adversaries and decrypted later once a quantum computer is available — the so-called "harvest now, decrypt later" threat.

---

## 4.7 Strategies for Quantum-Resistant Cryptography

### 4.7.1 Strategy 1: Increase Symmetric Key Sizes

The simplest and most immediately actionable step is to move all symmetric cryptography to **256-bit keys**. As shown in Section 4.4, AES-256 provides 128 bits of security against Grover's algorithm — a comfortable margin.

Concrete actions:
- Replace AES-128 with AES-256 in all new deployments.
- Upgrade TLS cipher suites to prefer AES-256-GCM.
- Use SHA-384 or SHA-512 for hash-based constructions (Grover's algorithm also applies to hash collision search, though the impact is less severe than for key search).

This migration is low-risk and low-effort, and should be treated as an immediate priority [5].

### 4.7.2 Strategy 2: Migrate to Post-Quantum Algorithms

The core of the quantum defence is replacing RSA, DH, and ECC with **post-quantum cryptographic (PQC) algorithms** whose security does not depend on factoring or discrete logarithms.

The primary NIST-standardised PQC algorithms (as of 2024) are:

| Algorithm | Type | Use Case | Standard |
|-----------|------|----------|----------|
| ML-KEM (Kyber) | Lattice-based | Key encapsulation | FIPS 203 |
| ML-DSA (Dilithium) | Lattice-based | Digital signatures | FIPS 204 |
| SLH-DSA (SPHINCS+) | Hash-based | Digital signatures (backup) | FIPS 205 |

These algorithms are designed to resist both classical and quantum attacks. Their underlying hardness assumptions (Learning With Errors for lattice-based, hash pre-image resistance for hash-based) are not known to be vulnerable to any quantum algorithm, including Shor's [5].

Migration requires updating protocols (TLS, SSH, IPsec, S/MIME, code signing, etc.) to support the new algorithms. This is a multi-year effort for most organisations.

### 4.7.3 Strategy 3: Hybrid Cryptography

During the transition period, many organisations will adopt a **hybrid** approach: running a classical algorithm (e.g., ECDH) and a PQC algorithm (e.g., ML-KEM) in parallel, combining their outputs.

The security guarantee of a hybrid scheme is:

> The system is secure as long as **at least one** of the two algorithms is unbroken.

This provides a safety net in both directions:
- If quantum computers arrive and break ECDH, ML-KEM still protects the session.
- If a flaw is discovered in ML-KEM (which, being relatively new, has had less scrutiny than ECDH), ECDH still protects the session.

Hybrid modes are already being deployed:
- **TLS 1.3:** Chrome and other browsers have shipped hybrid key exchange (X25519 + ML-KEM-768) since 2024.
- **SSH:** OpenSSH 9.0+ supports hybrid key exchange using sntrup761 (a lattice-based KEM) combined with X25519.
- **Signal Protocol:** Uses PQXDH, which combines X25519 with ML-KEM.

### 4.7.4 Strategy 4: Crypto Agility

Perhaps the most important long-term strategy is **crypto agility**: designing systems, protocols, and infrastructure so that cryptographic algorithms can be swapped with minimal disruption.

Crypto agility means:
- Algorithms are identified by negotiable identifiers (like TLS cipher suite IDs), not hard-coded.
- Key sizes and ciphertext sizes are not fixed at the protocol level — the protocol accommodates variable sizes.
- Certificate chains, key stores, and APIs are algorithm-neutral.
- Testing and deployment pipelines include automated checks for algorithm compliance.

The reason crypto agility is so critical is that we have been surprised before and will be surprised again. The PQC algorithms standardised in 2024 are our best current candidates, but the field is young. SIKE — a PQC finalist — was broken by a classical attack in 2022, years after it was proposed [5]. Crypto agility ensures that if an algorithm falls, you can replace it without re-engineering your entire system.

### 4.7.5 Putting It All Together: A Migration Roadmap

A practical quantum-readiness plan combines all four strategies in phases:

| Phase | Actions | Timeline |
|-------|---------|----------|
| **Phase 1 — Immediate** | Inventory all cryptographic assets. Upgrade to AES-256 and SHA-384/512. Enable crypto agility in new software. | Now – 1 year |
| **Phase 2 — Near-term** | Deploy hybrid (classical + PQC) key exchange in TLS, SSH, VPN. Begin testing PQC in non-critical systems. | 1 – 3 years |
| **Phase 3 — Medium-term** | Migrate production systems to PQC. Update certificate authorities to issue PQC certificates. Replace legacy hardware security modules (HSMs). | 3 – 7 years |
| **Phase 4 — Long-term** | Full PQC deployment. Remove classical-only fallbacks. Conduct regular algorithm audits. | 7 – 10 years |

The NSA's CNSA 2.0 guidance mandates that National Security Systems complete the transition to quantum-resistant algorithms by 2035, with preference for PQC algorithms in all new systems starting immediately [5].

---

## Worked Examples

### Worked Example A: Factoring N = 15 Using Shor's Classical Steps

We will walk through the classical portion of Shor's algorithm by hand, factoring the small number N = 15. (On a real quantum computer, the period-finding step would be done quantum-mechanically, but for a number this small we can compute it by hand.)

**Step 1: Choose a random base *a*.**

Pick a = 7. (We need 1 < a < N and gcd(a, N) = 1.)

Check: gcd(7, 15) = 1 ✓ (7 and 15 share no common factors, so we proceed.)

**Step 2: Compute successive powers of a mod N to find the period.**

We compute a^x mod 15 for x = 0, 1, 2, 3, ...:

| x | 7^x | 7^x mod 15 |
|---|-----|-----------|
| 0 | 1 | 1 |
| 1 | 7 | 7 |
| 2 | 49 | 49 mod 15 = 49 − 3×15 = 49 − 45 = **4** |
| 3 | 343 | 343 mod 15 = 343 − 22×15 = 343 − 330 = **13** |
| 4 | 2401 | 2401 mod 15 = 2401 − 160×15 = 2401 − 2400 = **1** |

The sequence is: 1, 7, 4, 13, **1**, 7, 4, 13, 1, ...

The pattern repeats with period **r = 4**.

**Step 3: Check that r is even.**

r = 4, which is even. ✓

**Step 4: Compute the candidate factors.**

Calculate a^(r/2) = 7^(4/2) = 7^2 = 49.

Now compute:
- gcd(a^(r/2) − 1, N) = gcd(49 − 1, 15) = gcd(48, 15)
- gcd(a^(r/2) + 1, N) = gcd(49 + 1, 15) = gcd(50, 15)

**Computing gcd(48, 15)** using the Euclidean algorithm:
- 48 = 3 × 15 + 3
- 15 = 5 × 3 + 0
- gcd(48, 15) = **3** ✓

**Computing gcd(50, 15)** using the Euclidean algorithm:
- 50 = 3 × 15 + 5
- 15 = 3 × 5 + 0
- gcd(50, 15) = **5** ✓

**Step 5: Verify.**

3 × 5 = 15 ✓

We have successfully factored 15 = 3 × 5.

**Key takeaway:** The only computationally hard step in Shor's algorithm is finding the period *r*. For N = 15, we computed it by brute-force enumeration. For N = a 2048-bit number, brute-force is impossible — but a quantum computer, using the Quantum Fourier Transform, can find the period in polynomial time.

---

### Worked Example B: Grover Iteration Count for AES-128

**Problem:** How many Grover iterations are needed to brute-force a 128-bit AES key?

**Setup:**

The search space is all possible 128-bit keys. The number of candidates is:

N = 2^128

Grover's algorithm finds the correct key (assuming exactly one correct key exists) in approximately:

iterations ≈ (π/4) · √N

**Calculation:**

√N = √(2^128) = 2^(128/2) = 2^64

iterations ≈ (π/4) · 2^64

Let us compute the numerical constant:

π/4 ≈ 3.14159 / 4 ≈ 0.7854

So:

iterations ≈ 0.7854 × 2^64

Since 2^64 ≈ 1.845 × 10^19:

iterations ≈ 0.7854 × 1.845 × 10^19 ≈ 1.449 × 10^19

This is approximately **1.45 × 10^19** quantum oracle calls — about 14.5 quintillion evaluations of AES.

**Interpretation in bits of security:**

Since 2^64 ≈ 1.845 × 10^19 and our iteration count is 0.7854 × 2^64, the effective security is just under 64 bits (specifically, about 63.2 bits, since log₂(0.7854) ≈ −0.35).

For comparison:
- 64-bit security is considered **broken** by modern standards. Dedicated classical hardware (like the DES cracker) demonstrated 56-bit brute-force in the 1990s. With today's hardware, 64-bit brute-force is feasible.
- 128-bit security (what AES-256 provides under Grover) is considered **safe** for the foreseeable future.

**Conclusion:** AES-128 does not provide adequate security in a post-quantum world. AES-256 should be used instead, providing 128 bits of post-quantum security.

**The full table:**

| Cipher | Key bits | Grover iterations | Effective security |
|--------|----------|-------------------|--------------------|
| AES-128 | 128 | (π/4) · 2^64 ≈ 1.45 × 10^19 | ~64 bits |
| AES-192 | 192 | (π/4) · 2^96 ≈ 6.22 × 10^28 | ~96 bits |
| AES-256 | 256 | (π/4) · 2^128 ≈ 2.67 × 10^38 | ~128 bits |

---

## References

[1] M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information*, Cambridge University Press, 2000. The standard textbook for quantum computing; covers the gate model, quantum circuits, and quantum parallelism.

[2] P. W. Shor, "Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer," *SIAM Journal on Computing*, vol. 26, no. 5, pp. 1484–1509, 1997. Originally published as arXiv:quant-ph/9508027 (1995). The foundational paper introducing the quantum factoring and discrete logarithm algorithms.

[3] L. K. Grover, "A Fast Quantum Mechanical Algorithm for Database Search," *Proceedings of the 28th Annual ACM Symposium on Theory of Computing (STOC)*, pp. 212–219, 1996. arXiv:quant-ph/9605043. The original paper on quantum search with quadratic speedup.

[4] C. Gidney and M. Ekerå, "How to Factor 2048 Bit RSA Integers in 8 Hours Using 20 Million Noisy Qubits," *Quantum*, vol. 5, p. 433, 2021. arXiv:2103.06159. The most detailed public resource estimate for quantum factoring of RSA-2048.

[5] National Security Agency (NSA), "Commercial National Security Algorithm Suite 2.0 (CNSA 2.0) FAQ," September 2022. Available at: https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF. Provides transition timelines and algorithm recommendations, including the mandate for AES-256 and PQC migration. See also NIST Post-Quantum Cryptography project: https://csrc.nist.gov/projects/post-quantum-cryptography.

---

## Self-Check Questions

**Question 1.**
Shor's algorithm converts the factoring problem into which intermediate mathematical problem that a quantum computer can solve efficiently?

<details>
<summary>Answer</summary>

**Period finding.** Shor's algorithm reduces integer factorisation to the problem of finding the period *r* of the modular exponentiation function f(x) = a^x mod N. The quantum computer solves the period-finding step efficiently using the Quantum Fourier Transform (QFT). Once the period is known, classical arithmetic (GCD computation) extracts the factors.
</details>

---

**Question 2.**
Grover's algorithm provides a quadratic speedup. If a symmetric cipher has a 256-bit key, how many bits of security does it provide against a Grover attack? What if the key is 128 bits?

<details>
<summary>Answer</summary>

Grover's algorithm halves the effective bit-security:
- A **256-bit** key provides **128 bits** of post-quantum security — still considered secure.
- A **128-bit** key provides only **64 bits** of post-quantum security — considered insecure by modern standards.

This is why CNSA 2.0 and most post-quantum guidance mandate AES-256 (or equivalent 256-bit ciphers).
</details>

---

**Question 3.**
Why can't we simply double the RSA key size (e.g., from RSA-2048 to RSA-4096) to defend against Shor's algorithm, the same way we double symmetric key sizes to defend against Grover?

<details>
<summary>Answer</summary>

Because Shor's algorithm runs in **polynomial time** with respect to key size, while Grover's runs in time proportional to the **square root** of the search space. Doubling an RSA key from 2048 to 4096 bits only increases Shor's workload by a small polynomial factor (roughly 4–8×), which is trivially absorbed. To force a quantum attacker to do 2^128 operations with Shor's algorithm, you would need an RSA modulus of approximately 2^128 bits — a number so large it cannot be stored on any conceivable computer. The only viable defence is to switch to entirely different algorithm families (lattice-based, hash-based, etc.) whose underlying problems are believed to be hard for quantum computers.
</details>

---

**Question 4.**
According to the Gidney–Ekerå (2021) resource estimate, approximately how many physical qubits are needed to factor RSA-2048, and roughly how long would the computation take?

<details>
<summary>Answer</summary>

The estimate calls for approximately **20 million physical qubits** (using the surface code with a physical error rate of ~10^−3) and a runtime of approximately **8 hours** (assuming a 1 μs gate cycle time). This translates to about 4,000 logical qubits and roughly 270 billion T-gates. As of 2026, the largest quantum processors have roughly 1,000–1,200 physical qubits — about four orders of magnitude short of the requirement.
</details>

---

**Question 5.**
What is *crypto agility*, and why is it considered the most important long-term engineering strategy for surviving the quantum transition?

<details>
<summary>Answer</summary>

**Crypto agility** is the practice of designing software, protocols, and infrastructure so that cryptographic algorithms can be replaced quickly and cheaply without re-architecting the entire system. It is considered the most important long-term strategy because:

1. **Uncertainty about algorithms:** Even the newly standardised PQC algorithms may eventually be found vulnerable (as happened with SIKE in 2022). Crypto agility ensures you can swap in a replacement promptly.
2. **Uncertainty about timelines:** We do not know exactly when large-scale quantum computers will arrive. Crypto agility lets you respond to new intelligence about quantum progress.
3. **Evolving standards:** NIST and other bodies will continue to update their recommendations. A crypto-agile architecture can adopt new standards without multi-year re-engineering efforts.
4. **Defence in depth:** Combined with hybrid cryptography (running classical + PQC in parallel), crypto agility provides layered protection against both known and unknown threats.
</details>
