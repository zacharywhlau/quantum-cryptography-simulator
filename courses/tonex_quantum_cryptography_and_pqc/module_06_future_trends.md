# Module 6: Future Trends and Challenges

**Course:** Quantum Cryptography and Post-Quantum Cryptology Training  
**Estimated study time:** 3-4 hours

---

## Learning Objectives

By the end of this module you will be able to:

1. Describe emerging QKD technologies (satellite constellations, device-independent QKD, twin-field QKD) and their potential to overcome current limitations.
2. Trace the NIST post-quantum cryptography standardisation timeline and identify the finalised standards (FIPS 203, 204, 205) and remaining candidates.
3. Explain the roles of ETSI, ISO/IEC, and NSA CNSA 2.0 in shaping quantum-safe standards and certifications.
4. Articulate the principle of crypto agility and why it is essential for adapting to evolving quantum threats.
5. Discuss the ethical dimensions of quantum security, including the tension between surveillance and privacy, the quantum arms race, and equitable access.

---

## Key Terms Glossary

| Term | Definition |
|------|-----------|
| **Quantum internet** | A future global network where quantum devices are interconnected by quantum channels, enabling distributed quantum computing, blind quantum computing, and end-to-end QKD without trusted nodes. |
| **Quantum repeater** | A device that extends the range of entanglement distribution by performing entanglement swapping at intermediate nodes, eliminating the need for trusted relays. Requires quantum memories. |
| **Entanglement swapping** | A technique where two independently created entangled pairs (A-B and B-C) are connected by performing a Bell-state measurement at node B, resulting in entanglement between A and C -- two particles that never interacted directly. |
| **Quantum memory** | A device that can store a quantum state (e.g. the state of a photon) for a controllable period of time and retrieve it on demand. Essential for quantum repeaters and synchronisation in quantum networks. |
| **Bell state measurement (BSM)** | A joint measurement on two qubits that projects them into one of the four Bell states. In entanglement swapping, the BSM at the intermediate node is what transfers entanglement to the outer nodes. |
| **Device-independent QKD (DI-QKD)** | A QKD protocol whose security proof does not assume anything about the inner workings of the devices. Security is verified solely by observing the statistical correlations (Bell inequality violation) in the measurement outcomes. |
| **Measurement-device-independent QKD (MDI-QKD)** | A QKD protocol that eliminates all attacks on the measurement devices by having both Alice and Bob send photons to an untrusted central node for Bell-state measurement. Intermediate between standard QKD and full DI-QKD. |
| **Twin-field QKD (TF-QKD)** | A QKD protocol where Alice and Bob both send weak coherent pulses to a central node that performs single-photon interference. The key rate scales as the square root of channel transmittance rather than linearly, roughly doubling the achievable distance. |
| **Quantum Random Number Generator (QRNG)** | A device that produces random numbers by measuring an inherently unpredictable quantum process (e.g. vacuum fluctuations, photon path choice at a beam splitter). The randomness is guaranteed by the laws of physics. |
| **NIST PQC standardisation** | The U.S. National Institute of Standards and Technology's multi-year project (2016-2024+) to evaluate and standardise post-quantum cryptographic algorithms, resulting in FIPS 203 (ML-KEM), 204 (ML-DSA), and 205 (SLH-DSA). |
| **FIPS 203 / 204 / 205** | Federal Information Processing Standards published by NIST in August 2024. FIPS 203 standardises ML-KEM (key encapsulation); FIPS 204 standardises ML-DSA (digital signatures); FIPS 205 standardises SLH-DSA (hash-based digital signatures). |
| **Round 4 candidates (HQC, BIKE, Classic McEliece)** | Algorithms still under evaluation after NIST's third round. HQC (Hamming Quasi-Cyclic) is code-based KEM; BIKE (Bit Flipping Key Encapsulation) is code-based KEM; Classic McEliece is code-based KEM with very large keys but decades of cryptanalytic confidence. |
| **ETSI** | The European Telecommunications Standards Institute, which publishes standards and technical reports on quantum-safe cryptography and QKD through its Industry Specification Groups (ISG QSC and ISG QKD). |
| **ISO/IEC** | The International Organization for Standardization / International Electrotechnical Commission, which develops international standards including those for quantum-safe cryptography (e.g. ISO/IEC 23837 on QKD security). |
| **CNSA 2.0** | The U.S. NSA's Commercial National Security Algorithm Suite 2.0 (2022), mandating the transition of national security systems to quantum-resistant algorithms by specific deadlines (2025-2033). |
| **Common Criteria** | An international standard (ISO/IEC 15408) for evaluating the security of IT products. Quantum-safe protection profiles are being developed so that PQC implementations can be formally certified. |
| **Crypto agility** | The ability of a system to switch cryptographic algorithms rapidly and with minimal disruption, without redesigning the overall architecture. Essential for responding to future algorithm breaks or new standards. |
| **Algorithm agility** | A synonym for crypto agility, emphasising the ability to substitute one algorithm for another at the protocol level (e.g. swapping ML-KEM for a future KEM if ML-KEM were weakened). |
| **Mosaic threat landscape** | A security environment where multiple types of threats coexist: classical cyberattacks, quantum computing threats, supply-chain attacks, and insider threats, all requiring different defensive strategies. |
| **Dual-use technology** | Technology that has both civilian and military applications. Quantum computing and quantum cryptography are dual-use: they protect communications but can also be used to break them. |
| **Quantum supremacy (quantum advantage)** | The milestone where a quantum computer performs a specific task faster than any classical computer. Google claimed this in 2019 with its Sycamore processor (though the task had no practical application). |
| **Fault-tolerant quantum computing** | A quantum computer that uses quantum error correction to operate reliably despite physical qubit errors. Required for running Shor's algorithm at cryptographically relevant scales. Current systems are "noisy" (NISQ era). |
| **Topological qubit** | A qubit encoded in the global properties of a topological system (e.g. Majorana fermions), which is inherently resistant to local noise. Microsoft's primary quantum computing approach. No topological qubit has been conclusively demonstrated at scale. |
| **Hybrid quantum-classical network** | A network that combines QKD-secured quantum channels with classical encrypted channels, using the strengths of both: quantum physics for key distribution and classical algorithms for high-speed data encryption. |

