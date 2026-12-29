# Changelog

## [2026-03-16] (update 3)

### Added
- New course: "Quantum Cryptography and Post-Quantum Cryptology Training" based on Tonex curriculum (`courses/tonex_quantum_cryptography_and_pqc/`).
- Course README with overview, learning objectives, audience, and module table.
- Module 1: Introduction to Quantum Cryptography (quantum mechanics, superposition, entanglement, qubits, communication, challenges).
- Module 2: Quantum Key Distribution (BB84, BBM92, E91, Decoy-State QKD, CV-QKD, practical implementation).
- Module 3: Post-Quantum Cryptology (lattice, code, hash, multivariate polynomial cryptography, NIST standards).
- Module 4: Quantum Computing and Cryptographic Implications (Shor's, Grover's, symmetric/public-key impact, strategies).
- Module 5: Practical Applications (case studies, QKD networks, enterprise migration, cloud security, hands-on exercises).
- Module 6: Future Trends and Challenges (emerging tech, PQC standardisation, ethics, R&D frontiers).

## [2026-03-16] (update 2)

### Added
- Interactive Jupyter demo notebook (`demo.ipynb`) with 5 sections: quantum simulator, classical crypto, BB84 QKD with QBER plot, post-quantum crypto, and key source comparison.
- `.gitignore` for Python, venv, IDE, macOS, and Jupyter artefacts.
- `.cursor/rules/changelog.mdc` Cursor rule for maintaining this changelog.
- Optional `liboqs-python` dependency documented in `requirements.txt`.

## [2026-03-16]

### Added
- Project scaffolding: directory structure, `__init__.py` files, `requirements.txt`, `README.md`.
- Quantum state-vector simulator (`simulator/`): `QuantumState` class, in-place gates (H, X, Z, CNOT), full and single-qubit measurement.
- Classical cryptography modules (`crypto/classical/`): educational RSA-OAEP, X25519+HKDF key exchange, AES-GCM authenticated encryption.
- BB84 QKD protocol (`crypto/quantum/bb84.py`): qubit preparation, measurement, full session with optional eavesdropper, sifting, QBER calculation.
- Post-quantum cryptography modules (`post_quantum/`): ML-KEM-768 key encapsulation and ML-DSA-65 digital signatures via liboqs, with graceful fallback when liboqs is unavailable.
- Experiment scripts (`experiments/`): BB84 with/without Eve comparison, three key-source (X25519, BB84, ML-KEM) AES-GCM interoperability demo.
- Test suite (`tests/`): 58 tests covering simulator gates, measurement statistics, Bell state correlations, classical crypto round-trips, BB84 QBER validation, and PQC encapsulate/sign round-trips.
- Shared pytest fixtures in `tests/conftest.py` (deterministic RNG, 1-qubit, 2-qubit states).
- 12 tutorial notes (`docs/phase_00` through `phase_11`) covering prerequisites, quantum basics, classical crypto, BB84, PQC theory, NIST standards, Python stack setup, simulator design, crypto implementation, and capstone comparison.
- Learning roadmap (`docs/LEARNING_ROADMAP.md`) with phase summary table, dependency graph, and master reference list.
- Programming notes (`programming_note.md`) with environment setup, library patterns, and common pitfalls.
- `.gitignore` for Python, venv, IDE, macOS, and Jupyter artefacts.
- `.cursor/rules/changelog.mdc` Cursor rule for maintaining this changelog.
- Optional `liboqs-python` dependency documented in `requirements.txt`.
