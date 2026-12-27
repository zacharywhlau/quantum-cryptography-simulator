# Module 2: Quantum Key Distribution (QKD)

**Course:** Quantum Cryptography and Post-Quantum Cryptology Training  
**Estimated study time:** 4-5 hours

---

## Learning Objectives

By the end of this module you will be able to:

1. Explain why distributing secret keys over a public channel is fundamentally difficult, and how quantum physics offers a solution.
2. Describe the BB84 protocol step-by-step and calculate the Quantum Bit Error Rate (QBER) to detect eavesdropping.
3. Compare entanglement-based protocols (BBM92 and E91) with prepare-and-measure protocols.
4. Explain how decoy-state QKD and Continuous Variable QKD address practical hardware limitations.
5. Identify the major commercial QKD systems and the engineering trade-offs in fibre-optic vs free-space deployment.

---

## Key Terms Glossary

| Term | Definition |
|------|-----------|
| **Quantum Key Distribution (QKD)** | A method that uses quantum-mechanical properties to let two parties generate a shared secret key whose security is guaranteed by the laws of physics rather than computational difficulty. |
| **Key distribution problem** | The fundamental challenge of getting the same secret key to two parties (Alice and Bob) without an eavesdropper obtaining a copy. |
| **Prepare-and-measure protocol** | A QKD approach where one party (Alice) prepares quantum states and the other (Bob) measures them. BB84 is the canonical example. |
| **Entanglement-based protocol** | A QKD approach where a source produces entangled photon pairs and distributes one to each party. BBM92 and E91 are the main examples. |
| **BB84** | The first QKD protocol, proposed by Bennett and Brassard in 1984. Alice encodes bits in photon polarisation using two randomly chosen bases; Bob measures in a randomly chosen basis; they publicly compare bases and keep only the matching ones. |
| **Rectilinear basis (Z basis)** | The pair of horizontal (→, representing 0) and vertical (↑, representing 1) polarisation states. Also called the computational basis. |
| **Diagonal basis (X basis)** | The pair of +45° (↗, representing 0) and −45° (↘, representing 1) polarisation states. Also called the Hadamard basis. |
| **Sifting** | The step where Alice and Bob publicly announce which basis they used for each photon and discard all rounds where their bases did not match. |
| **Sifted key** | The shorter bit string that remains after sifting -- the bits where Alice and Bob used the same basis. |
| **Quantum Bit Error Rate (QBER)** | The fraction of sifted-key bits where Alice's and Bob's values disagree. A QBER above ~11% signals the likely presence of an eavesdropper. |
| **Eavesdropper (Eve)** | A malicious third party attempting to learn the key. In QKD, any measurement Eve performs on the quantum channel inevitably disturbs the states, raising the QBER. |
| **Intercept-resend attack** | Eve's simplest attack: intercept each photon, measure it in a randomly chosen basis, and send a fresh photon to Bob in the state she measured. This introduces a QBER of ~25%. |
| **BBM92** | A 1992 protocol by Bennett, Brassard, and Mermin. A source emits entangled Bell pairs; Alice and Bob each measure their photon in a random basis; sifting works the same as BB84. |
| **Entangled photon pair** | Two photons whose quantum states are correlated: measuring one instantly determines the outcome of measuring the other, regardless of distance. |
| **E91** | A 1991 protocol by Artur Ekert. Like BBM92 it uses entangled pairs, but security is verified by testing the Bell/CHSH inequality rather than checking QBER directly. |
| **Bell inequality** | A mathematical bound on correlations between measurements on two particles. Quantum entanglement violates this bound, proving the particles are genuinely entangled. |
| **CHSH inequality** | A specific version of the Bell inequality named after Clauser, Horne, Shimony, and Holt. The parameter S must satisfy S ≤ 2 for classical systems; quantum mechanics predicts S up to 2√2 ≈ 2.83. |
| **Bell test** | An experiment that measures the CHSH parameter S. If S > 2, classical physics cannot explain the correlations, confirming entanglement and channel security. |
| **Decoy state** | A randomly chosen intensity level (vacuum, weak, or signal) used to detect photon-number-splitting attacks in practical QKD systems that use attenuated laser pulses instead of true single photons. |
| **Photon number splitting (PNS) attack** | An attack exploiting multi-photon pulses: Eve splits off one photon from a pulse, stores it, and lets the rest pass to Bob undisturbed. She measures her copy after basis announcement. |
| **Weak coherent pulse** | The output of a standard attenuated laser, which occasionally contains 0, 1, 2, or more photons according to a Poisson distribution -- not a true single photon. |
| **Vacuum / weak / signal intensities** | The three intensity levels used in decoy-state QKD. "Vacuum" sends ~0 photons, "weak" sends a low mean photon number, and "signal" sends the normal operating intensity. |
| **Continuous Variable QKD (CV-QKD)** | A QKD approach that encodes information in the continuous amplitude and phase (quadratures) of coherent light pulses rather than in single-photon polarisation. |
| **Coherent state** | The quantum state of laser light. It is described by a complex amplitude α whose real and imaginary parts correspond to the two quadratures. |
| **Quadrature** | One of two continuous variables (X and P) describing a light field, analogous to position and momentum. In CV-QKD, Alice modulates these quadratures to encode key information. |
| **Homodyne detection** | A measurement that reads out one quadrature (X or P) of a light pulse by interfering it with a strong local oscillator laser of the same frequency. |
| **Heterodyne detection** | A measurement that reads out both quadratures (X and P) simultaneously, at the cost of added noise (each quadrature is measured with half the precision of homodyne). |
| **Gaussian modulation** | A modulation scheme where Alice draws random values for X and P from a Gaussian (normal) distribution, producing coherent states scattered around the origin in phase space. |
| **Reconciliation** | An error-correction step where Alice and Bob use an authenticated classical channel to correct discrepancies in their raw keys without revealing the key itself. |
| **Privacy amplification** | A post-processing step that shortens the reconciled key using universal hash functions, eliminating any partial information an eavesdropper may have gained. |
| **Authenticated classical channel** | A public communication channel where messages can be read by anyone but cannot be altered undetected. Alice and Bob use this channel for sifting, reconciliation, and privacy amplification. |
| **Quantum channel** | The physical medium (optical fibre or free-space path) over which quantum states (photons) are transmitted. Any interception disturbs the states. |
| **Fibre-optic QKD** | QKD conducted over optical fibres. Current practical range is ~100-300 km before photon loss becomes too severe. |
| **Free-space QKD** | QKD conducted through the atmosphere or space (e.g. via satellite). Avoids fibre loss over long distances but requires line-of-sight and clear weather. |
| **Trusted node** | An intermediate station in a QKD network that terminates one QKD link and initiates another. The node must be physically secured because it temporarily holds key material in classical form. |

