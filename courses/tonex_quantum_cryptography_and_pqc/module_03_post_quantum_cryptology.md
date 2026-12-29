# Module 3: Post-Quantum Cryptology

**Estimated self-study time: 4-5 hours**

---

## Learning Objectives

By the end of this module, you will be able to:

- Explain **why** current public-key cryptography (RSA, ECC) will become insecure once large-scale quantum computers exist, and why the migration to quantum-resistant algorithms must begin now.
- Describe the **four surviving families** of post-quantum cryptography -- lattice-based, code-based, hash-based, and multivariate polynomial -- and articulate the core mathematical problem that makes each family hard to break.
- Walk through the **key encapsulation** and **digital signature** flows of the NIST-selected lattice-based standards (ML-KEM and ML-DSA), using the "noisy linear equations" analogy.
- Compare PQC families on **practical trade-offs**: key size, signature size, computational speed, maturity, and current NIST standardisation status.
- Recognise **cautionary tales** (Rainbow, SIKE) where promising candidates were broken, and explain what those failures teach us about cryptographic confidence.

---

## Key Terms Glossary

| Term | Plain-English Definition |
|------|--------------------------|
| **Post-Quantum Cryptography (PQC)** | Cryptographic algorithms designed to run on ordinary (classical) computers but remain secure even against attackers who possess a large-scale quantum computer. PQC does *not* require quantum hardware -- it is classical software hardened against quantum attacks. |
| **Quantum-resistant** | A property of an algorithm meaning that no known quantum algorithm can break it efficiently. Synonymous with "post-quantum secure." |
| **Cryptographic hardness assumption** | A mathematical problem that we *believe* is too difficult for any computer (classical or quantum) to solve quickly. The security of a cryptographic scheme rests on this belief. If someone finds a fast solution to the problem, the scheme breaks. |
| **Lattice** | A regular, repeating grid of points in multi-dimensional space. Think of an infinite sheet of graph paper, but in hundreds of dimensions. Every point on the grid can be reached by adding together integer multiples of a fixed set of basis vectors. |
| **Shortest Vector Problem (SVP)** | Given a lattice, find the shortest non-zero vector -- i.e., the grid point closest to the origin. In high dimensions this is extraordinarily hard, even for quantum computers. |
| **Closest Vector Problem (CVP)** | Given a lattice and a target point that is *not* on the lattice, find the lattice point nearest to that target. Closely related to SVP and similarly hard. |
| **Learning With Errors (LWE)** | A problem that asks: given a set of approximate (noisy) linear equations, recover the secret unknowns. The "errors" (small random noise added to each equation) make the system impossible to solve with standard linear algebra. LWE is the foundation of most lattice-based PQC schemes. |
| **Module-LWE** | A structured variant of LWE where the secret and noise live in a *module* over a polynomial ring. This structure makes operations faster and keys smaller, while preserving hardness. ML-KEM and ML-DSA are built on Module-LWE. |
| **Ring-LWE** | A special case of Module-LWE where the module has rank 1. Even more compact, but the extra algebraic structure has raised (so far unfounded) concerns about hidden attacks. |
| **Noise / Error** | The small random values deliberately added to each equation in an LWE instance. Without noise, the system is just ordinary linear algebra and is trivially solvable. The noise is what makes the problem hard. |
| **Key Encapsulation Mechanism (KEM)** | A protocol in which two parties establish a shared secret key. Unlike raw public-key encryption, a KEM is purpose-built for key agreement: one party *encapsulates* a secret inside a ciphertext, and the other *decapsulates* it to recover the same secret. |
| **Encapsulation** | The KEM step where the sender uses the recipient's public key to produce (a) a ciphertext and (b) a shared secret. The ciphertext is sent over the network; the shared secret is kept locally. |
| **Decapsulation** | The KEM step where the recipient uses their private key to extract the shared secret from the received ciphertext. If the ciphertext was honestly produced, the sender and recipient now share the same secret. |
| **Shared secret** | A short, random-looking value (typically 256 bits) that both parties derive from a KEM exchange. It is used as the key for a fast symmetric cipher (e.g., AES) that encrypts the actual data. |
| **ML-KEM (Kyber)** | The NIST-standardised lattice-based KEM (FIPS 203). Originally known as CRYSTALS-Kyber. It uses Module-LWE to let two parties agree on a shared secret. Key sizes range from about 800 bytes to 1.5 KB depending on security level. |
| **ML-DSA (Dilithium)** | The NIST-standardised lattice-based digital signature (FIPS 204). Originally known as CRYSTALS-Dilithium. It uses Module-LWE to produce signatures that prove a message was signed by the holder of a particular private key. |
| **Digital signature** | A cryptographic proof that a specific message was approved by the holder of a specific private key. Anyone with the corresponding public key can verify the signature, but no one can forge it without the private key. The post-quantum analogue of RSA or ECDSA signatures. |
| **Code-based cryptography** | A family of PQC schemes whose security relies on the difficulty of decoding a random linear error-correcting code. The attacker sees a codeword with deliberate errors injected and must correct those errors without knowing the code's secret structure. |
| **Error-correcting code** | A mathematical scheme that adds structured redundancy to data so that a receiver can detect and fix a limited number of transmission errors. Examples include Hamming codes and Goppa codes. In PQC, the code's structure is the secret "trapdoor." |
| **Syndrome decoding** | Given a parity-check matrix H and a syndrome vector s, find the error pattern e such that He = s. For a random code, this problem is NP-hard and is believed to be hard even for quantum computers. |
| **McEliece cryptosystem** | The oldest code-based public-key encryption scheme, proposed by Robert McEliece in 1978. It disguises a Goppa code (which has an efficient decoding algorithm) as a random-looking code. Its main drawback is very large public keys (hundreds of kilobytes). |
| **HQC (Hamming Quasi-Cyclic)** | A code-based KEM selected by NIST for future standardisation. It uses quasi-cyclic codes to achieve much smaller keys than McEliece, though keys are still larger than lattice-based schemes. |
| **Hash function** | A deterministic function that takes an input of any size and produces a fixed-size output (the "hash" or "digest"). Good hash functions are one-way (hard to invert), collision-resistant (hard to find two inputs with the same output), and produce outputs that look random. SHA-256 and SHA-3 are common examples. |
| **Hash-based signature** | A digital signature scheme whose security relies *only* on the properties of a hash function. Because hash functions are well-understood and quantum computers only weaken them moderately (Grover's algorithm halves the effective security), hash-based signatures are considered very conservative and trustworthy. |
| **One-time signature (OTS)** | A signature scheme where each key pair must be used to sign *exactly one* message. Signing a second message with the same key leaks enough information for an attacker to forge signatures. Lamport signatures and WOTS+ are examples. |
| **Merkle tree** | A binary tree of hash values where each leaf is the hash of a one-time public key, and each internal node is the hash of its two children. The single root hash acts as the "master" public key, authenticating an exponential number of OTS key pairs. |
| **Stateful vs. stateless** | A *stateful* signature scheme must track which one-time keys have already been used; reusing a key is catastrophic. A *stateless* scheme needs no such bookkeeping -- any key can be used any number of times. Stateless schemes are operationally simpler but usually produce larger signatures. |
| **XMSS (eXtended Merkle Signature Scheme)** | A stateful hash-based signature scheme standardised in RFC 8391. It uses a Merkle tree of OTS keys. Signatures are compact, but the signer must reliably maintain state to avoid key reuse. |
| **SLH-DSA (SPHINCS+)** | The NIST-standardised stateless hash-based signature (FIPS 205). Originally known as SPHINCS+. It eliminates the state-management burden of XMSS at the cost of larger signatures (tens of kilobytes). Its security depends only on hash function properties, making it the most conservative NIST PQC standard. |
| **Multivariate polynomial** | A polynomial (an expression of sums and products of variables) that involves two or more variables. For example, x₁² + 3·x₁·x₂ + 2·x₂ is a multivariate polynomial of degree 2 in variables x₁ and x₂. |
| **System of polynomial equations** | A collection of polynomial equations that must all be satisfied simultaneously. Solving such systems is the core hard problem in multivariate cryptography. |
| **MQ problem (Multivariate Quadratic)** | The problem of solving a system of *quadratic* (degree-2) polynomial equations over a finite field. MQ is NP-hard in general and is believed to resist quantum attacks. |
| **Unbalanced Oil and Vinegar (UOV)** | A multivariate signature scheme that splits variables into two groups -- "oil" and "vinegar" -- with special algebraic relationships. The signer knows the split (the trapdoor); the verifier sees only the mixed system. UOV has survived decades of cryptanalysis and is advancing through NIST evaluation. |
| **Rainbow (and why it was broken)** | A layered extension of UOV that used multiple "oil and vinegar" layers to improve efficiency. In 2022, Ward Beullens published a devastating attack that broke Rainbow in a weekend on a laptop [5]. Rainbow was eliminated from the NIST competition, serving as a reminder that efficiency shortcuts can introduce fatal weaknesses. |
| **Isogeny-based cryptography (SIKE -- broken)** | A family of PQC schemes based on the difficulty of finding paths (isogenies) between elliptic curves. SIKE was a NIST Round 4 candidate offering tiny keys, but in 2022 Castryck and Decru published a classical polynomial-time attack that broke it completely. SIKE is now abandoned, but isogeny research continues in other directions. |

---

## 3.1 Why Do We Need Post-Quantum Cryptography?

### The Quantum Threat to Today's Cryptography

Nearly every secure connection on the internet today -- HTTPS, VPNs, encrypted messaging, digital signatures on software updates -- relies on one of two mathematical problems being hard to solve:

1. **Integer factorisation.** RSA security depends on the assumption that multiplying two large prime numbers is easy, but reversing the process (given the product, find the primes) is infeasibly hard.
2. **Discrete logarithms / elliptic-curve discrete logarithms.** Diffie-Hellman, ECDH, ECDSA, and EdDSA all depend on variants of the discrete logarithm problem being hard.

In 1994, mathematician Peter Shor showed that a sufficiently large quantum computer could solve *both* of these problems efficiently using what is now called **Shor's algorithm** [1]. "Efficiently" here means in polynomial time -- the quantum computer's runtime grows only modestly as the numbers get larger, rather than exponentially as it does for classical computers.

To put this in concrete terms: breaking a 2048-bit RSA key on the best classical supercomputer today would take longer than the age of the universe. A large-scale quantum computer running Shor's algorithm could do it in hours.

### How Close Are We?

As of 2025, no quantum computer is large or reliable enough to run Shor's algorithm against real-world key sizes. Current machines have on the order of 1,000-1,500 noisy qubits; breaking RSA-2048 is estimated to require millions of error-corrected logical qubits [1]. Estimates for when such machines will exist range from the early 2030s to beyond 2040 -- but no one knows for certain.

### Harvest Now, Decrypt Later

Even though large quantum computers do not yet exist, the threat is already real because of a strategy called **harvest now, decrypt later** (HNDL). An adversary -- a nation-state intelligence agency, for example -- can record encrypted traffic today and store it. Years or decades later, when a quantum computer becomes available, the adversary decrypts everything at leisure.

This means that any data whose confidentiality must last 10, 20, or 30 years is *already at risk*. Medical records, state secrets, long-term business strategies, and personal communications all fall into this category. The migration to quantum-resistant cryptography must therefore begin **before** quantum computers arrive, not after.

### NIST's Response

Recognising this urgency, the United States National Institute of Standards and Technology (NIST) launched the **Post-Quantum Cryptography Standardisation Process** in 2016 [1]. The process was structured as a multi-round public competition:

- **Round 1 (2017):** 69 candidate algorithms submitted.
- **Round 2 (2019):** 26 candidates advanced.
- **Round 3 (2020):** 15 candidates (7 finalists + 8 alternates).
- **2022:** First standards selected -- ML-KEM (Kyber), ML-DSA (Dilithium), and SLH-DSA (SPHINCS+).
- **2024:** FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), and FIPS 205 (SLH-DSA) officially published [2][3][4].
- **Ongoing:** Additional signatures (e.g., HQC, UOV) continue through evaluation.

