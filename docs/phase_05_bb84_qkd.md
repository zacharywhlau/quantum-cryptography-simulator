# Phase 5: BB84 Quantum Key Distribution Protocol

**Estimated time:** 12--15 hours

## Objective

Understand the BB84 protocol for distributing secret keys using quantum mechanics. Learn how two parties (Alice and Bob) can establish a shared key whose security is guaranteed by the laws of physics rather than computational hardness, and why an eavesdropper (Eve) cannot intercept the key without being detected.

## Prerequisites

- **Phase 0 -- Prerequisites:** basic probability, Python/NumPy.
- **Phase 3 -- Quantum Computing Basics:** qubit state vectors, the Hadamard gate, measurement, collapse, the Born rule.
- **Phase 4 -- Quantum Threats:** why classical public-key distribution is vulnerable to quantum computers (motivation for QKD).

---

## Key Terms Glossary

| Term | Short Definition |
|------|-----------------|
| **Quantum Key Distribution (QKD)** | A family of protocols that use quantum mechanics to let two parties share a secret key, with security based on physics rather than mathematical hardness. |
| **BB84** | The first QKD protocol, proposed by Charles Bennett and Gilles Brassard in 1984 [1]. |
| **Rectilinear basis (Z basis)** | The standard measurement basis using states \|0⟩ and \|1⟩. Also called the "computational basis." |
| **Diagonal basis (X basis)** | A measurement basis using states \|+⟩ and \|−⟩, rotated 45° from the Z basis. |
| **\|+⟩ state** | The equal superposition (1/√2)(\|0⟩ + \|1⟩). Represents bit value 0 in the X basis. |
| **\|−⟩ state** | The equal superposition (1/√2)(\|0⟩ − \|1⟩). Represents bit value 1 in the X basis. |
| **Conjugate bases** | Two bases that are maximally "incompatible": measuring a state prepared in one basis using the other gives a completely random result. Z and X are conjugate. |
| **Encoding a bit in a basis** | Choosing a basis and mapping bit value 0 to one state and bit value 1 to the other. |
| **Sifting** | The step where Alice and Bob publicly announce which basis they used for each qubit and discard qubits where their bases disagreed. |
| **Sifted key** | The subset of bits remaining after sifting, where Alice and Bob used the same basis. |
| **Quantum Bit Error Rate (QBER)** | The fraction of sifted-key bits where Alice's and Bob's values disagree. A high QBER signals eavesdropping. |
| **Eavesdropper (Eve)** | An adversary who tries to learn the key by intercepting qubits in transit. |
| **Intercept-resend attack** | Eve measures each qubit and sends a new qubit to Bob based on her result. |
| **No-cloning theorem** | A fundamental law of quantum mechanics: it is impossible to create an exact copy of an unknown quantum state. |
| **Measurement disturbance** | Measuring a quantum state in the wrong basis irreversibly changes it, introducing detectable errors. |
| **Reconciliation** | An error-correction step performed over a public channel to fix remaining bit errors in the sifted key. |
| **Privacy amplification** | A procedure that shortens the key to eliminate any partial information Eve might have gained. |
| **Authenticated classical channel** | A public communication channel where messages cannot be tampered with (but can be overheard). Required for the classical steps of BB84. |

---

## 5.1 The Key Distribution Problem

In Phase 2, we learned that symmetric encryption (like AES) is fast and secure, but requires both parties to share a secret key in advance. The central question is: **how do Alice and Bob establish that shared key if they have never met?**

Classically, this is solved by public-key cryptography (RSA, Diffie-Hellman). But as Phase 4 showed, Shor's algorithm will break these systems once a large quantum computer exists. We need an alternative.

**Quantum Key Distribution** (QKD) is that alternative. Instead of relying on the computational difficulty of a math problem, QKD relies on the *physical laws governing quantum mechanics*. Even a quantum computer cannot violate the laws of physics, so QKD remains secure regardless of an attacker's computational power [1][2].

---

## 5.2 The Two Bases of BB84

BB84 uses two measurement bases. A **basis** is a pair of orthogonal qubit states that together span the qubit's state space.

### Rectilinear basis (Z basis)