---

## 1. The Key Distribution Problem

Imagine you and a colleague on the other side of the world both need the same secret password to encrypt your messages. How do you agree on that password without anyone else learning it?

This is the **key distribution problem**, one of the oldest challenges in cryptography [1]. In classical cryptography there are two well-known solutions, and both have significant drawbacks:

**Option A -- Pre-shared keys.** You meet in person before the mission and agree on a long random key. This works, but it is impractical when the two parties are far apart, when keys must be refreshed frequently, or when there are many pairs of users.

**Option B -- Public-key cryptography.** Algorithms like RSA or Diffie-Hellman let two strangers agree on a shared secret over an open channel by relying on mathematical problems (factoring large numbers, computing discrete logarithms) that are hard for classical computers. The trouble is that a sufficiently powerful quantum computer running Shor's algorithm could solve those problems in polynomial time, breaking the security entirely (this threat is covered in depth in Module 4).

**Quantum Key Distribution (QKD)** offers a fundamentally different approach. Instead of relying on computational hardness, QKD exploits the laws of quantum physics -- specifically the fact that measuring a quantum state generally disturbs it. If an eavesdropper (Eve) intercepts the quantum signal, she inevitably introduces errors that Alice and Bob can detect. When no eavesdropper is present, Alice and Bob end up with a perfectly correlated random bit string -- a shared secret key -- whose security is guaranteed by physics, not by assumptions about computer speed [6].

