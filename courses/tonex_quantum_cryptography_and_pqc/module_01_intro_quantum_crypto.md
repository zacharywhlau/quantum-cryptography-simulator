# Module 1: Introduction to Quantum Cryptography

**Course:** Quantum Cryptography and Post-Quantum Cryptology Training (Tonex)
**Estimated study time:** 3–4 hours
**Prerequisites:** None — every concept is explained from first principles.

---

## Learning Objectives

After completing this module you will be able to:

- **Explain** the core principles of quantum mechanics — superposition, entanglement, and measurement — in plain English and with simple mathematics.
- **Describe** what a qubit is, how it differs from a classical bit, and name three physical systems used to build qubits.
- **State** the no-cloning theorem and explain why it is the cornerstone that makes quantum communication secure.
- **Outline** the basic architecture of a quantum communication channel and identify the role of photons in transmitting quantum information.
- **Identify** the principal engineering challenges — decoherence, photon loss, detector imperfections, distance limits, and cost — that quantum cryptography must overcome before widespread deployment.

---

## Key Terms Glossary

Every technical term used in this module is defined here in plain English. Skim this list now; return to it whenever a term feels unfamiliar.

**Quantum mechanics** — The branch of physics that describes how nature behaves at extremely small scales: atoms, electrons, photons, and other subatomic particles. At these scales the familiar rules of everyday physics break down and are replaced by probabilities and wave-like behaviour [1].

**Classical physics** — The body of physics that governs the everyday, macroscopic world — Newton's laws of motion, Maxwell's electromagnetism, thermodynamics. Classical physics is deterministic: if you know the starting conditions perfectly, you can predict the future exactly. Quantum mechanics replaces this determinism with probability.

**Wave-particle duality** — The experimentally confirmed fact that quantum objects such as photons and electrons behave as waves in some experiments (producing interference patterns) and as particles in others (arriving one at a time at a detector). Neither "wave" nor "particle" alone captures the full reality; quantum mechanics provides the unified mathematical description [1].

**Photon** — The smallest indivisible packet (quantum) of electromagnetic radiation — light, radio waves, X-rays, and so on. A single photon carries energy proportional to its frequency. Photons are the workhorse carriers of quantum information in most quantum communication systems because they travel at the speed of light and interact weakly with the environment.

**Superposition** — The quantum mechanical principle that a system can exist in a combination of multiple states simultaneously until it is measured. Think of a coin spinning in the air: it is neither heads nor tails, but some blend of both possibilities. When the coin lands (measurement), you get a definite outcome.

**Probability amplitude** — A complex number α or β whose squared absolute value |α|² or |β|² gives the probability of obtaining the corresponding measurement outcome. Unlike ordinary probabilities, amplitudes can be negative or complex, and they can interfere with one another — a feature that has no classical analogue.

**Measurement** — The physical act of observing a quantum system. In quantum mechanics, measurement is not a passive process: it forces the system to "choose" one of the possible outcomes allowed by the measurement basis. Before measurement the system may be in superposition; after measurement it is in a single definite state.

**Collapse** — The abrupt, irreversible transition of a quantum state from a superposition to a single definite outcome upon measurement. Before you open the box, Schrödinger's cat is described as alive-and-dead superposed; the moment you look, the state collapses to alive or dead. Collapse is a fundamental feature of the standard interpretation of quantum mechanics.

**Qubit** (quantum bit) — The basic unit of quantum information. Whereas a classical bit can be 0 or 1, a qubit can be in any superposition α|0⟩ + β|1⟩ of those two basis states. Physical qubits are realised by photon polarisation, electron spin, superconducting circuits, trapped ions, and other quantum systems.

**Classical bit** — The basic unit of classical information, taking exactly one of two values: 0 or 1. Everything in conventional computing — from text messages to streaming video — is encoded as sequences of classical bits.

**Bloch sphere** — A geometric representation of a single qubit's state as a point on the surface of a unit sphere. The north pole represents |0⟩, the south pole represents |1⟩, and every other point on the surface represents a different superposition. The Bloch sphere makes it easy to visualise rotations and transformations on qubit states.

**Basis state** — One of the reference states in a chosen measurement basis. In the computational basis the two basis states are |0⟩ and |1⟩. In the diagonal basis they are |+⟩ = (|0⟩ + |1⟩)/√2 and |−⟩ = (|0⟩ − |1⟩)/√2. A qubit can be expressed as a superposition of basis states.

**Quantum entanglement** — A correlation between two or more quantum systems that is stronger than any correlation possible in classical physics. When two qubits are entangled, measuring one instantly determines the state of the other, regardless of the distance between them. Entanglement is a physical resource used in quantum key distribution, quantum teleportation, and quantum computing [1][3].

**EPR pair** — A pair of entangled particles named after the 1935 thought experiment by Einstein, Podolsky, and Rosen. They proposed the experiment to argue that quantum mechanics was incomplete; subsequent experiments have confirmed that the entanglement is real and not explained by hidden classical information [3].

**Bell state** — One of four specific maximally entangled states of two qubits. The most commonly referenced Bell state is |Φ+⟩ = (|00⟩ + |11⟩)/√2. Bell states serve as the "gold standard" entangled resource in quantum information protocols.