The **rectilinear basis**, also called the **Z basis** or **computational basis**, uses the states we already know:

| Bit value | State | Vector |
|-----------|-------|--------|
| 0 | \|0⟩ | (1, 0)ᵀ |
| 1 | \|1⟩ | (0, 1)ᵀ |

These are the "standard" qubit states. A measurement in the Z basis always gives a definite 0 or 1 for a qubit prepared in this basis.

### Diagonal basis (X basis)

The **diagonal basis**, also called the **X basis**, uses two states that are equal superpositions:

| Bit value | State | Formula | Vector |
|-----------|-------|---------|--------|
| 0 | \|+⟩ | (1/√2)(\|0⟩ + \|1⟩) | (1/√2, 1/√2)ᵀ |
| 1 | \|−⟩ | (1/√2)(\|0⟩ − \|1⟩) | (1/√2, −1/√2)ᵀ |

The state \|+⟩ is the equal superposition with both amplitudes positive. The state \|−⟩ is the equal superposition where the amplitude for \|1⟩ is negative. Both are produced by applying the Hadamard gate: H\|0⟩ = \|+⟩ and H\|1⟩ = \|−⟩ (recall Phase 3, Section 3.3.3).

### Conjugate bases and incompatibility

The Z and X bases are **conjugate bases**. This means they are maximally incompatible: if you prepare a qubit in one basis and measure it in the other, the outcome is completely random (50/50), regardless of which state was prepared.

Concretely:

- Prepare \|0⟩ (Z basis, bit = 0) and measure in X basis → get \|+⟩ or \|−⟩ each with probability 50%. You learn nothing about the original bit.
- Prepare \|+⟩ (X basis, bit = 0) and measure in Z basis → get \|0⟩ or \|1⟩ each with probability 50%. Again, no information.

This incompatibility is the engine of BB84's security.

---

## 5.3 The BB84 Protocol Step by Step

The protocol involves two parties: **Alice** (sender) and **Bob** (receiver), communicating over two channels:

1. A **quantum channel** (e.g., an optical fibre) for sending qubits.
2. An **authenticated classical channel** (e.g., a phone line) for public discussion. "Authenticated" means Eve can listen but cannot alter messages.

### Step 1: Bit and basis generation (Alice)

Alice generates two random sequences, each of length n:
- A sequence of **random bits**: b₁, b₂, ..., bₙ (each 0 or 1).
- A sequence of **random basis choices**: each is either Z (rectilinear) or X (diagonal).

### Step 2: Qubit preparation and transmission (Alice → Bob)

For each bit bᵢ and basis choice, Alice prepares the corresponding qubit state:

| Bit | Basis | Qubit State |
|-----|-------|-------------|
| 0 | Z | \|0⟩ |
| 1 | Z | \|1⟩ |
| 0 | X | \|+⟩ |
| 1 | X | \|−⟩ |

Alice sends each qubit to Bob through the quantum channel, one at a time.

### Step 3: Measurement (Bob)

Bob independently generates his own random sequence of basis choices (Z or X). For each received qubit, Bob measures in his chosen basis.

- If Bob's basis **matches** Alice's basis: Bob's measurement result equals Alice's bit with certainty (in the ideal, noiseless case).
- If Bob's basis **does not match** Alice's basis: Bob's result is completely random (50/50), independent of Alice's bit.

### Step 4: Sifting (public classical channel)

After all qubits have been sent and measured, Alice and Bob publicly announce their basis choices (but NOT their bit values or measurement results). They compare bases for each position and **discard** every bit where their bases disagreed.

The remaining bits, where they used the same basis, form the **sifted key**. On average, their bases agree about half the time, so the sifted key is roughly n/2 bits long.

### Step 5: Error estimation (public classical channel)

Alice and Bob randomly select a small subset of sifted-key bits and publicly compare their values. This reveals the **Quantum Bit Error Rate** (QBER) -- the fraction of bits where their values disagree.

- In a perfect channel with no eavesdropper, QBER = 0.
- Noise in the quantum channel introduces a small QBER (typically 1--5% in real systems).
- An eavesdropper introduces additional errors, raising the QBER.