The NIST process is the largest and most scrutinised cryptographic standardisation effort in history, and its outputs will shape internet security for decades.

---

## 3.2 Overview of Quantum-Resistant Approaches

Researchers have proposed PQC schemes based on five distinct families of hard mathematical problems. Each family takes a different bet on what problems will remain hard even for quantum computers.

### The Five Families

| Family | Core Hard Problem | Analogy | NIST Survivors? |
|--------|-------------------|---------|-----------------|
| **Lattice-based** | Shortest/Closest Vector, LWE | Finding a specific point in a vast, high-dimensional grid | Yes -- ML-KEM, ML-DSA |
| **Code-based** | Syndrome decoding | Correcting errors in a garbled message without knowing the code's secret structure | Yes -- HQC (Round 4) |
| **Hash-based** | Hash function inversion/collision | Relying on the one-way nature of cryptographic hash functions | Yes -- SLH-DSA |
| **Multivariate** | Solving systems of polynomial equations (MQ) | Solving a tangled web of quadratic equations simultaneously | Partially -- UOV advancing; Rainbow broken |
| **Isogeny-based** | Finding isogenies between elliptic curves | Navigating a maze of mathematical curves to find a secret path | No -- SIKE broken in 2022 |

### Why Not Just One Family?

Cryptographers deliberately maintain *diversity* across families. If a breakthrough attack is discovered against one family (as happened with isogenies), schemes from other families remain secure. This "don't put all your eggs in one basket" philosophy is a core principle of post-quantum migration strategy.