**Quantum channel** — Any physical medium or free-space path used to transmit quantum states (typically single photons) from a sender to a receiver. Optical fibres and line-of-sight satellite links are the two main types of quantum channel used today. Unlike a classical channel, a quantum channel preserves superposition and entanglement, but it is also subject to noise and loss.

**Quantum communication** — The transmission of information encoded in quantum states. Because quantum states cannot be copied without disturbance (no-cloning theorem), quantum communication offers security guarantees that are impossible in purely classical communication [2].

**No-cloning theorem** — A fundamental result of quantum mechanics proving that it is physically impossible to create an exact copy of an arbitrary unknown quantum state. This theorem is the bedrock of quantum cryptographic security: any eavesdropper who tries to copy a quantum signal necessarily disturbs it, and the legitimate users can detect that disturbance [1][2].

**Decoherence** — The process by which a quantum system loses its quantum properties (superposition, entanglement) through unwanted interaction with its environment. Decoherence is the primary enemy of practical quantum technologies: it scrambles the delicate quantum information and turns it into classical noise.

**Noise** — Any unwanted disturbance that corrupts a signal. In quantum systems, noise can arise from thermal fluctuations, stray electromagnetic fields, imperfect components, or background photons. Noise degrades the fidelity of quantum states transmitted through a channel.

**Photon polarisation** — The orientation of the electric-field oscillation of a photon. Polarisation can be horizontal (↔), vertical (↕), diagonal at +45° (⤢), or diagonal at −45° (⤡), among other possibilities. Because polarisation states obey the rules of quantum mechanics, they serve as a natural and widely used physical realisation of qubits.

**Single-photon source** — A device that emits exactly one photon at a time on demand. Perfect single-photon sources are essential for secure quantum communication because multi-photon pulses leak information that an eavesdropper can exploit. Building reliable, high-rate single-photon sources remains an active area of engineering research.

---

## 1. What Is Quantum Mechanics?

### The world you already know

Start with what you know. Drop a ball, and it falls. Throw it harder, and it goes farther. Point a laser pointer at a wall, and you see a red dot right where you aimed it. These observations follow the laws of classical physics — the physics codified by Newton, Maxwell, and their successors over three centuries. Classical physics is deterministic and intuitive: objects have definite positions, definite speeds, and behave like solid, well-defined things [1].

Classical physics works brilliantly for baseballs, bridges, and rockets. It predicted the orbit of Neptune before anyone saw it through a telescope. There was a time, around the end of the 19th century, when many physicists believed the fundamental laws of nature were essentially understood.

### The cracks appear

Then experiments began to produce results that classical physics simply could not explain. In 1900, Max Planck found that the spectrum of radiation emitted by a hot object only made sense if energy came in discrete packets — quanta — rather than in a continuous stream. In 1905, Albert Einstein explained the photoelectric effect by proposing that light itself is made of these quanta, later called photons. In the 1920s, experiments on electrons fired through double slits showed interference patterns — a hallmark of waves — even when the electrons arrived at the detector one at a time, as particles.

These discoveries revealed that at the scale of atoms and subatomic particles, nature does not behave like a miniature version of the everyday world. The rules are genuinely different.

### What makes quantum mechanics different

Quantum mechanics, the theory developed to account for these discoveries, differs from classical physics in several fundamental ways:

**Discreteness.** Energy, angular momentum, and other physical quantities often come in discrete values rather than varying continuously. You cannot have half a photon, just as you cannot have half a coin.

**Probabilistic outcomes.** If you prepare an electron in a certain way and then measure its position, you cannot predict exactly where you will find it. You can only calculate the probability of each possible outcome. This probabilistic nature is not due to ignorance or measurement imprecision — it is a fundamental feature of reality [1].

**Superposition.** A quantum system can exist in a combination (superposition) of different states at the same time. A photon can be polarised horizontally and vertically simultaneously, in a precise mathematical sense, until a measurement forces it into one or the other.

**Entanglement.** Two quantum systems can become linked — entangled — so that the outcome of a measurement on one instantly constrains the possible outcomes of a measurement on the other, no matter how far apart they are.

**Measurement disturbance.** Observing a quantum system generally changes it. Unlike peeking at a playing card (which does not alter the card), measuring a qubit in superposition collapses that superposition irreversibly.

These features may sound bizarre, but they have been confirmed by over a century of exquisitely precise experiments. They are not loopholes or approximations — they are the rules. And, crucially for this course, they are the rules that make quantum cryptography possible.

### Why this matters for cryptography

Classical cryptography draws its security from mathematical assumptions — for example, the assumption that factoring very large numbers is computationally hard. These assumptions may or may not hold in the future, especially once large-scale quantum computers exist (a topic explored in Module 4 of this course).

Quantum cryptography draws its security from the laws of physics themselves. The no-cloning theorem and the disturbance caused by measurement mean that an eavesdropper cannot silently copy or intercept quantum information. If someone tampers with a quantum communication, the legitimate users can detect the tampering with high probability. This is a fundamentally different kind of security guarantee, and understanding it begins with the quantum phenomena described in the sections that follow.

