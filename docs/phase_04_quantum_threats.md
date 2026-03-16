# Phase 4: Quantum Threats -- Shor's Algorithm and Grover's Algorithm

**Estimated time:** 8--12 hours

## Objective

Understand how quantum computers threaten modern cryptography. Learn the high-level mechanics of Shor's algorithm (which breaks RSA and elliptic-curve cryptography) and Grover's algorithm (which weakens symmetric ciphers), and quantify the impact in terms of "bits of security."

## Prerequisites

- **Phase 0 -- Prerequisites:** basic modular arithmetic (computing remainders), greatest common divisor (GCD).
- **Phase 2 -- Classical Crypto Basics:** RSA key generation (factoring is hard), AES (symmetric encryption), the concept of key length.
- **Phase 3 -- Quantum Computing Basics:** qubits, superposition, quantum gates, measurement, the Born rule.

---

## Key Terms Glossary

| Term | Short Definition |
|------|-----------------|
| **Polynomial time** | An algorithm whose running time grows as a polynomial function of the input size (e.g., n², n³). Considered "fast." |
| **Exponential time** | An algorithm whose running time grows as an exponential function of the input size (e.g., 2ⁿ). Considered "slow" / intractable for large inputs. |
| **Period finding** | Discovering the smallest positive integer r such that f(x+r) = f(x) for all x, given a function f. |
| **Quantum Fourier Transform (QFT)** | A quantum operation that detects hidden repetition patterns in a quantum state's amplitudes. |
| **Oracle** | A "black-box" function that an algorithm can query without knowing its internal workings. |
| **Quadratic speedup** | Reducing the number of steps from N to approximately √N -- squaring the exponent in the base rather than halving it. |
| **Brute-force search** | Trying every possible input one by one until the correct answer is found. |
| **Bits of security** | The base-2 logarithm of the number of operations an attacker needs; "128-bit security" means ~2¹²⁸ operations. |
| **Resource estimation** | Calculating how many qubits and gate operations a quantum computer needs to run a given algorithm. |
| **Logical qubit** | An idealised, error-free qubit used in algorithm descriptions. |
| **Physical qubit** | A real-world qubit that suffers from noise and errors. |
| **Error correction** | Using many physical qubits to simulate one reliable logical qubit by detecting and correcting errors. |

---

## 4.1 Why Quantum Computers Threaten Cryptography

Modern public-key cryptography (RSA, Diffie-Hellman, elliptic-curve cryptography) relies on **hard mathematical problems** -- problems that classical computers cannot solve in a reasonable time for large inputs. The two most important are:

1. **Integer factorisation:** Given a large number N = p × q (where p and q are prime), find p and q.
2. **Discrete logarithm:** Given g, gᵃ mod p, find a.

Classical algorithms for these problems require **exponential time** (or sub-exponential time, to be precise). This means the work roughly doubles every time you add one more digit to the key. For a 2048-bit RSA key, the best classical attack would take longer than the age of the universe.

A quantum computer running **Shor's algorithm** can solve both problems in **polynomial time** -- the work grows as a gentle polynomial (roughly n² or n³ in the number of digits) instead of exponentially. This is why quantum computers are an existential threat to today's public-key cryptography [1].

**Analogy:** Think of a combination lock with a billion possible combinations. A classical computer tries them one at a time (or in clever batches, but still many). Shor's algorithm is like having a device that can "hear" the internal click pattern of the lock and deduce the combination directly, needing far fewer tries.

---

## 4.2 Polynomial Time vs. Exponential Time

Before diving into the algorithms, let us make "polynomial" and "exponential" concrete with an analogy.

**How fast does the work grow?** Imagine you have a problem of "size" n (for example, n is the number of digits in the number you want to factor).

- A **polynomial-time** algorithm might take n³ steps. If n = 10, that is 1,000 steps. If n = 100, that is 1,000,000 steps. If n = 1,000, that is 1,000,000,000 steps (a billion -- large but doable for a computer).
- An **exponential-time** algorithm might take 2ⁿ steps. If n = 10, that is about 1,000 steps (similar). If n = 100, that is about 10³⁰ steps (a million trillion trillion). If n = 1,000, that is about 10³⁰⁰ steps -- more than the number of atoms in the observable universe.

The takeaway: polynomial-time algorithms remain feasible as input size grows, while exponential-time algorithms become hopelessly impractical. When we say Shor's algorithm runs in "polynomial time," we mean that factoring a 4096-bit number is hard but within reach, whereas classically it is astronomically impossible.

