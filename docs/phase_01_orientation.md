# Phase 1: Orientation — Why Quantum Changes Everything

**Estimated time:** 10–15 hours

## Objective

Understand *why* quantum computing threatens the cryptographic systems that protect today's internet, learn the three broad responses (classical hardening, Quantum Key Distribution, and Post-Quantum Cryptography), and become familiar with the NIST standards that will shape the transition.

## Prerequisites

Complete [Phase 0 — Prerequisites](phase_00_prerequisites.md). You should be comfortable with vectors, matrices, and basic probability before starting this phase.

---

## Key Terms Glossary

| Term | Definition |
|------|-----------|
| **Cryptography** | The science of protecting information so that only intended recipients can read it. |
| **Encryption** | The process of scrambling readable data (plaintext) into unreadable data (ciphertext) using a secret key. |
| **Decryption** | The reverse of encryption — turning ciphertext back into plaintext using the correct key. |
| **Plaintext** | The original, human-readable message or data before encryption. |
| **Ciphertext** | The scrambled, unreadable output produced by encryption. |
| **Key** | A piece of secret information (usually a string of bits) that controls how encryption and decryption work. Without the correct key, decryption should be practically impossible. |
| **Algorithm** | A precise, step-by-step procedure for performing a computation. A cryptographic algorithm defines the rules for encryption, decryption, key generation, etc. |
| **Public-key (asymmetric) cryptography** | A system that uses *two* mathematically related keys: a public key (shared openly) and a private key (kept secret). Anyone can encrypt with the public key; only the private-key holder can decrypt. |
| **Symmetric cryptography** | A system where the *same* secret key is used for both encryption and decryption. Both parties must share the key in advance through a secure channel. |
| **Quantum computer** | A computing device that exploits quantum-mechanical phenomena — superposition and entanglement — to process information in fundamentally different ways from classical computers. |
| **Qubit** | Short for *quantum bit*. The basic unit of information in a quantum computer. Unlike a classical bit (which is either 0 or 1), a qubit can exist in a *superposition* of both states simultaneously. We will formalise this in Phase 3. |
| **Factoring** | Breaking a large number into the prime numbers that multiply together to give it. For example, 15 = 3 × 5. |
| **Discrete logarithm** | Given numbers *g*, *p*, and *h* where *h = gˣ mod p*, finding *x* is called the discrete logarithm problem. It is easy to compute *gˣ mod p* but hard to reverse. |
| **RSA** | A widely used public-key cryptosystem whose security relies on the difficulty of factoring the product of two large prime numbers [1]. |
| **AES** | The Advanced Encryption Standard — a symmetric encryption algorithm that is the current global standard, approved by NIST in 2001 [2]. |
| **Diffie-Hellman (DH)** | A key-exchange protocol that allows two parties to agree on a shared secret over a public channel, without ever directly transmitting the secret itself. Its security rests on the discrete logarithm problem. |
| **Shor's algorithm** | A quantum algorithm, discovered by mathematician Peter Shor in 1994, that can factor large numbers and solve discrete logarithms in polynomial time — exponentially faster than any known classical method [3]. |
| **Grover's algorithm** | A quantum algorithm, discovered by Lov Grover in 1996, that searches an unstructured list of *N* items in roughly √N steps instead of the *N* steps a classical computer needs [4]. |
| **Quantum Key Distribution (QKD)** | A method for two parties to generate a shared secret key using the laws of quantum physics, with the guarantee that any eavesdropper will be detected. The most famous QKD protocol is BB84. |
| **Post-Quantum Cryptography (PQC)** | Classical (non-quantum) cryptographic algorithms specifically designed to resist attacks by both classical *and* quantum computers. They run on ordinary hardware. |
| **NIST** | The National Institute of Standards and Technology — a U.S. government agency that develops and publishes technical standards, including cryptographic standards used worldwide. |
| **FIPS** | Federal Information Processing Standards — official standards published by NIST. A "FIPS number" is the identifier for a specific standard (e.g., FIPS 203). |
| **Harvest-now-decrypt-later** | An attack strategy where an adversary records encrypted communications today, planning to decrypt them in the future once a sufficiently powerful quantum computer becomes available. |
| **Security level** | A measure of how much computational effort an attacker needs to break a cryptographic scheme. Often expressed in *bits*: a scheme with *n*-bit security requires roughly 2ⁿ operations to break. |