---

## 1. Emerging Trends in Quantum Cryptography

Quantum cryptography is advancing on multiple fronts. This section surveys the technologies that will shape the next decade.

### Satellite QKD Constellations

China's Micius satellite (2017) proved that satellite-to-ground QKD works over intercontinental distances. The next step is deploying **constellations** -- fleets of QKD-capable satellites providing continuous, global coverage.

Currently, a single low-Earth-orbit (LEO) satellite can only perform QKD during the few minutes it passes over a ground station, typically at night (daylight introduces background photon noise). A constellation of dozens or hundreds of satellites would ensure that at least one satellite is always in view of each ground station, enabling 24/7 key distribution.

Several countries and organisations are pursuing satellite QKD constellations:

- **China** has announced plans for a constellation extending the Micius capability to continuous global coverage.
- **The European Union**, through the EuroQCI initiative, plans to include satellite QKD segments connecting EU member states, complementing terrestrial fibre links.
- **Singapore** has launched the SpeQtral programme for small-satellite QKD.
- **The UK** funded the ROKS (Responsive Operations for Key Services) project to explore nanosatellite QKD.

The engineering challenges include: daytime QKD (requires narrow spectral filtering to reject sunlight), higher-orbit satellites (geostationary orbit at 36,000 km introduces much greater loss than LEO at 500 km), and inter-satellite quantum links (needed for a space-based quantum network without ground relays).

### The Quantum Internet Vision

The ultimate goal is a **quantum internet** -- a global network where quantum devices (computers, sensors, memories) are connected by quantum channels that distribute entanglement on demand [1].

Stephanie Wehner, David Elkouss, and Ronald Hanson proposed a staged development model with six levels:

| Stage | Capability | Analogy |
|-------|-----------|---------|
| 0 | Trusted-node QKD | Today's QKD networks |
| 1 | Prepare-and-measure QKD | BB84 without trusted nodes (short range) |
| 2 | Entanglement distribution | Share entangled pairs between distant nodes |
| 3 | Quantum memory network | Store and retrieve quantum states on demand |
| 4 | Few-qubit fault-tolerant network | Run small distributed quantum computations |
| 5 | Quantum computing network | Full distributed quantum computing |