---

## 4.3 Shor's Algorithm -- Overview

Shor's algorithm, published by mathematician Peter Shor in 1994, factors large integers in polynomial time on a quantum computer [1]. It has two parts:

1. **Classical reduction:** Convert the factoring problem into a **period-finding** problem using standard number theory. This part runs on an ordinary computer.
2. **Quantum period finding:** Use a quantum computer to find the period of a specific function. This is the step that provides the exponential speedup.

### The idea in plain English

Shor's algorithm works like this: to factor a number N, you pick a random number *a* and study the repeating pattern (period) of the sequence a¹ mod N, a² mod N, a³ mod N, ... Once you know the period *r*, a classical formula involving the Greatest Common Divisor (GCD) extracts a factor of N. The hard part classically is finding the period *r* -- this is where the quantum computer comes in.

### The Quantum Fourier Transform (QFT)

The quantum part of Shor's algorithm uses the **Quantum Fourier Transform** (QFT). The QFT is a quantum operation that finds hidden repetition patterns in the amplitudes of a quantum state. Think of it like a tuning fork for numbers: if the amplitudes have a periodic pattern with period *r*, the QFT concentrates the probability on multiples of 1/r, allowing you to read off the period by measuring.

You do not need to understand the QFT's matrix to appreciate Shor's algorithm -- just know that it is the quantum step that makes period-finding efficient. The QFT itself runs in O(n²) gate operations, where n is the number of qubits [1].

---

## 4.4 Worked Example: Factoring N = 15 by Hand (Classical Steps of Shor's Algorithm)

This example walks through the *classical* steps of Shor's algorithm to show what the quantum computer replaces. We factor N = 15 (which is 3 × 5, so we know the answer).

### Step 1 -- Choose a random number *a* coprime to N

Pick a = 7. Check that gcd(7, 15) = 1 (they share no common factors), confirming a is coprime to N. If gcd(a, N) > 1, we would have found a factor already (lucky case).

### Step 2 -- Compute powers of *a* mod N and find the period *r*

Compute the sequence aˣ mod N for x = 0, 1, 2, 3, ...:

| x | 7ˣ | 7ˣ mod 15 |
|---|------|-----------|
| 0 | 1 | 1 |
| 1 | 7 | 7 |
| 2 | 49 | 4 |
| 3 | 343 | 13 |
| 4 | 2401 | 1 |
| 5 | 16807 | 7 |
| 6 | 117649 | 4 |

The sequence of remainders is: 1, 7, 4, 13, 1, 7, 4, ... It repeats with **period r = 4** (the pattern restarts after 4 steps).

**This is the step the quantum computer replaces.** Classically, for a large N, you might need to compute an astronomically long sequence to find the period. The quantum computer, using superposition and the QFT, finds the period in polynomial time.

### Step 3 -- Check that r is even

r = 4, which is even. (If r were odd, you would need to choose a different *a* and try again.)

### Step 4 -- Compute candidate factors using GCD

The mathematical theory (due to Euler and others) tells us that if r is even, then the factors of N are likely:

$$
\text{factor}_1 = \gcd(a^{r/2} - 1, \; N), \qquad \text{factor}_2 = \gcd(a^{r/2} + 1, \; N)
$$

Substituting:

- a^(r/2) = 7^(4/2) = 7² = 49
- factor₁ = gcd(49 − 1, 15) = gcd(48, 15) = 3
- factor₂ = gcd(49 + 1, 15) = gcd(50, 15) = 5

### Step 5 -- Verify

3 × 5 = 15. We have successfully factored N = 15 into its prime factors 3 and 5.

### What the quantum computer contributed

In this toy example, finding the period r = 4 was easy (just compute a few powers). For a 2048-bit RSA modulus, the period could be hundreds of digits long, and no classical algorithm can find it efficiently. Shor's quantum period-finding circuit does this in roughly n² to n³ quantum gate operations, where n is the number of bits in N [1].

---

## 4.5 Impact on RSA and Elliptic-Curve Cryptography

Shor's algorithm does not just factor integers. A variant of the same approach also solves the **discrete logarithm problem** in polynomial time. This means:

| Cryptosystem | Hard Problem | Quantum Attack | Status |
|-------------|-------------|----------------|--------|
| RSA | Integer factorisation | Shor's algorithm (polynomial) | **Broken** |
| Diffie-Hellman (DH) | Discrete logarithm | Shor's algorithm (polynomial) | **Broken** |
| Elliptic Curve (ECC) | EC discrete logarithm | Shor's variant (polynomial) | **Broken** |
| AES (symmetric) | Brute-force key search | Grover's algorithm (quadratic speedup) | **Weakened** (double key length) |