---

## 2. Quantum Superposition

### The coin-in-the-air analogy

Imagine flipping a coin. Once it lands on the table, it is definitely either heads or tails — two distinct outcomes, like the 0 and 1 of a classical bit. But while the coin is spinning in the air, it is not yet heads, and it is not yet tails. In a loose but useful sense, it is "both at once," with some probability of landing on each side.

A quantum system in superposition is like that airborne coin, except the analogy is not merely a convenient way of saying "we don't know yet." In quantum mechanics, the superposition is the physical reality of the system. The system genuinely occupies a blend of possibilities described by specific mathematical coefficients, and those coefficients produce observable physical effects — such as interference — that have no classical explanation.

### Mathematical representation

The state of a qubit is written using Dirac notation (also called bra-ket notation). The two basis states are |0⟩ and |1⟩. A general qubit state is:

> |ψ⟩ = α|0⟩ + β|1⟩

where α and β are complex numbers called probability amplitudes. They satisfy the normalisation condition:

> |α|² + |β|² = 1

This condition ensures that the total probability of all outcomes adds up to one — you must get some result when you measure.

If α = 1 and β = 0, the qubit is definitely in state |0⟩. If α = 0 and β = 1, the qubit is definitely in state |1⟩. Any other combination is a genuine superposition. For instance, with α = 1/√2 and β = 1/√2, the qubit is in the state:

> |+⟩ = (|0⟩ + |1⟩) / √2

This is one of the two diagonal basis states. If you measure this state in the computational basis {|0⟩, |1⟩}, you will get |0⟩ with probability |1/√2|² = 1/2 and |1⟩ with probability |1/√2|² = 1/2 — a perfectly fair quantum coin toss.

### What happens when you measure: the Born rule and collapse

The Born rule, named after physicist Max Born, states that the probability of obtaining outcome |0⟩ when measuring |ψ⟩ = α|0⟩ + β|1⟩ in the computational basis is |α|², and the probability of obtaining |1⟩ is |β|².

But there is a critical detail: after the measurement, the qubit is no longer in the superposition. It has collapsed into whichever state was observed. If you measured and got |0⟩, the qubit is now in state |0⟩ — the β component is gone, irreversibly. Performing the same measurement again will return |0⟩ with certainty.

This collapse is not something that happens because your measurement device is clumsy. It is a fundamental feature of quantum mechanics. There is no way, even in principle, to measure the amplitudes α and β of a single unknown qubit directly. You can only observe one outcome per copy of the state. To reconstruct the full state, you would need to prepare many identical copies and collect statistics — a procedure called quantum state tomography [1].

### Superposition is not randomness

It is tempting to think of superposition as merely "the qubit is either 0 or 1 and we just don't know which." This interpretation is wrong, and the difference matters. A classical coin in a sealed box is definitely heads or tails — your ignorance does not change the physical reality. A qubit in superposition, on the other hand, is in a state that is physically distinct from either |0⟩ or |1⟩. The proof comes from interference experiments: when two superposition states combine, their amplitudes can add (constructive interference) or cancel (destructive interference), producing outcomes that no classical probability mixture can replicate.

This distinction is not philosophical hairsplitting. It is the physical basis for quantum computing speedups and for the security of quantum key distribution protocols.

### Superposition in everyday language

To anchor the mathematics in intuition: a qubit in the state (|0⟩ + |1⟩)/√2 is not hedging its bets. It is in a third, genuinely distinct physical configuration that is neither |0⟩ nor |1⟩. If you could somehow peek at it without disturbing it (which you cannot — that is the whole point), you would not find it "secretly" in |0⟩ or |1⟩. The superposition is the reality, and the fact that measurement forces a choice is one of the deepest and most counter-intuitive features of the natural world. Every quantum technology — quantum computing, quantum communication, quantum sensing — exploits this feature in one form or another.

### Superposition in multiple qubits

A system of two qubits has four basis states: |00⟩, |01⟩, |10⟩, |11⟩. A general state is:

> |ψ⟩ = α₀₀|00⟩ + α₀₁|01⟩ + α₁₀|10⟩ + α₁₁|11⟩

with |α₀₀|² + |α₀₁|² + |α₁₀|² + |α₁₁|² = 1. For n qubits there are 2ⁿ basis states — an exponentially large space described by 2ⁿ amplitudes. This exponential scaling is why quantum computers can, in certain problems, outperform classical machines.

---

## 3. Quantum Entanglement

### Spooky action at a distance

In 1935, Albert Einstein, Boris Podolsky, and Nathan Rosen published a paper that would become one of the most cited in physics [3]. They considered a thought experiment in which two particles are prepared together in a special correlated state and then separated by a great distance. Quantum mechanics predicted that measuring one particle would instantly determine the state of the other — no matter how far apart they were. Einstein famously called this "spooky action at a distance" and argued that it revealed a flaw in quantum mechanics. He believed that some hidden, classical information must be travelling between the particles.