We are currently at Stage 0-1. The major bottleneck for reaching Stage 2 and beyond is the development of practical **quantum repeaters**, which require:

- **Quantum memories** with storage times of milliseconds to seconds (current state-of-the-art: microseconds to low milliseconds in atomic ensembles and nitrogen-vacancy centres).
- **High-fidelity entanglement swapping** with low error rates.
- **Efficient quantum-classical interfaces** to convert between photonic qubits (for transmission) and matter qubits (for storage and processing).

### Device-Independent QKD (DI-QKD)

Standard QKD protocols (BB84, BBM92) assume that Alice's and Bob's devices behave as specified. If a manufacturer has installed a backdoor or if a device has a subtle flaw, security could be compromised without Alice or Bob knowing.

**Device-independent QKD** removes this assumption entirely. The security proof relies only on the observed measurement statistics -- specifically, the violation of a Bell inequality. If the correlations between Alice's and Bob's outcomes violate the CHSH bound (S > 2), then:

1. The outcomes must be genuinely random (not predetermined by a hidden variable).
2. No eavesdropper can have full information about the key.

This holds regardless of what is inside the black boxes producing the outcomes. The devices could be manufactured by the adversary, and the protocol would still be secure.

The catch: DI-QKD requires a **loophole-free Bell test**, meaning that the measurement choices must be truly random and space-like separated (Alice's measurement must be completed before information about Bob's choice could reach her, and vice versa). This is technically very demanding and has only been achieved in a few laboratory experiments. Practical DI-QKD systems are still years away from deployment.

### MDI-QKD and Twin-Field QKD

Between standard QKD and full DI-QKD lie two intermediate protocols that address specific practical vulnerabilities:

**Measurement-Device-Independent QKD (MDI-QKD)** removes all attacks on the detectors (historically the most vulnerable component) by placing the measurement apparatus at an untrusted central node. Alice and Bob both send photons to this node, which performs a Bell-state measurement. The node learns nothing about the key bits. MDI-QKD has been demonstrated in metropolitan field trials at distances up to ~400 km.

**Twin-Field QKD (TF-QKD)** goes further in extending range. Alice and Bob each send weak coherent pulses to a central node, which observes single-photon interference. The key insight is that the key rate scales as √η (where η is the channel transmittance) rather than η for standard protocols. This effectively doubles the achievable distance in terms of fibre loss:

| Protocol | Key rate scaling | Approximate max distance (fibre) |
|----------|-----------------|----------------------------------|
| Standard BB84 | ∝ η | ~200 km |
| MDI-QKD | ∝ η | ~400 km (with better detectors) |
| Twin-Field QKD | ∝ √η | ~600 km (lab record: 830 km) |

TF-QKD is the current record holder for the longest fibre-based QKD distance.

### QRNG as Commodity Hardware

Quantum Random Number Generators are transitioning from niche laboratory instruments to commodity products:

- **ID Quantique Quantis** series: PCIe cards and USB modules generating true random numbers at rates up to 250 Mbit/s.
- **Chip-scale QRNGs**: Companies like IDQ, Toshiba, and SK Telecom are developing chip-sized QRNGs that can be embedded in smartphones, IoT devices, and secure microcontrollers.
- **Cloud QRNG services**: Some providers offer QRNG-as-a-service via APIs, allowing applications to request quantum-random bytes remotely.

As QRNGs become cheaper and smaller, they will replace pseudo-random number generators in high-security applications, eliminating an entire class of vulnerabilities related to weak randomness.

---

## 2. Post-Quantum Cryptography Standardisation

### The NIST PQC Project Timeline

The most consequential standardisation effort in modern cryptography is NIST's Post-Quantum Cryptography project [2].