"Broken" means a sufficiently large quantum computer would crack the system in feasible time. "Weakened" means the effective security is reduced but not eliminated.

---

## 4.6 How Many Qubits Does Shor's Algorithm Need?

Knowing that Shor's algorithm *exists* is different from knowing when it will be *practical*. Running Shor's algorithm requires a large, fault-tolerant quantum computer.

### Logical vs. physical qubits

In algorithm descriptions, we talk about **logical qubits** -- idealised qubits that behave perfectly. Real quantum hardware has **physical qubits** that suffer from noise, decoherence, and gate errors. To create one reliable logical qubit, you need many physical qubits working together through **quantum error correction** (QEC). Current estimates suggest roughly 1,000 to 10,000 physical qubits per logical qubit, depending on the hardware and error rates.

### Resource estimation

**Resource estimation** is the discipline of calculating exactly how many qubits and gate operations a quantum algorithm needs for a given problem size. Microsoft's Azure Quantum Resource Estimator [3] is a tool that performs these calculations. Current estimates for breaking RSA-2048 range from roughly 4,000 logical qubits (optimistic) to 20,000+ logical qubits, which translates to millions of physical qubits [1][3].

As of 2024, the largest quantum computers have around 1,000--1,200 physical qubits, far short of the millions needed. However, hardware is improving rapidly, and the consensus among cryptographers is to begin migrating to quantum-resistant algorithms *now*, because:

1. Encrypted data captured today can be stored and decrypted later ("harvest now, decrypt later" attacks).
2. Migrating large-scale cryptographic infrastructure takes many years.

---

## 4.7 Grover's Algorithm -- Overview

Grover's algorithm, published by Lov Grover in 1996, solves the problem of searching an unstructured database (or, equivalently, inverting a function) with a **quadratic speedup** [2].

### The problem: unstructured search

Imagine you have a function f that takes an input x (from a set of N possible inputs) and returns either 0 ("wrong answer") or 1 ("correct answer"). The function is provided as an **oracle** -- a black box that you can query but whose internal workings are hidden. Classically, finding the correct input requires trying inputs one by one, needing on average N/2 queries and at most N queries.

### Grover's speedup

Grover's algorithm finds the correct input using only about √N oracle queries, which is a **quadratic speedup**. The word "quadratic" here means that the exponent is halved: if the classical cost is 2¹²⁸ (searching a 128-bit key space), the quantum cost is 2⁶⁴.

### How Grover's algorithm works (plain English)

Grover's algorithm uses two repeated steps:

1. **Oracle query:** Mark the correct answer by flipping its amplitude's sign (from + to −, or vice versa). This does not reveal the answer directly but "tags" it within the superposition.
2. **Amplitude amplification:** A reflection operation (called the "diffusion operator") that boosts the amplitude of the marked item while suppressing the others. After each iteration, the correct answer becomes slightly more probable.

After approximately (π/4)√N iterations of these two steps, the correct answer's amplitude is close to 1, and measuring gives the answer with high probability.

---

## 4.8 Impact of Grover's Algorithm on Symmetric Cryptography

Grover's algorithm applies to **brute-force key search**. For a symmetric cipher like the Advanced Encryption Standard (AES) with a k-bit key, a classical brute-force attack tries all 2ᵏ keys. Grover's algorithm reduces this to approximately 2^(k/2) quantum operations. This effectively halves the security level:

| Cipher | Key Length | Classical Security | Quantum Security (Grover) |
|--------|------------|-------------------|---------------------------|
| AES-128 | 128 bits | 128 bits | ~64 bits |
| AES-192 | 192 bits | 192 bits | ~96 bits |
| AES-256 | 256 bits | 256 bits | ~128 bits |

### What "bits of security" means

When we say a cipher has "128 bits of security," we mean an attacker needs approximately 2¹²⁸ operations to break it. Every additional bit doubles the work. So:

- 64 bits of security ≈ 2⁶⁴ ≈ 1.8 × 10¹⁹ operations -- potentially feasible for a well-resourced attacker.
- 128 bits of security ≈ 2¹²⁸ ≈ 3.4 × 10³⁸ operations -- far beyond any foreseeable capability.

