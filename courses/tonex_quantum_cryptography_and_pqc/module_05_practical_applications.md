# Module 5: Practical Applications

**Course:** Quantum Cryptography and Post-Quantum Cryptology Training  
**Estimated study time:** 4-5 hours

---

## Learning Objectives

By the end of this module you will be able to:

1. Describe at least four real-world QKD deployments and explain their significance.
2. Explain the engineering trade-offs in fibre-optic, trusted-node, and satellite QKD implementations.
3. Outline a step-by-step enterprise migration roadmap for quantum-safe cryptography.
4. Compare QKD network topologies and identify the role of trusted nodes and quantum repeaters.
5. Perform hands-on exercises using post-quantum key encapsulation, digital signatures, and QKD simulation.

---

## Key Terms Glossary

| Term | Definition |
|------|-----------|
| **QKD network** | An infrastructure of linked QKD devices that distributes quantum-generated encryption keys across multiple nodes and users. |
| **Point-to-point link** | A direct QKD connection between two endpoints (Alice and Bob) with no intermediate stations. Limited by photon loss in fibre (~100-300 km). |
| **Trusted node** | An intermediate station where a QKD link terminates and a new one begins. The node handles key material in classical form and must be physically secured against tampering. |
| **Quantum repeater** | A future device that extends QKD range without trusted nodes by using entanglement swapping and quantum memory to relay entanglement over long distances. Still in the research stage. |
| **Relay** | A general term for any intermediate device that helps extend the range of a QKD network. Trusted nodes are the simplest form of relay. |
| **Key Management System (KMS)** | Software that stores, rotates, distributes, and retires encryption keys. In a QKD network, the KMS receives fresh keys from QKD devices and supplies them to applications. |
| **Key lifecycle** | The stages a cryptographic key passes through: generation, distribution, storage, use, rotation, and destruction. QKD primarily addresses the generation and distribution stages. |
| **Crypto agility** | The design principle of building systems so that cryptographic algorithms can be swapped out quickly -- without re-architecting the entire system -- when new threats or standards emerge. |
| **Cryptographic inventory** | A catalogue of every cryptographic algorithm, key, certificate, and protocol used across an organisation. The first step in any quantum-safe migration is creating this inventory. |
| **Hybrid TLS** | A TLS (Transport Layer Security) handshake that combines a classical key exchange (e.g. X25519) with a post-quantum key exchange (e.g. ML-KEM) so that security is maintained even if one of the two algorithms is broken. |
| **CNSA 2.0** | The U.S. National Security Agency's Commercial National Security Algorithm Suite 2.0, published in 2022. It mandates a timeline for federal systems to transition to quantum-resistant algorithms by 2033. |
| **Quantum-safe VPN** | A Virtual Private Network that uses post-quantum algorithms for its key exchange and/or authentication, protecting traffic against future quantum attacks. |
| **Quantum Random Number Generator (QRNG)** | A device that generates random numbers by measuring a quantum-mechanical process (e.g. photon arrival times, vacuum fluctuations). The randomness is guaranteed by physics, unlike algorithmic pseudo-random number generators. |
| **Hardware Security Module (HSM)** | A dedicated physical device that stores cryptographic keys and performs cryptographic operations in a tamper-resistant environment. Modern HSMs are being updated to support PQC algorithms. |
| **Migration roadmap** | A phased plan for transitioning an organisation's cryptographic infrastructure from classical algorithms (vulnerable to quantum attack) to quantum-safe alternatives. |
| **Risk assessment** | The process of identifying which data, systems, and communications are most vulnerable to quantum threats, based on data sensitivity, retention period, and exposure to harvest-now-decrypt-later attacks. |

---

## 1. Case Studies in Quantum Cryptography

Real-world deployments have moved QKD from the laboratory to operational networks. The following five case studies illustrate the evolution and current state of practical quantum cryptography.

### 1.1 DARPA Quantum Network (Boston, USA, 2004)

The first multi-node QKD network was built by BBN Technologies under a DARPA contract and operated in the Boston metropolitan area starting in 2004 [3].

**What was done.** Ten nodes were connected through a combination of fibre-optic and free-space links. The network operated continuously, generating fresh AES keys via BB84 QKD and feeding them to IPsec VPN gateways that encrypted ordinary internet traffic.

**Technology.** Fibre-based BB84 with attenuated laser sources (pre-decoy-state era), plus a single free-space link across the rooftops of BBN's building. Trusted nodes relayed keys between non-adjacent endpoints.