QKD does not replace all of classical cryptography. It only solves the key distribution step. Once Alice and Bob share a key, they still use a classical symmetric cipher (such as AES) to encrypt their actual messages. But because the key was distributed with information-theoretic security, the overall system's security rests on physics rather than on unproven mathematical conjectures.

---

## 2. QKD Protocols Overview

QKD protocols fall into two broad families based on how the quantum states are generated, and two further families based on the type of variable used to encode information.

### Prepare-and-Measure vs Entanglement-Based

In a **prepare-and-measure** protocol, Alice creates (prepares) individual quantum states -- for example, polarised photons -- and sends them to Bob through a quantum channel. Bob measures each photon in a randomly chosen basis. The canonical example is **BB84** [1].

In an **entanglement-based** protocol, a source (which may be controlled by neither Alice nor Bob) generates pairs of entangled photons and sends one to Alice and one to Bob. Each party measures their photon independently. The canonical examples are **BBM92** [2] and **E91** [3].

Both families achieve the same goal -- a shared secret key -- but entanglement-based protocols offer an extra security guarantee: they can detect a wider class of attacks by testing Bell inequalities.

### Discrete-Variable vs Continuous-Variable

**Discrete-Variable (DV) QKD** encodes key bits in discrete properties of single photons, such as polarisation direction. Each photon carries one bit. BB84, BBM92, and E91 are all DV protocols.

**Continuous-Variable (CV) QKD** encodes key information in the continuous amplitude and phase of coherent light pulses. Instead of counting individual photons, Bob measures continuous-valued quadratures using standard telecom photodetectors. CV-QKD has the practical advantage of not requiring expensive single-photon detectors [5].

| | Prepare-and-Measure | Entanglement-Based |
|---|---|---|
| **Discrete-Variable** | BB84, Decoy-state BB84 | BBM92, E91 |
| **Continuous-Variable** | GG02 (Gaussian-modulated coherent state) | Entanglement-based CV-QKD |

---

## 3. BB84 Protocol

BB84, proposed by Charles Bennett and Gilles Brassard in 1984, is the first and most widely studied QKD protocol [1]. It is a prepare-and-measure, discrete-variable protocol.

### The Two Bases

BB84 uses two **conjugate bases** for photon polarisation:

- **Rectilinear basis (Z):** horizontal |→⟩ = |0⟩ and vertical |↑⟩ = |1⟩
- **Diagonal basis (X):** +45° |↗⟩ = |+⟩ and −45° |↘⟩ = |−⟩

The key quantum principle at work: if Alice prepares a photon in the Z basis and Bob measures in the Z basis, he gets Alice's bit with certainty. But if Bob measures in the X basis instead, the outcome is completely random -- a 50/50 coin flip -- and Bob's measurement has destroyed the original state. This is a direct consequence of the uncertainty principle and the no-cloning theorem.

### Step-by-Step Protocol

**Step 1 -- Preparation (Alice).** For each bit of the key, Alice randomly chooses a bit value (0 or 1) and a basis (Z or X). She prepares a photon in the corresponding polarisation state and sends it to Bob through the quantum channel.

| Alice's bit | Alice's basis | Photon state |
|:-----------:|:------------:|:------------:|
| 0 | Z | |→⟩ (horizontal) |
| 1 | Z | |↑⟩ (vertical) |
| 0 | X | |↗⟩ (+45°) |
| 1 | X | |↘⟩ (−45°) |

**Step 2 -- Measurement (Bob).** For each arriving photon, Bob independently and randomly chooses a basis (Z or X) and measures. If his basis matches Alice's, he obtains Alice's bit with certainty. If his basis differs, he gets a random result.

**Step 3 -- Sifting.** Over the authenticated classical channel, Alice and Bob publicly announce which basis they used for each photon (but NOT the bit values). They discard all rounds where their bases did not match. The remaining bits form the **sifted key**. On average, their bases match 50% of the time, so about half the photons are discarded.

**Step 4 -- Error estimation.** Alice and Bob publicly compare a random subset of their sifted key bits (sacrificing those bits). They compute the **QBER** -- the fraction of compared bits that disagree. In a noise-free channel with no eavesdropper, the QBER should be 0%. A QBER above approximately 11% means the channel is insecure and the protocol is aborted [6].

