# Phase 6: Post-Quantum Cryptography Theory

**Estimated time: 20-25 hours**

## Objective

Understand the mathematical problems that underpin post-quantum cryptography (PQC), learn how the three main families of PQC algorithms work (lattice-based, hash-based, and code-based), and trace the path from hard problems to the concrete NIST-standardised algorithms ML-KEM, ML-DSA, and SLH-DSA.

## Prerequisites

| Phase | Title | Why you need it |
|-------|-------|-----------------|
| 0 | [Prerequisites](phase_00_prerequisites.md) | Linear algebra (vectors, matrices, modular arithmetic) |
| 1 | [Orientation](phase_01_orientation.md) | Landscape of classical, quantum, and post-quantum crypto |
| 2 | [Classical Crypto](phase_02_classical_crypto.md) | Public-key encryption, digital signatures, key exchange |
| 3 | [Quantum Basics](phase_03_quantum_basics.md) | Qubits, superposition, measurement |
| 4 | [Quantum Threats](phase_04_quantum_threats.md) | Why Shor's algorithm breaks RSA and ECC |
| 5 | [BB84 QKD](phase_05_bb84_qkd.md) | Quantum key distribution as one defence |

---

## Key Terms Glossary

| Term | Definition |
|------|-----------|
| **Lattice** | A regular, repeating grid of points in space. In 2D you can picture evenly-spaced dots on graph paper; PQC uses the same idea in hundreds of dimensions. |
| **Shortest Vector Problem (SVP)** | Given a lattice, find the shortest non-zero vector from the origin to any lattice point. Easy in 2D, believed to be intractable in high dimensions. |
| **Closest Vector Problem (CVP)** | Given a lattice and an arbitrary target point, find the lattice point nearest to the target. Closely related to SVP. |
| **Learning With Errors (LWE)** | A problem where you are given a set of approximate linear equations (each with a small random error added) and must recover the secret values. The added noise is what makes it hard. |
| **Module-LWE** | A structured variant of LWE that operates over modules (think: vectors of polynomials) instead of plain integers. Balances efficiency and security. |
| **Ring-LWE** | An even more structured variant of LWE that works inside a polynomial ring, giving very compact keys but relying on extra algebraic structure. |
| **Noise / Error** | A small random value deliberately added to each equation in LWE. Without noise, the system is just linear algebra; with noise, it becomes exponentially harder. |
| **Key Encapsulation Mechanism (KEM)** | A protocol that lets two parties establish a shared secret key. Unlike encryption (which wraps your actual message), a KEM produces only a random shared secret; you then use that secret with a symmetric cipher like AES to encrypt data. |
| **Encapsulation** | The KEM step performed by the sender: it takes the recipient's public key and outputs a ciphertext plus a shared secret. |
| **Decapsulation** | The KEM step performed by the recipient: it takes the ciphertext and the recipient's private key and recovers the same shared secret. |
| **Shared secret** | The symmetric key that both parties derive at the end of a KEM exchange; it is never transmitted directly. |
| **ML-KEM** | Module-Lattice Key Encapsulation Mechanism (formerly known as CRYSTALS-Kyber). The NIST-standardised KEM based on Module-LWE, published as FIPS 203. |
| **ML-DSA** | Module-Lattice Digital Signature Algorithm (formerly known as CRYSTALS-Dilithium). The NIST-standardised digital signature scheme based on Module-LWE, published as FIPS 204. |
| **Hash-based signature** | A digital signature scheme whose security depends only on the properties of a cryptographic hash function, not on any algebraic hard problem. |
| **Merkle tree** | A binary tree where every leaf is a hash of a data block and every internal node is the hash of its two children. Think of it as a pyramid of hashes: changing any leaf changes the root. |
| **One-time signature (OTS)** | A signature scheme where each key pair must be used to sign exactly one message. Secure but impractical on its own; Merkle trees combine many OTS key pairs. |
| **Stateless vs. stateful** | A stateful signature scheme must remember which keys it has already used (dangerous if state is lost). A stateless scheme avoids this bookkeeping. |
| **SLH-DSA** | Stateless Hash-based Digital Signature Algorithm (formerly known as SPHINCS+). The NIST-standardised hash-based signature, published as FIPS 205. |
| **Code-based cryptography** | Schemes whose security relies on the difficulty of decoding a random linear error-correcting code. |
| **Error-correcting code** | A mathematical scheme that adds structured redundancy to data so that a receiver can detect and fix a limited number of errors. |
| **Syndrome decoding** | Given a parity-check matrix and a syndrome vector, find the error pattern. This is NP-hard for general codes. |
| **McEliece** | The oldest code-based public-key encryption scheme (1978). Still unbroken, but has very large public keys. |
| **HQC** | Hamming Quasi-Cyclic, a code-based KEM selected by NIST in 2025 as an additional standard for key encapsulation. |
| **Isogeny** | A structure-preserving map between elliptic curves. Isogeny-based cryptography was a PQC candidate family but its main scheme (SIKE) was broken in 2022. |