**Key results.** The network ran for several years, demonstrating that QKD could integrate with standard IP networking infrastructure. Key rates were modest (kilobits per second) but sufficient for key refresh.

**Significance.** Proved that QKD was not just a two-party laboratory curiosity but could operate as a multi-node network providing continuous key supply to real applications.

### 1.2 SwissQuantum Network (Geneva, Switzerland, 2009-2011)

The SwissQuantum project, led by ID Quantique and the University of Geneva, operated a three-node QKD network in the Geneva metropolitan area for over two years [2].

**What was done.** Three nodes -- at the University of Geneva, CERN, and a data centre -- were connected by standard telecom fibres spanning 17 km and 35 km. The network ran unattended 24/7 for 21 months.

**Technology.** Commercial ID Quantique Cerberis QKD systems using BB84 with decoy states at 1550 nm. Keys were fed into link encryptors for real-time data protection.

**Key results.** Demonstrated long-term operational stability: the system required minimal maintenance, achieved consistent key rates, and operated through varying environmental conditions (temperature fluctuations, fibre vibrations).

**Significance.** First long-duration field trial showing that QKD can operate reliably as infrastructure-grade equipment, not just as a short-term experiment.

### 1.3 Micius Satellite QKD (China-Austria, 2017)

China's Micius satellite, launched in August 2016, performed the first satellite-to-ground QKD experiments and the first intercontinental quantum-secured video call (between Beijing and Vienna) in 2017 [1].

**What was done.** Micius distributed entangled photon pairs from orbit to ground stations separated by up to 1,200 km. It also performed satellite-to-ground BB84 QKD, generating keys between the satellite and a ground station at a rate of ~1 kilobit per second during a 10-minute satellite pass.

**Technology.** The satellite carried a Sagnac-loop entangled photon source and a BB84 transmitter. Ground stations used 1.2-metre telescopes with single-photon detectors. For the intercontinental link, Micius acted as a trusted relay between ground stations in China and Austria.

**Key results.**
- Satellite-to-ground QKD over 1,200 km with a QBER of ~1.1% [1].
- Entanglement distribution over 1,200 km -- the longest distance at the time.
- Intercontinental quantum-secured video conference between Beijing and Vienna.

**Significance.** Proved that satellite QKD can bridge intercontinental distances, bypassing the ~300 km fibre limit. Established China as the global leader in quantum communication infrastructure.

### 1.4 Beijing-Shanghai Quantum Backbone (China, 2017)

In parallel with the Micius satellite, China constructed the world's longest terrestrial QKD network: a 2,000 km fibre-optic backbone connecting Beijing, Jinan, Hefei, and Shanghai [1].

**What was done.** Over 30 trusted relay nodes were installed along the fibre route. Each adjacent pair of nodes runs a QKD link (typically ~80 km), and keys are relayed hop-by-hop. Government agencies and banks used the network for encrypted communications.

**Technology.** QuantumCTek BB84 QKD systems with decoy states. Trusted nodes at each relay point.

**Key results.** Achieved routine key distribution over 2,000 km. Combined with the Micius satellite, enabled a 4,600 km quantum-secured link from Beijing to Vienna.

**Significance.** Demonstrated that large-scale QKD networks are feasible using current technology (trusted nodes), even if true quantum repeaters are not yet available.

### 1.5 SK Telecom and KT Quantum Networks (South Korea)

South Korea's two major telecoms, SK Telecom and KT, have deployed QKD networks protecting critical infrastructure, including the national 5G backbone and government data centres.

**What was done.** SK Telecom installed QKD links on its LTE/5G backbone connecting Seoul and surrounding regions. KT deployed QKD for government and financial-sector clients.

**Technology.** IDQ-sourced and domestically developed QKD systems, integrated with existing telecom infrastructure.

**Key results.** Demonstrated commercial-grade QKD operating within a production telecom environment, not just a research testbed.

**Significance.** Showed that QKD can be integrated into existing commercial telecom networks without requiring a separate "quantum network" -- an important step toward mainstream adoption.

---

## 2. Implementing QKD in Secure Communication

### Distance Limitations and Solutions

QKD's fundamental constraint is **photon loss**. In optical fibre at 1550 nm, each kilometre absorbs about 4.5% of the photons (0.2 dB/km). The consequences:

| Distance | Photon survival rate | Practical? |
|----------|---------------------|------------|
| 10 km | ~63% | Easily achievable |
| 50 km | ~10% | Standard for metro networks |
| 100 km | ~1% | Practical with good detectors |
| 200 km | ~0.01% | Challenging, requires low-noise detectors |
| 300 km | ~0.0001% | Near the limit for standard protocols |
| 500+ km | Negligible | Requires twin-field QKD or satellite |

Three strategies address the distance limitation:

**Trusted nodes.** Chain multiple QKD links with intermediate stations that store keys in classical form. Simple and deployable today, but each node must be physically secured. Used in the Beijing-Shanghai backbone.

**Free-space / satellite links.** Transmit photons through the atmosphere or space, where loss is lower than in fibre over long distances. Micius demonstrated this at intercontinental scale. Requires clear weather and precise tracking.

**Quantum repeaters.** Future devices that use entanglement swapping and quantum memories to extend entanglement over long distances without trusted nodes. Not yet available commercially, but active research is under way at multiple institutions worldwide.

### Integration with Classical Key Management

A QKD system does not encrypt data directly. It generates shared symmetric keys that are then used by classical encryption systems:

1. **QKD device** continuously generates fresh 256-bit AES keys between two endpoints.
2. **Key Management System (KMS)** receives these keys, stores them securely, and handles key rotation.
3. **Applications** (VPN gateways, database encryptors, file transfer systems) request keys from the KMS via a standardised API.
4. **Encryption** uses standard algorithms (AES-256-GCM) with the QKD-supplied keys.

This architecture is compatible with existing security infrastructure and requires minimal changes to applications.

### Performance: Key Rates and Latency

Typical key rates for current commercial QKD systems:

| Scenario | Typical key rate |
|----------|-----------------|
| Metropolitan fibre (20-50 km) | 1-10 kbit/s |
| Long-haul fibre (100 km) | 0.1-1 kbit/s |
| Satellite pass (10 min window) | ~1 kbit/s during pass |
| Twin-field QKD (300+ km, lab) | ~0.01 kbit/s |

These rates are sufficient for key refresh (a 256-bit AES key is only 32 bytes), but not for one-time-pad encryption of high-bandwidth data streams. In practice, QKD-generated keys are used with AES, which can encrypt at gigabits per second once the key is established.

---

## 3. Quantum-Safe Cryptography in Enterprise Environments

### The Harvest-Now, Decrypt-Later Threat

Adversaries can record encrypted communications today and store them until a quantum computer capable of running Shor's algorithm becomes available. For data that must remain confidential for decades -- government secrets, medical records, financial data, intellectual property -- the threat is real now, even though large-scale quantum computers do not yet exist.

This "harvest-now, decrypt-later" (HNDL) strategy means that organisations holding long-lived sensitive data must begin their quantum-safe migration today, not when quantum computers arrive.

### Step-by-Step Migration Roadmap

**Phase 1: Cryptographic Inventory (Months 1-3)**

Catalogue every cryptographic algorithm, protocol, key, and certificate used across the organisation. This includes:

- TLS/SSL versions and cipher suites on web servers
- VPN configurations (IPsec, WireGuard)
- Database encryption algorithms
- Code-signing certificates
- Email encryption (S/MIME, PGP)
- SSH keys and configurations
- Hardware Security Modules and their supported algorithms

The inventory reveals which systems are vulnerable to quantum attack (anything using RSA, ECDH, ECDSA, Ed25519 for key exchange or signatures).

**Phase 2: Risk Assessment (Months 3-6)**

Prioritise systems based on:

- **Data sensitivity:** How damaging would disclosure be?
- **Data retention period:** How long must the data remain confidential?
- **Exposure:** Is the encrypted traffic transmitted over public networks where it could be intercepted and stored?
- **Regulatory requirements:** Does CNSA 2.0, GDPR, HIPAA, or sector-specific regulation mandate quantum-safe protections?

High-priority targets: government classified data, healthcare records, financial transactions, critical infrastructure control channels.

**Phase 3: Pilot Deployment (Months 6-12)**

Select one or two high-priority systems and deploy quantum-safe solutions:

- Replace RSA/ECDH key exchange with hybrid TLS (X25519 + ML-KEM).
- Replace ECDSA/Ed25519 signatures with ML-DSA or a hybrid signature scheme.
- If budget permits, pilot a QKD link for the most sensitive point-to-point connection.