Decades of experiments — most decisively those by Alain Aspect in the 1980s and the loophole-free tests of the 2010s — have confirmed that Einstein was wrong on this point. The correlations are real, they are stronger than anything classical physics allows, and they do not involve any signal travelling faster than light. Instead, entanglement represents a genuinely new kind of correlation that exists only in the quantum world.

### What entanglement looks like mathematically

Consider two qubits, A and B. If each qubit is independently in a definite state, the combined state can be written as a product:

> |ψ⟩ = |ψ_A⟩ ⊗ |ψ_B⟩

For example, |0⟩_A ⊗ |1⟩_B (qubit A is |0⟩, qubit B is |1⟩). Such a state is called separable — the two qubits have no special connection.

Now consider the following state:

> |Φ+⟩ = (|00⟩ + |11⟩) / √2

Try to write |Φ+⟩ as a product of one state for A and one for B. You will find that it is impossible. This state is entangled. The two qubits are bound together in a way that cannot be described by specifying each qubit independently.

### EPR pairs and Bell states

The state |Φ+⟩ above is the canonical example of an EPR pair — a pair of entangled qubits named after Einstein, Podolsky, and Rosen. It is also one of the four Bell states, which form a complete basis for the two-qubit Hilbert space [1]:

> |Φ+⟩ = (|00⟩ + |11⟩) / √2
>
> |Φ−⟩ = (|00⟩ − |11⟩) / √2
>
> |Ψ+⟩ = (|01⟩ + |10⟩) / √2
>
> |Ψ−⟩ = (|01⟩ − |10⟩) / √2

Each Bell state is maximally entangled — the measurement outcome of one qubit is perfectly correlated (or anti-correlated) with the outcome on the other.

### How entanglement behaves

Take the |Φ+⟩ state. If Alice measures her qubit in the computational basis, she gets |0⟩ with probability 1/2 and |1⟩ with probability 1/2 — a perfectly random result. But now consider what happens to Bob's qubit:

- If Alice gets |0⟩, the combined state collapses to |00⟩. Bob's qubit is now |0⟩ with certainty.
- If Alice gets |1⟩, the combined state collapses to |11⟩. Bob's qubit is now |1⟩ with certainty.

Alice's result looks random on its own. Bob's result looks random on its own. But if Alice and Bob compare their results later, they find that their outcomes always match — every single time. This perfect correlation holds even if Alice and Bob are on opposite sides of the planet, and it holds no matter which of them measures first. Classical physics has no mechanism for producing such strong correlations without a pre-arranged agreement or a signal between the parties [3].

### An analogy: the magic gloves

Imagine a factory that produces pairs of gloves and ships one glove to Alice in London and the other to Bob in Tokyo. When Alice opens her box and finds a left glove, she knows instantly that Bob has a right glove. There is no mystery here — the gloves were determined at the factory.

Entanglement is stranger. It is as if the factory shipped two boxes, each containing a glove that is simultaneously left and right until someone opens the box. The glove "decides" its handedness only at the moment of opening, yet the two gloves always come out opposite. Experiments (Bell tests) have ruled out the classical glove-factory explanation. The quantum correlations are intrinsically non-classical [3].

### Why entanglement matters for communication

Entanglement by itself does not allow faster-than-light signalling — Alice's local measurement results look random regardless of anything Bob does. But entanglement is an enormously useful resource when combined with classical communication:

**Quantum key distribution (QKD).** Some QKD protocols (notably E91, covered in Module 2 of this course) use entangled pairs to generate a shared secret key. The security guarantee comes from Bell-inequality violations: if an eavesdropper has tampered with the entangled pairs, the correlations weaken, and the legitimate users detect the intrusion.

**Quantum teleportation.** By sharing an EPR pair and exchanging two classical bits of information, Alice can transfer the complete quantum state of a qubit to Bob — even though she never sends the qubit itself through the quantum channel.

**Superdense coding.** By manipulating her half of an EPR pair and sending it to Bob, Alice can transmit two classical bits of information using only one qubit.

Each of these applications exploits entanglement as a physical resource, in much the same way that a battery stores energy. Entanglement is consumed during the protocol and must be replenished for the next round.

### Entanglement is not communication

A common misconception deserves explicit correction: entanglement does not allow Alice to send a message to Bob by manipulating her qubit. Alice's local measurements always produce random outcomes regardless of what Bob does (or does not do) to his qubit. The correlations between their results only become apparent when they compare notes afterwards over a classical channel. No information travels faster than light. What entanglement provides is a shared, pre-established correlation — a resource that, when combined with classical communication and quantum protocols, enables feats impossible by classical means alone.

---

## 4. The Quantum Bit — Qubit

### Classical bit vs qubit

A classical bit is the fundamental unit of classical information. It has exactly two possible values, conventionally labelled 0 and 1. Every email, photograph, and video you have ever viewed is encoded as a long sequence of classical bits. A classical bit is always in a definite state — it is 0 or it is 1, never anything in between.

A qubit is the quantum analogue. Like a classical bit, a qubit has two basis states, |0⟩ and |1⟩. Unlike a classical bit, a qubit can exist in any superposition of these two states:

> |ψ⟩ = α|0⟩ + β|1⟩