---

## 1. What Is Cryptography and Why Does It Matter?

Cryptography is the practice of securing information. Every time you visit a website whose address starts with "https," send a WhatsApp message, or tap your bank card, cryptographic algorithms are working behind the scenes to ensure three things:

- **Confidentiality** — only the intended recipient can read the message.
- **Integrity** — no one has tampered with the message in transit.
- **Authenticity** — the message genuinely came from who it claims to be from.

All modern cryptography relies on **mathematical problems that are easy to perform in one direction but extremely hard to reverse**. For instance, multiplying two large prime numbers together is trivial for a computer, but given only the product, finding the original primes (factoring) takes an astronomical amount of time on today's machines. RSA, one of the most widely deployed public-key systems, depends on exactly this asymmetry [1].

---

## 2. How Quantum Computers Threaten Cryptography

### 2.1 Shor's algorithm — breaking public-key crypto

In 1994, Peter Shor showed that a quantum computer could factor large integers and compute discrete logarithms in *polynomial time* [3]. "Polynomial time" is a technical way of saying "the time grows manageably as the input gets larger" — in contrast to the *exponential time* that the best known classical factoring algorithms require.

What this means in practice: **a sufficiently powerful quantum computer running Shor's algorithm could break RSA, Diffie-Hellman, and Elliptic Curve Cryptography (ECC) in hours or minutes**, instead of the billions of years these systems are designed to resist on classical hardware.

To be specific:

- **RSA** relies on the difficulty of factoring. Shor's algorithm factors efficiently. RSA falls.
- **Diffie-Hellman** relies on the discrete logarithm problem. Shor's algorithm solves this too. DH falls.
- **Elliptic Curve Cryptography (ECC)** relies on a variant of the discrete logarithm problem defined on elliptic curves. Shor's algorithm has a variant that handles this. ECC falls.

No one has yet built a quantum computer powerful enough to break real-world key sizes (RSA-2048 or 256-bit ECC). Current estimates suggest this may require thousands to millions of *logical* qubits — far beyond the noisy devices available in 2025 [5]. But the threat is taken seriously because of the timeline: encrypted data captured *today* might still be sensitive a decade from now.

### 2.2 Grover's algorithm — weakening symmetric crypto

Grover's algorithm does not break symmetric cryptography outright, but it effectively **halves the security level** [4]. A brute-force search for a 256-bit AES key classically requires trying up to 2²⁵⁶ keys. Grover's algorithm reduces this to roughly 2¹²⁸ quantum operations — still enormous, but a significant reduction.

The practical response is straightforward: **double the key length**. AES-256 under Grover's attack offers a 128-bit security level, which is still considered safe. For this reason, symmetric cryptography is not considered fundamentally broken by quantum computing — it just needs longer keys [5].

| Algorithm type | Classical security | Under Shor's algorithm | Under Grover's algorithm |
|---|---|---|---|
| RSA-2048 | ~112 bits | **Broken** | N/A |
| ECC P-256 | ~128 bits | **Broken** | N/A |
| AES-128 | 128 bits | N/A | ~64 bits (weakened) |
| AES-256 | 256 bits | N/A | ~128 bits (still safe) |

---

## 3. Harvest-Now-Decrypt-Later

Imagine someone photocopying your locked diary today, confident that they will find the key ten years from now. That is the essence of the **harvest-now-decrypt-later** (HNDL) attack.

Nation-state intelligence agencies and other well-resourced adversaries can — and almost certainly do — record vast amounts of encrypted network traffic right now. The data is useless today because they cannot decrypt it. But if a large-scale quantum computer is built in 10, 15, or 20 years, they can go back and decrypt everything they stored.

This means the quantum threat is not a future problem — it is a *present* problem for any data that needs to remain confidential for more than a decade: government secrets, medical records, financial data, intellectual property, and personal communications [5][6].

The HNDL threat is the primary motivator behind the urgency of the post-quantum migration: we need to deploy quantum-resistant encryption *before* quantum computers arrive, not after.

---

## 4. Three Paradigms for Quantum-Safe Communication

The cryptographic community has developed three broad strategies for dealing with the quantum threat. Each has different strengths and trade-offs.

### 4.1 Classical hardening

The simplest response: increase key sizes for symmetric algorithms and use quantum-resistant modes. AES-256 remains secure against Grover's algorithm. However, this strategy does **nothing** to protect public-key systems like RSA or ECC against Shor's algorithm.