Measure performance impact, compatibility, and operational procedures.

**Phase 4: Broad Rollout (Months 12-36)**

Extend quantum-safe configurations to all identified systems, working through the risk-prioritised list. Update procurement policies to require quantum-safe algorithms in new systems.

**Phase 5: Continuous Monitoring (Ongoing)**

Monitor NIST, ETSI, and other standards bodies for algorithm updates. Maintain crypto agility so algorithms can be swapped without re-architecting systems.

### CNSA 2.0 Timeline

The U.S. NSA's CNSA 2.0 (2022) sets hard deadlines for federal and defence systems:

| Capability | Algorithm | Deadline |
|-----------|-----------|----------|
| Software/firmware signing | SLH-DSA (SPHINCS+) | 2025 |
| Web servers, cloud | ML-KEM + ML-DSA | 2025 |
| VPN, routers | ML-KEM | 2026 |
| Legacy systems | Full migration | 2033 |

These deadlines apply to U.S. national security systems but serve as a strong signal for the entire industry.

### Crypto Agility

Crypto agility means designing systems so that the cryptographic algorithm is a configurable parameter, not hardcoded. This involves:

- **Abstract crypto interfaces:** Applications call `encrypt(key, plaintext)` without knowing whether the underlying algorithm is AES-128, AES-256, or a future algorithm.
- **Algorithm negotiation:** Protocols like TLS already negotiate cipher suites; ensure that quantum-safe suites are supported.
- **Key and certificate management:** Use certificate formats and key stores that can accommodate larger PQC keys and signatures.
- **Testing infrastructure:** Regularly test that algorithm substitution works smoothly in staging environments.

---

## 4. Quantum Key Distribution Networks

### Network Topologies

| Topology | Description | Pros | Cons |
|----------|-------------|------|------|
| **Point-to-point** | Direct QKD link between two endpoints | Simplest; highest security | Limited to ~300 km; only two parties |
| **Star** | Central hub connected to multiple endpoints | Efficient for a single site; hub manages all keys | Hub is a single point of failure |
| **Mesh** | Multiple interconnected nodes, each linked to several others | Redundancy; multiple routing paths | Complex; expensive; many QKD devices needed |
| **Chain (backbone)** | Linear sequence of trusted nodes | Covers long distances | Every node must be secured; any compromised node breaks the chain |

### Trusted-Node Networks

Today's deployed QKD networks all use **trusted nodes**. At each node, the incoming QKD key is decrypted into classical form, XORed with a new key from the next QKD link, and forwarded. The node temporarily holds key material in plaintext and must therefore be physically secured (locked rooms, tamper-evident enclosures, security cameras).

**China's Beijing-Shanghai backbone** uses 32 trusted nodes over 2,000 km. It has been operational since 2017 and serves government agencies and financial institutions.

**EuroQCI (European Quantum Communication Infrastructure)** is a planned pan-European QKD network connecting all 27 EU member states. It will combine terrestrial fibre links with satellite segments. Initial deployment began in 2023, with full operation expected by 2027.

### Measurement-Device-Independent (MDI) QKD Networks

MDI-QKD removes the requirement to trust intermediate nodes by having both Alice and Bob send photons to a central measurement station. The station performs a Bell-state measurement but never learns the key bits (because it only sees interference patterns, not individual states). This architecture:

- Eliminates all detector side-channel attacks.
- Allows the measurement station to be untrusted -- even operated by Eve.
- Enables star-topology networks where the central station is a dumb relay.

MDI-QKD has been demonstrated in the lab and in metropolitan field trials, but is not yet commercially deployed at scale.

### Toward Quantum Repeaters

True quantum repeaters would revolutionise QKD networking by enabling entanglement distribution over arbitrary distances without trusted nodes. The basic mechanism is **entanglement swapping**:

1. Create entanglement between nodes A-B and between nodes B-C.
2. At node B, perform a Bell-state measurement on its two photons.
3. This "teleports" the entanglement to span A-C directly.

The challenge is that entanglement swapping requires **quantum memories** that can store photons long enough for the swapping operation, and these memories must preserve quantum coherence. Current quantum memories operate for microseconds to milliseconds -- not yet sufficient for practical deployment, but improving rapidly.

---

## 5. Quantum-Secure Cloud Computing

Cloud computing concentrates vast amounts of sensitive data in remote data centres, making it a high-value target for harvest-now-decrypt-later attacks. Several technologies are converging to create quantum-secure cloud environments.

