# Phase 7: NIST Standards and Threat Modeling

**Estimated time: 10-15 hours**

## Objective

Learn the concrete NIST post-quantum standards (FIPS 203, 204, 205), understand security levels and parameter sets, compare algorithm sizes for real-world deployment, and plan a migration strategy using hybrid classical/PQC modes.

## Prerequisites

| Phase | Title | Why you need it |
|-------|-------|-----------------|
| 0-5 | [Phases 0-5](phase_00_prerequisites.md) | Foundations: math, classical crypto, quantum threats, QKD |
| 6 | [PQC Theory](phase_06_pqc_theory.md) | Understanding of LWE, lattice problems, hash-based and code-based schemes |

---

## Key Terms Glossary

| Term | Definition |
|------|-----------|
| **NIST security category (level)** | A classification system that describes how hard an algorithm is to break, expressed relative to the difficulty of breaking a well-known symmetric cipher. Level 1 means "at least as hard to break as AES-128," Level 3 means "at least as hard as AES-192," and Level 5 means "at least as hard as AES-256." The word "equivalent" here means that the best known attack against the PQC algorithm requires at least as much computational effort as the best known attack against the reference cipher. |
| **Parameter set** | A specific choice of algorithm dimensions, modulus, and noise distribution that targets a particular security level. For example, ML-KEM-768 is the parameter set of ML-KEM that targets security Level 3. Different parameter sets trade off key/ciphertext size against security margin. |
| **Public key size** | The number of bytes required to represent an algorithm's public key. This matters for certificates, stored credentials, and bandwidth-constrained protocols like TLS and SSH. |
| **Ciphertext size** | The number of bytes in the output of a KEM encapsulation (or an encryption). Larger ciphertexts increase bandwidth costs and can cause fragmentation in network protocols. |
| **Signature size** | The number of bytes in a digital signature. Larger signatures increase certificate chain sizes and slow down TLS handshakes. |
| **Hybrid mode** | A deployment strategy that combines a classical algorithm (e.g. X25519 or ECDSA) with a PQC algorithm (e.g. ML-KEM or ML-DSA) in the same protocol step. Both must be broken for the overall system to fail. Think of it as wearing both a seatbelt and having an airbag — either one alone provides protection, and together they cover each other's weaknesses. |
| **Dual signature** | A variant of hybrid mode for digital signatures: the message is signed with both a classical signature (e.g. Ed25519) and a PQC signature (e.g. ML-DSA). A verifier accepts only if both signatures are valid. |
| **FIPS 140** | Federal Information Processing Standard 140, a U.S. government standard that defines security requirements for cryptographic modules (hardware or software). Products that handle sensitive government data must be validated against FIPS 140. When NIST publishes a new FIPS for a PQC algorithm, implementations must also eventually pass FIPS 140 validation to be used in federal systems. |
| **Migration** | The process of transitioning an existing system from classical cryptographic algorithms (RSA, ECC) to post-quantum algorithms. Migration involves inventorying all cryptographic assets, planning a transition timeline, testing compatibility, and deploying new algorithms — often in hybrid mode first. |

---

## 7.1 Overview of NIST Post-Quantum Standards

In August 2024, NIST released the first three finalised post-quantum cryptographic standards, marking the culmination of an eight-year public competition that began in 2016 [1]:

| Standard | Algorithm | Type | Family | Based on |
|----------|-----------|------|--------|----------|
| FIPS 203 | **ML-KEM** | Key Encapsulation Mechanism | Lattice-based | Module-LWE |
| FIPS 204 | **ML-DSA** | Digital Signature | Lattice-based | Module-LWE + Fiat-Shamir |
| FIPS 205 | **SLH-DSA** | Digital Signature | Hash-based | Merkle trees + FORS |

Additionally, NIST selected HQC (a code-based KEM) in 2025 for future standardisation, providing algorithmic diversity beyond lattice-based schemes [2].

These standards are designed to be **drop-in replacements** for the classical algorithms they supersede: ML-KEM replaces ECDH key exchange, ML-DSA replaces ECDSA/Ed25519 signatures, and SLH-DSA offers an ultra-conservative signature alternative [1].

---

## 7.2 NIST Security Levels