where α and β are complex probability amplitudes with |α|² + |β|² = 1. When you measure the qubit, the superposition collapses and you get |0⟩ with probability |α|² or |1⟩ with probability |β|². After measurement the qubit is in whichever state you observed — the superposition is gone.

The key difference is therefore not that a qubit can be 0 and 1 "at the same time" in some vague sense, but that the qubit carries more information than a single classical bit while it remains unmeasured. That extra information manifests as interference effects and correlations (including entanglement) that have no classical parallel.

### The Bloch sphere

Because |ψ⟩ = α|0⟩ + β|1⟩ is specified by two complex numbers (subject to normalisation and an irrelevant overall phase), a single-qubit state has two real degrees of freedom. These can be written as two angles, θ and φ:

> |ψ⟩ = cos(θ/2)|0⟩ + e^(iφ) sin(θ/2)|1⟩

This parameterisation maps every single-qubit state to a point on the surface of a unit sphere — the Bloch sphere. The north pole (θ = 0) is |0⟩. The south pole (θ = π) is |1⟩. Points on the equator are equal superpositions with different relative phases. The state |+⟩ = (|0⟩ + |1⟩)/√2 sits on the positive x-axis of the equator, and |−⟩ = (|0⟩ − |1⟩)/√2 sits on the negative x-axis.

The Bloch sphere is not merely a pretty picture. Quantum operations on a single qubit correspond to rotations of the sphere, and the distance between two points on the sphere is directly related to how distinguishable the corresponding quantum states are. Any two states represented by diametrically opposite points (antipodal points) are perfectly distinguishable by an appropriate measurement, while states that are close together on the sphere are hard to tell apart [1].

### Physical realisations of qubits

A qubit is an abstract concept. To build one in the laboratory, you need a physical system with two distinguishable quantum states. Here are the three most common realisations:

**Photon polarisation.** A photon's polarisation can be horizontal (H, corresponding to |0⟩) or vertical (V, corresponding to |1⟩). Superpositions such as diagonal (+45°) and anti-diagonal (−45°) polarisation arise naturally when a polarised photon passes through a half-wave plate oriented at the appropriate angle. Photon-polarisation qubits are the standard choice for quantum communication because photons travel at the speed of light, interact weakly with the environment, and can be transmitted through optical fibres or free-space links [2].

**Electron spin.** An electron possesses an intrinsic angular momentum called spin. When measured along any axis, the spin takes one of two values: spin-up (|↑⟩) or spin-down (|↓⟩). Electron-spin qubits are used in certain solid-state quantum computing platforms, including quantum dots and nitrogen-vacancy centres in diamond.

**Superconducting circuits.** A tiny loop of superconducting metal cooled to near absolute zero can support a quantum of magnetic flux in a clockwise or counter-clockwise direction. These two directions serve as |0⟩ and |1⟩. Superconducting qubits are the technology behind the quantum processors built by IBM, Google, and others. They are fast and relatively easy to control but require temperatures below 20 millikelvin.

Other physical realisations include trapped ions (individual atoms held in place by electromagnetic fields), neutral atoms in optical tweezers, and topological qubits (still largely theoretical). The diversity of physical platforms reflects the fact that the qubit is a universal abstraction: any two-level quantum system will do.

### Qubit vs classical bit — a summary

| Property | Classical bit | Qubit |
|---|---|---|
| Possible values | 0 or 1 | α\|0⟩ + β\|1⟩ |
| State before measurement | Definite (0 or 1) | Superposition |
| State after measurement | Unchanged | Collapsed to \|0⟩ or \|1⟩ |
| Copyable? | Yes (trivially) | No (no-cloning theorem) |
| Physical examples | Voltage levels, magnetic domains | Photon polarisation, electron spin, superconducting circuits |

---

## 5. Quantum Communication Principles

### Why quantum communication is different

Classical communication — whether you are sending a letter, an email, or an encrypted message — relies on copying information. Your email server copies your message from your outbox to the recipient's inbox, and intermediate routers may copy packets along the way. Copying is so routine in the classical world that you barely think about it.

Quantum communication is fundamentally different because of one extraordinary fact: you cannot copy an unknown quantum state. This is the no-cloning theorem, and it changes everything about how information is transmitted, secured, and authenticated in the quantum realm [1][2].

### The no-cloning theorem

The no-cloning theorem states that there exists no physical process that can take an arbitrary unknown quantum state |ψ⟩ and produce a second system in the same state |ψ⟩ while leaving the original unchanged. Formally, there is no unitary operation U such that:

> U(|ψ⟩ ⊗ |blank⟩) = |ψ⟩ ⊗ |ψ⟩

for every possible |ψ⟩. The proof is surprisingly short: it follows from the linearity of quantum mechanics. If U could clone two different states |ψ⟩ and |φ⟩, then applying U to a superposition of those states produces a result inconsistent with U being a linear operator.

An analogy: imagine you find a book written in an alien language. The no-cloning theorem says you cannot photocopy the book — the act of trying to duplicate it scrambles the text irreversibly. You can read the original (measure it), but reading destroys information in the book that you have not yet read (collapse). This is a rough analogy, but it conveys the core constraint.

