# Phase 2: Classical Crypto Basics

**Estimated time:** 8–12 hours

## Objective

Understand the building blocks of modern (pre-quantum) cryptography — symmetric encryption, asymmetric encryption, key exchange, digital signatures, and key derivation — so that you can recognise exactly which components are vulnerable to quantum attack and why their replacements (studied in later phases) are designed the way they are.

## Prerequisites

- [Phase 0 — Prerequisites](phase_00_prerequisites.md): vectors, matrices, basic probability, Python/NumPy.
- [Phase 1 — Orientation](phase_01_orientation.md): the quantum threat landscape, Shor's and Grover's algorithms (at a high level), and the distinction between QKD and PQC.

---

## Key Terms Glossary

| Term | Definition |
|------|-----------|
| **Symmetric encryption** | An encryption scheme where the same secret key is used for both encryption and decryption. Fast, but requires both parties to share the key securely beforehand. |
| **Asymmetric encryption** | An encryption scheme using a *pair* of keys — a public key (for encrypting or verifying) and a private key (for decrypting or signing). Slower, but solves the key-distribution problem. |
| **Key exchange** | A protocol that allows two parties to agree on a shared secret over an insecure channel, without ever transmitting the secret directly. |
| **Digital signature** | A mathematical scheme that proves a message was created by a specific sender and has not been altered. Analogous to a handwritten signature, but unforgeable. |
| **Hash function** | A function that takes an input of any size and produces a fixed-size output (the *hash* or *digest*). It is a one-way function: easy to compute, practically impossible to reverse. |
| **Key Derivation Function (KDF)** | A function that takes a source of key material (which may not be uniformly random) and produces one or more cryptographically strong keys. |
| **HKDF** | HMAC-based Key Derivation Function — a widely used KDF standardised in RFC 5869 [1]. It takes a shared secret and expands it into keys suitable for encryption. |
| **Nonce** | A "number used once" — a unique value included in a cryptographic operation to ensure that encrypting the same plaintext twice produces different ciphertexts. |
| **Authenticated encryption** | Encryption that simultaneously provides confidentiality (secrecy) *and* integrity (tamper detection). |
| **AEAD** | Authenticated Encryption with Associated Data — a category of authenticated encryption that also protects unencrypted metadata (such as packet headers) from tampering. |
| **GCM** | Galois/Counter Mode — an AEAD mode of operation used with block ciphers like AES. AES-GCM is the dominant choice for symmetric encryption on the internet today. |
| **RSA** | A public-key cryptosystem named after its inventors Rivest, Shamir, and Adleman (1977). Security rests on the difficulty of factoring the product of two large primes. |
| **Public key** | The key in an asymmetric pair that is shared openly. Used to encrypt messages *to* the key owner, or to verify signatures *from* the key owner. |
| **Private key** | The key in an asymmetric pair that is kept secret. Used to decrypt messages or create signatures. |
| **Modulus** | In RSA, the product *n = p × q* of two large primes. It is part of both the public and private keys, and its size (e.g., 2048 bits) determines the security level. |
| **Exponent** | In RSA, the public exponent *e* (used for encryption) and private exponent *d* (used for decryption). |
| **Elliptic Curve Cryptography (ECC)** | A family of public-key systems based on the algebraic structure of elliptic curves over finite fields. ECC offers the same security as RSA with much smaller keys. |
| **X25519** | A specific elliptic-curve Diffie-Hellman key-exchange function using Curve25519, designed by Daniel Bernstein for high speed and resistance to implementation errors [2]. |
| **Diffie-Hellman (DH)** | A key-exchange protocol where two parties each generate a private value, exchange public values derived from it, and independently compute the same shared secret. |
| **Shared secret** | The value both parties compute at the end of a Diffie-Hellman exchange. It is never transmitted directly and serves as raw material for deriving encryption keys. |
| **Prime number** | A natural number greater than 1 that has no divisors other than 1 and itself (e.g., 2, 3, 5, 7, 11, …). Primes are fundamental to RSA. |
| **Modular arithmetic** | Arithmetic where numbers "wrap around" after reaching a certain value (the modulus). Think of a clock: after 12 comes 1, not 13. We write *a mod m* to mean the remainder when *a* is divided by *m*. |
| **Padding (OAEP)** | Optimal Asymmetric Encryption Padding — a scheme that adds structured randomness to a message before RSA encryption, preventing several known attacks [3]. |
| **Padding (PSS)** | Probabilistic Signature Scheme — a padding scheme for RSA signatures that incorporates randomness to make signatures non-deterministic and provably secure [3]. |

