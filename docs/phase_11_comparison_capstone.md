# Phase 11: Comparison and Capstone

**Estimated time:** 20–30 hours

## Objective

Bring together every cryptographic method from the project — classical (X25519 + AES-GCM), quantum (BB84 QKD), and post-quantum (ML-KEM, ML-DSA) — and compare them head-to-head through reproducible experiments. By the end of this phase you will have quantitative data on performance, key sizes, and security properties, and a clear understanding of when each approach is appropriate.

## Prerequisites

- **Phase 2** — classical key exchange and symmetric encryption concepts.
- **Phase 5** — BB84 protocol, sifting, QBER.
- **Phase 7** — NIST PQC standards and security categories.
- **Phase 9** — working quantum simulator (`simulator/`).
- **Phase 10** — all crypto implementations (`crypto/`, `post_quantum/`).

---

## Key Terms Glossary

| Term | Definition |
|------|-----------|
| **Benchmark** | The process of measuring the performance of a piece of code under controlled conditions — typically how long it takes (latency) and how much work it can do per second (throughput). |
| **Latency** | The time it takes to complete a single operation, measured in seconds or milliseconds. Lower latency means faster response. For example, "ML-KEM key generation takes 0.3 ms" is a latency measurement. |
| **Throughput** | The amount of data processed per unit of time, often expressed in megabytes per second (MB/s) or operations per second (ops/s). AES-GCM, for instance, can encrypt several gigabytes per second on modern hardware. |
| **Wire size** | The total number of bytes that must be sent over the network for a protocol to complete. This includes public keys, ciphertexts, signatures, and any handshake metadata. Smaller wire size means lower bandwidth cost and faster transmission. |
| **Security category** | NIST's classification system for post-quantum algorithms. Categories 1, 2, 3, 4, and 5 correspond roughly to the classical security of AES-128, SHA-256 collision, AES-192, SHA-384 collision, and AES-256, respectively. Higher categories offer stronger security but typically cost more in performance and size [1]. |
| **Bits of security** | A standardised way to express how hard an algorithm is to break. An algorithm with *k* bits of security requires approximately 2^*k* operations to defeat. AES-256 provides 256 bits of classical security but only 128 bits of quantum security (due to Grover's algorithm, which provides a square-root speedup for brute-force search). |
| **QBER threshold** | The maximum Quantum Bit Error Rate that BB84 can tolerate before the protocol must be aborted. For BB84 with one-way error correction, this threshold is approximately 11 %. Errors above this level suggest an eavesdropper is present and the key is unsafe [2]. |
| **Key rate** | The number of usable secret-key bits produced per qubit sent. In an ideal BB84 run with no eavesdropper, roughly 50 % of qubits survive sifting (those where Alice and Bob chose the same basis). In practice, error correction and privacy amplification reduce the rate further. |
| **Integration test** | A test that exercises multiple modules together end-to-end, as opposed to a unit test that checks one function in isolation. For this project, an integration test might derive a key via BB84, encrypt a message with AES-GCM, then decrypt and verify correctness. |

---

## 1. The Four Comparison Tracks

This capstone is organised into four tracks. You do not need to complete them in order — they are largely independent — but together they give a comprehensive picture.

### Track 1: Session-Key Establishment

The central question: *How do two parties agree on a shared secret key?*

We compare three methods:

| Method | Basis of security | Quantum-resistant? |
|--------|-------------------|--------------------|
| X25519 + HKDF | Computational difficulty of elliptic-curve discrete log | No — Shor's algorithm breaks it |
| BB84 sifting | Laws of quantum physics (no-cloning theorem) | Yes — information-theoretically secure (in the physical implementation) |
| ML-KEM-768 | Computational difficulty of Module-LWE lattice problem | Yes — no known quantum algorithm solves Module-LWE efficiently |

All three produce the same output: a 32-byte (256-bit) shared secret suitable for AES-256-GCM.

### Track 2: Digital Signatures

The question: *How does a sender prove a message is authentic?*

| Method | Quantum-resistant? | Signature size |
|--------|--------------------|----------------|
| RSA-2048 (educational) | No | ~256 bytes |
| Ed25519 (optional) | No | 64 bytes |
| ML-DSA-65 | Yes | ~3 293 bytes |

ML-DSA signatures are considerably larger than classical ones, which is a practical trade-off of lattice-based cryptography.

### Track 3: Symmetric AEAD

AES-256-GCM is the shared symmetric layer across all key-establishment methods. This track benchmarks encryption/decryption throughput for various message sizes to establish the baseline cost that is common to all three pipelines.

### Track 4: Quantum Protocol / Attack Simulation

This track runs BB84 experiments with varying eavesdropper intensity and (optionally) demonstrates toy versions of Shor's or Grover's algorithms to make the quantum threat concrete.

---

## 2. Metrics

For each experiment, we collect a standard set of metrics. Defining them precisely ensures reproducible, comparable results.

### 2.1 Latency

We measure wall-clock time for each operation using Python's `time.perf_counter()`, which provides the highest available resolution. Each operation is repeated multiple times and we report the median to reduce the effect of system jitter.

```python
import time

def benchmark_latency(fn, n_runs: int = 100) -> float:
    """Return the median latency in seconds over n_runs."""
    times = []
    for _ in range(n_runs):
        t0 = time.perf_counter()
        fn()
        t1 = time.perf_counter()
        times.append(t1 - t0)
    times.sort()
    return times[n_runs // 2]
```

### 2.2 Key / Ciphertext / Signature Sizes

These are measured in bytes by simply calling `len()` on the Python `bytes` objects. The table below summarises expected values:

| Algorithm | Public key | Secret key | Ciphertext / Signature | Shared secret |
|-----------|-----------|------------|------------------------|---------------|
| X25519 | 32 B | 32 B | — (DH exchange) | 32 B |
| ML-KEM-768 | 1 184 B | 2 400 B | 1 088 B | 32 B |
| ML-DSA-65 | 1 952 B | 4 032 B | 3 293 B (signature) | — |
| AES-256-GCM | — | 32 B (key) | plaintext + 16 B tag | — |

### 2.3 Security Category

NIST assigns each PQC algorithm a security category. ML-KEM-768 and ML-DSA-65 are both Category 3, which means an attacker would need computational effort comparable to breaking AES-192 [1]. X25519 offers roughly 128 bits of classical security but 0 bits of post-quantum security (Shor's algorithm breaks it in polynomial time).

### 2.4 QBER and Sifted Key Rate

For BB84 experiments, we track:

- **QBER**: errors in sifted key ÷ sifted key length.
- **Sifted key rate**: sifted key length ÷ total qubits sent. Without Eve, this approaches 0.5 (half the bases match on average).

---

## 3. Experiment 1 — BB84 With and Without Eve

This is the flagship experiment of the quantum track. It demonstrates that eavesdropping introduces detectable errors.

### The experiment

Run BB84 twice with the same number of qubits:
1. **Control run** — `eve_intercept_prob = 0.0` (no eavesdropper).
2. **Attack run** — `eve_intercept_prob = 1.0` (Eve intercepts every qubit).

### Code: `experiments/run_bb84_comparison.py`

```python
"""BB84 comparison: no-Eve vs full-Eve interception."""

import numpy as np
from crypto.quantum.bb84 import bb84_session


def main() -> None:
    n_bits = 4096
    seed = 2024

    print("=" * 60)
    print("BB84 QKD Comparison Experiment")
    print("=" * 60)

    # --- Control: no eavesdropper ---
    rng_safe = np.random.default_rng(seed)
    safe = bb84_session(n_bits=n_bits, eve_intercept_prob=0.0, rng=rng_safe)
    sifted_len_safe = len(safe["sifted_key"])
    print(f"\n[No Eve]")
    print(f"  Qubits sent:         {n_bits}")
    print(f"  Sifted key length:   {sifted_len_safe}")
    print(f"  Sifted key rate:     {sifted_len_safe / n_bits:.4f}")
    print(f"  QBER:                {safe['qber']:.4f}")
    print(f"  Verdict:             {'SAFE' if safe['qber'] < 0.11 else 'ABORT'}")

    # --- Attack: Eve intercepts everything ---
    rng_eve = np.random.default_rng(seed + 1)
    eve = bb84_session(n_bits=n_bits, eve_intercept_prob=1.0, rng=rng_eve)
    sifted_len_eve = len(eve["sifted_key"])
    print(f"\n[Eve intercepts 100%]")
    print(f"  Qubits sent:         {n_bits}")
    print(f"  Sifted key length:   {sifted_len_eve}")
    print(f"  Sifted key rate:     {sifted_len_eve / n_bits:.4f}")
    print(f"  QBER:                {eve['qber']:.4f}")
    print(f"  Verdict:             {'SAFE' if eve['qber'] < 0.11 else 'ABORT'}")

    print("\n" + "=" * 60)
    print("The ~25% QBER under full interception confirms that BB84")
    print("detects eavesdropping through increased error rates.")
    print("=" * 60)


if __name__ == "__main__":
    main()
```

### Expected output

```
============================================================
BB84 QKD Comparison Experiment
============================================================

[No Eve]
  Qubits sent:         4096
  Sifted key length:   ~2048
  Sifted key rate:     ~0.5000
  QBER:                0.0000
  Verdict:             SAFE

[Eve intercepts 100%]
  Qubits sent:         4096
  Sifted key length:   ~2048
  Sifted key rate:     ~0.5000
  QBER:                ~0.2500
  Verdict:             ABORT

============================================================
The ~25% QBER under full interception confirms that BB84
detects eavesdropping through increased error rates.
============================================================
```

### Why ~25 % QBER?

When Eve intercepts a qubit, she picks a random basis (right half the time, wrong half the time). When she picks the wrong basis, her measurement completely randomises the qubit. After sifting (keeping only matching-basis bits), the re-prepared qubit has a 50 % chance of being wrong whenever Eve used the wrong basis. Since Eve uses the wrong basis half the time, the overall error rate on sifted bits is 0.5 × 0.5 = 0.25, i.e. 25 %. This derivation is a concrete example of the no-cloning theorem in action: Eve cannot copy the qubit to measure it without disturbing the original.

---

## 4. Experiment 2 — Key Sources Comparison

This experiment demonstrates that all three key-agreement methods produce keys that work identically with AES-GCM.

### Code: `experiments/run_key_sources.py`

```python
"""Derive keys from X25519, BB84, and ML-KEM; encrypt the same message."""

import os
import hashlib
import numpy as np

from crypto.classical.x25519_hkdf import x25519_handshake
from crypto.classical.aes_gcm import encrypt, decrypt
from crypto.quantum.bb84 import bb84_session


def _bb84_derive_key(n_bits: int = 4096, seed: int = 99) -> bytes:
    """Run BB84, hash the sifted key into 32 bytes."""
    rng = np.random.default_rng(seed)
    result = bb84_session(n_bits=n_bits, eve_intercept_prob=0.0, rng=rng)
    sifted = result["sifted_key"]
    raw = bytes(sifted[:256])  # take first 256 bits (32 bytes)
    return hashlib.sha256(raw).digest()


def main() -> None:
    plaintext = b"The quick brown fox jumps over the lazy dog."
    aad = b"experiment-key-sources-v1"

    print("=" * 60)
    print("Key Sources Comparison Experiment")
    print("=" * 60)

    # --- Source A: X25519 + HKDF ---
    alice_key, bob_key = x25519_handshake()
    assert alice_key == bob_key, "X25519 handshake mismatch"
    key_x25519 = alice_key

    nonce_a, ct_a = encrypt(key_x25519, plaintext, aad)
    pt_a = decrypt(key_x25519, nonce_a, ct_a, aad)
    print(f"\n[X25519+HKDF]")
    print(f"  Key (hex):     {key_x25519.hex()[:16]}...")
    print(f"  CT length:     {len(ct_a)} bytes")
    print(f"  Round-trip OK: {pt_a == plaintext}")

    # --- Source B: BB84 sifted key ---
    key_bb84 = _bb84_derive_key()

    nonce_b, ct_b = encrypt(key_bb84, plaintext, aad)
    pt_b = decrypt(key_bb84, nonce_b, ct_b, aad)
    print(f"\n[BB84 sifted key]")
    print(f"  Key (hex):     {key_bb84.hex()[:16]}...")
    print(f"  CT length:     {len(ct_b)} bytes")
    print(f"  Round-trip OK: {pt_b == plaintext}")

    # --- Source C: ML-KEM-768 ---
    try:
        from post_quantum.ml_kem import kem_keygen, kem_encapsulate, kem_decapsulate

        pub, sec, _ = kem_keygen("ML-KEM-768")
        ct_kem, ss_sender = kem_encapsulate(pub, "ML-KEM-768")
        ss_receiver = kem_decapsulate(ct_kem, sec, "ML-KEM-768")
        assert ss_sender == ss_receiver, "ML-KEM shared secret mismatch"
        key_mlkem = hashlib.sha256(ss_sender).digest()

        nonce_c, ct_c = encrypt(key_mlkem, plaintext, aad)
        pt_c = decrypt(key_mlkem, nonce_c, ct_c, aad)
        print(f"\n[ML-KEM-768]")
        print(f"  Key (hex):     {key_mlkem.hex()[:16]}...")
        print(f"  KEM CT size:   {len(ct_kem)} bytes")
        print(f"  AES CT length: {len(ct_c)} bytes")
        print(f"  Round-trip OK: {pt_c == plaintext}")
    except ImportError:
        print("\n[ML-KEM-768] Skipped (liboqs-python not installed)")

    print("\n" + "=" * 60)
    print("All three key sources produce valid AES-256-GCM session keys.")
    print("The symmetric layer is identical; only key establishment differs.")
    print("=" * 60)


if __name__ == "__main__":
    main()
```

### Expected output

```
============================================================
Key Sources Comparison Experiment
============================================================

[X25519+HKDF]
  Key (hex):     9a3f7c12b8e6d4a1...
  CT length:     60 bytes
  Round-trip OK: True

[BB84 sifted key]
  Key (hex):     4d2e8b1a0f73c596...
  CT length:     60 bytes
  Round-trip OK: True

[ML-KEM-768]
  Key (hex):     b7f3a10c92d58e46...
  KEM CT size:   1088 bytes
  AES CT length: 60 bytes
  Round-trip OK: True

============================================================
All three key sources produce valid AES-256-GCM session keys.
The symmetric layer is identical; only key establishment differs.
============================================================
```

The AES ciphertext length is always the same (plaintext length + 16-byte tag = 44 + 16 = 60 bytes) regardless of which key source was used. This confirms the modularity discussed in Phase 10.

---

## 5. Comparison Summary Table

| Property | X25519 + AES-GCM | BB84 + AES-GCM | ML-KEM-768 + AES-GCM |
|----------|-------------------|-----------------|----------------------|
| Key establishment | ECDH handshake | QKD (physics-based) | KEM encapsulate/decapsulate |
| Wire size (key exchange) | 64 B (two 32 B pubkeys) | *n* qubits + classical sifting | 1 184 B pubkey + 1 088 B CT |
| Session key size | 32 B | 32 B (after hashing sifted bits) | 32 B |
| Quantum-resistant? | No | Yes (physical impl.) | Yes |
| NIST security category | ~128 bits classical | Information-theoretic | Category 3 (~AES-192) |
| Latency (key estab.) | ~0.1 ms | Depends on qubit count | ~0.3 ms |
| AES-GCM throughput | Same for all — hardware-dependent, typically GB/s | Same | Same |
| Practical deployment | Widely deployed (TLS 1.3) | Requires quantum hardware | Standardised (FIPS 203), software-only |

---

## 6. Integration Testing

An integration test verifies that the full pipeline — key establishment through encryption and decryption — works end-to-end. Unlike unit tests (which check one function at a time), integration tests catch issues at module boundaries, such as type mismatches or incorrect key formatting.

Think of it like this: unit tests check that each Lego brick is the right shape. Integration tests check that when you snap them together, the model actually stands up.

A solid integration test for this project:

```python
import hashlib
import numpy as np
from crypto.classical.x25519_hkdf import x25519_handshake
from crypto.classical.aes_gcm import encrypt, decrypt
from crypto.quantum.bb84 import bb84_session


def test_bb84_to_aesgcm_pipeline():
    """End-to-end: BB84 key -> AES-GCM encrypt -> decrypt -> verify."""
    rng = np.random.default_rng(123)
    result = bb84_session(n_bits=2048, eve_intercept_prob=0.0, rng=rng)

    assert result["qber"] == 0.0, "No-Eve run should have zero QBER"
    assert len(result["sifted_key"]) > 256, "Need enough sifted bits"

    raw_key_bits = bytes(result["sifted_key"][:256])
    session_key = hashlib.sha256(raw_key_bits).digest()

    message = b"Integration test message"
    nonce, ct = encrypt(session_key, message)
    recovered = decrypt(session_key, nonce, ct)
    assert recovered == message


def test_x25519_to_aesgcm_pipeline():
    """End-to-end: X25519 key -> AES-GCM encrypt -> decrypt -> verify."""
    alice_key, bob_key = x25519_handshake()
    assert alice_key == bob_key

    message = b"Integration test message"
    nonce, ct = encrypt(alice_key, message)
    recovered = decrypt(alice_key, nonce, ct)
    assert recovered == message
```

---

## 7. Optional Extensions

### 7.1 Toy Shor's Algorithm

A simplified simulation of Shor's factoring algorithm on very small numbers (e.g. factoring 15 = 3 × 5) makes the quantum threat tangible. While our state-vector simulator can handle the few qubits required, a real Shor's attack on RSA-2048 would need thousands of error-corrected logical qubits — a capability that does not yet exist.

### 7.2 Toy Grover's Algorithm

Grover's search algorithm provides a square-root speedup for brute-force search. For AES-256, this reduces the effective security from 256 bits to 128 bits — still secure, but it explains why the cryptographic community recommends AES-256 (not AES-128) for long-term post-quantum security.

### 7.3 Hybrid Key Establishment

In a hybrid scheme, you run *both* a classical key exchange (X25519) and a post-quantum KEM (ML-KEM) in parallel, then combine the two shared secrets (e.g. by hashing them together). The result is secure as long as *either* algorithm remains unbroken. This belt-and-suspenders approach is what Chrome and other browsers are deploying today as a transitional measure [1].

---

## 8. Reporting Your Results

When you run the experiments, record the following for your capstone report:

1. **Hardware**: CPU model, RAM, OS version.
2. **Software**: Python version, library versions (from `pip freeze`).
3. **Raw data**: latency measurements, key sizes, QBER values.
4. **Plots** (using matplotlib):
   - QBER vs `eve_intercept_prob` (sweep from 0.0 to 1.0 in steps of 0.1).
   - Bar chart comparing wire sizes across the three key-establishment methods.
   - Latency comparison bar chart for key generation, encapsulation, and encryption.
5. **Analysis**: one paragraph per track summarising what you observed and why.

These outputs form the deliverable of the capstone and demonstrate that you can not only implement but also critically evaluate cryptographic systems.

---

## Self-Check Questions

1. **QBER derivation**: Walk through the probability calculation that leads to ~25 % QBER under full eavesdropping. At which step does the no-cloning theorem play a role?

2. **Wire size trade-off**: ML-KEM-768 has a combined wire size (public key + ciphertext) of about 2 272 bytes, compared to 64 bytes for X25519. Under what circumstances would this larger wire size be a practical problem? When would it be acceptable?

3. **Security categories**: ML-KEM-768 is Security Category 3 (roughly AES-192 equivalent). If you need Category 5 (AES-256 equivalent), which ML-KEM parameter set would you choose, and how would it affect key and ciphertext sizes?

4. **Integration vs unit testing**: Give an example of a bug that a unit test on `encrypt()` alone would miss, but an integration test covering key-establishment through decryption would catch.

5. **Hybrid motivation**: Explain in two sentences why a hybrid X25519 + ML-KEM scheme is safer than using ML-KEM alone during the current transition period.

---

## References

- [1] NIST Post-Quantum Cryptography FAQ. https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/faqs — Covers security categories, migration guidance, and hybrid recommendations.
- [2] C. H. Bennett and G. Brassard, "Quantum Cryptography: Public Key Distribution and Coin Tossing," 1984. — The original BB84 paper establishing the QBER-based security argument.
- [3] FIPS 203 — ML-KEM Standard. https://csrc.nist.gov/pubs/fips/203/final
- [4] FIPS 204 — ML-DSA Standard. https://csrc.nist.gov/pubs/fips/204/final

---

## Related Code

| File | Purpose |
|------|---------|
| [`experiments/run_bb84_comparison.py`](../experiments/run_bb84_comparison.py) | BB84 with and without Eve — QBER comparison |
| [`experiments/run_key_sources.py`](../experiments/run_key_sources.py) | Derive keys from X25519, BB84, ML-KEM; encrypt same message |
| [`crypto/classical/aes_gcm.py`](../crypto/classical/aes_gcm.py) | AES-256-GCM (shared symmetric layer) |
| [`crypto/quantum/bb84.py`](../crypto/quantum/bb84.py) | BB84 session implementation |
| [`post_quantum/ml_kem.py`](../post_quantum/ml_kem.py) | ML-KEM-768 KEM |
| [`post_quantum/ml_dsa.py`](../post_quantum/ml_dsa.py) | ML-DSA-65 signatures |

---

*Previous phase: [Phase 10 — Implementing Crypto Methods](phase_10_implementing_crypto.md)*