NIST defines five security categories, but the PQC standards target three of them — Levels 1, 3, and 5. Each level is defined by comparison to a symmetric-key cipher that the cryptographic community considers well-understood [1][2]:

| Security Level | Reference Cipher | Meaning |
|----------------|-----------------|---------|
| **Level 1** | AES-128 | Breaking the PQC algorithm is at least as hard as an exhaustive key search on AES-128, which requires roughly 2¹²⁸ operations. |
| **Level 2** | SHA-256 collision | At least as hard as finding a collision in SHA-256 (~2¹²⁸ operations). Not currently targeted by the main PQC standards. |
| **Level 3** | AES-192 | At least as hard as an exhaustive search on AES-192 (~2¹⁹² operations). |
| **Level 4** | SHA-384 collision | Not currently targeted by the main PQC standards. |
| **Level 5** | AES-256 | At least as hard as an exhaustive search on AES-256 (~2²⁵⁶ operations). |

**What "equivalent" means in practice.** When we say ML-KEM-768 provides "Level 3 security, equivalent to AES-192," we mean that the best known attack — classical or quantum — against ML-KEM-768 requires at least as much computational effort as the best known attack against AES-192. This is a *lower bound* on the attacker's cost; the actual security could be higher. NIST sets these levels to give system designers a common yardstick for comparing algorithms [2].

**Analogy.** Think of security levels like the thickness of a steel vault door. Level 1 is a door that takes the same effort to break through as cracking a 128-bit combination lock. Level 5 is a much thicker door — equivalent to a 256-bit combination lock. You choose the thickness based on how long you need the contents to stay protected and how powerful you expect future attackers to be.

---

## 7.3 Parameter Sets and Concrete Sizes

Each NIST standard defines multiple parameter sets targeting different security levels. Below are the concrete sizes, which are critical for understanding the real-world impact on protocols, certificates, and bandwidth.

### 7.3.1 ML-KEM Parameter Sets (FIPS 203)

ML-KEM defines three parameter sets [3]:

| Parameter Set | Security Level | Public Key | Ciphertext | Shared Secret |
|--------------|---------------|------------|------------|---------------|
| **ML-KEM-512** | 1 | 800 bytes | 768 bytes | 32 bytes |
| **ML-KEM-768** | 3 | 1,184 bytes | 1,088 bytes | 32 bytes |
| **ML-KEM-1024** | 5 | 1,568 bytes | 1,568 bytes | 32 bytes |

For comparison, a classical X25519 key exchange uses a 32-byte public key and 32-byte shared secret. ML-KEM-768 is roughly 37× larger in public key size. This sounds dramatic, but 1,184 bytes is still small enough to fit comfortably in a single network packet. The shared secret is always 32 bytes regardless of the parameter set, which simplifies integration with symmetric ciphers [3].

### 7.3.2 ML-DSA Parameter Sets (FIPS 204)

ML-DSA defines three parameter sets [4]:

| Parameter Set | Security Level | Public Key | Signature Size |
|--------------|---------------|------------|----------------|
| **ML-DSA-44** | 2 (~Level 1+) | 1,312 bytes | 2,420 bytes |
| **ML-DSA-65** | 3 | 1,952 bytes | 3,309 bytes |
| **ML-DSA-87** | 5 | 2,592 bytes | 4,627 bytes |

For comparison, an Ed25519 signature is 64 bytes with a 32-byte public key. ML-DSA-65 signatures are roughly 52× larger. This is the most impactful size increase for protocols like TLS, where multiple signatures appear in certificate chains. A chain of three ML-DSA-65 certificates contributes roughly 16 KB of signatures alone, compared to ~200 bytes for Ed25519 [4].

### 7.3.3 SLH-DSA Parameter Sets (FIPS 205)

SLH-DSA offers a larger selection of parameter sets, balancing signature size against signing speed. Each parameter set exists in two variants: **f** (fast signing) and **s** (small signature) [5]:

| Parameter Set | Security Level | Public Key | Signature Size (f) | Signature Size (s) |
|--------------|---------------|------------|--------------------|--------------------|
| **SLH-DSA-128** | 1 | 32 bytes | ~17,088 bytes | ~7,856 bytes |
| **SLH-DSA-192** | 3 | 48 bytes | ~35,664 bytes | ~16,224 bytes |
| **SLH-DSA-256** | 5 | 64 bytes | ~49,856 bytes | ~29,792 bytes |

SLH-DSA has remarkably small public keys (just 32-64 bytes) but very large signatures (7-50 KB). It is best suited for use cases where signature size is less critical than having ultra-conservative security assumptions [5].

### 7.3.4 Size Comparison Summary

| Algorithm | Public Key | Ciphertext/Signature | Security Level |
|-----------|-----------|---------------------|----------------|
| X25519 (classical KEM) | 32 B | 32 B | ~Level 1 (pre-quantum) |
| **ML-KEM-768** | 1,184 B | 1,088 B | 3 |
| Ed25519 (classical sig) | 32 B | 64 B | ~Level 1 (pre-quantum) |
| **ML-DSA-65** | 1,952 B | 3,309 B | 3 |
| **SLH-DSA-192s** | 48 B | ~16,224 B | 3 |

The table makes clear that PQC algorithms are significantly larger than their classical counterparts. Network protocols, certificate storage, and embedded devices must all be evaluated for compatibility [1][2].

---

## 7.4 Hybrid Deployment

### 7.4.1 Why Hybrid?

Hybrid mode combines a classical algorithm with a PQC algorithm in a single protocol step. There are two compelling reasons to deploy in hybrid mode rather than switching directly to PQC [2]:

1. **Hedging against PQC weaknesses.** The lattice problems underlying ML-KEM and ML-DSA are well-studied, but not as battle-tested as RSA or ECC (which have been deployed for decades). If a breakthrough attack on Module-LWE were discovered, the classical component would still protect the system.

2. **Hedging against quantum threats.** If a large quantum computer is built sooner than expected, the PQC component still protects the system even after the classical component is broken.

In hybrid mode, an attacker must break *both* the classical and the PQC algorithm to compromise the system. Security is the maximum of the two components, not the minimum.

**Analogy.** Hybrid mode is like locking a door with two different locks — a traditional deadbolt and a modern electronic lock. A lockpick specialist can open the deadbolt but not the electronic lock; a hacker can bypass the electronic lock but not the deadbolt. Only someone who can defeat both gets in.

### 7.4.2 Hybrid Key Exchange

In a hybrid key exchange (e.g. in TLS 1.3), both a classical key exchange (X25519) and a PQC KEM (ML-KEM-768) are performed simultaneously. The two shared secrets are combined (typically concatenated and fed through a key derivation function) to produce the final session key [2]:

```
Final key = KDF(X25519_shared_secret || ML-KEM_shared_secret)
```

The overhead is the sum of both key exchanges: ~32 bytes (X25519 public key) + ~1,184 bytes (ML-KEM-768 public key) in the client's key share, and ~32 bytes (X25519) + ~1,088 bytes (ML-KEM-768 ciphertext) in the server's response.

### 7.4.3 Dual Signatures

For digital signatures, the hybrid approach is called dual signing. A certificate contains two signatures — one classical (e.g. ECDSA P-256) and one PQC (e.g. ML-DSA-65). The verifier checks both and accepts only if both are valid [2].

Dual signatures roughly double certificate sizes but provide the strongest migration guarantee. Some organisations may instead choose to issue separate classical and PQC certificate chains, depending on their infrastructure constraints.

---

## 7.5 Threat Modeling for PQC Migration

### 7.5.1 The "Harvest Now, Decrypt Later" Threat

One of the most urgent motivations for PQC migration is the "harvest now, decrypt later" (HNDL) attack. An adversary records encrypted traffic today — even though they cannot decrypt it — and stores it until a quantum computer is available. Data with long secrecy requirements (medical records, classified documents, financial data) is particularly vulnerable [2].

This means that even though large quantum computers may be years away, the migration to PQC for key exchange and encryption should begin now for data that must remain confidential for decades.

**Analogy.** Imagine someone photocopies your sealed, locked diary every day. Right now they cannot open the lock, but they keep every photocopy. Ten years from now, when a master key is invented, they can open every single day's entry. To prevent this, you need to switch to a lock that even the future master key cannot open — and you need to do it before the diary entries you care about are photocopied.

