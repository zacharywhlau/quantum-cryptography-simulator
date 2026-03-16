# Quantum Cryptography -- Learning Roadmap

This roadmap guides you from zero prior knowledge through building a working quantum simulator and comparing classical, quantum (BB84), and post-quantum cryptographic methods.

## How to Use This Roadmap

Work through the phases in order. Each phase has a tutorial note in this `docs/` folder with detailed explanations, worked examples, and references. Phases 9-11 also produce code in the repository.

---

## Phase Summary

| Phase | Title | Tutorial Note | Est. Hours | Produces Code? |
|-------|-------|---------------|------------|----------------|
| 0 | Prerequisites | [phase_00_prerequisites.md](phase_00_prerequisites.md) | 5-10 | No |
| 1 | Orientation | [phase_01_orientation.md](phase_01_orientation.md) | 10-15 | No |
| 2 | Classical Crypto Basics | [phase_02_classical_crypto.md](phase_02_classical_crypto.md) | 8-12 | No |
| 3 | Quantum Computing Basics | [phase_03_quantum_basics.md](phase_03_quantum_basics.md) | 15-20 | No |
| 4 | Quantum Threats (Shor, Grover) | [phase_04_quantum_threats.md](phase_04_quantum_threats.md) | 8-12 | No |
| 5 | BB84 QKD Protocol | [phase_05_bb84_qkd.md](phase_05_bb84_qkd.md) | 12-15 | No |
| 6 | PQC Theory | [phase_06_pqc_theory.md](phase_06_pqc_theory.md) | 20-25 | No |
| 7 | NIST Standards | [phase_07_nist_standards.md](phase_07_nist_standards.md) | 10-15 | No |
| 8 | Python Stack Setup | [phase_08_python_stack.md](phase_08_python_stack.md) | 5-8 | No (setup only) |
| 9 | Building the Simulator | [phase_09_building_simulator.md](phase_09_building_simulator.md) | 15-20 | `simulator/` |
| 10 | Implementing Crypto Methods | [phase_10_implementing_crypto.md](phase_10_implementing_crypto.md) | 25-35 | `crypto/`, `post_quantum/` |
| 11 | Comparison and Capstone | [phase_11_comparison_capstone.md](phase_11_comparison_capstone.md) | 20-30 | `experiments/` |

**Total estimated time: 150-220 hours** (self-paced).

---

## Phase Dependencies

```
Phase 0 (Prerequisites)
   |
   v
Phase 1 (Orientation) ------> Phase 7 (NIST Standards)
   |                                  |
   v                                  v
Phase 2 (Classical Crypto)     Phase 8 (Python Stack Setup)
   |                                  |
   v                                  v
Phase 3 (Quantum Basics)      Phase 9 (Building Simulator)
   |                                  |
   v                                  v
Phase 4 (Quantum Threats)     Phase 10 (Implementing Crypto)
   |                                  |
   v                                  v
Phase 5 (BB84 QKD)            Phase 11 (Comparison Capstone)
   |
   v
Phase 6 (PQC Theory)
```

Phases 0-7 are primarily theory/reading. Phases 8-11 are hands-on coding.

---

## Master Reference List

### Standards and Government Publications

- **[NIST-PQC]** NIST Post-Quantum Cryptography Project. https://csrc.nist.gov/projects/post-quantum-cryptography
- **[NIST-Release]** NIST Releases First 3 Finalized Post-Quantum Encryption Standards (Aug 2024). https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards
- **[FIPS197]** AES Standard. https://csrc.nist.gov/pubs/fips/197/final
- **[FIPS203]** ML-KEM (Module-Lattice-Based Key-Encapsulation Mechanism) Standard. https://csrc.nist.gov/pubs/fips/203/final
- **[FIPS204]** ML-DSA (Module-Lattice-Based Digital Signature Algorithm) Standard. https://csrc.nist.gov/pubs/fips/204/final
- **[FIPS205]** SLH-DSA (Stateless Hash-Based Digital Signature Algorithm) Standard. https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.205.pdf
- **[NIST-PQC-FAQ]** NIST PQC FAQ. https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/faqs
- **[NIST-BB84]** NIST BB84 Software. https://www.nist.gov/itl/nist-develops-bb84-software
- **[RFC5869]** HMAC-based Extract-and-Expand Key Derivation Function (HKDF). https://datatracker.ietf.org/doc/html/rfc5869
- **[RFC8017]** PKCS #1: RSA Cryptography Specifications. https://datatracker.ietf.org/doc/html/rfc8017
- **[RFC8032]** Edwards-Curve Digital Signature Algorithm (EdDSA). https://datatracker.ietf.org/doc/html/rfc8032

