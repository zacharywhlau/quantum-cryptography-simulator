# Phase 10: Implementing Crypto Methods

**Estimated time:** 25–35 hours

## Objective

Implement three families of cryptographic primitives — classical, quantum (BB84), and post-quantum — in Python, so that Phase 11 can compare them head-to-head. By the end of this phase you will be able to establish session keys, encrypt and decrypt messages, and sign data using each approach.

## Prerequisites

- **Phase 2** — symmetric vs asymmetric crypto, key exchange concepts, RSA theory.
- **Phase 3 & 5** — qubit states, bases, the BB84 protocol (prepare, transmit, measure, sift).
- **Phase 6 & 7** — lattice-based PQC theory, ML-KEM and ML-DSA standards (FIPS 203 / 204).
- **Phase 8** — Python environment with `cryptography`, `numpy`, and (optionally) `liboqs-python`.
- **Phase 9** — working quantum simulator (`simulator/` package).

---

## Key Terms Glossary

| Term | Definition |
|------|-----------|
| **Session key** | A temporary symmetric key generated for one communication session and discarded afterwards. Using a fresh key each time limits the damage if any single key is compromised. |
| **Key agreement** | A protocol where two parties each contribute randomness and jointly compute the same shared secret, without ever sending that secret over the wire. X25519 and BB84 sifting are both key-agreement mechanisms. |
| **Round-trip** | An encrypt-then-decrypt cycle that confirms the original plaintext is recovered. A round-trip test is the simplest correctness check for any encryption implementation. |
| **API** | Application Programming Interface — the set of functions, classes, and parameters a library exposes for you to call. When we say "the `cryptography` library API," we mean the specific functions it provides. |
| **Context manager** | A Python pattern using the `with` statement that automatically acquires and releases a resource. For example, `with open("file") as f:` ensures the file is closed even if an error occurs. Some crypto libraries use context managers to ensure keys are wiped from memory. |
| **HKDF** | HMAC-based Key Derivation Function (defined in RFC 5869 [1]) — a standard way to stretch or compress raw key material into a key of a specific length. |
| **AEAD** | Authenticated Encryption with Associated Data — an encryption mode that provides both confidentiality (secrecy) and integrity (tamper detection) in a single operation. AES-GCM is an AEAD cipher. |
| **KEM** | Key Encapsulation Mechanism — a way to establish a shared secret where one party *encapsulates* (wraps) a secret into a ciphertext that only the other party can *decapsulate* (unwrap). ML-KEM is a post-quantum KEM. |
| **QBER** | Quantum Bit Error Rate — the fraction of sifted key bits where Alice and Bob disagree. A QBER above a threshold (typically around 11 %) signals that an eavesdropper may be present [6]. |

---

## 1. Classical Cryptography

### 1.1 Educational RSA — `crypto/classical/rsa.py`

RSA (named after its inventors Rivest, Shamir, and Adleman) is the oldest widely-used public-key cryptosystem. We implement a small, **educational** version — emphatically not for real security — to illustrate the mathematics from Phase 2.

The core idea: multiplying two large prime numbers is easy, but factoring the product back into those primes is hard (for classical computers). This asymmetry between "easy to do, hard to undo" is what makes RSA work. Think of it like mixing two colours of paint: mixing is trivial, but separating the result back into the originals is practically impossible.

Our educational RSA uses small key sizes (512 bits) so that operations are fast and you can inspect the numbers. Production RSA uses 2048+ bits.

```python
# crypto/classical/rsa.py  (simplified outline)
import secrets
from math import gcd

def generate_keys(bits: int = 512) -> tuple[tuple[int, int], tuple[int, int]]:
    """Return (public_key, private_key) where each key is (exponent, modulus)."""
    p = _generate_prime(bits // 2)
    q = _generate_prime(bits // 2)
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537
    d = pow(e, -1, phi)   # modular inverse (Python 3.8+)
    return (e, n), (d, n)

def encrypt(message: int, public_key: tuple[int, int]) -> int:
    e, n = public_key
    if not 0 <= message < n:
        raise ValueError("Message must be in range [0, n)")
    return pow(message, e, n)

def decrypt(ciphertext: int, private_key: tuple[int, int]) -> int:
    d, n = private_key
    return pow(ciphertext, d, n)
```