Grover's algorithm reduces AES-128 from 128-bit to ~64-bit quantum security, which is considered *potentially breakable*. AES-256, reduced to ~128-bit quantum security, remains safe. The standard recommendation for the post-quantum era is: **use AES-256 for symmetric encryption** [2].

---

## 4.9 Grover's Algorithm Does NOT Break Everything

It is important to understand the limits of Grover's speedup:

1. **Only a quadratic speedup.** Unlike Shor's exponential speedup (which completely breaks RSA), Grover's speedup is "merely" quadratic. Doubling the key length fully compensates.

2. **Requires a working oracle.** The function f must be implementable as a quantum circuit. For AES, this means encoding the entire AES algorithm as a sequence of quantum gates, which is expensive in terms of qubits and circuit depth.

3. **Sequential nature.** Grover's iterations must run one after another (they cannot be parallelised in the usual sense). This limits the practical advantage because classical brute-force *can* be massively parallelised.

4. **Overhead from error correction.** Each Grover iteration involves many quantum gates, each of which must be error-corrected. The actual wall-clock time may be far longer than a classical search using specialised hardware.

For these reasons, the practical threat of Grover's algorithm to AES-256 is considered low. The primary quantum threat to cryptography comes from Shor's algorithm against public-key systems.

---

## 4.10 Timeline and the "Q-Day" Debate

When will a quantum computer large enough to run Shor's algorithm against RSA-2048 exist? Estimates vary widely:

- **Optimistic estimates:** 2030--2035 (assuming rapid hardware progress).
- **Conservative estimates:** 2040--2050 or later.
- **Some researchers:** argue that fundamental engineering obstacles may delay this further.

Regardless of the exact timeline, the cryptographic community has already begun the migration to **post-quantum cryptography** (PQC) -- algorithms believed to resist both classical and quantum attacks. NIST finalised its first PQC standards in August 2024 (see Phase 7). The guiding principle is: *plan for the worst case, not the average case* [1][3].

---

## 4.11 Summary

| Algorithm | Target | Speedup | Impact |
|-----------|--------|---------|--------|
| Shor's | Public-key crypto (RSA, ECC, DH) | Exponential (polynomial vs. exponential) | Completely breaks these systems |
| Grover's | Symmetric crypto (AES), hash functions | Quadratic (√N vs. N) | Halves effective security; mitigated by doubling key length |

**The bottom line:**
- All widely-used public-key cryptosystems (RSA, Diffie-Hellman, ECC) will be broken by a sufficiently large quantum computer.
- Symmetric ciphers and hash functions are weakened but not broken -- just use larger keys/outputs.
- The transition to post-quantum cryptography should start now.

---

## Self-Check Questions

1. **Polynomial vs. exponential.** A classical factoring algorithm takes about 2^(n^(1/3)) steps for an n-bit number. Is this polynomial or exponential in n? (Hint: is the exponent a polynomial function of n, or does n appear in the exponent?)

2. **Shor's classical steps.** Factor N = 21 using the classical steps of Shor's algorithm with a = 2. Compute 2ˣ mod 21 for x = 0, 1, ..., until you find the period r. Then compute gcd(2^(r/2) − 1, 21) and gcd(2^(r/2) + 1, 21).

3. **Grover's impact.** A hash function produces 256-bit outputs. Classically, finding a preimage (an input that hashes to a given output) requires about 2²⁵⁶ operations. How many quantum operations would Grover's algorithm need? Is the result still considered secure?

4. **Why not just double the RSA key?** Shor's algorithm runs in polynomial time. If you double the RSA key length from 2048 to 4096 bits, does that make it quantum-safe? Why or why not?

5. **Logical vs. physical qubits.** If a quantum error correction code needs 1,000 physical qubits per logical qubit, and Shor's algorithm needs 4,000 logical qubits to factor RSA-2048, how many physical qubits are needed in total?

---

## References

- **[1]** P. Shor, "Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer," 1995. [https://arxiv.org/abs/quant-ph/9508027](https://arxiv.org/abs/quant-ph/9508027)
- **[2]** L. K. Grover, "A Fast Quantum Mechanical Algorithm for Database Search," 1996. [https://arxiv.org/abs/quant-ph/9605043](https://arxiv.org/abs/quant-ph/9605043)
- **[3]** Microsoft, "Azure Quantum Resource Estimator." [https://learn.microsoft.com/en-us/azure/quantum/overview-resources-estimator](https://learn.microsoft.com/en-us/azure/quantum/overview-resources-estimator)