### Quantum Computing and QKD

- **[BB84]** C. H. Bennett and G. Brassard, "Quantum Cryptography: Public Key Distribution and Coin Tossing," 1984.
- **[Bennett88]** C. H. Bennett, G. Brassard, and J.-M. Robert, "Privacy Amplification by Public Discussion," 1988.
- **[Shor95]** P. Shor, "Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer," 1995. https://arxiv.org/abs/quant-ph/9508027
- **[Grover96]** L. K. Grover, "A Fast Quantum Mechanical Algorithm for Database Search," 1996. https://arxiv.org/abs/quant-ph/9605043
- **[NC]** M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information*, Cambridge University Press (textbook).
- **[Diehl-QSim]** S. Diehl, "Classical and Quantum Computing." https://www.stephendiehl.com/posts/classical_quantum/
- **[QCUK-Gates]** Quantum Computing UK, "Introduction to Quantum Logic Gates and Matrices." https://quantumcomputinguk.org/tutorials/introduction-to-quantum-logic-gates-and-matrices

### Qiskit and Simulators

- **[Qiskit-Install]** Qiskit Installation Guide. https://docs.quantum.ibm.com/guides/install-qiskit
- **[Qiskit-Aer]** Qiskit Aer Getting Started. https://qiskit.github.io/qiskit-aer/getting_started.html
- **[Qiskit-Aer-Methods]** Qiskit Aer Simulator Methods. https://qiskit.github.io/qiskit-aer/stubs/qiskit_aer.AerSimulator.html
- **[Qiskit-BB84]** Qiskit Community Tutorials. https://github.com/qiskit-community/qiskit-community-tutorials
- **[Stim]** C. Gidney, "Stim: a fast stabilizer circuit simulator," 2021. https://arxiv.org/abs/2103.02202
- **[QuTiP]** Quantum Toolbox in Python. https://qutip.org/
- **[MS-ResourceEst]** Microsoft Azure Quantum Resource Estimator. https://learn.microsoft.com/en-us/azure/quantum/overview-resources-estimator

### Libraries

- **[Cryptography-X25519]** Python `cryptography` library -- X25519. https://cryptography.io/en/latest/hazmat/primitives/asymmetric/x25519/
- **[OQS-Python]** Open Quantum Safe -- liboqs-python. https://github.com/open-quantum-safe/liboqs-python
- **[OQS-ML-KEM]** Open Quantum Safe -- ML-KEM. https://openquantumsafe.org/liboqs/algorithms/kem/ml-kem
- **[NumPy]** NumPy Quickstart Tutorial. https://numpy.org/doc/stable/user/quickstart.html

### PQC Theory

- **[Bernstein-Book]** D. J. Bernstein et al., *Post-Quantum Cryptography*, Springer.
- **[CRYSTALS]** CRYSTALS (Cryptographic Suite for Algebraic Lattices). https://pq-crystals.org/

### Other

- **[Wiki-PQC]** Wikipedia -- Post-Quantum Cryptography. https://en.wikipedia.org/wiki/Post-quantum_cryptography
- **[Wiki-BB84]** Wikipedia -- BB84. https://en.wikipedia.org/wiki/BB84
- **[GirlsInQ]** Girls in Quantum -- Classical vs Quantum Cryptography. https://girlsinquantum.com/classical-vs-quantum-cryptography/
- **[KA-LA]** Khan Academy -- Linear Algebra. https://www.khanacademy.org/math/linear-algebra
- **[KA-C]** Khan Academy -- Imaginary and Complex Numbers. https://www.khanacademy.org/math/algebra2/x2ec2f6f830c9fb89:complex
- **[ePrint-BB84]** ePrint 2020/1074. https://eprint.iacr.org/2020/1074
- **[BB84-Sim-GitHub]** BB84 Simulator. https://github.com/Kairos-T/BB84-Simulator