| Year | Milestone |
|------|-----------|
| 2016 | NIST issues call for PQC algorithm submissions. 82 candidates submitted. |
| 2017-2019 | **Round 1:** 69 complete submissions evaluated; 26 advance to Round 2. |
| 2019-2020 | **Round 2:** Deeper analysis; 15 candidates advance (7 finalists + 8 alternates). |
| 2020-2022 | **Round 3:** Intensive cryptanalysis. NIST selects 4 algorithms for standardisation. |
| 2022 | **Selections announced:** ML-KEM (Kyber) for key encapsulation; ML-DSA (Dilithium), Falcon, and SLH-DSA (SPHINCS+) for digital signatures. SIKE (isogeny-based) is broken and eliminated. |
| 2022-2024 | **Round 4:** Additional KEM candidates (HQC, BIKE, Classic McEliece) and additional signature candidates continue evaluation. |
| Aug 2024 | **FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA) published** as final standards. |
| 2024+ | Falcon standardisation expected. Round 4 KEM selection expected (HQC leading). Additional signature schemes under evaluation. |

### The Three Finalised Standards

**FIPS 203 -- ML-KEM (Module-Lattice-Based Key Encapsulation Mechanism)**

Formerly known as Kyber. A lattice-based KEM built on the Module Learning With Errors (Module-LWE) problem. Available in three security levels:

| Parameter set | Security level | Public key | Ciphertext | Shared secret |
|--------------|---------------|------------|------------|---------------|
| ML-KEM-512 | NIST Level 1 (128-bit) | 800 bytes | 768 bytes | 32 bytes |
| ML-KEM-768 | NIST Level 3 (192-bit) | 1,184 bytes | 1,088 bytes | 32 bytes |
| ML-KEM-1024 | NIST Level 5 (256-bit) | 1,568 bytes | 1,568 bytes | 32 bytes |

ML-KEM is the recommended replacement for RSA key exchange, Diffie-Hellman, and ECDH.

**FIPS 204 -- ML-DSA (Module-Lattice-Based Digital Signature Algorithm)**

Formerly known as Dilithium. A lattice-based signature scheme, also built on Module-LWE.

| Parameter set | Security level | Public key | Signature |
|--------------|---------------|------------|-----------|
| ML-DSA-44 | NIST Level 2 | 1,312 bytes | 2,420 bytes |
| ML-DSA-65 | NIST Level 3 | 1,952 bytes | 3,309 bytes |
| ML-DSA-87 | NIST Level 5 | 2,592 bytes | 4,627 bytes |

ML-DSA is the recommended replacement for RSA signatures, ECDSA, and Ed25519.

**FIPS 205 -- SLH-DSA (Stateless Hash-Based Digital Signature Algorithm)**

Formerly known as SPHINCS+. A hash-based signature scheme whose security relies solely on the security of the underlying hash function -- the most conservative security assumption possible.

| Parameter set | Security level | Public key | Signature |
|--------------|---------------|------------|-----------|
| SLH-DSA-128s | NIST Level 1 | 32 bytes | 7,856 bytes |
| SLH-DSA-192s | NIST Level 3 | 48 bytes | 16,224 bytes |
| SLH-DSA-256s | NIST Level 5 | 64 bytes | 29,792 bytes |

SLH-DSA has the smallest public keys but the largest signatures. It is intended as a conservative backup in case lattice-based schemes are broken.

### Round 4 and Beyond

**HQC (Hamming Quasi-Cyclic)** is the leading Round 4 KEM candidate, offering a code-based alternative to lattice-based ML-KEM. NIST has indicated it will likely standardise HQC to provide algorithm diversity.

**Classic McEliece** is the oldest unbroken public-key encryption scheme (proposed in 1978). Its keys are very large (~1 MB public key), limiting its applicability, but its 46-year track record against cryptanalysis is unmatched.

**Additional signature candidates** are being evaluated in a separate process to provide alternatives to ML-DSA and SLH-DSA. Candidates include CROSS, LESS, and MAYO (multivariate), among others.

### International Standardisation Efforts

NIST is not the only body working on PQC standards:

- **ETSI** (European Telecommunications Standards Institute): The ISG QSC (Quantum-Safe Cryptography) group publishes technical reports and guidance on PQC migration.
- **ISO/IEC JTC 1/SC 27**: Working on international standards for quantum-safe cryptography, including ISO/IEC 18033 (encryption) and ISO/IEC 14888 (signatures) updates.
- **China**: The Chinese Academy of Sciences and national standards bodies are developing their own PQC standards, in some cases selecting different algorithms than NIST.
- **South Korea**: KISA (Korea Internet & Security Agency) has published quantum-safe migration guidelines aligned with but not identical to NIST selections.

---

## 3. Quantum-Safe Standards and Certifications

### ETSI Quantum-Safe Cryptography (QSC) Group

ETSI's Industry Specification Group on Quantum-Safe Cryptography provides practical guidance for industry adoption:

- **ETSI TR 103 619**: Migration strategies for quantum-safe schemes. Provides a framework for organisations to plan their transition.
- **ETSI TS 103 744**: Quantum-safe hybrid key exchange for TLS 1.3.
- **ETSI GR QKD 014**: Security requirements for QKD implementations.

ETSI does not mandate specific algorithms but provides interoperability standards and implementation guidance that complement NIST's algorithm selections.

### ISO/IEC Standards Track

The international standards landscape for quantum-safe cryptography is evolving:

- **ISO/IEC 23837**: A two-part standard specifically for QKD security requirements and evaluation methods.
- **ISO/IEC 18033-2**: Being updated to include PQC encryption algorithms.
- **ISO/IEC 14888-3**: Being updated to include PQC signature algorithms.

These international standards ensure that quantum-safe products can be evaluated and certified consistently across national boundaries.

### NSA CNSA 2.0 Mandate

The NSA's CNSA 2.0 (September 2022) is the most consequential government mandate for quantum-safe migration. It specifies:

- **Which algorithms to use**: ML-KEM for key establishment, ML-DSA for digital signatures, SLH-DSA as a hash-based signature backup, AES-256 for symmetric encryption, SHA-384 for hashing.
- **Hard deadlines**: Software and firmware signing must use quantum-safe algorithms by 2025; web browsers, cloud services, and VPNs by 2026; all national security systems by 2033.
- **Hybrid is a transition step, not a final state**: CNSA 2.0 views hybrid (classical + PQC) as acceptable during transition but expects full PQC-only deployments as the end state.

CNSA 2.0 applies directly to U.S. Department of Defense and intelligence community systems, but its influence extends globally: defence contractors, allied nations, and critical infrastructure operators worldwide are aligning their plans with CNSA 2.0 timelines.

### Common Criteria Quantum-Safe Profiles

The Common Criteria (ISO/IEC 15408) is the international standard for IT security product evaluation. **Protection Profiles** define security requirements for specific product categories (e.g. firewalls, HSMs, smart cards).

Quantum-safe Protection Profiles are being developed for:

- **Hardware Security Modules (HSMs)** that implement PQC algorithms.
- **VPN gateways** using quantum-safe key exchange.
- **QKD systems** themselves (independent of the algorithms they support).

Products certified against these profiles provide assurance that their PQC implementations are correct, secure, and free of common implementation flaws (side-channel leaks, incorrect parameter choices, etc.).

---

## 4. Adapting to Evolving Quantum Threats

### Crypto Agility as a Design Principle

The history of cryptography is a history of algorithms being broken. DES was broken by brute force. MD5 was broken by collision attacks. SHA-1 was deprecated. Rainbow was broken in 2022 during the NIST PQC process. SIKE was broken the same year.

**Crypto agility** means designing systems so that when the next break happens, the affected algorithm can be replaced without redesigning the entire system. This requires:

1. **Abstract cryptographic interfaces.** Applications should call generic functions like `encrypt(algorithm, key, plaintext)` rather than hardcoding specific algorithms. The algorithm identifier is a configuration parameter.

2. **Algorithm negotiation in protocols.** TLS, SSH, and IPsec already support negotiating cipher suites. Ensure that quantum-safe suites are added to the negotiation list.

3. **Flexible key and certificate formats.** X.509 certificates, JWTs, and key stores must support the larger keys and signatures of PQC algorithms. In some cases, dual-certificate schemes (one classical, one PQC) may be needed during the transition.

4. **Automated testing.** Regularly verify that swapping algorithms in a staging environment does not break functionality. Automated test suites should exercise each supported algorithm.