In the sections that follow, we examine the four surviving families in detail: lattice-based (Section 3.3), code-based (Section 3.4), hash-based (Section 3.5), and multivariate (Section 3.6).

---

## 3.3 Lattice-Based Cryptography

Lattice-based cryptography is the dominant family in the NIST PQC standards. Both the selected KEM (ML-KEM) and the primary selected signature (ML-DSA) are lattice-based. Understanding lattices is therefore essential.

### What Is a Lattice?

Imagine a sheet of graph paper that extends infinitely in every direction. The intersections of the grid lines form a **lattice** in two dimensions. Every intersection can be reached by walking some whole number of steps along the horizontal axis and some whole number of steps along the vertical axis. Those two axis directions are the lattice's **basis vectors**.

Now generalise this picture from 2 dimensions to hundreds or thousands of dimensions. You can no longer visualise it, but the mathematics works the same way: a lattice is the set of all points you can reach by taking integer combinations of a set of basis vectors.

Formally, given n linearly independent vectors **b₁**, **b₂**, ..., **b_n** in ℝⁿ, the lattice L is:

```
L = { a₁·b₁ + a₂·b₂ + ... + aₙ·bₙ  |  a₁, a₂, ..., aₙ ∈ ℤ }
```

### Why Are Lattices Hard?

Two problems on lattices are believed to be hard even for quantum computers:

1. **Shortest Vector Problem (SVP):** Find the lattice point closest to the origin (other than the origin itself). In two dimensions, you can just look at the graph paper and eyeball it. In 500 dimensions, the best known algorithms take exponential time.

2. **Closest Vector Problem (CVP):** Given a target point that is *not* on the lattice, find the lattice point nearest to it. This is like being dropped at a random spot on an infinite desert of sand dunes and trying to find the nearest oasis -- except in 500 dimensions.

The key insight for cryptography: with a "good" basis (short, nearly orthogonal vectors), these problems are easy. With a "bad" basis (long, nearly parallel vectors), they are astronomically hard. The cryptographic scheme gives the public a bad basis and keeps the good basis as the private key.

### Learning With Errors (LWE)

LWE is the specific hard problem used by ML-KEM and ML-DSA. It can be stated simply:

> Given a system of linear equations where each equation has a small random error added to it, recover the secret variables.

Without the errors, this is just solving a system of linear equations -- something any first-year algebra student can do with Gaussian elimination. The errors destroy the ability to use standard linear algebra techniques.

**Analogy:** Imagine you are trying to guess a friend's secret phone number. They give you "hints" -- each hint is the number multiplied by some known value, but with a small random offset added. One hint might be 3 too high; the next might be 1 too low. With a few hints, you cannot tell whether the errors are pulling you above or below the true answer. With hundreds of dimensions, the problem becomes completely intractable.

Formally, the LWE problem is:

```
Given: matrix A (public), vector b = A·s + e (mod q)
       where s is the secret and e is a small error vector
Find:  s
```

The parameters are:
- **A**: a random m×n matrix over ℤ_q (publicly known)
- **s**: the secret vector of length n
- **e**: a vector of small errors (each entry is much smaller than q)
- **q**: a modulus (a specific number we do all arithmetic modulo)

### Module-LWE and Ring-LWE

Plain LWE requires large matrices, leading to large keys. Two structured variants reduce key sizes dramatically:

- **Ring-LWE** replaces vectors and matrices with polynomials in a specific polynomial ring. Operations become polynomial multiplications, which can be done very fast using the Number Theoretic Transform (NTT). However, the extra algebraic structure theoretically *might* help an attacker.

- **Module-LWE** is a middle ground: it works with small vectors of polynomials (modules over a polynomial ring). This retains most of Ring-LWE's efficiency while offering a security margin closer to plain LWE. Both ML-KEM and ML-DSA are built on Module-LWE.

### ML-KEM (Kyber): Key Encapsulation

ML-KEM (FIPS 203) allows two parties to agree on a shared secret over an insecure channel [2]. The flow works as follows:

**Key Generation:**
1. Alice generates a random Module-LWE secret **s** and error **e**.
2. She computes the public key **pk = (A, b = A·s + e mod q)**, where A is a public random matrix.
3. She keeps **s** as her private key and publishes **pk**.

**Encapsulation (Bob → Alice):**
1. Bob obtains Alice's public key **pk**.
2. He picks a random message m, generates his own ephemeral secret and error vectors.
3. He computes a ciphertext **ct** that "hides" a shared secret using the LWE structure.
4. He sends **ct** to Alice and derives the shared secret **K** locally.