### 4.2 Quantum Key Distribution (QKD)

QKD uses the laws of quantum physics themselves to establish a shared secret key between two parties. The most famous protocol, BB84 (proposed by Charles Bennett and Gilles Brassard in 1984), encodes key bits onto the polarisation states of individual photons [7].

The remarkable property of QKD is that **any attempt by an eavesdropper to intercept the photons inevitably disturbs them**, introducing detectable errors. If the error rate is too high, Alice and Bob (the standard names for the two communicating parties) abort the protocol and try again.

QKD has real-world limitations: it requires specialised hardware (single-photon sources, detectors), dedicated fibre-optic links or satellite channels, and currently works over limited distances (a few hundred kilometres without quantum repeaters). It is deployed in some high-security government and financial networks but is not practical for general internet use [8].

We will study BB84 in detail in Phase 5.

### 4.3 Post-Quantum Cryptography (PQC)

Post-Quantum Cryptography takes a fundamentally different approach: instead of using quantum physics, it designs *classical* algorithms based on mathematical problems that are believed to be hard for **both** classical and quantum computers. PQC algorithms run on ordinary laptops, servers, and smartphones — no quantum hardware needed [5].

The hard problems that PQC algorithms rely on include:

- **Lattice problems** — finding the shortest vector in a high-dimensional grid of points. (We will explore lattices in Phase 6.)
- **Hash-based constructions** — building signatures from the collision resistance of hash functions.
- **Code-based problems** — decoding random-looking error-correcting codes.
- **Multivariate polynomial systems** — solving systems of many polynomial equations in many variables.

PQC is the strategy most likely to be deployed at scale across the internet, because it requires no new hardware and can be integrated into existing protocols like TLS (the protocol behind HTTPS).

---

## 5. The NIST Post-Quantum Cryptography Standardisation

The transition to post-quantum cryptography is being led globally by NIST. In 2016, NIST launched a public competition inviting researchers worldwide to submit candidate PQC algorithms. After multiple rounds of evaluation — examining security, performance, and implementation characteristics — NIST released its first three finalised PQC standards in August 2024 [6]:

| Standard | Algorithm name | Type | Based on |
|----------|---------------|------|----------|
| **FIPS 203** | ML-KEM (Module-Lattice-Based Key-Encapsulation Mechanism) | Key encapsulation (key exchange) | CRYSTALS-Kyber lattice problem |
| **FIPS 204** | ML-DSA (Module-Lattice-Based Digital Signature Algorithm) | Digital signatures | CRYSTALS-Dilithium lattice problem |
| **FIPS 205** | SLH-DSA (Stateless Hash-Based Digital Signature Algorithm) | Digital signatures | Hash functions (SPHINCS+) |

Let us unpack the names:

- A **Key-Encapsulation Mechanism (KEM)** is a way for two parties to agree on a shared secret key. Think of it as a successor to Diffie-Hellman key exchange, but built on a quantum-resistant mathematical problem.
- A **Digital Signature Algorithm** lets someone "sign" a message in a way that anyone can verify, but no one can forge — like a tamper-proof wax seal on a letter.

FIPS 203 (ML-KEM) replaces the key-exchange role that RSA and Diffie-Hellman/ECC currently fill. FIPS 204 and 205 (ML-DSA and SLH-DSA) replace the digital signature role.

These standards are already being integrated into major software libraries and internet protocols. Google, Cloudflare, and others have begun testing PQC in production TLS connections [5][6].

---

## 6. Putting It Together — A Timeline Perspective

| Period | Event |
|--------|-------|
| 1976 | Diffie-Hellman key exchange published; public-key cryptography born. |
| 1977 | RSA algorithm published. |
| 1994 | Peter Shor discovers his quantum factoring algorithm [3]. |
| 1996 | Lov Grover discovers his quantum search algorithm [4]. |
| 2001 | NIST standardises AES (FIPS 197) [2]. |
| 2016 | NIST launches the PQC standardisation competition [5]. |
| 2024 | NIST publishes FIPS 203, 204, 205 — the first PQC standards [6]. |
| 2025+ | Industry migration to PQC begins in earnest. Hybrid modes (classical + PQC) deployed. |
| 20??  | A cryptographically relevant quantum computer is built. Harvest-now-decrypt-later attacks become real. |