**Step 5 -- Reconciliation.** Alice and Bob perform classical error correction on the remaining sifted key to fix any errors caused by channel noise (not eavesdropping).

**Step 6 -- Privacy amplification.** They apply a universal hash function to the reconciled key, producing a shorter final key from which any information Eve may have gained is erased.

### Why Eavesdropping Is Detected

Consider the simplest eavesdropping strategy: the **intercept-resend attack**. Eve intercepts each photon, measures it in a randomly chosen basis, and sends a new photon to Bob prepared in the state she measured.

- When Eve guesses Alice's basis correctly (probability 1/2), she gets Alice's bit and sends the correct state to Bob. No error is introduced.
- When Eve guesses wrong (probability 1/2), she gets a random result and sends a photon in the wrong basis. When Bob then measures in Alice's correct basis, he gets a random result -- wrong 50% of the time.

Overall, Eve introduces errors in 1/2 × 1/2 = 1/4 = **25%** of the sifted key bits. Alice and Bob will see a QBER of ~25% and immediately know the channel is compromised.

Even more sophisticated attacks cannot escape detection, because the no-cloning theorem forbids Eve from copying the quantum state to measure it in both bases. Any interaction with the photon inevitably disturbs it.

### Worked Example A: 8-Bit BB84 Round with Eve

Let us trace a complete BB84 round for 8 photons. Eve performs an intercept-resend attack.

| Photon | Alice bit | Alice basis | Alice state | Eve basis | Eve result | Eve sends | Bob basis | Bob result | Bases match? | Sifted bit | Error? |
|:------:|:---------:|:-----------:|:-----------:|:---------:|:----------:|:---------:|:---------:|:----------:|:------------:|:----------:|:------:|
| 1 | 0 | Z | →  | Z | 0 | →  | Z | 0 | ✓ | 0 | No |
| 2 | 1 | X | ↘  | Z | random→0 | →  | X | random→0 | ✓ | 0 | **Yes** |
| 3 | 1 | Z | ↑  | X | random→1 | ↘  | Z | random→0 | ✓ | 0 | **Yes** |
| 4 | 0 | X | ↗  | X | 0 | ↗  | Z | random→1 | ✗ | — | — |
| 5 | 1 | Z | ↑  | Z | 1 | ↑  | X | random→0 | ✗ | — | — |
| 6 | 0 | Z | →  | X | random→1 | ↘  | Z | random→0 | ✓ | 0 | No* |
| 7 | 1 | X | ↘  | X | 1 | ↘  | X | 1 | ✓ | 1 | No |
| 8 | 0 | Z | →  | Z | 0 | →  | Z | 0 | ✓ | 0 | No |

*Photon 6: Eve measured in the wrong basis and got a random result, but by luck Bob still got the correct value after Eve's re-prepared state was measured.

**Sifted key (Alice):** 0, 1, 1, 0, 1, 0 → from photons 1, 2, 3, 6, 7, 8  
**Sifted key (Bob):** 0, 0, 0, 0, 1, 0

**Errors in sifted key:** photons 2 and 3 → 2 errors out of 6 sifted bits → **QBER = 33%**.

This QBER of 33% far exceeds the 11% threshold. Alice and Bob abort the protocol and conclude that the channel was compromised. In a real system with many thousands of photons, the QBER from an intercept-resend attack converges to 25%.

---

## 4. BBM92 Protocol

BBM92, proposed by Bennett, Brassard, and Mermin in 1992, is the entanglement-based counterpart of BB84 [2].

### How It Works

Instead of Alice preparing and sending photons, a **source** generates entangled photon pairs in the Bell state:

|Φ+⟩ = (|00⟩ + |11⟩) / √2

This means: if both parties measure in the same basis, they always get the same result. If they measure in different bases, their results are uncorrelated.

The source sends one photon to Alice and one to Bob. The source can be located anywhere -- even controlled by Eve -- because the entanglement itself provides security.

**Step 1.** The source emits entangled pairs. Alice and Bob each independently choose a random basis (Z or X) and measure their photon.

**Step 2 -- Sifting.** Alice and Bob publicly announce their bases and keep only the rounds where they chose the same basis. Their bits are perfectly correlated (both get 0 or both get 1).