**Decapsulation (Alice):**
1. Alice uses her private key **s** to "remove" the LWE noise from the ciphertext.
2. She recovers the same shared secret **K**.

The shared secret K is then used as the key for a symmetric cipher (e.g., AES-256) to encrypt actual data. The crucial point is that an eavesdropper who intercepts both **pk** and **ct** faces an LWE problem to recover **K** -- and LWE is believed to be hard even for quantum computers.

### ML-DSA (Dilithium): Digital Signatures

ML-DSA (FIPS 204) lets a signer prove that a message is authentic [3]. The mechanism is conceptually different from a KEM but uses the same underlying Module-LWE hardness:

**Key Generation:**
1. The signer generates secret polynomials **s₁** and **s₂** with small coefficients.
2. She computes the public key **t = A·s₁ + s₂ mod q**.

**Signing:**
1. To sign a message μ, the signer picks a random masking vector **y**.
2. She computes **w = A·y** and derives a challenge hash **c** from (w, μ).
3. She computes the response **z = y + c·s₁** and checks that **z** has small enough coefficients (if not, she retries with a new **y** -- this is the "rejection sampling" step).
4. The signature is **(z, c)**.

**Verification:**
1. The verifier checks that **A·z - c·t** is consistent with the challenge **c** and the message μ.
2. If it checks out, the signature is valid.

The rejection sampling step is essential: without it, the distribution of **z** would leak information about the secret **s₁**. By only publishing signatures where **z** looks uniformly random, the signer reveals nothing about her private key.

---

## 3.4 Code-Based Cryptography

Code-based cryptography is the oldest family of PQC, predating even RSA. It relies on the difficulty of decoding random error-correcting codes.

### Error-Correcting Codes: The Foundation

An **error-correcting code** is a method of encoding data so that the receiver can detect and fix errors introduced during transmission. The classic analogy: if you shout a single word across a noisy room, the listener might mishear it. But if you shout the word three times, the listener can take a "majority vote" and recover the original word even if one repetition was garbled.

Real error-correcting codes are far more sophisticated. A **linear code** over a finite field maps a message vector **m** of length k into a codeword vector **c** of length n (where n > k) using a **generator matrix G**:

```
c = m · G
```

The extra n - k symbols are redundancy. If the codeword suffers up to t errors during transmission, a decoder that knows the code's structure can correct them.

### Syndrome Decoding: The Hard Problem

Given a **parity-check matrix H** (which defines the code) and a received word **r = c + e** (codeword plus error), the **syndrome** is:

```
s = H · r = H · e
```

(Because H · c = 0 for any valid codeword.) The **syndrome decoding problem** asks: given H and s, find the error vector **e** of minimum weight. For a *structured* code (one with a known efficient decoding algorithm), this is easy. For a *random-looking* code, syndrome decoding is NP-hard [1].

The cryptographic trick: the private key is a structured code with a fast decoder. The public key is a disguised version of the same code that *looks* random to an outsider. The public can encode messages (add errors), but only the private-key holder can decode them (correct the errors).

### The McEliece Cryptosystem

Robert McEliece proposed this scheme in 1978, a year *before* RSA [1]. The setup:

1. **Private key:** A binary Goppa code with parameters [n, k, t] and its efficient decoder.
2. **Key disguise:** Randomly permute the code's coordinates and apply a random invertible matrix, producing a generator matrix G' that looks random.
3. **Public key:** G'.
4. **Encryption:** To encrypt a message m, compute c = m · G' + e, where e is a random error vector of weight t.
5. **Decryption:** The private-key holder reverses the permutation and invertible matrix, then uses the Goppa decoder to correct the t errors and recover m.

McEliece has survived over 45 years of cryptanalysis with its core hardness intact. Its main drawback is the public key size: for 128-bit security, the public key is roughly 260 kilobytes -- orders of magnitude larger than RSA or lattice-based keys [1].

### HQC: A More Compact Alternative

**HQC (Hamming Quasi-Cyclic)** is a code-based KEM selected by NIST for additional standardisation [1]. It uses quasi-cyclic codes, which have algebraic structure that allows each row of the key matrix to be derived from the previous one by a cyclic shift. This dramatically reduces the key size compared to McEliece (to roughly 5-8 KB at the 128-bit security level), though keys are still larger than ML-KEM's.

HQC's security rests on the **decisional syndrome decoding** problem for quasi-cyclic codes. While the quasi-cyclic structure introduces a theoretical concern (structure could potentially help an attacker), decades of study have not yielded a practical exploit.

---

## 3.5 Hash-Based Cryptography

Hash-based signatures are the most *conservative* PQC approach. Their security depends on a single, minimal assumption: that the underlying hash function is secure. No algebraic structure, no lattices, no codes -- just hashing.

### Hash Functions as a Cryptographic Foundation

A cryptographic hash function H takes an arbitrary-length input and produces a fixed-length output (e.g., 256 bits). Three properties matter:

1. **Pre-image resistance (one-wayness):** Given h = H(x), it is infeasible to find x.
2. **Second pre-image resistance:** Given x, it is infeasible to find a different x' with H(x) = H(x').
3. **Collision resistance:** It is infeasible to find *any* two distinct inputs x ≠ x' with H(x) = H(x').

Grover's algorithm (a quantum search algorithm) can find pre-images in roughly √N operations instead of N, effectively halving the bit-security of a hash function. This means SHA-256, which offers 256-bit security classically, offers about 128-bit security against quantum attacks -- still perfectly adequate [1].

### One-Time Signatures (OTS)

The simplest hash-based signature is the **Lamport signature** (1979):

**Key Generation:**
1. To sign a 1-bit message, generate two random values (x₀, x₁).
2. Compute (y₀, y₁) = (H(x₀), H(x₁)).
3. The public key is (y₀, y₁). The private key is (x₀, x₁).

**Signing:**
- To sign bit 0, reveal x₀. To sign bit 1, reveal x₁.

**Verification:**
- Check that H(revealed value) matches the corresponding public key component.

For a 256-bit message (e.g., a hash of the actual document), you need 256 pairs, so the public key is 512 hash values. The signature is 256 hash values (one per bit).