---

## 1. The Two Worlds of Cryptography

Modern cryptography divides into two complementary worlds: **symmetric** and **asymmetric**. Almost every secure communication system uses both, because each compensates for the other's weakness.

### 1.1 Symmetric encryption — the padlock with one key

Think of symmetric encryption as a padlock where the same physical key both locks and unlocks the box. If Alice and Bob each have a copy of the key, they can exchange locked boxes securely. The problem: how did they share the key in the first place without an eavesdropper (traditionally called Eve) intercepting it?

The dominant symmetric algorithm today is the **Advanced Encryption Standard (AES)**, standardised by NIST as FIPS 197 [4]. AES operates on 128-bit blocks of data and supports key sizes of 128, 192, or 256 bits. In practice, AES is almost always used in a *mode of operation* that handles messages longer than one block and provides additional security properties.

The most important mode for us is **AES-GCM** (Galois/Counter Mode). AES-GCM is an AEAD scheme, meaning it provides:

1. **Confidentiality** — an eavesdropper cannot read the plaintext.
2. **Integrity** — any modification to the ciphertext is detected.
3. **Authenticity of associated data** — unencrypted headers (like packet metadata) are also protected from tampering.

AES-GCM requires a **nonce** (a number used once). If you reuse a nonce with the same key, the security guarantees collapse entirely — this is one of the most common implementation mistakes in cryptography. Each encryption operation must use a unique nonce.

**Quantum impact:** AES is a symmetric algorithm. As discussed in Phase 1, Grover's algorithm effectively halves the security level. AES-256 retains a 128-bit security level post-quantum, which is considered sufficient. AES itself does not need to be replaced — only the key exchange mechanisms that deliver the AES key to both parties [5].

### 1.2 Asymmetric encryption — the mailbox analogy

Asymmetric (public-key) cryptography solves the key-distribution problem. Think of a mailbox: anyone can drop a letter through the slot (encrypt with the public key), but only the person with the mailbox key can open it and read the letters (decrypt with the private key).

The two most important asymmetric systems in use today are:

- **RSA** — security based on the difficulty of factoring large numbers.
- **Elliptic Curve Cryptography (ECC)** — security based on the discrete logarithm problem over elliptic curves.

Both are broken by Shor's algorithm on a sufficiently powerful quantum computer, as described in Phase 1.

---

## 2. Roles in a Cryptographic System

Asymmetric and symmetric primitives are combined to serve three distinct roles:

### 2.1 Key exchange

**What it does:** Allows Alice and Bob to agree on a shared secret key over a public channel, even if Eve is listening.

**How it works (Diffie-Hellman, conceptual):** Imagine Alice and Bob each pick a secret colour of paint. They agree publicly on a common base colour. Each mixes their secret colour with the base and sends the mixture to the other person. Each then mixes the received mixture with their own secret colour. Both arrive at the same combined colour — but Eve, who saw only the two mixtures, cannot easily determine the final colour because unmixing paint is hard.

In mathematical terms, classical Diffie-Hellman works as follows. Alice and Bob agree on a large prime *p* and a generator *g*. Alice picks a secret number *a* and sends *g^a mod p* to Bob. Bob picks a secret number *b* and sends *g^b mod p* to Alice. Alice computes *(g^b)^a mod p* and Bob computes *(g^a)^b mod p*. These are equal because *(g^b)^a = g^(ab) = (g^a)^b*. Eve sees *g^a mod p* and *g^b mod p* but cannot efficiently compute *g^(ab) mod p* without solving the discrete logarithm problem [6].