**Step 3 -- Error estimation, reconciliation, and privacy amplification** proceed exactly as in BB84.

### Why It Is Secure

If Eve intercepts one photon of an entangled pair and measures it, she collapses the entanglement. The remaining photon is no longer entangled with its partner, so Alice and Bob's measurement results lose their perfect correlation. This shows up as an increased QBER.

A key advantage of BBM92 over BB84 is that neither party needs a trusted photon source. The source can be untrusted or even adversarial -- security depends only on the entanglement being genuine.

### Worked Example B: 8-Pair BBM92 Round

| Pair | Bell state | Alice basis | Alice result | Bob basis | Bob result | Bases match? | Sifted bit | Match? |
|:----:|:----------:|:-----------:|:------------:|:---------:|:----------:|:------------:|:----------:|:------:|
| 1 | Φ+ | Z | 0 | Z | 0 | ✓ | 0 | ✓ |
| 2 | Φ+ | X | 1 | Z | random→0 | ✗ | — | — |
| 3 | Φ+ | Z | 1 | Z | 1 | ✓ | 1 | ✓ |
| 4 | Φ+ | X | 0 | X | 0 | ✓ | 0 | ✓ |
| 5 | Φ+ | Z | 0 | X | random→1 | ✗ | — | — |
| 6 | Φ+ | X | 1 | X | 1 | ✓ | 1 | ✓ |
| 7 | Φ+ | Z | 1 | X | random→0 | ✗ | — | — |
| 8 | Φ+ | Z | 0 | Z | 0 | ✓ | 0 | ✓ |

**Sifted key (both Alice and Bob):** 0, 1, 0, 1, 0 → from pairs 1, 3, 4, 6, 8.

All sifted bits match perfectly (QBER = 0%). No eavesdropper is present. Alice and Bob proceed to privacy amplification on this 5-bit sifted key.

If Eve had intercepted and measured any of the photons, some sifted bits would disagree, producing a non-zero QBER.

---

## 5. E91 Protocol

The E91 protocol, proposed by Artur Ekert in 1991, is another entanglement-based protocol, but it takes a fundamentally different approach to security verification: instead of checking QBER, it tests a **Bell inequality** [3].

### The Idea

Quantum entanglement produces correlations between distant measurements that no classical system can replicate. John Bell proved in 1964 that any local hidden-variable theory (a classical explanation for entanglement) must satisfy a mathematical bound on the strength of these correlations. Quantum mechanics violates this bound.

Ekert's insight was to use this violation as a security test. If Alice and Bob's measurement statistics violate the Bell inequality, their photons must have been genuinely entangled, and no eavesdropper could have intercepted them without breaking the entanglement.

### The CHSH Inequality

The CHSH inequality (Clauser-Horne-Shimony-Holt, 1969) is the most commonly used form of the Bell inequality. It involves four combinations of measurement settings:

Alice chooses from angles: a₁, a₂  
Bob chooses from angles: b₁, b₂

For each combination, they compute the **correlation coefficient** E(aᵢ, bⱼ), which ranges from −1 (always opposite) to +1 (always same).

The CHSH parameter is:

**S = E(a₁, b₁) − E(a₁, b₂) + E(a₂, b₁) + E(a₂, b₂)**

For any classical (local hidden-variable) theory: **|S| ≤ 2**.

For quantum mechanics with the optimal angle choices: **|S| = 2√2 ≈ 2.83**.

### E91 Protocol Steps

**Step 1.** A source emits entangled pairs in the Bell state |Φ+⟩. One photon goes to Alice, the other to Bob.

**Step 2.** Alice randomly chooses one of three measurement angles: 0°, 45°, 90°. Bob randomly chooses one of three measurement angles: 22.5°, 67.5°, 112.5°. Each measurement yields +1 or −1.

**Step 3.** After all measurements, Alice and Bob publicly announce their angle choices (not results).

**Step 4 -- Key generation.** When Alice used 0° and Bob used 22.5°, or Alice used 45° and Bob used 67.5°, their measurements are effectively in conjugate bases similar to BB84. These rounds produce the raw key (after sifting).