The critical limitation: each key pair can sign **exactly one** message. If you sign two messages with the same key, the attacker sees both x₀ and x₁ for some bit positions, allowing them to forge signatures on new messages. The WOTS+ scheme (used inside XMSS and SPHINCS+) improves efficiency by using hash chains instead of independent values, but it remains a one-time scheme.

### Merkle Trees: Turning One-Time into Many-Time

Ralph Merkle (1979) solved the one-time limitation by organising OTS key pairs into a binary tree:

```
                    [Root Hash]                  ← Public Key
                   /            \
             [H(L‖R)]          [H(L‖R)]
             /      \          /      \
        [H(L‖R)]  [H(L‖R)]  [H(L‖R)]  [H(L‖R)]
         /    \    /    \    /    \    /    \
       OTS₀ OTS₁ OTS₂ OTS₃ OTS₄ OTS₅ OTS₆ OTS₇   ← Leaf Keys
```

**How it works:**

1. Generate 2ʰ one-time key pairs (OTS₀ through OTS_{2ʰ-1}), where h is the tree height.
2. Hash each OTS public key to form the leaves.
3. Each internal node is the hash of its two children concatenated: node = H(left_child ‖ right_child).
4. The **root hash** is the single public key for the entire tree.

**Signing with leaf i:**

1. Sign the message using OTS_i.
2. Include the **authentication path**: the sibling hashes along the path from leaf i to the root.

**Verification:**

1. Verify the OTS signature.
2. Hash the OTS public key to get the leaf.
3. Walk up the tree using the authentication path, hashing at each level.
4. Check that you arrive at the published root hash.

A tree of height 20 supports 2²⁰ ≈ 1 million signatures, all authenticated by a single 256-bit root hash. The authentication path is only 20 hashes long -- a tiny overhead.

### XMSS: Stateful Hash-Based Signatures

**XMSS** (eXtended Merkle Signature Scheme, RFC 8391) implements this Merkle-tree approach with several refinements:

- Uses WOTS+ for the one-time signatures (more compact than Lamport).
- Supports multi-tree constructions (XMSS^MT) for very large numbers of signatures.
- Signatures are compact: roughly 2.5 KB at the 128-bit security level.

The downside is that XMSS is **stateful**: the signer must maintain a counter tracking which leaf has been used. If the state is lost (e.g., restored from a backup) and a leaf is reused, security is completely broken. This makes XMSS unsuitable for many applications where state management is difficult (e.g., distributed systems, embedded devices) [1].

### SLH-DSA (SPHINCS+): Stateless Hash-Based Signatures

**SLH-DSA** (FIPS 205), originally SPHINCS+, eliminates the state-management problem by using a more complex tree structure: a *hypertree* of Merkle trees, with a FORS (Forest of Random Subsets) few-time signature at the leaves [4].

Instead of sequentially assigning leaves, SLH-DSA deterministically selects which leaf to use based on a hash of the message itself. This means:

- No state to maintain -- the same message always uses the same leaf.
- No risk of accidental key reuse.
- The signer can be deployed in stateless environments (web servers, load balancers, containers).

The trade-off: SLH-DSA signatures are large. At the 128-bit security level, the "small" parameter set produces signatures of about 7.9 KB, and the "fast" parameter set about 17 KB. Compare this to ML-DSA's 2.4 KB signatures or ECDSA's 64 bytes.

Despite the size, SLH-DSA's security argument is the simplest of any NIST PQC standard: it depends *only* on the hash function being secure. No algebraic assumptions, no lattice problems, no code structures. If SHA-256 or SHAKE-256 is secure, so is SLH-DSA. This makes it the ultimate "conservative fallback" [4].

---

## 3.6 Multivariate Polynomial Cryptography

Multivariate cryptography builds security on the difficulty of solving systems of polynomial equations over finite fields. Unlike the other families, multivariate schemes are primarily used for **signatures** (not encryption or key exchange), and their history includes both long-standing survivors and spectacular failures.

### The MQ Problem

The core hard problem is:

> Given m quadratic equations in n variables over a finite field GF(q), find a solution.

For example, over GF(2) (where every variable is either 0 or 1):

```
x₁·x₂ + x₃·x₄ + x₁ = 1
x₂·x₃ + x₁·x₄ + x₂ = 0
x₁·x₃ + x₂·x₄ + x₃ + x₄ = 1
```

Finding values of x₁, x₂, x₃, x₄ that satisfy all three equations simultaneously is the **MQ (Multivariate Quadratic) problem**. In general, MQ is NP-hard [1], and no quantum algorithm is known to solve it significantly faster than classical algorithms.

The difficulty scales badly for an attacker: with n variables and m ≈ n equations, brute force requires checking on the order of qⁿ possibilities. For n = 100 over GF(2), that is 2¹⁰⁰ ≈ 10³⁰ -- far beyond any computer's reach.

### How Multivariate Signatures Work (High Level)

A multivariate signature scheme constructs a trapdoor within a system of polynomial equations:

1. **Private key:** A system of polynomial equations that is *easy* to invert (solve), typically because it has a special hidden structure.
2. **Public key:** The same system, but with the structure scrambled by applying secret invertible linear transformations. The public system looks like a random set of quadratic equations.
3. **Signing:** To sign a message, hash the message to get a target value, then use the private key's hidden structure to efficiently find a solution (the signature).
4. **Verification:** Plug the signature into the public polynomial system and check that it evaluates to the hash of the message. This is fast -- just polynomial evaluation.

The asymmetry is that *evaluating* a polynomial system is easy (plug in values and compute), but *solving* a random-looking polynomial system is NP-hard.

### Unbalanced Oil and Vinegar (UOV)

UOV, introduced by Kipnis, Patarin, and Goubin in 1999, is the longest-surviving multivariate signature scheme. It splits the n variables into two groups:

- **Vinegar variables** (v variables): freely chosen by the signer.
- **Oil variables** (o variables): solved for, given the chosen vinegar values.

The key observation: when the vinegar variables are fixed, the remaining equations become *linear* in the oil variables and can be solved efficiently using Gaussian elimination. The public key mixes oil and vinegar variables together, so an outsider cannot tell which is which.