**X25519** is a modern, high-performance variant of Diffie-Hellman using the elliptic curve Curve25519. It produces a 32-byte shared secret and is the default key exchange in many modern protocols [2].

**Post-exchange step — HKDF:** The raw shared secret from Diffie-Hellman is not directly suitable as an encryption key. It may have non-uniform randomness or be the wrong length. HKDF (HMAC-based Key Derivation Function) takes this raw material and derives one or more cryptographically strong keys of the desired length [1]. HKDF has two steps:

1. **Extract** — condense the raw key material into a fixed-length pseudorandom key.
2. **Expand** — stretch that key into as many output bytes as needed.

### 2.2 Encryption

Once Alice and Bob share a symmetric key (established via key exchange), they use it to encrypt and decrypt messages with AES-GCM. This is the **hybrid encryption** model used by virtually all secure internet protocols:

1. Asymmetric key exchange (e.g., X25519) → shared secret.
2. Key derivation (HKDF) → AES key.
3. Symmetric encryption (AES-GCM) → ciphertext.

RSA can also be used directly for encryption (encrypting a short message or a symmetric key with the recipient's public key), though this is less common in modern protocols.

### 2.3 Digital signatures

**What they do:** Let Alice prove that she authored a message and that no one has tampered with it.

**Analogy:** Think of a wax seal on a letter. Only the person with the seal (private key) can stamp it, but anyone can look at the stamp and verify it matches the known seal design (public key). If the seal is broken, you know the letter was tampered with.

RSA can produce signatures: Alice computes a hash of the message, then "encrypts" that hash with her *private* key. Anyone with her public key can "decrypt" it and check that the hash matches. The PSS padding scheme adds randomness to make this provably secure [3].

ECC also has signature algorithms: ECDSA (Elliptic Curve Digital Signature Algorithm) and EdDSA (Edwards-Curve Digital Signature Algorithm, as used in Ed25519).

---

## 3. Modular Arithmetic — "Clock Arithmetic"

Modular arithmetic is essential for understanding RSA and Diffie-Hellman. It works like a clock: the numbers wrap around after reaching a certain value.

On a 12-hour clock, if it is 10 o'clock and you wait 5 hours, the time becomes 3 o'clock — not 15. In mathematical notation:

$$
10 + 5 \equiv 3 \pmod{12}
$$

The symbol ≡ means "is congruent to" and "mod 12" means "on a clock of size 12." More formally, *a ≡ b (mod m)* means that *a* and *b* have the same remainder when divided by *m*.

Key properties:

- **(a + b) mod m = ((a mod m) + (b mod m)) mod m**
- **(a × b) mod m = ((a mod m) × (b mod m)) mod m**

These properties allow us to keep numbers small during intermediate steps of RSA computations — essential when working with numbers hundreds of digits long.

**Example:** Compute 7³ mod 11.

$$
7^3 = 343 \qquad 343 \div 11 = 31 \text{ remainder } 2 \qquad \text{so } 7^3 \equiv 2 \pmod{11}
$$

Or, reducing as we go:

$$
7^2 = 49 \equiv 5 \pmod{11} \qquad 5 \times 7 = 35 \equiv 2 \pmod{11}
$$

Both approaches give the same answer: 2.

---

## 4. RSA — Step by Step

RSA is the most important public-key algorithm to understand for this project, because it is the system most directly threatened by Shor's algorithm. We will walk through the entire algorithm with tiny numbers so you can verify every step by hand.

### 4.1 How RSA works (overview)

RSA has three phases:

1. **Key generation** — create a public key and a matching private key.
2. **Encryption** — anyone with the public key can encrypt a message.
3. **Decryption** — only the private key holder can recover the original message.

The security depends on the fact that the public key contains *n = p × q* (the product of two primes), and factoring *n* back into *p* and *q* is computationally infeasible for large numbers (thousands of bits). With *p* and *q*, deriving the private key is straightforward — so anyone who can factor *n* can break the system.

### 4.2 Key generation

**Step 1 — Choose two distinct prime numbers *p* and *q*.**

In real RSA these are enormous (1024+ bits each). For our example:

$$
p = 5, \quad q = 11
$$

**Step 2 — Compute the modulus *n*.**

$$
n = p \times q = 5 \times 11 = 55
$$

The modulus *n* is part of both the public and private keys. Its size determines the security level: RSA-2048 means *n* is 2048 bits long.

**Step 3 — Compute the Carmichael totient λ(n).**

The Carmichael totient function, written λ(n) (the Greek letter lambda), tells us the "cycle length" of the multiplicative group modulo *n*. For two primes, the formula is:

$$
\lambda(n) = \text{lcm}(p - 1, \, q - 1)
$$

where lcm stands for "least common multiple" — the smallest positive number that is a multiple of both inputs.

$$
p - 1 = 4, \quad q - 1 = 10 \quad \Rightarrow \quad \lambda(55) = \text{lcm}(4, 10) = 20
$$

To find lcm(4, 10): multiples of 4 are 4, 8, 12, 16, **20**, 24, … and multiples of 10 are 10, **20**, 30, … The first common value is 20.

**Step 4 — Choose the public exponent *e*.**

We need *e* such that:
- 1 < *e* < λ(n)
- *e* and λ(n) share no common factors other than 1 (i.e., gcd(*e*, λ(n)) = 1, where gcd means "greatest common divisor")

The most common choice in practice is *e* = 65537 (a prime that makes computation efficient). For our small example, let us choose:

$$
e = 3
$$

Check: gcd(3, 20) = 1 ✓ (since 20 = 4 × 5 and 3 shares no prime factors with 20).

**Step 5 — Compute the private exponent *d*.**

We need *d* such that:

$$
e \times d \equiv 1 \pmod{\lambda(n)}
$$

In other words, *d* is the *modular inverse* of *e*: when you multiply *e* by *d* and divide by λ(n), the remainder is 1.

We need: 3 × *d* ≡ 1 (mod 20). Try values:
- 3 × 1 = 3 (mod 20 = 3) ✗
- 3 × 2 = 6 ✗
- 3 × 3 = 9 ✗
- 3 × 7 = 21 (mod 20 = 1) ✓

$$
d = 7
$$

**The keys are:**

| | Value |
|---|---|
| Public key | (*n* = 55, *e* = 3) |
| Private key | (*n* = 55, *d* = 7) |

In practice, Alice publishes (*n*, *e*) and keeps *d* secret. The primes *p* and *q* are discarded after computing *d* (or stored securely).

### 4.3 Encryption

To encrypt a message *m* (which must be a number less than *n*), compute:

$$
c = m^e \mod n
$$

Let us encrypt *m* = 9:

$$
c = 9^3 \mod 55
$$

Compute step by step:

$$
9^2 = 81 \equiv 81 - 55 = 26 \pmod{55}
$$

$$
9^3 = 9^2 \times 9 = 26 \times 9 = 234
$$

$$
234 \div 55 = 4 \text{ remainder } 14 \quad \Rightarrow \quad 234 \equiv 14 \pmod{55}
$$

$$
c = 14
$$

The ciphertext 14 is sent to Alice. Anyone intercepting it sees only 14 and the public key (55, 3). To recover *m* = 9, they would need to compute the *e*-th root modulo *n*, which requires knowing the factorisation of *n*.

### 4.4 Decryption

To decrypt, compute:

$$
m = c^d \mod n
$$

$$
m = 14^7 \mod 55
$$

This is a larger computation, so let us use repeated squaring (a standard trick for efficient modular exponentiation):

$$
14^1 \equiv 14 \pmod{55}
$$

$$
14^2 = 196 \equiv 196 - 3 \times 55 = 196 - 165 = 31 \pmod{55}
$$

$$
14^4 = (14^2)^2 = 31^2 = 961 \equiv 961 - 17 \times 55 = 961 - 935 = 26 \pmod{55}
$$

Now combine: 7 = 4 + 2 + 1, so:

$$
14^7 = 14^4 \times 14^2 \times 14^1 \equiv 26 \times 31 \times 14 \pmod{55}
$$

$$
26 \times 31 = 806 \equiv 806 - 14 \times 55 = 806 - 770 = 36 \pmod{55}
$$

$$
36 \times 14 = 504 \equiv 504 - 9 \times 55 = 504 - 495 = 9 \pmod{55}
$$

$$
m = 9 \quad \checkmark
$$

We recovered the original message. The decryption works because of a deep mathematical result (Euler's theorem) that guarantees *m^(ed) ≡ m (mod n)* whenever *ed ≡ 1 (mod λ(n))*.

### 4.5 Why RSA is broken by quantum computers

The security of RSA depends on the attacker not knowing *p* and *q*. The public key exposes *n = pq*. If an attacker can factor *n* (find *p* and *q*), they can recompute λ(n) and then *d*, and decrypt everything.

With classical computers, factoring a 2048-bit *n* would take longer than the age of the universe. Shor's algorithm on a sufficiently powerful quantum computer does it in polynomial time [5][7].

---

## 5. Elliptic Curve Cryptography and X25519

Elliptic Curve Cryptography (ECC) achieves the same security as RSA with dramatically smaller keys. A 256-bit ECC key provides roughly the same security as a 3072-bit RSA key [8].

An elliptic curve (for cryptographic purposes) is a set of points *(x, y)* satisfying an equation of the form:

$$
y^2 = x^3 + ax + b
$$

defined over a finite field (modular arithmetic with a prime number). The points on this curve form a mathematical group: you can "add" two points together according to a geometric rule and get another point on the curve. Repeatedly adding a point to itself is called *scalar multiplication*: *kP* means "add the point *P* to itself *k* times."

The **Elliptic Curve Discrete Logarithm Problem (ECDLP)** is: given points *P* and *Q = kP*, find *k*. On classical computers, this is computationally infeasible for large curves. Shor's algorithm (adapted for elliptic curves) solves it efficiently.

### X25519 key exchange

X25519 is a Diffie-Hellman key exchange built on Curve25519. The protocol:

1. Alice generates a random 32-byte private key *a* and computes her public key *A = aG*, where *G* is a fixed base point on the curve.
2. Bob generates a random 32-byte private key *b* and computes *B = bG*.
3. Alice and Bob exchange public keys (*A* and *B*).
4. Alice computes the shared secret *S = aB = a(bG)*.
5. Bob computes *S = bA = b(aG)*.
6. Both arrive at the same point *S = abG*.

Eve sees *A* and *B* but cannot compute *S* without solving the ECDLP.

In Python, using the `cryptography` library [2]:

```python
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey

alice_private = X25519PrivateKey.generate()
alice_public = alice_private.public_key()

bob_private = X25519PrivateKey.generate()
bob_public = bob_private.public_key()

alice_shared = alice_private.exchange(bob_public)
bob_shared = bob_private.exchange(alice_public)

assert alice_shared == bob_shared  # both computed the same 32-byte secret
```

### From shared secret to encryption key — HKDF

The raw 32-byte output of X25519 should not be used directly as an AES key. Instead, pass it through HKDF [1]:

```python
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes

hkdf = HKDF(
    algorithm=hashes.SHA256(),
    length=32,
    salt=None,
    info=b"quantum-crypto-tutorial",
)
aes_key = hkdf.derive(alice_shared)
```

The `info` parameter is application-specific context that binds the derived key to a particular purpose, preventing keys derived for different uses from colliding.

---

## 6. Symmetric Encryption with AES-GCM

Once both parties have an AES key, they can encrypt messages:

```python
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

key = aes_key  # 32 bytes from HKDF
nonce = os.urandom(12)  # 96-bit nonce, MUST be unique per message

aesgcm = AESGCM(key)
plaintext = b"Hello from the quantum cryptography tutorial!"
associated_data = b"phase-02-example"

ciphertext = aesgcm.encrypt(nonce, plaintext, associated_data)
recovered = aesgcm.decrypt(nonce, ciphertext, associated_data)

assert recovered == plaintext
```

Key points:

- The **nonce** must never repeat for the same key. A common approach is to use a counter or a random 96-bit value (the chance of collision is negligible for reasonable message counts).
- **Associated data** is authenticated but not encrypted. It is visible to anyone, but any modification is detected during decryption (which raises an exception).
- AES-GCM appends a 128-bit *authentication tag* to the ciphertext. Decryption verifies this tag before returning plaintext. If verification fails, no plaintext is returned — this prevents an attacker from tricking the receiver with modified ciphertext.

---

## 7. Digital Signatures — RSA-PSS

A digital signature allows Alice to sign a message so that anyone can verify it came from her and was not altered.

**RSA-PSS** (Probabilistic Signature Scheme) works as follows:

1. Alice computes a hash (e.g., SHA-256) of the message.
2. She applies PSS padding to the hash — this introduces randomness so that signing the same message twice produces different signatures.
3. She "encrypts" the padded hash with her **private** key: *signature = padded_hash^d mod n*.
4. She sends the message and signature.
5. Bob "decrypts" the signature with Alice's **public** key: *recovered_hash = signature^e mod n*.
6. Bob checks that the recovered hash matches the hash of the received message.

If the hashes match, the signature is valid. If the message was altered in transit, the hashes will not match. If someone without Alice's private key tried to forge the signature, the decryption step would produce garbage.

---

## 8. Putting It All Together — The Hybrid Model

In a typical secure connection (like HTTPS/TLS), all these pieces combine:

```
1. Key exchange     Alice and Bob run X25519 (or RSA key transport)
                    → raw shared secret

2. Key derivation   HKDF(shared_secret) → AES-256 key

3. Encryption       AES-GCM(key, nonce, plaintext) → ciphertext
                    (used for all subsequent messages)

4. Signatures       Server presents a certificate signed with RSA-PSS
                    or ECDSA, proving its identity
```

The asymmetric parts (steps 1 and 4) are computationally expensive but only run once per connection. The symmetric part (step 3) is very fast and handles the bulk data.

**Quantum vulnerability map:**

| Component | Algorithm | Quantum threat | Replacement |
|-----------|-----------|---------------|-------------|
| Key exchange | X25519 / DH | Broken by Shor | ML-KEM (FIPS 203) |
| Signatures | RSA-PSS / ECDSA | Broken by Shor | ML-DSA (FIPS 204) / SLH-DSA (FIPS 205) |
| Bulk encryption | AES-256-GCM | Weakened by Grover (but still safe at 128-bit level) | No replacement needed |
| Key derivation | HKDF | Not directly threatened | No replacement needed |

---

## 9. Padding Schemes — OAEP and PSS

Raw "textbook RSA" (computing *m^e mod n* directly) is insecure in practice because it is deterministic — encrypting the same message twice produces the same ciphertext, which leaks information. Padding schemes fix this.

### OAEP (Optimal Asymmetric Encryption Padding)

OAEP is used for RSA encryption. Before computing *m^e mod n*, the message is transformed:

1. A random seed is generated.
2. The message and seed are mixed through a series of hash-function-based operations.
3. The result is a padded message that looks random, even for identical inputs.

This ensures that encrypting the same plaintext twice produces different ciphertexts, and prevents several mathematical attacks on textbook RSA [3].

### PSS (Probabilistic Signature Scheme)

PSS serves the same purpose for RSA signatures. It adds randomness to the signing process so that signing the same message twice yields different signatures. The randomness does not weaken security — it strengthens it by making the scheme provably secure under standard assumptions [3].

Both OAEP and PSS are specified in RFC 8017 (PKCS #1 v2.2) [3].

---

## 10. Worked Example — Full RSA Walkthrough with p = 5, q = 11

This section consolidates the RSA example from Section 4 into a single self-contained walkthrough that you can use as a reference.

**Given:** p = 5, q = 11.

| Step | Operation | Result |
|------|-----------|--------|
| 1 | n = p × q | **55** |
| 2 | λ(n) = lcm(p−1, q−1) = lcm(4, 10) | **20** |
| 3 | Choose e: gcd(e, 20) = 1, pick e = 3 | **e = 3** |
| 4 | Find d: 3d ≡ 1 (mod 20), so d = 7 | **d = 7** |
| 5 | Public key: (n, e) = (55, 3) | — |
| 6 | Private key: (n, d) = (55, 7) | — |
| 7 | Encrypt m = 9: c = 9³ mod 55 = 729 mod 55 | **c = 14** |
| 8 | Decrypt c = 14: m = 14⁷ mod 55 | **m = 9** ✓ |

**Verification of step 7 in Python:**

```python
p, q = 5, 11
n = p * q                    # 55
e, d = 3, 7

m = 9
c = pow(m, e, n)             # pow(base, exp, mod) does modular exponentiation
print(f"Ciphertext: {c}")    # 14

recovered = pow(c, d, n)
print(f"Recovered:  {recovered}")  # 9
assert recovered == m
```

Python's built-in `pow(base, exp, mod)` performs modular exponentiation efficiently — the same repeated-squaring technique we used by hand.

**Why can't Eve decrypt?**

Eve knows the public key (55, 3) and the ciphertext 14. She needs to find *m* such that *m³ ≡ 14 (mod 55)*. Without knowing p = 5 and q = 11, she cannot compute λ(55) = 20, and therefore cannot find d = 7. With our tiny numbers she could factor 55 instantly, but with a 2048-bit *n* (a number with about 617 decimal digits), classical factoring is infeasible.

---

## Self-Check Questions

1. **Symmetric vs asymmetric:** Explain in your own words why almost all secure internet communication uses *both* symmetric and asymmetric cryptography rather than one or the other.

2. **RSA by hand:** Using the keys from our worked example (n = 55, e = 3, d = 7), encrypt the message m = 2 and then decrypt the result. Show your work.

3. **Nonce reuse:** Why is it critical that a nonce is never reused with the same AES-GCM key? What could an attacker learn if two messages were encrypted with the same key and nonce?

4. **HKDF purpose:** After an X25519 key exchange produces a 32-byte shared secret, why do we pass it through HKDF instead of using it directly as an AES key?

5. **Quantum vulnerability:** For each of the following, state whether it is broken, weakened, or unaffected by quantum computers: (a) AES-256, (b) RSA-2048, (c) X25519, (d) HKDF, (e) SHA-256.

---

## References

- [1] RFC 5869 — HMAC-based Extract-and-Expand Key Derivation Function (HKDF). https://datatracker.ietf.org/doc/html/rfc5869
- [2] Python `cryptography` library — X25519. https://cryptography.io/en/latest/hazmat/primitives/asymmetric/x25519/
- [3] RFC 8017 — PKCS #1: RSA Cryptography Specifications Version 2.2. https://datatracker.ietf.org/doc/html/rfc8017
- [4] FIPS 197 — Advanced Encryption Standard (AES). https://csrc.nist.gov/pubs/fips/197/final
- [5] NIST Post-Quantum Cryptography Project. https://csrc.nist.gov/projects/post-quantum-cryptography
- [6] W. Diffie and M. Hellman, "New Directions in Cryptography," IEEE Transactions on Information Theory, 1976.
- [7] P. Shor, "Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer," 1995. https://arxiv.org/abs/quant-ph/9508027
- [8] Girls in Quantum — Classical vs Quantum Cryptography. https://girlsinquantum.com/classical-vs-quantum-cryptography/

---

*Previous phase: [Phase 1 — Orientation](phase_01_orientation.md)*
*Next phase: [Phase 3 — Quantum Computing Basics](phase_03_quantum_basics.md)*