The function `pow(base, exp, mod)` is Python's built-in modular exponentiation — it computes *base*^*exp* mod *mod* efficiently using repeated squaring [2].

### 1.2 X25519 + HKDF — `crypto/classical/x25519_hkdf.py`

X25519 is a modern key-agreement algorithm based on elliptic-curve Diffie–Hellman (ECDH) on Curve25519. Two parties each generate an ephemeral (short-lived) key pair, exchange public keys, and independently compute the same 32-byte shared secret. We then pass that raw secret through HKDF (HMAC-based Key Derivation Function) [1] to derive a uniform 32-byte session key suitable for AES.

The analogy: imagine Alice and Bob each secretly choose a number, publicly exchange a "mixed" version, and through a mathematical trick both arrive at the same final number — even though an eavesdropper who saw the public exchanges cannot figure it out.

```python
# crypto/classical/x25519_hkdf.py
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes


def x25519_handshake() -> tuple[bytes, bytes]:
    """Simulate a two-party X25519 key agreement.

    Returns (alice_derived_key, bob_derived_key). Both should be identical.
    """
    alice_private = X25519PrivateKey.generate()
    bob_private = X25519PrivateKey.generate()

    alice_public = alice_private.public_key()
    bob_public = bob_private.public_key()

    # Each side computes the shared secret from their private key
    # and the other party's public key.
    alice_shared = alice_private.exchange(bob_public)
    bob_shared = bob_private.exchange(alice_public)
    # alice_shared == bob_shared (same 32 raw bytes)

    def derive(raw: bytes) -> bytes:
        return HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b"quantum-crypto-tutorial",
        ).derive(raw)

    return derive(alice_shared), derive(bob_shared)
```

The `HKDF` step is essential because the raw X25519 output, while secret, is not uniformly random. HKDF extracts entropy and expands it into a key with the right statistical properties for a symmetric cipher [1][3].

### 1.3 AES-GCM — `crypto/classical/aes_gcm.py`

AES-GCM (Advanced Encryption Standard in Galois/Counter Mode) is the gold-standard AEAD cipher used in TLS, SSH, and most modern protocols. It takes a 128- or 256-bit key and a 96-bit nonce (number used once), encrypts the plaintext, and produces both ciphertext and an authentication tag.

The nonce is like a serial number stamped on each message: even if you encrypt the same plaintext twice with the same key, different nonces produce completely different ciphertexts. Re-using a nonce with the same key is catastrophic — it leaks plaintext — so we generate a fresh random nonce for every encryption.

```python
# crypto/classical/aes_gcm.py
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def encrypt(
    key: bytes, plaintext: bytes, aad: bytes | None = None
) -> tuple[bytes, bytes]:
    """Encrypt with AES-256-GCM. Returns (nonce, ciphertext_with_tag)."""
    if len(key) != 32:
        raise ValueError("Key must be 32 bytes for AES-256")
    nonce = os.urandom(12)  # 96-bit random nonce
    aesgcm = AESGCM(key)
    ct = aesgcm.encrypt(nonce, plaintext, aad)
    return nonce, ct


def decrypt(
    key: bytes, nonce: bytes, ciphertext: bytes, aad: bytes | None = None
) -> bytes:
    """Decrypt with AES-256-GCM. Raises InvalidTag if tampered."""
    aesgcm = AESGCM(key)
    return aesgcm.decrypt(nonce, ciphertext, aad)
```

The `aad` parameter stands for Associated Authenticated Data — extra data (like a message header) that is authenticated (tamper-checked) but not encrypted. Pass `None` if there is no associated data.

---

## 2. Quantum Cryptography — BB84

### Overview

BB84 (named after its inventors Bennett and Brassard, who published it in 1984 [6]) is a Quantum Key Distribution (QKD) protocol. Its goal is identical to X25519's — two parties establish a shared secret key — but it achieves security through the laws of quantum physics rather than computational hardness assumptions.

The intuition: Alice encodes random bits into qubits using randomly chosen bases. Bob measures each qubit in a randomly chosen basis. Afterwards, they publicly compare which bases they used (but not the bit values) and keep only the bits where their bases matched. If an eavesdropper (Eve) tried to intercept the qubits, her measurements disturb the quantum states, causing errors that Alice and Bob can detect.

### Encoding and decoding

From Phase 5, recall that BB84 uses two bases:

- **Rectilinear basis** (Z-basis, labelled +): |0⟩ encodes bit 0, |1⟩ encodes bit 1.
- **Diagonal basis** (X-basis, labelled ×): |+⟩ = H|0⟩ encodes bit 0, |−⟩ = H|1⟩ encodes bit 1.

In simulator terms: to prepare a qubit in the diagonal basis, apply a Hadamard gate. To encode bit value 1, apply an X gate before (and optionally after) the basis gate.

```python
# crypto/quantum/bb84.py
import numpy as np
from simulator.state import QuantumState
from simulator.gates import apply_h, apply_x
from simulator.measure import measure_qubit


def prepare_bb84_state(
    bit: int, basis: int, rng: np.random.Generator
) -> QuantumState:
    """Prepare a single qubit encoding *bit* in *basis*.

    basis=0 -> rectilinear (Z), basis=1 -> diagonal (X).
    """
    qs = QuantumState(n_qubits=1)
    if bit == 1:
        apply_x(qs, 0)
    if basis == 1:
        apply_h(qs, 0)
    return qs


def measure_bb84_state(
    state: QuantumState, basis: int, rng: np.random.Generator
) -> int:
    """Measure a BB84 qubit in the given basis. Returns 0 or 1."""
    if basis == 1:
        apply_h(state, 0)
    return measure_qubit(state, 0, rng)
```

If Bob measures in the same basis Alice used, he recovers the original bit with certainty. If his basis differs, the result is uniformly random — he gets 0 or 1 with equal probability — which is why mismatched-basis bits are discarded during sifting.

### Full BB84 session

```python
def bb84_session(
    n_bits: int,
    eve_intercept_prob: float = 0.0,
    rng: np.random.Generator | None = None,
) -> dict:
    """Run a complete BB84 session and return statistics.

    Parameters
    ----------
    n_bits : int
        Number of qubits Alice sends.
    eve_intercept_prob : float
        Probability that Eve intercepts each qubit (0.0 = no Eve, 1.0 = intercept all).
    rng : numpy random Generator
        For reproducibility.

    Returns
    -------
    dict with keys: alice_bits, alice_bases, bob_bases, bob_raw_bits,
                    matching_indices, sifted_key, qber
    """
    if rng is None:
        rng = np.random.default_rng()

    alice_bits = rng.integers(0, 2, size=n_bits).tolist()
    alice_bases = rng.integers(0, 2, size=n_bits).tolist()
    bob_bases = rng.integers(0, 2, size=n_bits).tolist()

    bob_raw_bits: list[int] = []

    for i in range(n_bits):
        qubit = prepare_bb84_state(alice_bits[i], alice_bases[i], rng)

        # Optional eavesdropper
        if rng.random() < eve_intercept_prob:
            eve_basis = rng.integers(0, 2)
            measure_bb84_state(qubit.copy(), eve_basis, rng)
            # Eve's measurement collapses the state; she re-prepares
            eve_result = measure_bb84_state(qubit, eve_basis, rng)
            qubit = prepare_bb84_state(eve_result, eve_basis, rng)

        bob_raw_bits.append(measure_bb84_state(qubit, bob_bases[i], rng))

    # Sifting: keep only bits where Alice and Bob chose the same basis
    matching = [i for i in range(n_bits)
                if alice_bases[i] == bob_bases[i]]
    sifted_alice = [alice_bits[i] for i in matching]
    sifted_bob = [bob_raw_bits[i] for i in matching]

    errors = sum(a != b for a, b in zip(sifted_alice, sifted_bob))
    qber = errors / len(sifted_alice) if sifted_alice else 0.0

    return {
        "alice_bits": alice_bits,
        "alice_bases": alice_bases,
        "bob_bases": bob_bases,
        "bob_raw_bits": bob_raw_bits,
        "matching_indices": matching,
        "sifted_key": sifted_alice,
        "qber": qber,
    }
```

---

## 3. Post-Quantum Cryptography

### 3.1 ML-KEM (Module-Lattice Key Encapsulation Mechanism) — `post_quantum/ml_kem.py`

ML-KEM (standardised as FIPS 203 [4]) is NIST's primary post-quantum key encapsulation mechanism. It replaces the role that RSA or X25519 key exchange play in classical protocols, but is designed to resist attacks from both classical and quantum computers.