**Step 5 -- Security check.** The remaining angle combinations are used to compute the CHSH parameter S. If |S| ≈ 2√2, the channel is secure. If |S| ≤ 2, an eavesdropper may have broken the entanglement, and the protocol is aborted.

### Worked Example C: CHSH S-Value Calculation

Suppose Alice and Bob choose optimal angles: a₁ = 0°, a₂ = 45° for Alice; b₁ = 22.5°, b₂ = 67.5° for Bob.

For the Bell state |Φ+⟩, quantum mechanics predicts the correlation coefficient:

E(a, b) = cos(2(a − b))

Computing each term:

| Combination | Angle difference | 2 × difference | cos(2(a−b)) |
|:-----------:|:---------------:|:--------------:|:-----------:|
| E(a₁, b₁) = E(0°, 22.5°) | −22.5° | −45° | cos(−45°) = +0.707 |
| E(a₁, b₂) = E(0°, 67.5°) | −67.5° | −135° | cos(−135°) = −0.707 |
| E(a₂, b₁) = E(45°, 22.5°) | +22.5° | +45° | cos(+45°) = +0.707 |
| E(a₂, b₂) = E(45°, 67.5°) | −22.5° | −45° | cos(−45°) = +0.707 |

**S = E(a₁,b₁) − E(a₁,b₂) + E(a₂,b₁) + E(a₂,b₂)**  
**S = 0.707 − (−0.707) + 0.707 + 0.707**  
**S = 0.707 + 0.707 + 0.707 + 0.707**  
**S = 2.828 ≈ 2√2**

Since S = 2.83 > 2, the classical bound is violated. The correlations can only be explained by genuine quantum entanglement, confirming the channel is secure.

If Eve had intercepted the photons, the entanglement would be broken, correlations would weaken, and S would drop to ≤ 2, triggering an abort.

---

## 6. Decoy-State QKD

The BB84 protocol assumes that Alice sends exactly one photon per pulse. In practice, however, true single-photon sources are expensive and difficult to build. Most real QKD systems use **attenuated lasers** that produce **weak coherent pulses** -- and these sometimes contain more than one photon [4].

### The Multi-Photon Problem

A weak coherent pulse with mean photon number μ follows a Poisson distribution:

- P(0 photons) = e^(−μ) ≈ 0.37 (for μ = 1)
- P(1 photon) = μ · e^(−μ) ≈ 0.37
- P(2 photons) = (μ²/2) · e^(−μ) ≈ 0.18
- P(3+ photons) ≈ 0.08

To keep multi-photon pulses rare, systems typically operate at μ ≈ 0.1-0.5, but this means most pulses are vacuum (zero photons), which is wasteful.

### The Photon Number Splitting (PNS) Attack

When a pulse contains two or more photons, Eve can split off one photon and store it in a quantum memory. She forwards the remaining photon(s) to Bob, who receives a valid signal and suspects nothing. After Alice and Bob publicly announce their bases during sifting, Eve measures her stored photon in the correct basis and learns the bit without introducing any errors.

The PNS attack is devastating because it is **undetectable** using standard BB84 error analysis -- the QBER remains at 0%.

### The Decoy-State Solution

The decoy-state method, proposed by Hwang (2003) and refined by Lo, Ma, and Chen (2005) [4], defeats the PNS attack with a simple statistical trick.

Alice randomly varies the intensity of each pulse among three levels:

1. **Signal** (μ_s ≈ 0.6): the normal operating intensity used for key generation.
2. **Weak decoy** (μ_w ≈ 0.1): a lower intensity, producing mostly 0 or 1 photon.
3. **Vacuum** (μ_v ≈ 0): essentially no photons sent.

Alice records which intensity she used for each pulse but does not tell Bob until after all measurements are complete.

**After measurement**, Alice reveals which intensity she used. They then separately compute the detection rate (how often Bob registered a click) for each intensity level.

Here is the critical insight: in a PNS attack, Eve blocks single-photon pulses (which she cannot split) and only forwards multi-photon pulses. This means:

- The **signal** detection rate stays reasonable (multi-photon pulses get through).
- The **weak decoy** detection rate drops dramatically (almost no multi-photon pulses to forward).
- The **vacuum** detection rate should be near zero (just dark counts).