### Quantum Random Number Generation (QRNG)

Classical computers generate pseudo-random numbers using deterministic algorithms seeded with entropy sources (hardware noise, timing jitter). These are "pseudo" random -- given the seed, the sequence is reproducible.

**QRNGs** generate true random numbers by measuring inherently unpredictable quantum processes:

- **Photon detection:** A beam splitter sends a photon randomly to one of two detectors. Which detector fires is governed by quantum mechanics and is fundamentally unpredictable.
- **Vacuum fluctuations:** Measuring the electromagnetic field of empty space (vacuum state) produces Gaussian random noise.

QRNG devices are now commercially available as PCIe cards, USB dongles, and chip-scale modules from vendors including ID Quantique (Quantis), Toshiba, and qutools. Cloud providers can integrate QRNGs to generate keys, nonces, and initialisation vectors with physics-guaranteed randomness.

### Hybrid TLS 1.3 with PQC

TLS 1.3 protects most internet traffic. Making it quantum-safe requires changing the key exchange and authentication algorithms:

**Key exchange:** Replace or augment X25519 (vulnerable to Shor's algorithm) with ML-KEM (lattice-based, quantum-resistant). In a hybrid scheme, both are performed, and the final key is derived from both shared secrets. If either algorithm is secure, the connection is secure.

**Authentication:** Replace ECDSA/Ed25519 certificates with ML-DSA (lattice-based signatures) or use dual certificates (one classical, one PQC).

Google, Cloudflare, and Amazon have already begun experimental deployments of hybrid TLS with ML-KEM. The main engineering challenge is that PQC key exchanges and signatures are larger than their classical counterparts, increasing handshake size and latency.

### Quantum-Safe VPNs

VPN protocols (IPsec, WireGuard) use key exchange algorithms vulnerable to quantum attack. Quantum-safe VPNs replace or augment these with PQC:

- **IPsec with PQC:** Experimental IKEv2 extensions add ML-KEM key exchange alongside classical DH. The IETF has drafts in progress.
- **WireGuard with PQC:** Research implementations replace Curve25519 with ML-KEM or use a hybrid approach.
- **QKD-supplied keys:** For point-to-point high-security links, QKD can feed keys directly to the VPN gateway, bypassing key exchange entirely.

### HSMs with PQC Support

Hardware Security Modules are being updated to support PQC algorithms:

- **Thales Luna HSMs** added ML-KEM and ML-DSA support in firmware updates.
- **Entrust nShield** offers PQC-capable firmware.
- **AWS CloudHSM** has announced a roadmap for PQC integration.

Organisations should verify that their HSMs support -- or have a firmware upgrade path to -- PQC algorithms before committing to long-term deployments.

### Cloud Provider Roadmaps

| Provider | Quantum-safe initiatives |
|----------|------------------------|
| **AWS** | Hybrid TLS with ML-KEM in AWS KMS; s2n-tls library with PQC support; QRNG evaluation |
| **Google Cloud** | Hybrid key exchange in Chrome and internal services; ALTS protocol with PQC; collaboration with NIST |
| **Microsoft Azure** | PQC in Azure Attestation; SEAL homomorphic encryption with PQC-aware parameters; topological qubit R&D |
| **IBM** | Quantum-safe cryptography roadmap; z16 mainframe with on-chip PQC acceleration; Qiskit Runtime with PQC |

---

## 6. Hands-On Exercises in Quantum-Resistant Solutions

The following four exercises provide practical experience with quantum-safe tools. Each exercise includes background, step-by-step instructions, and expected outputs.

### Exercise 1: ML-KEM Key Encapsulation and Decapsulation

**Background.** ML-KEM (formerly Kyber), standardised as NIST FIPS 203, is a lattice-based Key Encapsulation Mechanism. It allows two parties to establish a shared secret key over an insecure channel.

**What you will do.** Generate an ML-KEM key pair, encapsulate a shared secret, and decapsulate it.

**Step-by-step (Python with liboqs):**

```python
import oqs

# 1. Choose the algorithm
algorithm = "ML-KEM-768"

# 2. Generate a key pair (Alice)
kem = oqs.KeyEncapsulation(algorithm)
public_key = kem.generate_keypair()
# public_key is what Alice sends to Bob (1,184 bytes for ML-KEM-768)

# 3. Encapsulate (Bob)
#    Bob uses Alice's public key to produce a ciphertext and a shared secret
kem_bob = oqs.KeyEncapsulation(algorithm)
ciphertext, shared_secret_bob = kem_bob.encap_secret(public_key)
# ciphertext (1,088 bytes) is sent back to Alice
# shared_secret_bob (32 bytes) is Bob's copy of the shared secret

# 4. Decapsulate (Alice)
#    Alice uses her private key and Bob's ciphertext to recover the same shared secret
shared_secret_alice = kem.decap_secret(ciphertext)

# 5. Verify
assert shared_secret_alice == shared_secret_bob
print(f"Shared secret ({len(shared_secret_alice)} bytes): {shared_secret_alice.hex()[:32]}...")
print("Key encapsulation successful!")
```

**Expected output:** A 32-byte shared secret that matches on both sides.

**What to observe:**
- The public key is 1,184 bytes (much larger than X25519's 32 bytes).
- The ciphertext is 1,088 bytes.
- The shared secret is 32 bytes (same as X25519).
- Generation and encapsulation are fast (sub-millisecond on modern hardware).

---

### Exercise 2: ML-DSA Digital Signatures

**Background.** ML-DSA (formerly Dilithium), standardised as NIST FIPS 204, is a lattice-based digital signature scheme. It allows one party to sign a message and anyone with the public key to verify the signature.

**Step-by-step (Python with liboqs):**

```python
import oqs

# 1. Choose the algorithm
algorithm = "ML-DSA-65"

# 2. Generate a signing key pair
sig = oqs.Signature(algorithm)
public_key = sig.generate_keypair()

# 3. Sign a message
message = b"Quantum-safe digital signature demonstration"
signature = sig.sign(message)
print(f"Signature size: {len(signature)} bytes")

# 4. Verify the signature (anyone with the public key can do this)
verifier = oqs.Signature(algorithm)
is_valid = verifier.verify(message, signature, public_key)
print(f"Signature valid: {is_valid}")

# 5. Tamper with the message and verify again
tampered_message = b"Quantum-safe digital signature TAMPERED"
try:
    verifier.verify(tampered_message, signature, public_key)
    print("ERROR: Tampered message verified (should not happen)")
except Exception:
    print("Tampered message correctly rejected")
```

**Expected output:**
- Signature size: ~3,309 bytes (larger than Ed25519's 64 bytes).
- Valid signature returns True.
- Tampered message is rejected.

---

### Exercise 3: Compare AES-GCM Encryption with Keys from Different Sources

**Background.** This exercise demonstrates that once you have a shared key, AES-GCM encryption works identically regardless of whether the key came from X25519, BB84 QKD, or ML-KEM.

**Step-by-step (Python):**

```python
import os
import time
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def benchmark_aes_gcm(key: bytes, label: str, data: bytes, iterations: int = 1000):
    """Encrypt and decrypt data repeatedly, measuring throughput."""
    aes = AESGCM(key)
    nonce = os.urandom(12)

    start = time.perf_counter()
    for _ in range(iterations):
        ct = aes.encrypt(nonce, data, None)
        aes.decrypt(nonce, ct, None)
    elapsed = time.perf_counter() - start

    throughput_mbps = (len(data) * iterations * 2) / elapsed / 1e6
    print(f"{label:20s}  {elapsed:.3f}s  {throughput_mbps:.1f} MB/s")

# Three 256-bit keys from different sources
key_x25519 = os.urandom(32)   # Simulates X25519 + HKDF output
key_bb84   = os.urandom(32)   # Simulates BB84 sifted + amplified key
key_mlkem  = os.urandom(32)   # Simulates ML-KEM shared secret

data = os.urandom(4096)  # 4 KB payload

print(f"{'Source':20s}  {'Time':>7s}  {'Throughput':>10s}")
print("-" * 45)
benchmark_aes_gcm(key_x25519, "X25519 + HKDF", data)
benchmark_aes_gcm(key_bb84,   "BB84 QKD", data)
benchmark_aes_gcm(key_mlkem,  "ML-KEM-768", data)
```

**Expected output:** All three key sources produce nearly identical AES-GCM performance, demonstrating that the key source does not affect encryption speed or ciphertext size. The difference lies in how the key was generated and distributed, not in how it is used.

---

### Exercise 4: Measure BB84 QBER with Varying Eavesdropper Strength

**Background.** This exercise simulates the BB84 protocol with different levels of eavesdropping and shows how the QBER increases as Eve intercepts more photons.

**Step-by-step (Python):**

```python
import random

def simulate_bb84(n_bits: int, eve_probability: float, seed: int = 42) -> dict:
    """Simulate BB84 with Eve intercepting each photon with given probability."""
    rng = random.Random(seed)
    
    alice_bits = [rng.randint(0, 1) for _ in range(n_bits)]
    alice_bases = [rng.randint(0, 1) for _ in range(n_bits)]  # 0=Z, 1=X
    bob_bases = [rng.randint(0, 1) for _ in range(n_bits)]
    
    bob_bits = []
    for i in range(n_bits):
        bit = alice_bits[i]
        
        # Eve intercepts with given probability
        if rng.random() < eve_probability:
            eve_basis = rng.randint(0, 1)
            if eve_basis != alice_bases[i]:
                bit = rng.randint(0, 1)  # Eve measured in wrong basis
        
        # Bob measures
        if bob_bases[i] == alice_bases[i]:
            bob_bits.append(bit)
        else:
            bob_bits.append(rng.randint(0, 1))  # Wrong basis = random
    
    # Sifting: keep only matching bases
    sifted_alice = []
    sifted_bob = []
    for i in range(n_bits):
        if alice_bases[i] == bob_bases[i]:
            sifted_alice.append(alice_bits[i])
            sifted_bob.append(bob_bits[i])
    
    errors = sum(a != b for a, b in zip(sifted_alice, sifted_bob))
    qber = errors / len(sifted_alice) if sifted_alice else 0.0
    
    return {
        "n_bits": n_bits,
        "eve_probability": eve_probability,
        "sifted_length": len(sifted_alice),
        "errors": errors,
        "qber": qber,
    }

# Run with varying eavesdropper strength
print(f"{'Eve prob':>10s}  {'Sifted':>8s}  {'Errors':>8s}  {'QBER':>8s}")
print("-" * 40)
for eve_prob in [0.0, 0.1, 0.25, 0.5, 0.75, 1.0]:
    result = simulate_bb84(10000, eve_prob, seed=42)
    print(f"{eve_prob:10.2f}  {result['sifted_length']:8d}  "
          f"{result['errors']:8d}  {result['qber']:8.2%}")
```

**Expected output:**

| Eve probability | QBER |
|:-:|:-:|
| 0.00 | ~0% |
| 0.10 | ~2.5% |
| 0.25 | ~6.25% |
| 0.50 | ~12.5% |
| 0.75 | ~18.75% |
| 1.00 | ~25% |

The QBER increases linearly with Eve's interception probability, reaching ~25% when Eve intercepts every photon. The 11% abort threshold corresponds to Eve intercepting roughly 44% of photons.

---

## References

[1] S.-K. Liao et al., "Satellite-to-ground quantum key distribution," *Nature*, vol. 549, pp. 43-47, 2017.

[2] D. Stucki et al., "Long-term performance of the SwissQuantum quantum key distribution network in a field environment," *New Journal of Physics*, vol. 13, p. 123001, 2011.

[3] C. Elliott, "The DARPA Quantum Network," in *Quantum Communications and Cryptography*, CRC Press, 2006.

[4] ETSI, "Quantum Key Distribution (QKD); Application Interface," ETSI GS QKD 004, 2020.

[5] NSA, "Commercial National Security Algorithm Suite 2.0 (CNSA 2.0) FAQ," 2022. Available: https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF

[6] NIST, "Post-Quantum Cryptography Standardization," 2024. Available: https://csrc.nist.gov/projects/post-quantum-cryptography

---

## Self-Check Questions

1. **What is the "harvest-now, decrypt-later" threat, and why does it make quantum-safe migration urgent even before large-scale quantum computers exist?** Give an example of data that would be particularly vulnerable.

2. **Explain the difference between a trusted node and a quantum repeater in a QKD network.** Why are trusted nodes considered a temporary solution?

3. **In the CNSA 2.0 timeline, which cryptographic capability has the earliest migration deadline, and what algorithm is mandated?**

4. **In Exercise 4, why does the QBER converge to 25% when Eve intercepts every photon, rather than 50%?** Trace through the probability calculation.

5. **A financial institution wants to protect its inter-data-centre traffic against quantum threats. It has two data centres 40 km apart connected by dedicated fibre. Propose a deployment plan using technologies discussed in this module, explaining your choices.**