KEM stands for Key Encapsulation Mechanism. The workflow has three steps:

1. **Key generation** — the receiver creates a public key and a secret key.
2. **Encapsulation** — the sender uses the receiver's public key to produce a *ciphertext* and a *shared secret*.
3. **Decapsulation** — the receiver uses their secret key and the ciphertext to recover the same shared secret.

Think of it like a special lockbox: anyone can put a secret inside and lock it (encapsulate), but only the person with the matching key can open it (decapsulate).

We use the `liboqs-python` library [5], which wraps the Open Quantum Safe C implementation.

```python
# post_quantum/ml_kem.py
import oqs


def kem_keygen(
    algorithm: str = "ML-KEM-768",
) -> tuple[bytes, bytes, bytes]:
    """Generate a KEM key pair.

    Returns (public_key, secret_key, algorithm_name_bytes).
    """
    with oqs.KeyEncapsulation(algorithm) as kem:
        public_key = kem.generate_keypair()
        secret_key = kem.export_secret_key()
    return public_key, secret_key, algorithm.encode()


def kem_encapsulate(
    public_key: bytes, algorithm: str = "ML-KEM-768"
) -> tuple[bytes, bytes]:
    """Encapsulate: produce (ciphertext, shared_secret) from a public key."""
    with oqs.KeyEncapsulation(algorithm) as kem:
        ciphertext, shared_secret = kem.encap_secret(public_key)
    return ciphertext, shared_secret


def kem_decapsulate(
    ciphertext: bytes,
    secret_key: bytes,
    algorithm: str = "ML-KEM-768",
) -> bytes:
    """Decapsulate: recover the shared secret from ciphertext + secret key."""
    with oqs.KeyEncapsulation(algorithm, secret_key) as kem:
        shared_secret = kem.decap_secret(ciphertext)
    return shared_secret
```

ML-KEM-768 offers NIST Security Category 3, roughly equivalent to AES-192 against both classical and quantum adversaries [4].

### 3.2 ML-DSA (Module-Lattice Digital Signature Algorithm) — `post_quantum/ml_dsa.py`

ML-DSA (standardised as FIPS 204 [7]) is the post-quantum counterpart to classical signature schemes like RSA-PSS or Ed25519. It allows one party to *sign* a message so that anyone with the corresponding public key can *verify* the signature is authentic.

The analogy: a hand-written signature proves you wrote a cheque, and anyone can check it against a known sample of your signature. ML-DSA does the same thing digitally, but remains secure even against quantum computers.

```python
# post_quantum/ml_dsa.py
import oqs


def sig_keygen(
    algorithm: str = "ML-DSA-65",
) -> tuple[bytes, bytes]:
    """Generate a signing key pair. Returns (public_key, secret_key)."""
    with oqs.Signature(algorithm) as sig:
        public_key = sig.generate_keypair()
        secret_key = sig.export_secret_key()
    return public_key, secret_key


def sig_sign(
    message: bytes,
    secret_key: bytes,
    algorithm: str = "ML-DSA-65",
) -> bytes:
    """Sign a message with the secret key."""
    with oqs.Signature(algorithm, secret_key) as sig:
        return sig.sign(message)


def sig_verify(
    message: bytes,
    signature: bytes,
    public_key: bytes,
    algorithm: str = "ML-DSA-65",
) -> bool:
    """Verify a signature. Returns True if valid, False otherwise."""
    with oqs.Signature(algorithm) as sig:
        return sig.verify(message, signature, public_key)
```

ML-DSA-65 offers NIST Security Category 3. The "65" roughly refers to the internal parameter dimensions [7].

---

## 4. Worked Examples

Each example below shows Python code you can run, followed by the expected output.

### Example 1 — X25519 Key Agreement

Both parties derive the same 32-byte session key without ever sending it directly.

```python
from crypto.classical.x25519_hkdf import x25519_handshake

alice_key, bob_key = x25519_handshake()

print(f"Alice's key: {alice_key.hex()}")
print(f"Bob's key:   {bob_key.hex()}")
print(f"Keys match:  {alice_key == bob_key}")
```

**Expected output** (hex values will differ each run because keys are random):

```
Alice's key: 9a3f...  (64 hex chars = 32 bytes)
Bob's key:   9a3f...  (identical)
Keys match:  True
```