UOV has withstood over 25 years of analysis and is currently advancing through the NIST additional signature standardisation process. Its signatures are small (roughly 100-200 bytes), but public keys are moderately large (roughly 60-120 KB depending on parameters).

### Rainbow: A Cautionary Tale

Rainbow, designed by Jintai Ding and Dieter Schmidt in 2005, extended UOV by introducing a multi-layered structure to reduce key sizes. The layers imposed additional algebraic relationships that allowed for a more compact representation.

For years, Rainbow was considered a leading multivariate candidate. It was selected as a NIST Round 3 finalist. Then, in February 2022, Ward Beullens published a paper titled "Breaking Rainbow Takes a Weekend on a Laptop" [5]. The attack exploited the specific algebraic structure of Rainbow's layers. Beullens showed that the layered construction, which was intended to improve efficiency, actually introduced a mathematical shortcut that allowed an attacker to recover the private key from the public key.

The attack did not use a quantum computer. It was a purely classical attack that ran in practical time on commodity hardware. Rainbow was immediately withdrawn from the NIST competition.

**Lessons from Rainbow's Fall:**

1. **Efficiency and security can be in tension.** Rainbow's layers made it faster and more compact than UOV, but those same layers were the attack surface.
2. **Cryptographic confidence takes time.** UOV's simpler structure has survived 25+ years of analysis. Rainbow's more complex structure hid a vulnerability for 17 years.
3. **Diversity in PQC families is essential.** If all NIST standards were multivariate, Rainbow's break would have been catastrophic. Because lattice-based and hash-based schemes were also selected, the impact was contained.

### Why Multivariate Cryptography Is Still Studied

Despite Rainbow's failure, the multivariate approach remains valuable:

- **UOV is unbroken** and produces very compact signatures.
- The MQ problem is NP-hard -- a stronger theoretical guarantee than what lattice problems offer (lattice problems are "only" believed to be hard, not proven NP-hard).
- Multivariate schemes can be very fast at both signing and verification.
- They provide **algorithmic diversity**: if a breakthrough attack hits lattice-based schemes, multivariate schemes might survive, and vice versa.

---

## 3.7 Comparison of PQC Families

The following table summarises the practical characteristics of the major PQC schemes. All sizes are approximate and correspond to NIST Security Level 1 (roughly 128-bit security) unless noted otherwise.

| Property | ML-KEM (Kyber) | ML-DSA (Dilithium) | SLH-DSA (SPHINCS+) | McEliece | HQC | UOV |
|----------|---------------|-------------------|-------------------|----------|-----|-----|
| **Type** | KEM | Signature | Signature | KEM | KEM | Signature |
| **Family** | Lattice | Lattice | Hash-based | Code-based | Code-based | Multivariate |
| **Public key** | ~800 B | ~1.3 KB | ~32 B | ~260 KB | ~2.2 KB | ~66 KB |
| **Private key** | ~1.6 KB | ~2.5 KB | ~64 B | ~6.5 KB | ~40 B | ~237 KB |
| **Ciphertext / Signature** | ~768 B (ct) | ~2.4 KB (sig) | ~7.9 KB (sig, small) | ~128 B (ct) | ~4.5 KB (ct) | ~96 B (sig) |
| **Speed (keygen)** | Fast | Fast | Slow | Very slow | Moderate | Slow |
| **Speed (enc/sign)** | Fast | Moderate | Slow | Fast | Moderate | Fast |
| **Speed (dec/verify)** | Fast | Fast | Moderate | Moderate | Moderate | Very fast |
| **Maturity** | FIPS 203 (2024) | FIPS 204 (2024) | FIPS 205 (2024) | Round 4 candidate | Round 4 → std | NIST add'l sig |
| **Security assumption** | Module-LWE | Module-LWE | Hash function only | Syndrome decoding | Syndrome decoding | MQ problem |
| **Main advantage** | Small keys + fast | Small keys + fast | Most conservative | 45+ years unbroken | Smaller code-based keys | Tiny signatures |
| **Main drawback** | Newer assumption | Larger sig than ECC | Large signatures | Huge public key | Larger keys than lattice | Large public key |

**Key takeaways:**

- **Lattice-based schemes** (ML-KEM, ML-DSA) offer the best overall balance of key size, speed, and maturity. They are the default choice for most applications.
- **SLH-DSA** is the safest bet from a theoretical perspective (minimal assumptions) but pays a price in signature size and speed. It is ideal as a conservative fallback or for applications where signature size is not critical.
- **Code-based schemes** have the longest track record (McEliece is older than RSA!) but suffer from large key sizes. HQC improves this significantly.
- **Multivariate schemes** produce the smallest signatures but have large public keys and a mixed track record (UOV: solid; Rainbow: broken).

No single family dominates on every metric. Real-world deployments will likely use a mix: ML-KEM for key exchange, ML-DSA for everyday signatures, SLH-DSA for long-lived root certificates, and potentially UOV for signature-size-constrained environments.

---

## Worked Examples

### Example A: Toy LWE Instance

This example walks through a miniature Learning With Errors problem to build intuition for how ML-KEM works. We use tiny numbers -- real ML-KEM uses vectors of polynomials with hundreds of coefficients and a modulus q = 3329.

**Setup:**

Let q = 17 (all arithmetic modulo 17).

**Step 1 -- Key Generation (Alice):**

Choose a random 3×2 public matrix A and a secret vector **s** of length 2:

```
        ┌  5  3 ┐            ┌ 2 ┐
  A  =  │ 10  7 │      s  =  │ 5 │
        └ 14  1 ┘            └   ┘
```

Choose a small error vector **e** (entries from {-1, 0, 1}):

```
        ┌  1 ┐
  e  =  │ -1 │
        └  0 ┘
```

Compute the public vector **b = A·s + e mod 17**:

```
  A·s = ┌  5·2 + 3·5  ┐   ┌ 25 ┐   ┌  8 ┐
        │ 10·2 + 7·5  │ = │ 55 │ = │  4 │  (mod 17)
        └ 14·2 + 1·5  ┘   └ 33 ┘   └ 16 ┘

  b = A·s + e mod 17:
      ┌  8 + 1  ┐   ┌  9 ┐
      │  4 + (-1)│ = │  3 │  (mod 17)
      └ 16 + 0  ┘   └ 16 ┘
```

**Alice's public key: (A, b) = (the matrix and the vector [9, 3, 16]ᵀ)**
**Alice's private key: s = [2, 5]ᵀ**

**Step 2 -- Why an attacker is stuck:**

An eavesdropper sees A and b and wants to find s. Without the error, they would solve the exact linear system A·s = b (mod 17), which is straightforward. But the error means A·s ≠ b -- it is only *approximately* equal. The attacker does not know the error values, so they cannot simply subtract them out.

With a 3×2 system, the attacker could try all 17² = 289 possible values of s. In real ML-KEM, the secret lives in a space of size roughly q^(n·k) ≈ 3329^(256·3) -- an astronomically large number. And the structured LWE problem does not yield to any known shortcut, classical or quantum.

**Step 3 -- Encryption analogy (Bob):**

Bob picks a random binary vector **r** = [1, 0, 1]ᵀ and computes:

```
  u = Aᵀ · r mod 17:
      ┌ 5  10  14 ┐ ┌ 1 ┐   ┌ 5 + 0 + 14 ┐   ┌ 19 ┐   ┌ 2 ┐
      │ 3   7   1 │ │ 0 │ = │ 3 + 0 +  1 │ = │  4 │ = │ 4 │  (mod 17)
      └           ┘ └ 1 ┘   └            ┘   └    ┘   └   ┘

  v = bᵀ · r + e' + encode(message_bit) mod 17
```

where e' is a fresh small error and encode maps the message bit to 0 or ⌊q/2⌉ = 9. The ciphertext (u, v) is sent to Alice, who uses s to compute v - sᵀ·u, which cancels most terms and leaves approximately encode(message_bit) plus small noise -- small enough to round and recover the message bit.