If the detection rates for different intensities are consistent with what physics predicts for an honest channel, no PNS attack is occurring. If the weak-decoy detection rate is suspiciously lower than expected, Eve is performing a PNS attack.

### Practical Impact

Decoy-state BB84 is the standard in all modern commercial QKD systems. It allows the use of cheap, reliable attenuated laser sources instead of finicky single-photon sources, while maintaining provable security against PNS attacks. The decoy-state technique increased practical QKD distances from ~25 km to well over 100 km.

---

## 7. Continuous Variable QKD (CV-QKD)

All protocols discussed so far are **discrete-variable** (DV) -- they encode key bits in the polarisation of individual photons and require single-photon detectors. **Continuous Variable QKD** takes a different approach [5].

### The Idea

Instead of counting individual photons, CV-QKD encodes information in the continuous amplitude and phase of laser pulses -- quantities called **quadratures**. Think of a radio signal: it has an amplitude (how loud) and a phase (where in the wave cycle). Similarly, a light pulse has two quadratures, traditionally called X (amplitude) and P (phase).

### GG02 Protocol (Gaussian-Modulated Coherent State)

The most widely studied CV-QKD protocol is GG02, proposed by Grosshans and Grangier in 2002 [5].

**Step 1 -- Preparation.** Alice draws two random numbers (x_A, p_A) from a Gaussian distribution (a bell curve centred at zero). She prepares a coherent light pulse with amplitude x_A and phase p_A, and sends it to Bob.

**Step 2 -- Measurement.** Bob randomly chooses to perform either:
- **Homodyne detection**: measures one quadrature (X or P) with high precision.
- **Heterodyne detection**: measures both quadratures simultaneously, but with half the precision on each.

**Step 3 -- Sifting (homodyne only).** If Bob used homodyne detection, he announces which quadrature he measured (X or P). Alice keeps only the corresponding value. If Bob used heterodyne detection, both quadratures are kept, so no sifting is needed.

**Step 4 -- Parameter estimation.** Alice reveals a random subset of her values. They compare with Bob's measurements to estimate the channel noise and loss. Excess noise beyond what the channel introduces indicates eavesdropping.

**Step 5 -- Reconciliation and privacy amplification** proceed as in DV-QKD, but on continuous-valued data rather than binary bits. Alice and Bob first discretise their analogue values and then apply error correction and privacy amplification.

### Why CV-QKD Detects Eavesdropping

The Heisenberg uncertainty principle guarantees that Eve cannot measure both quadratures (X and P) of a coherent state with arbitrary precision. Any attempt to tap the signal adds noise. Alice and Bob monitor the noise level; if it exceeds the expected channel noise, they know someone is listening.

### Advantages

1. **No single-photon detectors needed.** CV-QKD uses standard balanced photodetectors -- the same components found in classical telecom equipment. This dramatically reduces cost and complexity.
2. **Higher key rates at short distances.** At distances up to ~50 km, CV-QKD can achieve higher key generation rates than DV-QKD.
3. **Compatibility with existing telecom infrastructure.** The same wavelengths and fibres used for classical communications can be used.

### Limitations

1. **Shorter range.** CV-QKD is more sensitive to channel loss, limiting practical distances to ~50-100 km.
2. **Complex post-processing.** Reconciliation of continuous values is computationally harder than for binary keys.
3. **Security proofs are more complex** and were historically less mature than for DV-QKD, though significant progress has been made.

---

## 8. Practical Implementation of QKD

### Fibre-Optic QKD

Most deployed QKD systems operate over standard single-mode optical fibre at telecom wavelengths (1310 nm or 1550 nm). Photon loss in fibre is approximately 0.2 dB/km at 1550 nm, which means:

- After 50 km, about 90% of photons are lost.
- After 100 km, about 99% are lost.
- After 200 km, about 99.99% are lost.

This exponential loss sets a practical distance limit of roughly **100-300 km** for point-to-point fibre QKD, depending on the protocol and detector technology.

**Twin-field QKD** (a recent advancement) has pushed laboratory records beyond 600 km by having both Alice and Bob send pulses to a central node, effectively doubling the tolerable loss.