If the QBER exceeds a security threshold (typically around 11% for BB84), Alice and Bob abort the protocol, concluding that the channel is compromised.

### Step 6: Reconciliation (error correction)

The remaining sifted-key bits (after removing the subset used for error estimation) still contain some errors due to channel noise. Alice and Bob perform **reconciliation** -- an error-correction procedure conducted over the public classical channel. Standard techniques (such as Cascade or LDPC codes) allow them to correct errors without revealing the key to Eve. Some information is leaked during reconciliation (parity bits), but this is accounted for in the next step.

### Step 7: Privacy amplification

Even after sifting and error correction, Eve may have gained partial information about some bits (from eavesdropping and from the public error-correction discussion). **Privacy amplification** is a procedure that takes the reconciled key and shortens it using a hash function. The output is a shorter key about which Eve has essentially zero information, as quantified by information-theoretic bounds [1][3].

The final result is a shared secret key that Alice and Bob can use for symmetric encryption (e.g., AES-256, as recommended in Phase 4).

---

## 5.4 Why BB84 Is Secure: The No-Cloning Theorem and Measurement Disturbance

### The no-cloning theorem

The **no-cloning theorem** states that it is impossible to create an exact, independent copy of an arbitrary unknown quantum state [2]. This is a proven theorem of quantum mechanics, not a technological limitation. No future technology can circumvent it.

**Analogy:** The no-cloning theorem is like the fact that you cannot photocopy a snowflake -- the act of touching it melts it. More precisely, the delicate quantum information encoded in a qubit's amplitudes and phases cannot be duplicated without already knowing what the state is.

This matters for BB84 because Eve cannot simply copy each qubit in transit, forward the original to Bob, and measure her copy at leisure. She must interact with the original qubit, and doing so changes it.

### Measurement disturbance

When Eve intercepts a qubit and measures it, she causes **collapse** (Phase 3, Section 3.9). If Eve guesses the wrong basis, her measurement result is random, and the qubit she sends on to Bob is in a different state from what Alice sent. This introduces errors that Alice and Bob can detect.

Concretely, consider a qubit Alice prepared as \|+⟩ (X basis, bit = 0). If Eve measures in the Z basis, she gets \|0⟩ or \|1⟩ with equal probability (say she gets \|0⟩). She then sends \|0⟩ to Bob. If Bob measures in the X basis (matching Alice), he gets \|+⟩ or \|−⟩ with equal probability instead of the guaranteed \|+⟩ he would have gotten without Eve. Eve has introduced a 50% error rate on bits where she guesses the wrong basis.