The no-cloning theorem has a profound implication for security: if Eve (an eavesdropper) intercepts a quantum state in transit from Alice to Bob, she cannot copy it and send the original onward while keeping a duplicate for herself. Any interaction she has with the quantum state will disturb it, and Alice and Bob can detect that disturbance.

### Quantum channels

A quantum channel is the physical medium through which quantum states travel from sender to receiver. The two principal types are:

**Optical fibre.** Standard telecommunications fibre can carry single photons. The photons travel as pulses of light guided by total internal reflection. The main limitation is absorption: the fibre absorbs some photons, and the longer the fibre, the more photons are lost. At the standard telecommunications wavelength of 1550 nm, state-of-the-art fibre has an attenuation of about 0.2 dB per kilometre. Over 100 km, roughly 99% of photons are lost. Over 300 km, the loss becomes severe, though record-setting experiments have demonstrated QKD over more than 400 km of fibre using advanced protocols [2].

**Free-space (including satellite links).** Photons can also travel through the atmosphere or through the vacuum of space. Free-space channels avoid fibre losses but introduce atmospheric turbulence, weather dependence, and the requirement for precise line-of-sight alignment. Satellite-based quantum communication — demonstrated by the Chinese Micius satellite in 2017 — can bridge intercontinental distances because most of the photon's path is through the vacuum of space, where absorption is negligible.

In both cases the channel must preserve the quantum state of the photon. Any process that measures, copies, or randomises the photon's state destroys the quantum information it carries.

### Why quantum states can't be intercepted without detection

Suppose Alice sends a photon to Bob through a quantum channel, and Eve intercepts it. Eve has a problem: she does not know the basis Alice used to encode the qubit. If Eve measures the photon in the wrong basis, she gets a random result and disturbs the state. She then has to send something on to Bob, but because the no-cloning theorem prevented her from keeping a perfect copy, whatever she sends will not match the original state. When Alice and Bob later compare a sample of their data over a public classical channel, they will find an elevated error rate — a telltale sign of eavesdropping.

This is the physical foundation of quantum key distribution (QKD). The security does not depend on computational assumptions (such as the difficulty of factoring large numbers). It depends on the laws of quantum mechanics: no-cloning plus measurement disturbance. As long as those laws hold — and there is no experimental evidence that they do not — the security guarantee is unconditional [2].

### Photon transmission in practice

In a typical quantum communication setup, Alice uses a single-photon source (or an attenuated laser pulse, which approximates one) to prepare a photon in a chosen polarisation state. She sends the photon through an optical fibre or a free-space link to Bob, who measures it with a polarisation-sensitive detector (typically a single-photon avalanche diode or a superconducting nanowire single-photon detector).

Several practical challenges arise at each stage:

1. **Source imperfections.** Ideal single-photon sources are difficult to build. Attenuated laser pulses sometimes emit two or more photons, creating a security vulnerability called the photon-number-splitting attack. Decoy-state protocols (covered in Module 2) mitigate this risk.

2. **Channel loss.** Photons are absorbed or scattered in the fibre or atmosphere. Loss increases exponentially with distance. Unlike classical signals, quantum signals cannot be amplified by a repeater — amplification would require copying the quantum state, violating the no-cloning theorem. Quantum repeaters, which use entanglement and quantum error correction, are a promising but still immature technology.

3. **Detector imperfections.** Real detectors have finite efficiency (they miss some photons), dark counts (they occasionally click when no photon arrives), and timing jitter (the click does not always come at exactly the right moment). Each of these imperfections introduces errors and potential security loopholes.

Despite these challenges, quantum communication systems have been commercially deployed. Companies such as ID Quantique (Switzerland) and QuantumCTek (China) sell QKD systems for use in financial networks, government communications, and critical infrastructure protection.

---

## 6. Challenges in Quantum Cryptography

Quantum cryptography promises security rooted in the laws of physics, but turning that promise into a practical, deployable technology involves overcoming a gauntlet of engineering and scientific challenges. This section surveys the most significant obstacles.

### Decoherence

Quantum states are fragile. A qubit in superposition is like a soap bubble: the slightest interaction with the surrounding environment — stray thermal energy, electromagnetic noise, vibrations — can cause the superposition to decay into a classical mixture. This process is decoherence, and it is the single greatest enemy of all quantum technologies [1].

For quantum communication, decoherence means that the polarisation state of a photon can be randomised as it travels through a fibre. Thermal fluctuations cause the fibre's refractive index to drift, rotating the polarisation unpredictably. If the rotation is not tracked and compensated, Bob receives a garbled version of the state Alice sent, and the error rate rises to the point where no secure key can be extracted.

Mitigation strategies include active polarisation tracking (feedback systems that monitor a reference signal and correct the drift in real time), timing synchronisation, and operating at wavelengths where the fibre is most transparent and least dispersive.

### Distance limitations

In classical telecommunications, signals that weaken over distance are regenerated by repeaters — amplifiers that read the signal, copy it, and retransmit it. This is impossible for quantum signals because of the no-cloning theorem. You cannot amplify a quantum state without measuring and thereby destroying it.