5. **Monitoring and update mechanisms.** Subscribe to advisories from NIST, ETSI, and CERT organisations. When a vulnerability is disclosed, have a tested process for rotating algorithms quickly.

### Preparing for Unexpected Breaks

The Rainbow and SIKE breaks are instructive case studies:

**Rainbow** was a multivariate-polynomial digital signature scheme that had been studied for over a decade. In February 2022, Ward Beullens published a devastating attack that broke all Rainbow parameter sets on a standard laptop in a weekend. Rainbow was immediately eliminated from the NIST PQC process.

**SIKE** (Supersingular Isogeny Key Encapsulation) was an isogeny-based KEM that advanced to NIST Round 4. In July 2022, Castryck and Decru published an attack that broke SIKE on a single laptop core in under an hour. The entire isogeny-based cryptography family was thrown into doubt.

**Lessons learned:**

1. **Diversify.** Do not rely on a single algorithm family. NIST standardised both lattice-based (ML-KEM, ML-DSA) and hash-based (SLH-DSA) schemes precisely for this reason.
2. **Use hybrid schemes during transition.** A hybrid scheme that combines classical ECDH with ML-KEM is secure as long as either one is unbroken.
3. **Keep a conservative backup.** SLH-DSA (hash-based) depends only on the security of hash functions -- the most studied and trusted primitive in cryptography. Even if lattice problems are broken, SLH-DSA is expected to survive.
4. **Design for replacement.** Assume that any algorithm may eventually be broken, and build systems that can swap algorithms within days or weeks, not months or years.

---

## 5. Ethical Considerations in Quantum Security

Quantum cryptography and quantum computing raise ethical questions that technologists must consider alongside technical ones.

### Surveillance vs Privacy

Strong cryptography protects dissidents, journalists, and ordinary citizens from mass surveillance. At the same time, it can shield criminals and terrorists from lawful investigation. Quantum cryptography amplifies this tension:

- **QKD provides information-theoretic security** -- if implemented correctly, no amount of computing power (classical or quantum) can break it. This is the strongest possible privacy guarantee.
- **Governments have historically sought "exceptional access"** (backdoors) to encrypted communications. QKD makes backdoors fundamentally impossible at the key-distribution layer, which some governments view as a threat to national security.
- **The "going dark" debate** -- whether law enforcement is losing the ability to conduct surveillance due to encryption -- will intensify as quantum-safe cryptography becomes widespread.

There is no easy resolution. The technical community generally holds that backdoors weaken security for everyone, including the intended beneficiaries. But the policy debate will continue as quantum technologies mature.

### The Quantum Arms Race

Quantum computing and quantum cryptography represent a new dimension of geopolitical competition:

- **China** has invested heavily in both quantum computing and quantum communication infrastructure (Micius satellite, Beijing-Shanghai backbone, national quantum computing programmes).
- **The United States** has responded with the National Quantum Initiative (2018), CHIPS and Science Act (2022), and NSA CNSA 2.0.
- **The European Union** funds the Quantum Technologies Flagship (€1B+ over 10 years) and EuroQCI.
- **Russia, Japan, South Korea, Australia, India, and others** all have national quantum strategies.

The risk is a quantum divide: nations with quantum capabilities could gain an intelligence advantage over those without, potentially destabilising international relations.

### Equitable Access

If quantum-safe cryptography is expensive or requires specialised infrastructure, smaller organisations, developing nations, and individual users may be left unprotected. This raises equity concerns:

- **Open standards** (NIST FIPS 203/204/205) help ensure that quantum-safe algorithms are freely available to everyone.
- **Open-source implementations** (liboqs, PQClean) reduce barriers to adoption.
- **Cloud-based quantum security services** (QRNG-as-a-service, hybrid TLS) allow organisations without in-house expertise to benefit.

The cryptographic community has a responsibility to ensure that quantum-safe protections are accessible, not just to well-funded enterprises and military agencies.

### Dual-Use Concerns

Quantum technologies are inherently dual-use:

- **Quantum computers** can break encryption (offensive) or simulate molecules for drug discovery (beneficial).
- **QKD** can protect legitimate communications (defensive) or shield illicit activities from lawful interception.
- **Quantum sensors** can detect submarines (military) or map underground geological structures (civilian).

Export controls and international agreements attempt to manage dual-use risks, but the rapid pace of quantum development makes regulation difficult. The Wassenaar Arrangement, which governs export of dual-use technologies among 42 nations, includes quantum cryptography and quantum computing, but enforcement varies.

### Responsible Disclosure

When researchers discover vulnerabilities in cryptographic algorithms (as happened with Rainbow and SIKE), the responsible-disclosure question becomes critical:

- **Immediate publication** allows the entire community to stop using the broken algorithm, but may give adversaries a head start in exploiting deployed systems.
- **Coordinated disclosure** (notifying the algorithm designers and standards bodies before publication) gives time for mitigation, but delays public awareness.
- **The NIST PQC process** handled the Rainbow and SIKE breaks well: researchers published openly, and the breaks were incorporated into the evaluation immediately. This transparency served the community.

---

## 6. Staying Ahead: Research and Development

### Topological Qubits and Microsoft's Approach

Most quantum computers today use superconducting qubits (Google, IBM, Rigetti) or trapped ions (IonQ, Quantinuum). Microsoft has pursued a fundamentally different approach: **topological qubits**.

A topological qubit encodes quantum information in the global properties of a topological system, typically involving Majorana fermions -- exotic quasiparticles that appear at the boundaries of certain superconducting nanowires. The key advantage is **inherent error resistance**: because the information is stored non-locally (in the topology of the system rather than in a single particle), local noise has minimal effect.

In early 2025, Microsoft announced a 12-qubit topological chip, claiming significant error-rate improvements over competing architectures. If topological qubits deliver on their promise, they could dramatically reduce the number of physical qubits needed for fault-tolerant quantum computing -- potentially bringing Shor's-algorithm-capable quantum computers closer to reality.

### Fault-Tolerant Quantum Computing Timeline

Running Shor's algorithm on a cryptographically relevant key (e.g. RSA-2048) requires approximately:

- **~4,000 logical qubits** and **~10^10 T-gates** (Gidney & Ekerå, 2021).
- Each logical qubit may require **1,000-10,000 physical qubits** for error correction (depending on the physical error rate and the error correction code used).
- This translates to **millions of physical qubits** -- far beyond current hardware.

Current status (as of 2025-2026):

| Platform | Record qubit count | Error correction status |
|----------|-------------------|----------------------|
| IBM (superconducting) | 1,121 qubits (Condor) | Demonstrated small error-corrected circuits |
| Google (superconducting) | 105 qubits (Willow) | Demonstrated below-threshold error correction |
| Quantinuum (trapped ions) | 56 qubits (H2) | Highest gate fidelities; small fault-tolerant demos |
| Microsoft (topological) | 12 qubits (announced) | Early stage; claims inherent error resistance |
| IonQ (trapped ions) | 36 algorithmic qubits | Focus on algorithmic performance |

**Timeline estimates** for a Shor's-algorithm-capable quantum computer vary widely:

- **Optimistic:** 10-15 years (2035-2040)
- **Moderate:** 15-25 years (2040-2050)
- **Conservative:** 25+ years or never for certain architectures

The wide range reflects genuine uncertainty. However, the cryptographic community's consensus is clear: begin migrating now, because the migration itself takes years and the data being protected must remain secure for decades.

### Hybrid Quantum-Classical Networks

The near-term future is not a fully quantum internet but **hybrid networks** that combine quantum and classical channels:

- **QKD links** generate symmetric keys between specific endpoints.
- **Classical networks** carry the encrypted data and the authenticated classical messages needed for QKD post-processing.
- **Post-quantum algorithms** (ML-KEM, ML-DSA) protect classical channels against quantum attack.
- **Trusted nodes** bridge QKD links across distances exceeding the point-to-point limit.

This architecture is deployable today and provides defence-in-depth: even if one layer (QKD or PQC) has an unexpected vulnerability, the other layer provides protection.

### Post-Quantum TLS at Scale