**Takeaway:** The noise (errors e, e') is what makes LWE secure. It is small enough that the legitimate recipient can "round it away," but large enough that an eavesdropper cannot solve the underlying linear system.

---

### Example B: Toy Multivariate System over GF(2)

This example illustrates why solving a system of quadratic equations is hard, even for small instances.

**Setup:**

We work over GF(2) = {0, 1}, where addition is XOR and multiplication is AND. We have 4 variables (x₁, x₂, x₃, x₄) and 3 quadratic equations:

```
  Equation 1:   x₁·x₂  +  x₃·x₄  +  x₁        = 1
  Equation 2:   x₂·x₃  +  x₁·x₄  +  x₂        = 0
  Equation 3:   x₁·x₃  +  x₂·x₄  +  x₃  + x₄  = 1
```

(All arithmetic modulo 2: 1 + 1 = 0, etc.)

**Step 1 -- Try brute force:**

There are 2⁴ = 16 possible assignments. Let's check a few:

**(x₁, x₂, x₃, x₄) = (0, 0, 0, 0):**
```
  Eq 1: 0·0 + 0·0 + 0 = 0 ≠ 1  ✗  (fail)
```

**(x₁, x₂, x₃, x₄) = (1, 0, 1, 0):**
```
  Eq 1: 1·0 + 1·0 + 1 = 1  ✓
  Eq 2: 0·1 + 1·0 + 0 = 0  ✓
  Eq 3: 1·1 + 0·0 + 1 + 0 = 1 + 0 + 1 + 0 = 0 ≠ 1  ✗  (fail)
```

**(x₁, x₂, x₃, x₄) = (1, 1, 0, 1):**
```
  Eq 1: 1·1 + 0·1 + 1 = 1 + 0 + 1 = 0 ≠ 1  ✗  (fail)
```

**(x₁, x₂, x₃, x₄) = (1, 0, 0, 1):**
```
  Eq 1: 1·0 + 0·1 + 1 = 0 + 0 + 1 = 1  ✓
  Eq 2: 0·0 + 1·1 + 0 = 0 + 1 + 0 = 1 ≠ 0  ✗  (fail)
```

**(x₁, x₂, x₃, x₄) = (1, 1, 1, 0):**
```
  Eq 1: 1·1 + 1·0 + 1 = 1 + 0 + 1 = 0 ≠ 1  ✗  (fail)
```

**(x₁, x₂, x₃, x₄) = (0, 1, 1, 1):**
```
  Eq 1: 0·1 + 1·1 + 0 = 0 + 1 + 0 = 1  ✓
  Eq 2: 1·1 + 0·1 + 1 = 1 + 0 + 1 = 0  ✓
  Eq 3: 0·1 + 1·1 + 1 + 1 = 0 + 1 + 1 + 1 = 1  ✓  ← Solution found!
```

**Step 2 -- Why this is hard at scale:**

For 4 variables over GF(2), brute force checks at most 16 combinations -- trivial. But in a real multivariate scheme:

| Variables (n) | Possible assignments (2ⁿ) | Time at 10⁹ checks/sec |
|---------------|---------------------------|-------------------------|
| 4 | 16 | ~instant |
| 20 | ~1 million | ~1 ms |
| 40 | ~1 trillion | ~17 minutes |
| 80 | ~10²⁴ | ~38 billion years |
| 100 | ~10³⁰ | ~40 trillion billion years |

And brute force is *not* the best classical attack -- Gröbner basis algorithms and XL-style algorithms are faster. But even these advanced methods have exponential worst-case complexity on random MQ instances. No quantum algorithm provides a super-polynomial speedup for MQ.

**Step 3 -- The trapdoor:**

In a real multivariate scheme like UOV, the signer knows a secret decomposition of the public polynomial system. She can split the variables into oil and vinegar groups, fix the vinegar variables randomly, and then solve the resulting *linear* system for the oil variables. Without knowing the decomposition, the verifier (or attacker) faces the full NP-hard MQ problem.

**Takeaway:** Even tiny multivariate systems resist easy shortcuts. At cryptographic scales (n ≈ 100-200 variables), solving the public system without the trapdoor is computationally impossible.

---

## References

[1] NIST, "Post-Quantum Cryptography," https://csrc.nist.gov/projects/post-quantum-cryptography (2016-present). Comprehensive project page including all submissions, evaluation reports, and status updates.

[2] NIST, "FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM)," 2024. https://csrc.nist.gov/pubs/fips/203/final

[3] NIST, "FIPS 204: Module-Lattice-Based Digital Signature Standard (ML-DSA)," 2024. https://csrc.nist.gov/pubs/fips/204/final

[4] NIST, "FIPS 205: Stateless Hash-Based Digital Signature Standard (SLH-DSA)," 2024. https://csrc.nist.gov/pubs/fips/205/final

[5] W. Beullens, "Breaking Rainbow Takes a Weekend on a Laptop," *Advances in Cryptology -- CRYPTO 2022*, Lecture Notes in Computer Science, vol. 13508, Springer, 2022. The paper that eliminated Rainbow from the NIST competition.

[6] D. J. Bernstein and T. Lange (editors), *Post-Quantum Cryptography*, Springer, 2009. Foundational textbook covering all PQC families.

[7] R. Avanzi et al., "CRYSTALS-Kyber: Algorithm Specifications and Supporting Documentation," https://pq-crystals.org/kyber/ (Kyber specification and reference implementation).

[8] L. Ducas et al., "CRYSTALS-Dilithium: Algorithm Specifications and Supporting Documentation," https://pq-crystals.org/dilithium/ (Dilithium specification and reference implementation).

[9] W. Castryck and T. Decru, "An Efficient Key Recovery Attack on SIDH," *Advances in Cryptology -- EUROCRYPT 2023*, 2023. The attack that broke SIKE.

---

## Self-Check Questions

**Q1.** Why must organisations begin migrating to post-quantum cryptography *before* large-scale quantum computers exist? What specific threat model makes this urgent?

<details>
<summary>Answer</summary>

The "harvest now, decrypt later" (HNDL) threat: adversaries can record encrypted traffic today and store it indefinitely. When a sufficiently powerful quantum computer becomes available -- possibly in 10-20 years -- they can retroactively decrypt everything. Any data whose confidentiality must outlast the arrival of quantum computers is therefore already at risk. Since cryptographic migrations take years (updating protocols, firmware, certificates, and infrastructure), the transition must start well in advance.
</details>

**Q2.** Explain in your own words why adding small errors to a system of linear equations (the LWE problem) makes the system hard to solve. What would happen if there were no errors?

<details>
<summary>Answer</summary>

Without errors, the system A·s = b (mod q) is a standard system of linear equations that can be solved efficiently using Gaussian elimination in polynomial time. The small errors transform the exact equations into approximate ones: A·s ≈ b (mod q). An attacker cannot simply apply Gaussian elimination because the "right-hand side" b is not exactly A·s -- it is off by unknown small amounts. The attacker does not know which part of b is signal (A·s) and which part is noise (e), and the number of possible error patterns grows exponentially with the dimension. No known classical or quantum algorithm can efficiently separate the signal from the noise in high dimensions.
</details>

**Q3.** Compare stateful (XMSS) and stateless (SLH-DSA) hash-based signatures. In what scenario would you choose one over the other?

<details>
<summary>Answer</summary>

XMSS (stateful) produces compact signatures (~2.5 KB) and is very fast, but the signer must maintain a counter that tracks which one-time leaf key has been used. If the state is lost, duplicated (e.g., VM snapshot restored), or corrupted, a leaf may be reused, completely breaking security. SLH-DSA (stateless) eliminates this risk -- the leaf is chosen deterministically from the message hash, so no state needs to be maintained. However, SLH-DSA signatures are much larger (~8-17 KB) and signing is slower.

Choose XMSS when: the signer is a single, well-managed device with reliable persistent storage (e.g., a hardware security module).

Choose SLH-DSA when: the signer may be replicated, load-balanced, or run in ephemeral environments (e.g., containers, cloud functions) where state management is unreliable.
</details>

**Q4.** Why was Rainbow broken while UOV -- a simpler scheme from the same family -- has survived? What general lesson does this teach about cryptographic design?

<details>
<summary>Answer</summary>

Rainbow extended UOV by adding a multi-layered structure to improve efficiency (smaller keys, faster operations). This layered structure introduced additional algebraic relationships between the variables. Beullens' 2022 attack specifically exploited these inter-layer relationships to recover the private key. UOV's simpler single-layer structure lacks these extra relationships, giving attackers fewer footholds.

The general lesson: adding structure to a cryptographic scheme for efficiency reasons can inadvertently create exploitable weaknesses. Simpler schemes with fewer structural assumptions tend to be more robust, even if they are less efficient. This is why cryptographers prefer schemes that have withstood many years of analysis and are cautious about optimisations that alter the underlying mathematical structure.
</details>

**Q5.** An organisation needs to secure both (a) its TLS web traffic today and (b) a set of 50-year digital signatures on legal contracts. Using the comparison table in Section 3.7, recommend a PQC scheme for each use case and justify your choice.

<details>
<summary>Answer</summary>

**(a) TLS web traffic (key exchange + authentication):**
Use **ML-KEM** for key encapsulation and **ML-DSA** for server authentication signatures. Rationale: TLS requires fast handshakes with minimal latency. ML-KEM offers small ciphertexts (~768 B) and fast encapsulation/decapsulation. ML-DSA offers reasonably small signatures (~2.4 KB) and fast verification. Both are NIST-standardised (FIPS 203/204) with strong community confidence. The slightly larger sizes compared to ECDH/ECDSA are acceptable for web traffic.

**(b) 50-year digital signatures on legal contracts:**
Use **SLH-DSA** (SPHINCS+). Rationale: these signatures must remain valid for half a century. SLH-DSA's security depends only on the hash function being secure -- the most conservative and well-understood assumption in all of PQC. If a future breakthrough weakens lattice-based schemes (however unlikely), SLH-DSA signatures remain valid. The larger signature size (~8-17 KB) is irrelevant for legal documents stored on disk. The slower signing speed is also acceptable since contracts are signed infrequently.
</details>