The gap between "PQC standards published" and "quantum computer arrives" is the migration window. The cybersecurity community's goal is to complete the transition before that window closes.

---

## 7. Classical vs QKD vs PQC — Comparison

| Property | Classical (RSA/ECC) | QKD (e.g., BB84) | PQC (e.g., ML-KEM) |
|----------|-------------------|-------------------|---------------------|
| Runs on ordinary hardware? | Yes | No (needs quantum devices) | Yes |
| Secure against classical computers? | Yes | Yes | Yes |
| Secure against quantum computers? | **No** (Shor breaks it) | Yes (physics-based) | Yes (believed) |
| Proven security? | Computational (math assumptions) | Information-theoretic (physics laws) | Computational (new math assumptions) |
| Practical for internet scale? | Yes | No (distance/hardware limits) | Yes |
| Standardised? | Yes (decades of use) | Limited standards | Yes (NIST FIPS 203/204/205) |

The practical takeaway: **PQC is the main path forward for most applications.** QKD adds a physics-based layer of security for specialised, high-value links. Classical symmetric crypto (AES-256) remains safe when used with adequate key sizes. The public-key algorithms (RSA, DH, ECC) are the components that must be replaced.

---

## 8. What This Project Will Build

Over the remaining phases of this project, you will:

1. **Phase 2** — Study classical cryptographic primitives (RSA, AES-GCM, Diffie-Hellman, X25519) so you understand what needs replacing.
2. **Phase 3** — Learn the quantum computing fundamentals (qubits, gates, measurement) needed to understand why Shor's and Grover's algorithms work.
3. **Phase 4** — Walk through Shor's and Grover's algorithms in detail.
4. **Phase 5** — Study the BB84 QKD protocol.
5. **Phase 6** — Learn the mathematical foundations of PQC (lattices, Learning With Errors).
6. **Phase 7** — Examine the NIST PQC standards (FIPS 203/204/205) in depth.
7. **Phases 8–11** — Build a working quantum simulator, implement classical/quantum/PQC crypto, and run comparison experiments.

---

## Self-Check Questions

1. **Shor vs Grover:** Explain in one sentence the difference between what Shor's algorithm and Grover's algorithm threaten. Which types of cryptography does each one attack?

2. **HNDL analogy:** A hospital encrypts patient records using RSA-2048 today. Those records must remain confidential for 50 years. Using the harvest-now-decrypt-later concept, explain why this hospital should be concerned *now*, even though no quantum computer exists yet that can break RSA-2048.

3. **NIST standards:** Name the three FIPS standards published in August 2024. For each one, state whether it is a key-encapsulation mechanism or a digital signature algorithm.

4. **PQC vs QKD:** A small startup wants quantum-safe encryption for its web application serving millions of users. Should it deploy QKD or PQC? Justify your answer using at least two criteria from the comparison table.

5. **Security levels:** AES-128 provides 128-bit security against classical computers. What security level does it provide against a quantum computer running Grover's algorithm? What is the standard recommendation to maintain 128-bit post-quantum security for symmetric encryption?

---

## References

- [1] RFC 8017 — PKCS #1: RSA Cryptography Specifications Version 2.2. https://datatracker.ietf.org/doc/html/rfc8017
- [2] FIPS 197 — Advanced Encryption Standard (AES). https://csrc.nist.gov/pubs/fips/197/final
- [3] P. Shor, "Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer," 1995. https://arxiv.org/abs/quant-ph/9508027
- [4] L. K. Grover, "A Fast Quantum Mechanical Algorithm for Database Search," 1996. https://arxiv.org/abs/quant-ph/9605043
- [5] NIST Post-Quantum Cryptography Project. https://csrc.nist.gov/projects/post-quantum-cryptography
- [6] NIST Releases First 3 Finalized Post-Quantum Encryption Standards (Aug 2024). https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards
- [7] C. H. Bennett and G. Brassard, "Quantum Cryptography: Public Key Distribution and Coin Tossing," Proceedings of IEEE International Conference on Computers, Systems and Signal Processing, 1984.
- [8] Wikipedia — Post-Quantum Cryptography. https://en.wikipedia.org/wiki/Post-quantum_cryptography

---

*Previous phase: [Phase 0 — Prerequisites](phase_00_prerequisites.md)*
*Next phase: [Phase 2 — Classical Crypto Basics](phase_02_classical_crypto.md)*