### 7.5.2 Migration Timeline

NIST and the U.S. government have outlined the following general timeline [1][2]:

| Milestone | Target Date | Action |
|-----------|------------|--------|
| Standards published | August 2024 | FIPS 203, 204, 205 released |
| Hybrid deployment begins | 2024-2026 | Organisations begin testing and deploying hybrid modes |
| FIPS 140 validations | 2025-2027 | Cryptographic module implementations receive FIPS 140 validation |
| Deprecation of classical-only | ~2030-2035 | Federal systems required to support PQC; classical-only modes deprecated |
| Full PQC migration | ~2035+ | Classical algorithms fully retired for sensitive applications |

These dates are estimates and depend on the pace of quantum computing progress. Organisations should begin their cryptographic inventory (cataloguing where and how cryptographic algorithms are used) as soon as possible.

### 7.5.3 Migration Steps

A practical PQC migration follows these steps [2]:

1. **Cryptographic inventory.** Identify every place in your systems where cryptographic algorithms are used: TLS certificates, SSH keys, VPN configurations, database encryption, code-signing keys, API tokens, and more.

2. **Risk assessment.** For each cryptographic asset, assess: How long must this data remain confidential? Is it vulnerable to HNDL? What is the cost of compromise?

3. **Algorithm selection.** Choose appropriate PQC algorithms and parameter sets based on security requirements and performance constraints. ML-KEM-768 and ML-DSA-65 (Level 3) are reasonable defaults for most applications.

4. **Hybrid deployment.** Deploy hybrid mode first, combining classical and PQC algorithms. This provides immediate protection against HNDL while maintaining compatibility and providing a fallback if PQC issues are discovered.

5. **Testing and validation.** Test interoperability, performance, and correctness. Verify that key sizes, handshake latencies, and certificate chain sizes are acceptable.

6. **Full PQC transition.** Once confidence in PQC algorithms is established and FIPS 140 validations are available, transition to PQC-only mode where appropriate.

---

## 7.6 Real-World Deployment Considerations

### 7.6.1 TLS Handshake Impact

The Transport Layer Security (TLS) protocol secures most internet traffic. A TLS 1.3 handshake involves a key exchange (one round trip) and server authentication (certificate chain with signatures). The impact of PQC on TLS [2]:

- **Key exchange:** Replacing X25519 with hybrid X25519 + ML-KEM-768 adds roughly 2,240 bytes to the handshake (1,184-byte public key from client + 1,088-byte ciphertext from server). This is well within typical Maximum Transmission Unit (MTU) limits for most networks.

- **Signatures:** Replacing ECDSA with ML-DSA-65 in a chain of 3 certificates adds approximately 15 KB. This may cause packet fragmentation and increase handshake latency, especially on high-latency or bandwidth-constrained links (e.g. satellite, IoT).

- **SLH-DSA impact:** Using SLH-DSA-192s instead of ML-DSA-65 would add approximately 48 KB per chain — a significant overhead that makes SLH-DSA less suitable for TLS unless signature-size constraints are relaxed.

### 7.6.2 Embedded and IoT Devices

Devices with limited memory and processing power face additional challenges. ML-KEM-512 (Level 1) may be appropriate for constrained environments where Level 3 security is not required. Key generation and encapsulation in ML-KEM are computationally lightweight compared to RSA key generation, which is actually a benefit of lattice-based schemes [3].

### 7.6.3 Certificate Authorities and PKI

Public Key Infrastructure (PKI) — the system of certificate authorities (CAs) that issue digital certificates for websites — must also migrate. CAs will need to issue PQC certificates (likely hybrid certificates initially) and manage the larger key and signature sizes in their infrastructure. The X.509 certificate format is being updated to accommodate PQC algorithms [2].

---

## 7.7 Choosing Between ML-DSA and SLH-DSA

NIST standardised two signature schemes. Here is guidance on when to use each [4][5]:

| Criterion | ML-DSA (FIPS 204) | SLH-DSA (FIPS 205) |
|-----------|-------------------|---------------------|
| **Security assumption** | Module-LWE (algebraic) | Hash function properties (minimal) |
| **Signature size** | 2.4-4.6 KB | 7.8-49.8 KB |
| **Public key size** | 1.3-2.6 KB | 32-64 bytes |
| **Signing speed** | Fast | Slower |
| **Verification speed** | Fast | Moderate |
| **Best for** | General purpose (TLS, code signing, PKI) | Conservative applications, long-term archives |

**Recommendation:** Use ML-DSA as the default signature algorithm for most applications. Reserve SLH-DSA for situations where the minimal security assumptions of hash-based signatures outweigh the cost of larger signatures — for example, signing firmware updates that must remain verifiable for decades, or in environments where trust in lattice assumptions is lower [4][5].

---

## 7.8 Worked Example: Comparing Protocol Overhead

To make the size differences tangible, let us walk through a simplified TLS handshake comparison.

### Classical TLS 1.3 Handshake (X25519 + Ed25519)

```
Client Key Share:        32 bytes  (X25519 public key)
Server Key Share:        32 bytes  (X25519 public key)
Server Certificate:      ~800 bytes (chain of 3 Ed25519 certs)
   - 3 public keys:     3 × 32 = 96 bytes
   - 3 signatures:      3 × 64 = 192 bytes
   - Metadata:          ~512 bytes
Total crypto overhead:   ~864 bytes
```

### Hybrid TLS 1.3 Handshake (X25519 + ML-KEM-768, ECDSA + ML-DSA-65)

```
Client Key Share:        32 + 1,184 = 1,216 bytes
Server Key Share:        32 + 1,088 = 1,120 bytes
Server Certificate:      ~16,700 bytes (chain of 3 hybrid certs)
   - 3 classical keys:  3 × 32 = 96 bytes
   - 3 PQC keys:        3 × 1,952 = 5,856 bytes
   - 3 classical sigs:  3 × 64 = 192 bytes
   - 3 PQC sigs:        3 × 3,309 = 9,927 bytes
   - Metadata:          ~630 bytes
Total crypto overhead:   ~19,036 bytes
```

### Analysis

The hybrid handshake is roughly **22× larger** than the classical handshake (~19 KB vs. ~0.9 KB). Most of this increase comes from the certificate chain's PQC signatures. On a modern broadband connection, 19 KB adds negligible latency (under 1 ms at 100 Mbps). On a constrained link (e.g. 50 Kbps satellite), it adds roughly 3 seconds — a meaningful impact that requires careful engineering [2].

---

## Self-Check Questions

1. **Security levels.** In your own words, explain what it means for ML-KEM-768 to provide "Level 3 security, equivalent to AES-192." Does this mean it uses AES-192 internally?

2. **Hybrid rationale.** Give two distinct reasons why an organisation might deploy hybrid mode (classical + PQC) rather than switching directly to PQC-only.

3. **Size impact.** A constrained IoT device has 4 KB of RAM available for cryptographic operations. Which ML-KEM parameter set(s) could feasibly fit in this budget? Explain your reasoning using the size table.

4. **HNDL threat.** A hospital stores encrypted patient records that must remain confidential for 50 years. Explain why the "harvest now, decrypt later" threat is relevant and what migration step the hospital should prioritise.

5. **Signature choice.** A software company needs to sign firmware updates that embedded devices will verify for the next 30 years. Should they choose ML-DSA or SLH-DSA? Justify your answer.

---

## References

1. NIST, "NIST Releases First 3 Finalized Post-Quantum Encryption Standards," August 2024. https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards
2. NIST Post-Quantum Cryptography FAQ. https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/faqs
3. NIST FIPS 203: ML-KEM (Module-Lattice-Based Key-Encapsulation Mechanism) Standard. https://csrc.nist.gov/pubs/fips/203/final
4. NIST FIPS 204: ML-DSA (Module-Lattice-Based Digital Signature Algorithm) Standard. https://csrc.nist.gov/pubs/fips/204/final
5. NIST FIPS 205: SLH-DSA (Stateless Hash-Based Digital Signature Algorithm) Standard. https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.205.pdf
6. NIST Post-Quantum Cryptography Project. https://csrc.nist.gov/projects/post-quantum-cryptography