The consequence is a hard distance limit. Over standard telecom fibre, QKD becomes impractical beyond a few hundred kilometres because so few photons survive the trip. The current record for fibre-based QKD is somewhat above 400 km under laboratory conditions, and practical deployed systems typically operate at shorter distances.

Two approaches aim to extend the reach of quantum communication:

**Trusted relay nodes.** The quantum key is shared over short hops, and intermediate nodes are trusted to handle the key material honestly. This is the approach used in China's 2,000 km Beijing-Shanghai QKD backbone. The downside is that each relay node is a potential point of compromise — the security guarantee degrades to trusting the physical security of every node.

**Quantum repeaters.** A true quantum repeater would use entanglement swapping and quantum error correction to extend entanglement over arbitrary distances without any trusted intermediate. This technology is under active development but has not yet reached practical deployment. Building a working quantum repeater requires long-lived quantum memories and high-fidelity entanglement generation — both extremely demanding technical goals.

### Photon loss

Photon loss is closely related to distance limitations but deserves separate emphasis. Even over short distances, some photons are lost to absorption, scattering, and coupling inefficiencies. In a typical fibre-based QKD system, the raw key generation rate drops roughly exponentially with distance.

Photon loss does not directly compromise security — it simply reduces the rate at which the key is generated. But if the loss is too high, the protocol cannot generate a key faster than it is consumed, rendering the system impractical. Moreover, an eavesdropper can exploit high loss to mask her presence: if many photons are already being lost to natural causes, Eve can intercept a few without raising the error rate above the threshold.

### Detector imperfections

Real-world single-photon detectors are not ideal. The main imperfections are:

**Dark counts.** A detector sometimes registers a click even when no photon has arrived, due to thermal fluctuations or electrical noise. Dark counts introduce false positives that inflate the error rate.

**Limited efficiency.** The best commercially available single-photon detectors (superconducting nanowire detectors) have efficiencies above 90%, but many deployed systems use cheaper avalanche photodiodes with efficiencies of 10–25%. Every missed photon lowers the key generation rate.

**Timing jitter.** The detector's response time is not perfectly sharp. The click arrives with some uncertainty in timing, which can cause bits to be assigned to the wrong time slot.

**Detector blinding attacks.** A clever eavesdropper can exploit detector non-idealities by shining a bright classical light on the detector, forcing it to behave like a classical (linear) detector rather than a single-photon detector. This attack, demonstrated experimentally, can allow Eve to obtain full knowledge of the key without raising the error rate. Countermeasures include monitoring detector behaviour for anomalies and using measurement-device-independent (MDI) QKD protocols that eliminate all detector side-channel attacks.

### Hardware maturity

Quantum cryptography hardware is advancing rapidly, but it remains far less mature than conventional telecommunications equipment. Single-photon sources, detectors, and quantum random number generators are commercially available, but they are expensive, require specialised maintenance, and have limited operating environments (some detectors must be cooled to cryogenic temperatures).

Integration with existing telecommunications infrastructure is another challenge. Quantum signals and classical signals can share a fibre through wavelength-division multiplexing, but the classical signals generate noise (spontaneous Raman scattering) that can swamp the faint quantum signal. Careful wavelength planning and filtering are required.

### Cost

The cost of a QKD system remains high compared to software-based cryptographic solutions. A typical commercial QKD link costs tens to hundreds of thousands of dollars, not including the dedicated fibre or the trusted relay infrastructure. For most organisations, the cost-benefit analysis currently favours post-quantum cryptographic algorithms (software solutions that run on existing hardware) over QKD hardware deployments.

Costs are expected to decrease as manufacturing scales up, integrated photonic chips replace bulky optical components, and quantum repeaters eliminate the need for trusted relays. But as of the mid-2020s, cost remains a significant barrier to widespread adoption.

### Summary of challenges

| Challenge | Root cause | Current mitigation | Long-term solution |
|---|---|---|---|
| Decoherence | Interaction with environment | Active polarisation tracking, low-noise fibres | Better materials, topological protection |
| Distance limits | No-cloning theorem prevents amplification | Trusted relay nodes | Quantum repeaters |
| Photon loss | Fibre absorption, coupling losses | Low-loss fibre, optimised wavelengths | Quantum repeaters, satellite links |
| Detector imperfections | Noise, efficiency, timing | Better detectors, MDI-QKD | Ideal single-photon detectors |
| Hardware maturity | Young technology | Continued R&D, integration | Integrated photonic chips |
| Cost | Low production volume, exotic components | Government/military early adoption | Manufacturing scale-up |

---

## Worked Example: A Single Photon Through Polarisation Filters

This example traces a single photon through a sequence of polarisation measurements, showing exactly how the choice of measurement basis determines whether the outcome is predictable or random. Follow along step by step.

### Setup

Alice prepares a single photon polarised horizontally. In our qubit encoding:

- Horizontal polarisation (H) → |0⟩
- Vertical polarisation (V) → |1⟩

These two states form the rectilinear basis, also called the HV basis or the computational basis.

There is a second useful basis — the diagonal basis:

- +45° diagonal (D) → |+⟩ = (|0⟩ + |1⟩) / √2
- −45° diagonal (A) → |−⟩ = (|0⟩ − |1⟩) / √2

### Step 1: Preparation

Alice prepares the photon in the horizontal state:

> |ψ₁⟩ = |0⟩ (horizontal polarisation)

This means α = 1, β = 0. The photon is definitely horizontal — no superposition, no uncertainty.

### Step 2: Measurement in the correct basis (rectilinear)

Bob measures using a horizontal/vertical polarisation filter — the same basis Alice used.

Applying the Born rule:

> P(horizontal, i.e. |0⟩) = |α|² = |1|² = 1
>
> P(vertical, i.e. |1⟩) = |β|² = |0|² = 0

Bob gets horizontal with 100% certainty. The photon's state after measurement is still |0⟩. No information has been lost.

**Conclusion:** When the measurement basis matches the preparation basis, the outcome is deterministic.

### Step 3: Measurement in the wrong basis (diagonal)

Now suppose Bob instead measures using a diagonal polarisation filter — the {|+⟩, |−⟩} basis.

First we re-express Alice's state |0⟩ in the diagonal basis. Using |0⟩ = (|+⟩ + |−⟩) / √2:

> |ψ₁⟩ = |0⟩ = (1/√2)|+⟩ + (1/√2)|−⟩

The probability amplitudes in the diagonal basis are α_+ = 1/√2 and α_− = 1/√2.

Applying the Born rule:

> P(+45°, i.e. |+⟩) = |1/√2|² = 1/2
>
> P(−45°, i.e. |−⟩) = |1/√2|² = 1/2

Bob gets either +45° or −45° with equal probability — a completely random outcome. The measurement basis was "wrong" relative to the preparation basis, and the information about horizontal polarisation has been destroyed.

**Conclusion:** When the measurement basis does not match the preparation basis, the outcome is random and the original state information is irretrievably lost.

### Step 4: State after the wrong-basis measurement

Suppose Bob's diagonal measurement returned |+⟩. The photon is now in state |+⟩ = (|0⟩ + |1⟩)/√2. If someone subsequently measures this photon in the rectilinear basis:

> P(horizontal) = |1/√2|² = 1/2
>
> P(vertical) = |1/√2|² = 1/2

The photon that was originally definitely horizontal now has a 50/50 chance of being measured as vertical. The wrong-basis measurement has completely randomised the photon relative to its original preparation.

### Step 5: Why this matters for eavesdropping

Imagine Eve intercepts the photon between Alice and Bob. Eve does not know which basis Alice used, so she guesses — and half the time she guesses wrong. When she measures in the wrong basis and re-sends the photon to Bob, she has irreversibly randomised the state. Bob, who might measure in the correct basis, now gets the wrong answer 25% of the time (half the time Eve guesses wrong, and when she does, Bob gets the wrong result half the time: 1/2 × 1/2 = 1/4).

Alice and Bob can detect this by publicly comparing a random subset of their results. If the error rate is significantly above zero, they know someone has been tampering with the quantum channel. This is the fundamental mechanism behind the BB84 quantum key distribution protocol, which is the subject of Module 2 of this course.

---

## References

[1] M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information*, 10th Anniversary Edition. Cambridge University Press, 2010. — The standard graduate textbook covering quantum mechanics foundations, quantum circuits, quantum algorithms, quantum error correction, and quantum information theory.

[2] C. H. Bennett, "Quantum Cryptography Using Any Two Nonorthogonal States," *Physical Review Letters*, vol. 68, no. 21, pp. 3121–3124, 1992. — Introduces a simplified QKD protocol and discusses the fundamental principles of quantum communication security.

[3] A. Einstein, B. Podolsky, and N. Rosen, "Can Quantum-Mechanical Description of Physical Reality Be Considered Complete?," *Physical Review*, vol. 47, no. 10, pp. 777–780, 1935. — The original EPR paper proposing the thought experiment that led to the concept of quantum entanglement and decades of Bell-test experiments.

---

## Self-Check Questions

**Q1.** A qubit is in the state |ψ⟩ = (√3/2)|0⟩ + (1/2)|1⟩. What is the probability of measuring |0⟩? What is the probability of measuring |1⟩? Verify that the probabilities sum to 1.

**Q2.** Explain in your own words why superposition is not the same as classical uncertainty (i.e. why a qubit in superposition is not simply "either 0 or 1, and we don't know which"). What experimental evidence distinguishes the two?

**Q3.** Two qubits are in the Bell state |Φ+⟩ = (|00⟩ + |11⟩)/√2. Alice measures her qubit and obtains |1⟩. What is the state of Bob's qubit immediately after Alice's measurement? Would the result change if Alice and Bob were separated by 1,000 km?

**Q4.** State the no-cloning theorem in one sentence. Then explain why this theorem is essential for the security of quantum communication — what would go wrong if an eavesdropper could perfectly clone quantum states?

**Q5.** Name three engineering challenges facing practical quantum cryptography systems today, and for each one, briefly describe one strategy that researchers or engineers use to mitigate the challenge.

---

*End of Module 1. Proceed to Module 2: Quantum Key Distribution (QKD).*