**What is happening step by step:**

1. Alice generates a random X25519 private key and derives her public key from it.
2. Bob does the same independently.
3. Alice computes a shared secret using her private key and Bob's public key.
4. Bob computes a shared secret using his private key and Alice's public key.
5. The X25519 algorithm guarantees both shared secrets are identical — this is the Diffie–Hellman property.
6. Both pass the raw 32-byte secret through HKDF-SHA256 to produce a uniform 32-byte session key.

### Example 2 — AES-GCM Encrypt then Decrypt

```python
import os
from crypto.classical.aes_gcm import encrypt, decrypt

key = os.urandom(32)  # 256-bit random key
plaintext = b"Hello, quantum world!"
aad = b"header-v1"

nonce, ciphertext = encrypt(key, plaintext, aad)
recovered = decrypt(key, nonce, ciphertext, aad)

print(f"Plaintext:  {plaintext}")
print(f"Ciphertext: {ciphertext.hex()[:40]}...")
print(f"Recovered:  {recovered}")
print(f"Round-trip:  {recovered == plaintext}")
```

**Expected output:**

```
Plaintext:  b'Hello, quantum world!'
Ciphertext: 7b2e...  (hex, varies each run due to random nonce)
Recovered:  b'Hello, quantum world!'
Round-trip:  True
```

The ciphertext is longer than the plaintext because AES-GCM appends a 16-byte authentication tag.

### Example 3 — BB84 Session with and without Eve

```python
import numpy as np
from crypto.quantum.bb84 import bb84_session

rng = np.random.default_rng(42)

# No eavesdropper
result_safe = bb84_session(n_bits=1000, eve_intercept_prob=0.0, rng=rng)
print(f"[No Eve]  Sifted key length: {len(result_safe['sifted_key'])}")
print(f"[No Eve]  QBER: {result_safe['qber']:.4f}")

# Full eavesdropping
rng2 = np.random.default_rng(42)
result_eve = bb84_session(n_bits=1000, eve_intercept_prob=1.0, rng=rng2)
print(f"[Eve=1.0] Sifted key length: {len(result_eve['sifted_key'])}")
print(f"[Eve=1.0] QBER: {result_eve['qber']:.4f}")
```

**Expected output** (approximate — randomness varies with seed):

```
[No Eve]  Sifted key length: ~500
[No Eve]  QBER: 0.0000
[Eve=1.0] Sifted key length: ~500
[Eve=1.0] QBER: ~0.2500
```

Without an eavesdropper, the QBER is exactly 0 — Alice and Bob's sifted bits match perfectly. When Eve intercepts every qubit, she guesses the wrong basis about half the time, causing roughly 25 % of the sifted bits to be flipped. A QBER of ~25 % is well above the ~11 % threshold, so Alice and Bob would abort the protocol and conclude the channel is compromised [6].

### Example 4 — ML-KEM Encapsulate / Decapsulate

```python
from post_quantum.ml_kem import kem_keygen, kem_encapsulate, kem_decapsulate

pub, sec, _ = kem_keygen("ML-KEM-768")
ct, shared_secret_sender = kem_encapsulate(pub, "ML-KEM-768")
shared_secret_receiver = kem_decapsulate(ct, sec, "ML-KEM-768")

print(f"Public key size:  {len(pub)} bytes")
print(f"Ciphertext size:  {len(ct)} bytes")
print(f"Shared secret:    {len(shared_secret_sender)} bytes")
print(f"Secrets match:    {shared_secret_sender == shared_secret_receiver}")
```

**Expected output:**

```
Public key size:  1184 bytes
Ciphertext size:  1088 bytes
Shared secret:    32 bytes
Secrets match:    True
```

ML-KEM-768 has larger keys than X25519 (32 bytes), but the shared secret is the same 32 bytes — ready to use as an AES-256 key.

---

## 5. How the Pieces Fit Together

All three key-agreement methods (X25519, BB84 sifting, ML-KEM) produce a shared secret that can be used as the key for AES-GCM encryption. The symmetric layer (AES-GCM) does not know or care how the key was derived; it just needs 32 bytes.

```
  Classical:    X25519 + HKDF   ──→ 32-byte key ─┐
  Quantum:      BB84 sifting    ──→ 32-byte key ──┼──→ AES-GCM encrypt/decrypt
  Post-quantum: ML-KEM-768      ──→ 32-byte key ─┘
```