Since Eve must guess the basis for each qubit (she does not know Alice's choices), she guesses wrong about half the time. On those bits, she introduces a 50% error rate. Overall, the expected QBER from an intercept-resend attack is (1/2) × (1/2) = 25% -- far above the 11% threshold, and easily detected.

---

## 5.5 The Intercept-Resend Attack in Detail

The **intercept-resend attack** is the simplest eavesdropping strategy. Eve intercepts every qubit, measures it in a randomly chosen basis, and sends a new qubit to Bob prepared in the state she measured.

Let us trace the logic for a single qubit where Alice uses the X basis and sends \|+⟩ (bit = 0):

1. **Eve intercepts.** She randomly picks basis Z and measures the qubit.
2. **Eve's measurement.** \|+⟩ measured in Z gives \|0⟩ with probability 1/2 and \|1⟩ with probability 1/2. Suppose she gets \|0⟩.
3. **Eve sends \|0⟩ to Bob.**
4. **Bob measures.** Bob picks basis X (matching Alice). He measures \|0⟩ in the X basis: gets \|+⟩ (bit 0) with probability 1/2 or \|−⟩ (bit 1) with probability 1/2.
5. **Result.** There is a 50% chance Bob gets the wrong bit (1 instead of 0).

When Eve happens to guess the correct basis, she gets the correct bit and sends the correct state to Bob, causing no error. She guesses correctly 50% of the time.

Combining: QBER from intercept-resend = P(Eve wrong basis) × P(Bob wrong bit | Eve wrong basis) = (1/2)(1/2) = 25%.

---

## 5.6 Worked Example: A Complete 8-Bit BB84 Round

This example traces 8 qubits through the full protocol, including an eavesdropper (Eve) on 4 of them.

### Setup

- Alice generates 8 random bits and 8 random basis choices.
- Bob generates 8 random basis choices.
- Eve intercepts qubits 2, 4, 6, and 7 (positions are 0-indexed) and performs an intercept-resend attack with random basis choices.

### The Complete Table

| Pos | Alice bit | Alice basis | Qubit sent | Eve present? | Eve basis | Eve result | State after Eve | Bob basis | Bob result | Basis match? | Kept bit |
|-----|-----------|-------------|------------|-------------|-----------|------------|-----------------|-----------|------------|-------------|----------|
| 0 | 1 | Z | \|1⟩ | No | — | — | \|1⟩ | Z | 1 | Yes | 1 |
| 1 | 0 | X | \|+⟩ | No | — | — | \|+⟩ | Z | 0 | No | — |
| 2 | 1 | X | \|−⟩ | Yes | Z | 1 | \|1⟩ | X | 1 | Yes | 1* |
| 3 | 0 | Z | \|0⟩ | No | — | — | \|0⟩ | X | 1 | No | — |
| 4 | 1 | Z | \|1⟩ | Yes | X | 0 | \|+⟩ | Z | 0 | Yes | 0* |
| 5 | 0 | Z | \|0⟩ | No | — | — | \|0⟩ | Z | 0 | Yes | 0 |
| 6 | 1 | X | \|−⟩ | Yes | X | 1 | \|−⟩ | X | 1 | Yes | 1 |
| 7 | 0 | X | \|+⟩ | Yes | Z | 0 | \|0⟩ | Z | 0 | No | — |

*Asterisk (\*) marks bits corrupted by Eve's eavesdropping.

### Step-by-step walkthrough

**Position 0:** Alice encodes bit 1 in the Z basis → sends \|1⟩. No eavesdropper. Bob measures in Z basis → gets 1. Bases match → keep bit. Value: 1. Correct.

**Position 1:** Alice encodes bit 0 in the X basis → sends \|+⟩. No eavesdropper. Bob measures in Z basis → gets 0 or 1 randomly (say 0). Bases do not match → discard.

**Position 2:** Alice encodes bit 1 in the X basis → sends \|−⟩. Eve intercepts, measures in Z basis. The state \|−⟩ = (1/√2)(\|0⟩ − \|1⟩) measured in Z gives \|0⟩ or \|1⟩ with probability 1/2 each. Eve gets \|1⟩ and sends \|1⟩ to Bob. Bob measures in X basis (matches Alice). He measures \|1⟩ in X: gets \|+⟩ (bit 0) or \|−⟩ (bit 1) with probability 1/2 each. Say he gets \|−⟩ (bit 1). Bases match → keep bit. Value: 1. **Correct by luck** (Eve happened to get a result that still gave the right answer). However, Eve's interference *could* have flipped this bit -- the 50% chance just happened to go Alice's way.

**Position 3:** Alice encodes bit 0 in Z basis → sends \|0⟩. Bob measures in X basis → random result (say 1). Bases do not match → discard.

**Position 4:** Alice encodes bit 1 in Z basis → sends \|1⟩. Eve intercepts, measures in X basis. The state \|1⟩ measured in X gives \|+⟩ (bit 0) or \|−⟩ (bit 1) with probability 1/2 each. Eve gets \|+⟩ (bit 0) and sends \|+⟩ to Bob. Bob measures in Z basis (matches Alice). He measures \|+⟩ in Z: gets \|0⟩ or \|1⟩ with probability 1/2 each. Say he gets \|0⟩ (bit 0). Bases match → keep bit. Value: 0. **Error!** Alice sent bit 1, Bob got bit 0. Eve caused this by measuring in the wrong basis.

**Position 5:** Alice encodes bit 0 in Z basis → sends \|0⟩. No eavesdropper. Bob measures in Z basis → gets 0. Bases match → keep bit. Value: 0. Correct.

**Position 6:** Alice encodes bit 1 in X basis → sends \|−⟩. Eve intercepts, measures in X basis (matches Alice). Eve gets \|−⟩ (bit 1) and sends \|−⟩ to Bob. Bob measures in X basis (matches Alice). Gets \|−⟩ (bit 1). Bases match → keep bit. Value: 1. **Correct -- Eve guessed the right basis**, so she did not disturb the qubit.

**Position 7:** Alice encodes bit 0 in X basis → sends \|+⟩. Eve intercepts, measures in Z basis. Gets \|0⟩ (say). Sends \|0⟩ to Bob. Bob measures in Z basis. Gets \|0⟩ (bit 0). Bases do not match (Alice: X, Bob: Z) → discard.

### Sifted key

The positions where Alice and Bob used the same basis are: 0, 2, 4, 5, 6.

| Position | Alice bit | Bob bit | Match? |
|----------|-----------|---------|--------|
| 0 | 1 | 1 | Yes |
| 2 | 1 | 1 | Yes |
| 4 | 1 | 0 | **No** |
| 5 | 0 | 0 | Yes |
| 6 | 1 | 1 | Yes |

### Computing the QBER

Out of 5 sifted-key bits, 1 disagrees (position 4).

$$
\text{QBER} = \frac{\text{number of disagreements}}{\text{number of sifted bits}} = \frac{1}{5} = 20\%
$$

A QBER of 20% is well above the typical security threshold of ~11%. Alice and Bob would conclude that an eavesdropper is present and abort the protocol.

### What if Eve were absent?

Without Eve, all sifted-key bits would agree (QBER = 0% in the ideal case). In a real system with channel noise, QBER might be 2--5%, safely below the threshold. The high QBER is the signature of eavesdropping.

---

## 5.7 Reconciliation and Privacy Amplification

After sifting and error estimation, two more steps are needed to produce a usable key.

### Reconciliation (error correction)

Even without an eavesdropper, real quantum channels introduce noise (photon loss, detector dark counts, alignment drift). The sifted key will have some bit errors. **Reconciliation** is an error-correction procedure run over the public classical channel.

The most well-known reconciliation protocol is **Cascade**: Alice and Bob iteratively compare parities (even/odd sums) of random subsets of their bits and use binary search to locate and correct disagreements. More modern protocols use Low-Density Parity-Check (LDPC) codes for higher efficiency.

During reconciliation, some information about the key is leaked (the parity values are public). This leakage is carefully bounded and compensated for in the next step.

### Privacy amplification

After reconciliation, Alice and Bob hold identical keys, but Eve may have partial information from:
1. Qubits she intercepted.
2. Parity information disclosed during reconciliation.

**Privacy amplification** removes Eve's information by applying a hash function (chosen from a family of universal hash functions) that compresses the reconciled key into a shorter final key. The compression ratio is determined by an upper bound on Eve's information. After privacy amplification, Eve's expected information about the final key is negligibly small -- provably less than any desired threshold [1][3].

**Analogy:** Imagine you have a 1,000-page book, and you suspect someone has read 100 pages (but you don't know which ones). Privacy amplification is like distilling the entire book into a 50-page summary that can only be constructed from the *complete* book. Anyone who missed even a few pages cannot reconstruct the summary.

---

## 5.8 The Authenticated Classical Channel

BB84 requires that the public classical channel is **authenticated** -- Alice and Bob must be confident they are communicating with each other, not with Eve impersonating one of them.

Why? Without authentication, Eve could mount a "man-in-the-middle" attack: she runs separate BB84 sessions with Alice and Bob, establishing one key with Alice and a different key with Bob, then relays encrypted messages between them. Neither Alice nor Bob would detect the eavesdropper.

Authentication requires a small amount of pre-shared secret key (or a trusted public-key infrastructure). This is a fundamental limitation of BB84: it does not create a shared key from nothing; it *expands* a short pre-shared key into a much longer one. In practice, a small initial key can be pre-shared by trusted courier, and then BB84 continuously generates fresh key material [1].

---

## 5.9 Putting It All Together: BB84 Protocol Summary

```
Alice                              Quantum Channel                     Bob
  |                                                                      |
  |-- 1. Generate random bits and bases                                  |
  |                                                                      |
  |-- 2. Prepare qubits ------ send qubits ------>  3. Measure qubits --|
  |                                                  (random bases)      |
  |                                                                      |
  |<============= Authenticated Classical Channel =====================>|
  |                                                                      |
  |-- 4. Announce bases -------- compare -------->  4. Announce bases --|
  |                              (sifting)                               |
  |                                                                      |
  |-- 5. Sample subset -------- compare -------->  5. Sample subset  ---|
  |                        (estimate QBER)                               |
  |                                                                      |
  |   If QBER > threshold: ABORT (eavesdropper detected)                |
  |                                                                      |
  |-- 6. Reconciliation ---- error correct ----->  6. Reconciliation ---|
  |                                                                      |
  |-- 7. Privacy amplification ---- hash ------->  7. Privacy amp.  ----|
  |                                                                      |
  |   SHARED SECRET KEY                            SHARED SECRET KEY     |
```

---

## 5.10 Limitations and Practical Considerations

BB84 is a beautiful protocol, but real-world implementations face challenges:

1. **Distance.** Photons are lost in optical fibre. Over ~100 km, most photons are absorbed, reducing the key generation rate to near zero. Quantum repeaters (still experimental) are needed for long distances.

2. **Side-channel attacks.** Real hardware has imperfections (detector efficiency mismatch, photon-number splitting attacks on weak laser pulses). These side channels can leak information to Eve without triggering QBER checks. Countermeasures include decoy-state protocols and measurement-device-independent (MDI) QKD.

3. **Key rate.** QKD key rates (bits per second) are much lower than classical key exchange. Current systems achieve megabits per second over short distances, but rates drop sharply with distance.

4. **Authentication bootstrap.** As discussed in Section 5.8, some initial shared secret is required to authenticate the classical channel.

5. **Not a replacement for PQC.** QKD and Post-Quantum Cryptography (PQC, Phase 6) address the quantum threat differently. QKD provides information-theoretic security but requires specialised hardware and a quantum channel. PQC is software-based and runs over existing networks. Most experts recommend PQC for general-purpose use and QKD for high-security point-to-point links [2].

---

## 5.11 Summary

| Concept | Key Point |
|---------|-----------|
| BB84 | First QKD protocol; uses two conjugate bases (Z and X). |
| Security basis | No-cloning theorem + measurement disturbance → eavesdropping causes detectable errors. |
| QBER threshold | ~11% for BB84; above this, abort. |
| Intercept-resend | Eve's simplest attack; introduces ~25% QBER (well above threshold). |
| Post-processing | Sifting → error estimation → reconciliation → privacy amplification. |
| Final key | Information-theoretically secure shared secret, usable for AES encryption. |

---

## Self-Check Questions

1. **Basis incompatibility.** Alice prepares \|−⟩ (X basis, bit 1). Bob measures in the Z basis. What are the possible outcomes and their probabilities? Does Bob learn Alice's bit?

2. **Sifting fraction.** If Alice and Bob each choose Z or X with equal probability (50/50), what fraction of qubits survive sifting on average? Why?

3. **QBER calculation.** In a BB84 round with 1,000 qubits, 510 survive sifting. Of those, 12 have mismatched values. What is the QBER? Would Alice and Bob abort?

4. **No-cloning thought experiment.** Suppose Eve *could* clone qubits. Describe precisely how she would break BB84 without introducing any errors. Why does the no-cloning theorem prevent this?

5. **Privacy amplification intuition.** After reconciliation, Alice and Bob share a 256-bit key, but estimate that Eve knows at most 50 bits of information about it. After privacy amplification to a 128-bit key, approximately how much information does Eve have about the final key? (Answer: essentially zero, by the leftover hash lemma.)

---

## References

- **[1]** C. H. Bennett and G. Brassard, "Quantum Cryptography: Public Key Distribution and Coin Tossing," Proceedings of IEEE International Conference on Computers, Systems and Signal Processing, Bangalore, India, 1984, pp. 175--179.
- **[2]** Wikipedia, "BB84." [https://en.wikipedia.org/wiki/BB84](https://en.wikipedia.org/wiki/BB84)
- **[3]** ePrint 2020/1074, "A Security Proof of the BB84 Protocol." [https://eprint.iacr.org/2020/1074](https://eprint.iacr.org/2020/1074)
