# Programming Notes -- Quantum Cryptography Simulator

Organised reference for commands, patterns, and key concepts encountered
while building this project.

---

## Table of Contents

1. [Environment Setup](#environment-setup)
2. [Running Tests](#running-tests)
3. [Running Experiments](#running-experiments)
4. [Key Python Patterns](#key-python-patterns)
5. [NumPy Quick Reference](#numpy-quick-reference)
6. [Cryptography Library Patterns](#cryptography-library-patterns)
7. [liboqs Setup (PQC)](#liboqs-setup-pqc)
8. [Quantum Simulator Internals](#quantum-simulator-internals)
9. [BB84 Protocol Recap](#bb84-protocol-recap)
10. [Common Pitfalls](#common-pitfalls)

---

## Environment Setup

```bash
# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate    # macOS/Linux
# .venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Verify
python -c "import numpy; import cryptography; import pytest; print('OK')"
```

### requirements.txt contents

```
numpy>=1.24
cryptography>=42.0
pytest>=8.0
matplotlib>=3.8
```

---

## Running Tests

```bash
# All tests
pytest tests/ -v

# By module
pytest tests/test_simulator.py -v
pytest tests/test_classical_crypto.py -v
pytest tests/test_bb84.py -v
pytest tests/test_pqc.py -v          # skipped if liboqs missing

# With coverage (install pytest-cov first)
pytest tests/ --cov=simulator --cov=crypto --cov=post_quantum -v
```

---

## Running Experiments

```bash
python experiments/run_bb84_comparison.py    # BB84 with/without Eve
python experiments/run_key_sources.py        # Three key sources -> AES-GCM
```

---

## Key Python Patterns

### Type annotations

```python
from __future__ import annotations
from typing import NamedTuple

class MyResult(NamedTuple):
    value: int
    label: str

def process(data: bytes, n: int = 10) -> MyResult:
    ...
```

### NamedTuple for structured returns

```python
class HandshakeResult(NamedTuple):
    alice_key: bytes
    bob_key: bytes

result = x25519_handshake()
assert result.alice_key == result.bob_key
```

### Deterministic RNG (reproducible tests)

```python
import numpy as np
rng = np.random.default_rng(42)        # fixed seed
bit = int(rng.integers(0, 2))          # 0 or 1
idx = int(rng.choice(len(probs), p=probs))  # weighted sample
```

### pytest fixtures (conftest.py)

```python
import pytest
from simulator.state import QuantumState

@pytest.fixture
def one_qubit() -> QuantumState:
    return QuantumState(1)
```

---

## NumPy Quick Reference

```python
import numpy as np

# Complex array
amps = np.zeros(4, dtype=np.complex128)
amps[0] = 1.0 + 0j

# Probability from amplitudes
probs = np.abs(amps) ** 2

# Normalisation check
assert np.isclose(np.sum(probs), 1.0)

# Element-wise operations
amps /= np.sqrt(np.sum(np.abs(amps) ** 2))  # renormalise

# Matrix multiply
H = (1/np.sqrt(2)) * np.array([[1, 1], [1, -1]])
result = H @ np.array([1, 0])   # H|0> = |+>
```

---

## Cryptography Library Patterns

### AES-GCM

```python
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os

key = os.urandom(32)       # 256-bit key
nonce = os.urandom(12)     # 96-bit nonce
aes = AESGCM(key)
ct = aes.encrypt(nonce, plaintext, aad)
pt = aes.decrypt(nonce, ct, aad)
```

### X25519 + HKDF

```python
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes

priv = X25519PrivateKey.generate()
pub = priv.public_key()
shared = priv.exchange(other_pub)

derived = HKDF(
    algorithm=hashes.SHA256(),
    length=32,
    salt=None,
    info=b"session",
).derive(shared)
```

### RSA-OAEP

```python
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

private_key = rsa.generate_private_key(65537, 2048)
public_key = private_key.public_key()

ct = public_key.encrypt(msg, padding.OAEP(
    mgf=padding.MGF1(hashes.SHA256()),
    algorithm=hashes.SHA256(),
    label=None,
))
pt = private_key.decrypt(ct, padding.OAEP(...))
```

---

## liboqs Setup (PQC)

### Installation on macOS

```bash
# 1. Install liboqs-python wrapper
pip install liboqs-python

# 2. Build liboqs C library (shared)
brew install cmake
git clone --depth 1 --branch 0.14.0 \
    https://github.com/open-quantum-safe/liboqs.git /tmp/liboqs_build
cd /tmp/liboqs_build && mkdir build && cd build
cmake -DBUILD_SHARED_LIBS=ON ..
make -j$(sysctl -n hw.ncpu)

# 3. Copy to default search path
mkdir -p ~/_oqs/lib
cp build/lib/liboqs*.dylib ~/_oqs/lib/
```

### Verify

```python
import oqs
print(oqs.get_enabled_kem_mechanisms())   # should include ML-KEM-768
print(oqs.get_enabled_sig_mechanisms())   # should include ML-DSA-65
```

### ML-KEM usage

```python
import oqs
with oqs.KeyEncapsulation("ML-KEM-768") as kem:
    pk = kem.generate_keypair()
    sk = kem.export_secret_key()

with oqs.KeyEncapsulation("ML-KEM-768") as kem:
    ct, ss_enc = kem.encap_secret(pk)

with oqs.KeyEncapsulation("ML-KEM-768", sk) as kem:
    ss_dec = kem.decap_secret(ct)

assert ss_enc == ss_dec
```

### ML-DSA usage

```python
import oqs
with oqs.Signature("ML-DSA-65") as sig:
    pk = sig.generate_keypair()
    sk = sig.export_secret_key()

with oqs.Signature("ML-DSA-65", sk) as sig:
    signature = sig.sign(b"message")

with oqs.Signature("ML-DSA-65") as sig:
    is_valid = sig.verify(b"message", signature, pk)
```

---

## Quantum Simulator Internals

### State vector

- n qubits -> 2^n complex amplitudes
- Index `i` corresponds to basis state with binary representation `i`
- Example: 2 qubits -> indices 0=|00>, 1=|01>, 2=|10>, 3=|11>

### In-place gate application (amplitude pairs)

For a single-qubit gate on qubit `q`:
- Iterate over pairs `(i0, i1)` where `i0` has bit `q`=0, `i1` has bit `q`=1
- Apply the 2x2 gate matrix to `[amps[i0], amps[i1]]`

```python
step = 1 << qubit
for block_start in range(0, 1 << n_qubits, step << 1):
    for i in range(block_start, block_start + step):
        i0, i1 = i, i + step
        # Apply gate to (amps[i0], amps[i1])
```

### Measurement

1. Compute `probs = |amps|^2`
2. Sample index from `probs`
3. Collapse: zero out all other amplitudes, set chosen to 1.0

### Single-qubit measurement

1. Sum `|amps[i]|^2` for all `i` where bit `q`=0 -> `prob0`
2. Sample: result=0 with prob `prob0`, else result=1
3. Zero out amplitudes inconsistent with result
4. Renormalise remaining amplitudes

---

## BB84 Protocol Recap

1. **Alice** picks random bit and random basis (Z or X) per qubit
2. **Encode**: bit=0+Z->|0>, bit=1+Z->|1>, bit=0+X->|+>, bit=1+X->|->
3. **Eve** (optional): intercepts, measures in random basis, re-sends
4. **Bob** measures each qubit in a random basis
5. **Sift**: keep only positions where Alice and Bob used the same basis (~50%)
6. **QBER**: fraction of sifted bits where Alice != Bob
   - No Eve -> QBER = 0%
   - Full Eve -> QBER ~ 25%

### Why 25%?

- Eve picks the wrong basis 50% of the time
- When she does, she disturbs the qubit
- Bob then has a 50% chance of getting the wrong bit
- Combined: 50% x 50% = 25% error rate

---

## Common Pitfalls

| Issue | Solution |
|-------|----------|
| `liboqs-python` raises `SystemExit` on import | Use lazy import with `try/except (ImportError, RuntimeError, SystemExit)` |
| `cryptography` library rejects RSA < 1024 bits | Use `bits=2048` (default) or `1024` minimum |
| CNOT gate: amplitude swap logic | Only swap when the *control* bit is 1 in the index pair |
| `measure_qubit` leaves unnormalised state | Always renormalise after zeroing collapsed amplitudes |
| `np.random.default_rng(seed)` vs `np.random.seed()` | Use `default_rng` (modern API); avoid global `seed()` |
| macOS `DYLD_LIBRARY_PATH` stripped by SIP | Copy `.dylib` to `~/_oqs/lib/` instead |