This modularity is a core design principle in modern cryptography: separate the key-establishment layer from the data-encryption layer, so you can swap one without rebuilding the other.

---

## 6. Security Considerations (Educational Context)

| Implementation | Safe for production? | Why or why not? |
|----------------|---------------------|-----------------|
| Educational RSA (512-bit) | **No** | 512-bit RSA was factored in 1999. Real RSA uses 2048+ bits, and even then it is vulnerable to Shor's algorithm on a future quantum computer. |
| X25519 + HKDF + AES-GCM | Yes (classically) | This is the standard modern construction used in TLS 1.3. It is not quantum-resistant. |
| BB84 (simulator) | **No** | Our simulator runs on a classical computer; real QKD requires a quantum channel (e.g. fibre-optic with single-photon sources). The simulator proves protocol correctness, not physical security. |
| ML-KEM-768 via liboqs | Research/testing | liboqs implements the FIPS 203 standard but is not yet FIPS-validated. For production PQC, use a FIPS-validated module when available. |
| ML-DSA-65 via liboqs | Research/testing | Same caveat as ML-KEM — correct algorithm, pending formal validation. |

---

## Self-Check Questions

1. **Key agreement symmetry**: In the X25519 handshake, why do Alice and Bob end up with the same shared secret even though they never send that secret to each other?

2. **Nonce reuse**: What happens if you encrypt two different plaintexts with AES-GCM using the same key *and* the same nonce? Why is this dangerous?

3. **BB84 QBER**: If Eve intercepts every qubit and always measures in the Z-basis (instead of a randomly chosen basis), what QBER would Alice and Bob observe? (Hint: consider what happens when Alice used the X-basis.)

4. **KEM vs key exchange**: Explain in one or two sentences how ML-KEM's encapsulate/decapsulate flow differs from the X25519 Diffie–Hellman flow.

5. **Module structure**: Why does the project keep `simulator/`, `crypto/`, and `post_quantum/` as separate packages rather than putting everything in one directory?

---

## References

- [1] RFC 5869 — HMAC-based Extract-and-Expand Key Derivation Function (HKDF). https://datatracker.ietf.org/doc/html/rfc5869
- [2] RFC 8017 — PKCS #1: RSA Cryptography Specifications. https://datatracker.ietf.org/doc/html/rfc8017
- [3] Python `cryptography` library — X25519 documentation. https://cryptography.io/en/latest/hazmat/primitives/asymmetric/x25519/
- [4] FIPS 203 — ML-KEM (Module-Lattice-Based Key-Encapsulation Mechanism) Standard. https://csrc.nist.gov/pubs/fips/203/final
- [5] Open Quantum Safe — liboqs-python. https://github.com/open-quantum-safe/liboqs-python
- [6] C. H. Bennett and G. Brassard, "Quantum Cryptography: Public Key Distribution and Coin Tossing," 1984.
- [7] FIPS 204 — ML-DSA (Module-Lattice-Based Digital Signature Algorithm) Standard. https://csrc.nist.gov/pubs/fips/204/final

---

## Related Code

| File | Purpose |
|------|---------|
| [`crypto/classical/rsa.py`](../crypto/classical/rsa.py) | Educational RSA key generation, encrypt, decrypt |
| [`crypto/classical/x25519_hkdf.py`](../crypto/classical/x25519_hkdf.py) | X25519 key agreement + HKDF key derivation |
| [`crypto/classical/aes_gcm.py`](../crypto/classical/aes_gcm.py) | AES-256-GCM authenticated encryption / decryption |
| [`crypto/quantum/bb84.py`](../crypto/quantum/bb84.py) | BB84 QKD: prepare, measure, full session with optional Eve |
| [`post_quantum/ml_kem.py`](../post_quantum/ml_kem.py) | ML-KEM-768 key encapsulation via liboqs |
| [`post_quantum/ml_dsa.py`](../post_quantum/ml_dsa.py) | ML-DSA-65 digital signatures via liboqs |

---

*Previous phase: [Phase 9 — Building the Quantum Simulator](phase_09_building_simulator.md)*
*Next phase: [Phase 11 — Comparison and Capstone](phase_11_comparison_capstone.md)*
