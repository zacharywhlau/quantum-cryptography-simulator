# Quantum Cryptography Simulator

A self-contained educational project for comparing **classical**, **quantum (BB84 QKD)**, and **post-quantum (PQC)** cryptographic methods through hands-on simulation and experimentation.

## Project Structure

```
docs/                   Tutorial notes (Phases 0-11) + learning roadmap
simulator/              Custom state-vector quantum simulator
  state.py              QuantumState class (2^n amplitudes)
  gates.py              X, Z, H, CNOT gates (in-place)
  measure.py            Full and single-qubit measurement
crypto/
  classical/            RSA, X25519+HKDF, AES-GCM
  quantum/              BB84 QKD protocol
post_quantum/           ML-KEM (Kyber), ML-DSA (Dilithium) via liboqs
experiments/            Comparison scripts and benchmarks
tests/                  pytest test suite
```

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate    # macOS/Linux
pip install -r requirements.txt
pytest tests/ -v
```

## Learning Roadmap

See [`docs/LEARNING_ROADMAP.md`](docs/LEARNING_ROADMAP.md) for the full phased learning path, from prerequisites through the capstone comparison experiments.

## Dependencies

- **numpy** -- linear algebra and state-vector manipulation
- **cryptography** -- classical crypto primitives (AES-GCM, X25519, RSA)
- **pytest** -- testing framework
- **matplotlib** -- visualisation
- **liboqs-python** (optional) -- post-quantum algorithms (ML-KEM, ML-DSA)

## Running Experiments

```bash
python experiments/run_bb84_comparison.py    # BB84 with/without eavesdropper
python experiments/run_key_sources.py        # Compare key sources: X25519, BB84, ML-KEM
```

## Licence

Educational project -- use freely for learning.