### Free-Space and Satellite QKD

For intercontinental distances, fibre is impractical. Free-space QKD transmits photons through the atmosphere or through space.

The landmark achievement was China's **Micius satellite** (2017), which demonstrated satellite-to-ground QKD over 1,200 km and intercontinental QKD between China and Austria via the satellite as a trusted relay [7].

Free-space QKD avoids fibre loss but faces challenges: atmospheric turbulence, weather dependence, and the need for precise pointing and tracking between transmitter and receiver.

### Commercial QKD Systems

Several companies offer commercial QKD products:

| Vendor | Headquarters | Technology | Typical Range | Notes |
|--------|-------------|------------|---------------|-------|
| **ID Quantique** | Geneva, Switzerland | DV-QKD (BB84 with decoy states) | ~100 km fibre | Pioneer in commercial QKD; Cerberis system |
| **Toshiba** | Cambridge, UK | DV-QKD with twin-field extensions | ~100+ km fibre | Record-breaking laboratory distances |
| **QuantumCTek** | Hefei, China | DV-QKD | ~100 km fibre | Supplied the Beijing-Shanghai QKD backbone |
| **KETS Quantum Security** | Bristol, UK | Chip-based QKD | Developing | Photonic-chip approach for miniaturisation |

### Integration with Classical Networks

QKD does not replace the entire network stack. A practical deployment integrates QKD as a **key supply layer** alongside classical networking:

1. A QKD link continuously generates fresh symmetric keys between two endpoints.
2. A **Key Management System (KMS)** stores and distributes these keys to applications.
3. Applications (VPN gateways, database encryptors, etc.) request keys from the KMS and use them with standard encryption algorithms like AES-256-GCM.

For distances exceeding the QKD range, **trusted-node networks** chain multiple QKD links. Each intermediate node decrypts the key from the previous link and re-encrypts it for the next. The limitation is that each node must be physically secured, as it handles keys in classical form.

Future **quantum repeater** networks aim to extend QKD range without trusted nodes by using entanglement swapping, but this technology is still in the research stage.

---

## References

[1] C. H. Bennett and G. Brassard, "Quantum cryptography: Public key distribution and coin tossing," in *Proceedings of IEEE International Conference on Computers, Systems and Signal Processing*, Bangalore, India, 1984, pp. 175-179.

[2] C. H. Bennett, G. Brassard, and N. D. Mermin, "Quantum cryptography without Bell's theorem," *Physical Review Letters*, vol. 68, no. 5, pp. 557-559, 1992.

[3] A. K. Ekert, "Quantum cryptography based on Bell's theorem," *Physical Review Letters*, vol. 67, no. 6, pp. 661-663, 1991.

[4] H.-K. Lo, X. Ma, and K. Chen, "Decoy state quantum key distribution," *Physical Review Letters*, vol. 94, no. 23, p. 230504, 2005.

[5] F. Grosshans and P. Grangier, "Continuous variable quantum cryptography using coherent states," *Physical Review Letters*, vol. 88, no. 5, p. 057902, 2002.

[6] V. Scarani, H. Bechmann-Pasquinucci, N. J. Cerf, M. Dušek, N. Lütkenhaus, and M. Peev, "The security of practical quantum key distribution," *Reviews of Modern Physics*, vol. 81, no. 3, pp. 1301-1350, 2009.

[7] S.-K. Liao et al., "Satellite-to-ground quantum key distribution," *Nature*, vol. 549, pp. 43-47, 2017.

---

## Self-Check Questions

1. **In BB84, what is the expected QBER if Eve performs an intercept-resend attack on every photon?** Explain why this specific value arises from the probabilities of Eve choosing the correct or incorrect basis.

2. **Why does sifting discard approximately half the bits in BB84?** What would happen to the protocol if Alice and Bob did not perform sifting?

3. **How does BBM92 differ from BB84 in terms of who generates the quantum states?** What security advantage does this difference provide?

4. **In E91, what does it mean if the CHSH parameter S is measured to be 1.8 instead of 2.83?** What should Alice and Bob do?

5. **Why is decoy-state QKD necessary for practical implementations?** Describe the photon number splitting attack and explain how varying pulse intensity defeats it.