---

## 6.1 Why Do We Need Post-Quantum Cryptography?

In Phase 4 you saw that Shor's algorithm can factor large integers and compute discrete logarithms in polynomial time on a sufficiently powerful quantum computer [1]. That means RSA, Diffie-Hellman, and elliptic-curve cryptography (ECC) will all become insecure once large-scale quantum computers exist. Grover's algorithm also weakens symmetric ciphers, but doubling the key length (e.g. moving from AES-128 to AES-256) is a sufficient defence there [2].

Post-Quantum Cryptography (PQC) refers to a family of cryptographic algorithms designed to run on classical (non-quantum) computers but remain secure even against an adversary with a quantum computer. The core strategy is to base security on mathematical problems that neither classical nor quantum algorithms are known to solve efficiently. The three main families explored in this phase — lattice-based, hash-based, and code-based — each rely on a different hard problem [3].

**Analogy.** Think of a padlock. Classical crypto uses a padlock whose combination can be cracked with a quantum lockpick (Shor's algorithm). PQC replaces that padlock with one whose mechanism is fundamentally different, so the quantum lockpick simply does not fit.

---

## 6.2 Lattice-Based Cryptography

### 6.2.1 What Is a Lattice?

A lattice is a set of points in space formed by all integer combinations of a set of basis vectors. In plain English: imagine a 2D grid of dots, where every dot can be reached by stepping some whole number of paces along two fixed directions. Those two directions are the basis vectors, and the collection of all reachable dots is the lattice [3].

In two dimensions this is easy to visualise — it looks like graph paper. In cryptography, we use lattices in hundreds or thousands of dimensions. Our intuition for "nearby" and "far away" breaks down in high dimensions, and that is precisely what makes lattice problems hard.

Formally, given linearly independent vectors **b₁, b₂, …, bₙ** in ℝⁿ, the lattice they generate is:

```
L = { a₁·b₁ + a₂·b₂ + … + aₙ·bₙ  :  a₁, a₂, …, aₙ ∈ ℤ }
```

where ℤ denotes the set of all integers (…, -2, -1, 0, 1, 2, …).

### 6.2.2 The Shortest Vector Problem (SVP)

The Shortest Vector Problem asks: given a lattice (specified by its basis vectors), find the shortest non-zero lattice vector — that is, the lattice point closest to the origin, other than the origin itself.

In 2D, you can simply draw the lattice and eyeball the answer. In 500 dimensions, no known algorithm (classical or quantum) can solve this exactly in reasonable time. The best algorithms take time that grows exponentially with the number of dimensions [3][4].

### 6.2.3 The Closest Vector Problem (CVP)

The Closest Vector Problem is a close relative: given a lattice and an arbitrary target point **t** that is *not* on the lattice, find the lattice point nearest to **t**. CVP is at least as hard as SVP, and any algorithm that solves one can often be adapted to solve the other.

### 6.2.4 Learning With Errors (LWE)

Learning With Errors (LWE) is a problem introduced by Oded Regev in 2005 that has become the workhorse of lattice-based cryptography [4]. Here is the intuition:

Imagine someone picks a secret vector **s**. They give you many equations of the form:

```
⟨aᵢ, s⟩ + eᵢ = bᵢ   (mod q)
```

where **aᵢ** is a known random vector, **eᵢ** is a small random error, **bᵢ** is the result you observe, and *q* is a publicly known modulus (a fixed integer that defines the arithmetic). The angle-bracket notation ⟨**aᵢ**, **s**⟩ means the dot product (multiply corresponding entries and add them up).

Without the error terms, this is just a system of linear equations and you could solve it with Gaussian elimination (standard linear algebra). But the small random errors make it dramatically harder — you cannot simply "subtract out" the noise because you do not know which part of each **bᵢ** is signal and which is noise. Regev proved that solving LWE is as hard as solving certain worst-case lattice problems (including approximate SVP), which gives LWE a strong theoretical foundation [4].

**Analogy.** Imagine someone whispers a series of addition problems to you in a noisy room. Each answer you hear is close to the true answer but slightly off because of background noise. Figuring out the exact numbers being added is far harder than if you heard perfectly.

### 6.2.5 Module-LWE and Ring-LWE

Plain LWE works with individual integers arranged in vectors and matrices. This is secure but produces large keys and ciphertexts. Two structured variants reduce sizes dramatically:

- **Ring-LWE** replaces individual integers with polynomials in a ring (a special algebraic structure). Operations on polynomials can exploit the Number Theoretic Transform (a generalisation of the Fast Fourier Transform), making them very fast. However, the extra algebraic structure introduces theoretical concerns about whether the ring structure itself might be exploitable [3].

- **Module-LWE** is a middle ground: it uses small vectors (modules) of polynomials. This provides better security margins than Ring-LWE (because it does not rely on a single polynomial ring) while keeping keys much smaller than plain LWE. Both ML-KEM and ML-DSA are based on Module-LWE [5][6].

### 6.2.6 ML-KEM (Formerly Kyber) — Lattice-Based Key Encapsulation

ML-KEM (Module-Lattice Key Encapsulation Mechanism) is the NIST-standardised KEM published as FIPS 203 [5]. Its purpose is to let two parties establish a shared secret key over an insecure channel, replacing classical key exchanges like Diffie-Hellman or ECDH.

Recall from the glossary that a KEM differs from encryption: it does not encrypt your message. Instead, it produces a random shared secret, which you then feed into a symmetric cipher (like AES-GCM) to encrypt actual data.

**High-level ML-KEM flow:**

1. **Key Generation.** Alice generates a key pair. Her private key includes a secret vector **s** of small polynomials. Her public key includes a random matrix **A** and the product **A·s + e** (where **e** is a small error vector) — essentially an LWE instance.

2. **Encapsulation.** Bob wants to send Alice a shared secret. He picks his own random small vector **r**, computes a ciphertext by combining **A**, Alice's public key, and **r** (with additional small errors), and derives a shared secret from the result. He sends the ciphertext to Alice.

3. **Decapsulation.** Alice uses her private key **s** to strip away the randomness and errors from Bob's ciphertext, recovering the same shared secret. The small errors cancel out because the algebra is designed so that Alice's private key "undoes" the noise to a close-enough approximation, and a rounding step recovers the exact value.

An eavesdropper who sees the public key and ciphertext faces a Module-LWE problem: recovering either **s** or **r** is believed to be intractable [5].

### 6.2.7 ML-DSA (Formerly Dilithium) — Lattice-Based Digital Signatures

ML-DSA (Module-Lattice Digital Signature Algorithm) is the NIST-standardised signature scheme published as FIPS 204 [6]. Where ML-KEM establishes a shared secret, ML-DSA lets one party sign a message so that anyone with the public key can verify authenticity.

**High-level ML-DSA flow:**

1. **Key Generation.** The signer generates a matrix **A** and secret vectors **s₁**, **s₂** with small entries. The public key is (**A**, **t**) where **t = A·s₁ + s₂**.

2. **Signing.** To sign a message *m*, the signer picks a random masking vector **y**, computes **w = A·y**, derives a challenge *c* by hashing *m* together with a high-order portion of **w**, and computes the response **z = y + c·s₁**. A rejection-sampling step checks that **z** does not leak information about the secret; if it does, the signer starts over with a fresh **y**. This technique is called "Fiat-Shamir with aborts" [6].

3. **Verification.** The verifier recomputes **w** from (**A**, **t**, **z**, *c*) and checks that the hash matches. If it does, the signature is valid.

Security relies on the Module-LWE problem: an attacker who sees (**A**, **t**) cannot recover (**s₁**, **s₂**) [6].

---

## 6.3 Hash-Based Signatures

### 6.3.1 Why Hash-Based?

Hash-based signature schemes derive their security entirely from the properties of cryptographic hash functions — specifically collision resistance (it is hard to find two inputs that hash to the same output), preimage resistance (given a hash output it is hard to find the input), and second-preimage resistance (given an input it is hard to find a different input with the same hash) [3].

Since these properties are not threatened by quantum computers (Grover's algorithm only provides a square-root speedup, mitigated by using a longer hash), hash-based signatures have an exceptionally conservative security story. The trade-off is that they tend to produce larger signatures than lattice-based schemes.

### 6.3.2 One-Time Signatures (OTS)

The foundation of hash-based signatures is the one-time signature, a scheme where each key pair is used to sign exactly one message. The simplest example is the Lamport signature (1979):

- **Key generation:** For each bit of the message digest, generate two random secrets and publish their hashes. If the digest is 256 bits long, you have 256 pairs of hashes forming your public key.
- **Signing:** For each bit of the digest, reveal the secret corresponding to that bit's value (0 or 1).
- **Verification:** Hash each revealed secret and check it matches the corresponding public-key hash.

This is perfectly secure for a single message, but reusing the key leaks additional secrets and eventually allows forgery [3].

### 6.3.3 Merkle Trees

A Merkle tree solves the "one-time" limitation by organising many OTS key pairs into a binary tree structure.

Picture a balanced binary tree:

```
         Root Hash
        /         \
     H(01)       H(23)
     /   \       /   \
   H(0)  H(1) H(2)  H(3)
    |      |     |      |
  OTS₀   OTS₁  OTS₂   OTS₃
```

- Each leaf corresponds to the hash of one OTS public key.
- Each internal node is the hash of its two children concatenated.
- The root hash is the single, compact public key of the overall scheme.

To sign the *i*-th message, you use OTS key pair *i* and include the authentication path — the sibling hashes along the path from leaf *i* to the root. The verifier can recompute the root hash from the OTS public key and the authentication path, then compare it to the published root [3][7].

The downside is that a basic Merkle tree is **stateful**: you must track which OTS keys you have used. If you accidentally reuse one (e.g. after a backup restore), security is broken.

### 6.3.4 SLH-DSA (Formerly SPHINCS+) — Stateless Hash-Based Signatures

SLH-DSA (Stateless Hash-based Digital Signature Algorithm) is the NIST-standardised hash-based signature published as FIPS 205 [7]. It eliminates the state-management problem by using a hyper-tree — a tree of trees — combined with a few-time signature scheme called FORS (Forest of Random Subsets).

**High-level SLH-DSA flow:**

1. The signer has a single root public key derived from a large hyper-tree of Merkle trees.
2. To sign, the signer hashes the message to choose a random FORS instance (a few-time signature at the bottom layer), signs with FORS, and then authenticates the FORS key through the layers of Merkle trees up to the root.
3. Because the message hash determines which leaf is used, and the hash space is enormous, the probability of reusing a few-time key is negligible — no state tracking required.

SLH-DSA signatures are larger than ML-DSA signatures (tens of kilobytes vs. a few kilobytes), but its security rests purely on hash functions, making it a maximally conservative choice [7].

---

## 6.4 Code-Based Cryptography

### 6.4.1 Error-Correcting Codes

Before discussing code-based crypto, we need to understand error-correcting codes. An error-correcting code is a scheme for encoding data so that if a limited number of bit-flips occur during transmission, the receiver can detect and correct them. A familiar everyday example is the barcode on a product — it contains redundancy so that a slightly damaged barcode can still be read.

Mathematically, a linear code is defined by a generator matrix **G**. To encode a message vector **m**, you compute the codeword **c = m · G**. The code has parameters (n, k, d): codewords are *n* bits long, messages are *k* bits, and the minimum distance *d* means the code can correct up to ⌊(d-1)/2⌋ errors [3].

### 6.4.2 The Syndrome Decoding Problem

Given a parity-check matrix **H** (related to **G** so that **H · Gᵀ = 0**), and a received word **y = c + e** (codeword plus error), you can compute the syndrome **s = H · yᵀ = H · eᵀ**. The syndrome decoding problem asks: given **H** and **s**, find the minimum-weight error vector **e**. For a randomly chosen code, this problem is NP-hard, and no quantum algorithm is known to solve it efficiently [3].

### 6.4.3 McEliece Cryptosystem

The McEliece cryptosystem, proposed by Robert McEliece in 1978, is the oldest code-based public-key scheme and remains unbroken after more than 45 years [3].

**How it works:**

1. **Key generation:** Alice chooses a code with an efficient decoding algorithm (e.g. a Goppa code), represented by generator matrix **G**. She disguises it by applying random scrambling and permutation matrices to produce a public matrix **G′** that looks like a random code.

2. **Encryption:** Bob encodes his message with **G′** and adds a random error vector **e** of a specific weight: **c = m · G′ + e**.

3. **Decryption:** Alice reverses the scrambling and permutation to get a word in her original code with errors, then uses her efficient decoding algorithm to strip the errors and recover **m**.

The main drawback is key size: the public key **G′** can be hundreds of kilobytes to several megabytes, which limits practical deployment [3].

### 6.4.4 HQC (Hamming Quasi-Cyclic)

HQC (Hamming Quasi-Cyclic) is a code-based Key Encapsulation Mechanism that NIST selected in 2025 as an additional standard [8]. Unlike McEliece (which encrypts messages directly), HQC is a KEM — it produces a shared secret, not a ciphertext of your message.

HQC uses quasi-cyclic codes, where the generator matrix has a repeating cyclic structure. This structure compresses the public key to roughly 5-8 KB (much smaller than McEliece's keys) while preserving the hardness of syndrome decoding. HQC provides a code-based alternative to the lattice-based ML-KEM, giving users a diversity of mathematical assumptions to rely on [8].

---

## 6.5 Broken Candidates: Lessons Learned

Not every PQC candidate survived the NIST competition. The most notable failure was SIKE (Supersingular Isogeny Key Encapsulation), an isogeny-based scheme.

An isogeny is a structure-preserving map between two elliptic curves. SIKE's security relied on the difficulty of finding such maps between specific curves. In 2022, Castryck and Decru published an attack that broke SIKE in minutes on a standard laptop, exploiting additional algebraic structure that had been revealed by the public-key format [9]. This was a dramatic reminder that mathematical hardness assumptions must be tested thoroughly before deployment.

Other notable broken or withdrawn candidates include Rainbow (a multivariate signature scheme broken by Ward Beullens in 2022) and several first-round candidates that fell to algebraic or combinatorial attacks.

**Lesson:** Diversity of hard problems matters. This is why NIST standardised schemes from multiple families (lattice-based and hash-based, with code-based in progress) rather than putting all eggs in one basket [8].

---

## 6.6 Worked Example: Toy LWE Problem

This example illustrates why Learning With Errors is hard, using small numbers you can verify by hand.

### Setup

Choose the secret vector **s** and a public modulus *q*:

```
s = [1, 0]       (the secret we want to hide)
q = 7             (all arithmetic is done modulo 7)
```

Choose a random matrix **A** (3 equations, 2 unknowns):

```
A = [[3, 1],
     [2, 4],
     [1, 3]]
```

### Step 1: Compute the exact products (without noise)

Multiply each row of **A** by **s**:

```
Row 0: [3, 1] · [1, 0] = 3·1 + 1·0 = 3
Row 1: [2, 4] · [1, 0] = 2·1 + 4·0 = 2
Row 2: [1, 3] · [1, 0] = 1·1 + 3·0 = 1
```

So the exact result vector is **A·s = [3, 2, 1]**.

### Step 2: Add small random errors

Choose small error values (each is -1, 0, or +1):

```
e = [1, -1, 0]
```

Compute the noisy observations:

```
b = A·s + e  (mod 7)
b = [3+1, 2+(-1), 1+0]  (mod 7)
b = [4, 1, 1]
```

### Step 3: What an attacker sees

The attacker is given (**A**, **b**, *q*) but not **s** or **e**:

```
A = [[3, 1],      b = [4, 1, 1]      q = 7
     [2, 4],
     [1, 3]]
```

### Step 4: Why solving is hard

**Without noise**, the attacker would solve:

```
3·s₀ + 1·s₁ ≡ 3  (mod 7)
2·s₀ + 4·s₁ ≡ 2  (mod 7)
1·s₀ + 3·s₁ ≡ 1  (mod 7)
```

Standard Gaussian elimination gives **s = [1, 0]** immediately.

**With noise**, the attacker must solve:

```
3·s₀ + 1·s₁ + e₀ ≡ 4  (mod 7)
2·s₀ + 4·s₁ + e₁ ≡ 1  (mod 7)
1·s₀ + 3·s₁ + e₂ ≡ 1  (mod 7)
```

This is a system with 2 unknowns (**s₀**, **s₁**) plus 3 additional unknowns (**e₀**, **e₁**, **e₂**). The attacker knows the errors are small, but does not know which values they take. In this toy example with only 2 dimensions and modulus 7, brute-force search is trivial. But in ML-KEM, the secret vector has 256-dimensional polynomial entries, the modulus is 3329, and there are hundreds of noisy equations — making exhaustive search and lattice-reduction attacks infeasible [4][5].

### Step 5: Verify the solution

As the "honest" party who knows **s = [1, 0]**, compute:

```
b - A·s = [4, 1, 1] - [3, 2, 1] = [1, -1, 0]  (mod 7)
```

This recovers **e = [1, -1, 0]**, confirming our error vector. The key insight: knowing **s** lets you trivially extract the noise; not knowing **s** makes the problem believed to be exponentially hard in high dimensions.

---

## 6.7 Summary of PQC Families

| Family | Hard Problem | Algorithms | Strengths | Weaknesses |
|--------|-------------|------------|-----------|------------|
| Lattice-based | SVP / LWE / Module-LWE | ML-KEM (FIPS 203), ML-DSA (FIPS 204) | Small keys, fast operations, well-studied | Relatively new algebraic structure |
| Hash-based | Hash function properties | SLH-DSA (FIPS 205) | Minimal assumptions, conservative | Large signatures |
| Code-based | Syndrome decoding | McEliece, HQC | Very long track record (McEliece since 1978) | Large public keys (McEliece) |
| Isogeny-based | Isogeny computation | SIKE (broken) | Compact keys (was the main selling point) | **Broken in 2022** |

---

## Self-Check Questions

1. **Lattice intuition.** In your own words, explain why the Shortest Vector Problem becomes harder as the number of dimensions increases. What happens to our ability to "visualise" or "search" the lattice?

2. **LWE noise.** In the LWE problem, what would happen if the error values were always zero? Why is the noise essential to security?

3. **KEM vs. encryption.** Explain the difference between a Key Encapsulation Mechanism and a public-key encryption scheme. Why does ML-KEM produce a shared secret rather than encrypting your message directly?

4. **Stateful vs. stateless.** Why is a stateful hash-based signature scheme (like a basic Merkle tree) risky in practice? How does SLH-DSA avoid this problem?

5. **Broken assumptions.** What happened to SIKE, and what lesson does it teach about relying on a single hard problem?

---

## References

1. P. Shor, "Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer," 1995. https://arxiv.org/abs/quant-ph/9508027
2. L. K. Grover, "A Fast Quantum Mechanical Algorithm for Database Search," 1996. https://arxiv.org/abs/quant-ph/9605043
3. D. J. Bernstein et al., *Post-Quantum Cryptography*, Springer. (Covers lattice, hash-based, and code-based families comprehensively.)
4. O. Regev, "On Lattices, Learning with Errors, Random Linear Codes, and Cryptography," 2005. https://arxiv.org/abs/2401.03703
5. NIST FIPS 203: ML-KEM (Module-Lattice-Based Key-Encapsulation Mechanism) Standard. https://csrc.nist.gov/pubs/fips/203/final
6. NIST FIPS 204: ML-DSA (Module-Lattice-Based Digital Signature Algorithm) Standard. https://csrc.nist.gov/pubs/fips/204/final
7. NIST FIPS 205: SLH-DSA (Stateless Hash-Based Digital Signature Algorithm) Standard. https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.205.pdf
8. NIST Post-Quantum Cryptography FAQ. https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/faqs
9. W. Castryck and T. Decru, "An Efficient Key Recovery Attack on SIDH," 2022. https://eprint.iacr.org/2022/975
10. CRYSTALS — Cryptographic Suite for Algebraic Lattices. https://pq-crystals.org/