The largest-scale deployment of PQC is happening in TLS, the protocol that secures virtually all web traffic:

- **Google Chrome** has experimentally deployed hybrid X25519 + ML-KEM key exchange since 2024.
- **Cloudflare** enables PQC key exchange for all its customers.
- **AWS** has integrated PQC into its s2n-tls library and AWS Key Management Service.

Key engineering challenges for PQC TLS at scale:

1. **Larger handshake messages.** ML-KEM adds ~1 KB to the TLS handshake; ML-DSA certificates add several KB. On low-bandwidth or high-latency connections (satellite, IoT), this matters.
2. **Certificate chain size.** A chain of ML-DSA certificates is significantly larger than ECDSA certificates, impacting TLS handshake latency.
3. **Backward compatibility.** Servers must continue supporting classical cipher suites for clients that do not yet support PQC, while preferring PQC suites for clients that do.
4. **Performance.** ML-KEM is actually faster than X25519 for key generation and encapsulation. ML-DSA signing and verification are slightly slower than Ed25519 but still practical.

### Open Research Questions

The quantum cryptography and PQC fields remain active areas of research. Key open questions include:

1. **New PQC families.** Can we find fundamentally new mathematical problems that are hard for both classical and quantum computers? The more diverse our algorithmic portfolio, the more resilient we are against breakthroughs.

2. **Better QKD protocols.** Can twin-field QKD be made practical at longer distances? Can device-independent QKD be made efficient enough for deployment?

3. **Quantum-safe blockchain.** Blockchains rely heavily on digital signatures (ECDSA) and hash functions. Migrating to PQC signatures is straightforward in principle but complex in practice (larger signatures increase block size and transaction costs).

4. **Post-quantum zero-knowledge proofs.** Many privacy-preserving protocols (cryptocurrency mixers, anonymous credentials, verifiable computation) depend on zero-knowledge proofs built on assumptions broken by quantum computers. Building efficient quantum-safe replacements is an active research area.

5. **Formal verification of PQC implementations.** Can we mathematically prove that a specific software implementation of ML-KEM or ML-DSA is correct and free of side-channel vulnerabilities? Tools like Jasmin, EasyCrypt, and Coq are being applied to this problem.

---

## References

[1] S. Wehner, D. Elkouss, and R. Hanson, "Quantum internet: A vision for the road ahead," *Science*, vol. 362, no. 6412, eaam9288, 2018.

[2] NIST, "Post-Quantum Cryptography Standardization," 2024. Available: https://csrc.nist.gov/projects/post-quantum-cryptography

[3] NSA, "Cybersecurity Advisory: Commercial National Security Algorithm Suite 2.0," September 2022. Available: https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF

[4] ETSI, "Quantum-Safe Cryptography (QSC); Quantum-Safe threat assessment," ETSI GR QSC 006, 2021.

[5] ETSI, "Quantum Key Distribution (QKD); Protocol and data format of REST-based key delivery API," ETSI GS QKD 014, 2019.

[6] Quantum Internet Alliance, "Quantum Internet: A vision for the future." Available: https://quantum-internet.team

[7] W. Beullens, "Breaking Rainbow Takes a Weekend on a Laptop," *Crypto 2022*, Lecture Notes in Computer Science, vol. 13508, pp. 464-479, 2022.

---

## Self-Check Questions

1. **Explain the difference between MDI-QKD and DI-QKD.** What threat does each one address, and why is DI-QKD harder to implement in practice?

2. **The NIST PQC project resulted in three finalised standards in August 2024. Name them (FIPS number and algorithm name) and explain why NIST standardised both lattice-based and hash-based signature schemes rather than just one.**

3. **What is crypto agility, and why is it important even after an organisation has migrated to quantum-safe algorithms?** Give a historical example of an algorithm break that required rapid algorithm substitution.

4. **Describe two ethical concerns raised by the development of quantum cryptography. For each, explain the perspectives of at least two stakeholders (e.g. government, citizens, corporations).**

5. **A CTO asks you: "Should we wait for quantum repeaters before deploying a QKD network, or use trusted nodes now?" Provide a reasoned recommendation, citing the current state of quantum repeater technology and the urgency of quantum threats.**
