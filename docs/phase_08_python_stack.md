# Phase 8: Python Stack Setup

**Estimated time: 5-8 hours**

## Objective

Set up an isolated Python development environment with all the libraries needed for the hands-on phases (9-11): quantum simulation (Qiskit, Qiskit Aer), classical cryptography (`cryptography`), post-quantum cryptography (`liboqs-python`), and numerical computing (NumPy). Verify that every library is correctly installed and functional by running a verification script.

## Prerequisites

| Phase | Title | Why you need it |
|-------|-------|-----------------|
| 0-5 | [Phases 0-5](phase_00_prerequisites.md) | Foundations (especially Phase 0 for Python basics) |
| 6 | [PQC Theory](phase_06_pqc_theory.md) | Understanding what ML-KEM and ML-DSA do |
| 7 | [NIST Standards](phase_07_nist_standards.md) | Parameter sets and algorithm choices |

---

## Key Terms Glossary

| Term | Definition |
|------|-----------|
| **Virtual environment (venv)** | An isolated Python installation that keeps the packages for one project separate from all other projects and from your system Python. Without a venv, installing a library for Project A might break Project B if they need different versions of the same package. A venv is a self-contained folder (typically named `.venv`) that contains its own `python` binary and `pip`, so everything you install stays inside that folder. |
| **pip** | The standard Python package installer. It downloads packages from the Python Package Index (PyPI) and installs them into your current environment. When a venv is active, `pip install` places packages inside the venv folder, not globally. |
| **Package** | A distributable unit of Python code, typically published on PyPI. Examples: `numpy`, `cryptography`, `qiskit`. Packages can depend on other packages. |
| **Dependency** | A package that another package requires to function. For example, `qiskit` depends on `numpy`. When you install `qiskit`, pip automatically installs `numpy` if it is not already present. |
| **Qiskit** | IBM's open-source framework for quantum computing. It lets you build quantum circuits, run them on simulators or real quantum hardware (via the cloud), and analyse results. In this project we use Qiskit to simulate quantum circuits for the BB84 protocol [1]. |
| **Qiskit Aer** | A Qiskit extension that provides high-performance classical simulators for quantum circuits. The `AerSimulator` backend can simulate ideal (noise-free) circuits or realistic noisy circuits. We use Aer to run our BB84 simulations locally without needing access to real quantum hardware [2]. |
| **`cryptography` library** | A widely-used Python library that provides both high-level recipes (e.g. Fernet symmetric encryption) and low-level primitives (e.g. X25519 key exchange, AES-GCM, RSA, Ed25519). It wraps the OpenSSL C library for performance and correctness [3]. |
| **`liboqs-python`** | Python bindings for liboqs (the Open Quantum Safe C library). It provides access to post-quantum algorithms including ML-KEM (Kyber) and ML-DSA (Dilithium) via a simple Python API. This is how we will use PQC algorithms in Phases 10 and 11 [4]. |
| **NumPy** | The foundational Python library for numerical computing. It provides efficient multi-dimensional arrays and linear algebra operations. Our quantum simulator in Phase 9 uses NumPy arrays to represent quantum state vectors and gate matrices [5]. |
| **`requirements.txt`** | A text file listing all Python packages (with optional version constraints) that a project needs. Running `pip install -r requirements.txt` installs everything listed. This project's `requirements.txt` is at the repository root. |

---

## 8.1 Why Isolate Your Environment?

Before installing anything, it is essential to understand why we use a virtual environment rather than installing packages globally.

Your operating system may ship with a system Python that other tools depend on. If you install or upgrade packages globally, you risk breaking system tools or other projects. A virtual environment creates a sandboxed copy of Python where you can freely install, upgrade, and remove packages without side effects.

**Analogy.** Think of a virtual environment like a chemistry lab workbench with its own set of reagents. Each project gets its own workbench. If you spill something on Workbench A, Workbench B is unaffected. Without venvs, every project shares the same bench, and one spill can ruin everything.

Additionally, a `requirements.txt` file (or equivalent) records exactly which packages and versions your project needs. Anyone who clones your repository can recreate your exact environment with a single command [5].

---

## 8.2 System Prerequisites

Before creating the virtual environment, ensure you have the following installed on your system:

| Requirement | Minimum Version | How to check |
|-------------|----------------|--------------|
| Python | 3.10+ | `python3 --version` |
| pip | 22.0+ | `pip3 --version` |
| C compiler | (any) | `gcc --version` or `clang --version` |

A C compiler is required because some packages (`cryptography`, `liboqs-python`) include compiled C extensions. On macOS, the Xcode Command Line Tools provide `clang`. On Ubuntu/Debian, `build-essential` provides `gcc`.

If you are on macOS and do not have the Xcode Command Line Tools:

```bash
xcode-select --install
```

If you are on Ubuntu/Debian and do not have `gcc`:

```bash
sudo apt update && sudo apt install -y build-essential cmake
```

The `cmake` tool is also needed by `liboqs-python` because it builds the underlying C library during installation [4].

---

## 8.3 Creating the Virtual Environment

### Step 1: Navigate to the project root

Open your terminal and navigate to the project directory:

```bash
cd /path/to/Quantum\ Cryptography
```

Replace `/path/to/` with the actual path on your machine. On the author's system this is:

```bash
cd ~/Documents/CursorProject/Quantum\ Cryptography
```

### Step 2: Create the virtual environment

The `venv` module (bundled with Python 3.3+) creates a new virtual environment. We name it `.venv` by convention (the leading dot hides it from normal directory listings):

```bash
python3 -m venv .venv
```

This creates a `.venv/` folder containing a private copy of the Python interpreter, pip, and an empty `site-packages` directory where your installed packages will live.

### Step 3: Activate the virtual environment

Activation modifies your shell's PATH so that `python` and `pip` point to the venv's copies:

**macOS / Linux (bash/zsh):**

```bash
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows (cmd):**

```cmd
.venv\Scripts\activate.bat
```

After activation, your terminal prompt will change to show `(.venv)` at the beginning, confirming that the venv is active. You can verify by running:

```bash
which python
```

Expected output (macOS/Linux):

```
/path/to/Quantum Cryptography/.venv/bin/python
```

### Step 4: Upgrade pip

It is good practice to upgrade pip to the latest version inside the venv:

```bash
pip install --upgrade pip
```

---

## 8.4 Installing Dependencies

### 8.4.1 The Project's `requirements.txt`

This project maintains a [`requirements.txt`](../requirements.txt) at the repository root. At the time of writing, it contains:

```
numpy>=1.24
cryptography>=42.0
pytest>=8.0
matplotlib>=3.8
```

These are the core dependencies needed for the simulator and classical crypto phases. We will install these first, then add the quantum and post-quantum libraries.

### 8.4.2 Install Core Dependencies

With the venv active, run:

```bash
pip install -r requirements.txt
```

Expected output (abbreviated):

```
Collecting numpy>=1.24
  Downloading numpy-2.2.3-cp312-...
Collecting cryptography>=42.0
  Downloading cryptography-44.0.1-cp312-...
Collecting pytest>=8.0
  ...
Collecting matplotlib>=3.8
  ...
Successfully installed cryptography-44.0.1 matplotlib-3.9.4 numpy-2.2.3 pytest-8.3.4 ...
```

### 8.4.3 Install Qiskit and Qiskit Aer

Qiskit is IBM's quantum computing SDK. Qiskit Aer provides the simulator backends. Install both:

```bash
pip install 'qiskit>=1.0' 'qiskit-aer>=0.13'
```

Qiskit has many dependencies (Rust-compiled components, scipy, etc.), so this step may take a few minutes. Expected output (abbreviated):

```
Collecting qiskit>=1.0
  Downloading qiskit-1.3.2-cp312-...
Collecting qiskit-aer>=0.13
  Downloading qiskit_aer-0.16.1-cp312-...
Successfully installed qiskit-1.3.2 qiskit-aer-0.16.1 ...
```

### 8.4.4 Install liboqs-python (Post-Quantum Algorithms)

`liboqs-python` provides Python bindings for the Open Quantum Safe (OQS) library, giving access to ML-KEM, ML-DSA, and other post-quantum algorithms [4]:

```bash
pip install liboqs-python
```

This package builds the underlying C library (`liboqs`) from source during installation, which requires `cmake` and a C compiler. If the build fails, ensure you have the system prerequisites from Section 8.2.

Expected output (abbreviated):

```
Collecting liboqs-python
  Downloading liboqs_python-0.12.0.tar.gz
  ...
  Building wheel for liboqs-python ...
Successfully installed liboqs-python-0.12.0
```

> **Troubleshooting:** If installation fails with a CMake error, install CMake separately:
> ```bash
> pip install cmake
> ```
> Then retry `pip install liboqs-python`. On some systems you may also need `ninja`:
> ```bash
> pip install ninja
> ```

### 8.4.5 Verify All Packages

List all installed packages and their versions:

```bash
pip list
```

You should see (among others):

```
Package          Version
---------------- --------
cryptography     44.0.x
liboqs-python    0.12.x
matplotlib       3.9.x
numpy            2.2.x
pytest           8.3.x
qiskit           1.3.x
qiskit-aer       0.16.x
```

---

## 8.5 Worked Example: Verification Script

The following script tests that every library is correctly installed and functional. It performs one basic operation with each library and prints the result. If any import fails, you will see a clear error message.

### The Script

Save this as `verify_setup.py` in the project root (or run it interactively):

```python
"""
Verification script for the Quantum Cryptography project stack.
Run with: python verify_setup.py
"""

import sys


def check_numpy() -> None:
    import numpy as np

    a = np.array([[1, 2], [3, 4]])
    b = np.array([5, 6])
    result = a @ b
    assert result.tolist() == [17, 39], f"Unexpected result: {result}"
    print(f"  numpy {np.__version__}: matrix multiply OK -> {result.tolist()}")


def check_cryptography() -> None:
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey

    sk_a = X25519PrivateKey.generate()
    sk_b = X25519PrivateKey.generate()
    shared_a = sk_a.exchange(sk_b.public_key())
    shared_b = sk_b.exchange(sk_a.public_key())
    assert shared_a == shared_b, "X25519 shared secrets do not match"
    print(f"  cryptography: X25519 key exchange OK -> {shared_a[:8].hex()}...")


def check_qiskit() -> None:
    from qiskit import QuantumCircuit
    from qiskit_aer import AerSimulator

    qc = QuantumCircuit(1, 1)
    qc.h(0)
    qc.measure(0, 0)
    sim = AerSimulator()
    result = sim.run(qc, shots=100).result()
    counts = result.get_counts()
    assert "0" in counts or "1" in counts, f"Unexpected counts: {counts}"
    print(f"  qiskit {__import__('qiskit').__version__}: H-gate + measure OK -> {counts}")


def check_liboqs() -> None:
    import oqs

    kem = oqs.KeyEncapsulation("ML-KEM-768")
    public_key = kem.generate_keypair()
    ciphertext, shared_secret_enc = kem.encap_secret(public_key)
    shared_secret_dec = kem.decap_secret(ciphertext)
    assert shared_secret_enc == shared_secret_dec, "ML-KEM shared secrets do not match"
    print(f"  liboqs-python: ML-KEM-768 encap/decap OK -> {shared_secret_enc[:8].hex()}...")


def check_matplotlib() -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots()
    ax.plot([1, 2, 3], [1, 4, 9])
    plt.close(fig)
    print(f"  matplotlib {matplotlib.__version__}: plot creation OK")


def check_pytest() -> None:
    import pytest

    print(f"  pytest {pytest.__version__}: import OK")


def main() -> None:
    checks = [
        ("NumPy", check_numpy),
        ("cryptography", check_cryptography),
        ("Qiskit + Aer", check_qiskit),
        ("liboqs-python", check_liboqs),
        ("matplotlib", check_matplotlib),
        ("pytest", check_pytest),
    ]

    print(f"Python {sys.version}")
    print(f"Verifying {len(checks)} libraries...\n")

    passed = 0
    failed = 0

    for name, func in checks:
        try:
            func()
            passed += 1
        except ImportError as exc:
            print(f"  {name}: IMPORT FAILED -> {exc}")
            failed += 1
        except Exception as exc:
            print(f"  {name}: CHECK FAILED -> {exc}")
            failed += 1

    print(f"\nResult: {passed}/{len(checks)} passed, {failed}/{len(checks)} failed.")

    if failed > 0:
        print("\nFix the failing libraries before proceeding to Phase 9.")
        sys.exit(1)
    else:
        print("\nAll checks passed. You are ready for Phase 9!")
        sys.exit(0)


if __name__ == "__main__":
    main()
```

### Running the Verification Script

With the venv active, run:

```bash
python verify_setup.py
```

### Expected Output (All Passing)

```
Python 3.12.x (main, ...) [Clang 16.0.0 ...]
Verifying 6 libraries...

  numpy 2.2.3: matrix multiply OK -> [17, 39]
  cryptography: X25519 key exchange OK -> a3f1b2c9...
  qiskit 1.3.2: H-gate + measure OK -> {'0': 48, '1': 52}
  liboqs-python: ML-KEM-768 encap/decap OK -> 7e2d4f91...
  matplotlib 3.9.4: plot creation OK
  pytest 8.3.4: import OK

Result: 6/6 passed, 0/6 failed.

All checks passed. You are ready for Phase 9!
```

The exact hex values and Qiskit measurement counts will differ each run (they involve randomness), but the structure should match.

### Expected Output (Partial Failure)

If `liboqs-python` is not installed:

```
Python 3.12.x (main, ...) [Clang 16.0.0 ...]
Verifying 6 libraries...

  numpy 2.2.3: matrix multiply OK -> [17, 39]
  cryptography: X25519 key exchange OK -> a3f1b2c9...
  qiskit 1.3.2: H-gate + measure OK -> {'0': 53, '1': 47}
  liboqs-python: IMPORT FAILED -> No module named 'oqs'
  matplotlib 3.9.4: plot creation OK
  pytest 8.3.4: import OK

Result: 5/6 passed, 1/6 failed.

Fix the failing libraries before proceeding to Phase 9.
```

---

## 8.6 Understanding What Each Library Does

Now that everything is installed, here is a quick map of which library serves which purpose across the remaining phases:

| Library | Phase 9 (Simulator) | Phase 10 (Crypto) | Phase 11 (Capstone) |
|---------|--------------------|--------------------|---------------------|
| **numpy** | State vectors, gate matrices | — | Data analysis |
| **qiskit + aer** | — | BB84 circuit simulation | Comparison experiments |
| **cryptography** | — | X25519, AES-GCM, RSA, Ed25519 | Classical benchmarks |
| **liboqs-python** | — | ML-KEM, ML-DSA | PQC benchmarks |
| **matplotlib** | — | — | Plots and visualisations |
| **pytest** | Unit tests | Unit tests | Integration tests |

### numpy

NumPy provides the numerical backbone for our custom quantum simulator. In Phase 9, you will represent an *n*-qubit quantum state as a complex-valued NumPy array of length 2ⁿ. Gate operations become matrix multiplications, and measurement involves computing probabilities from amplitude magnitudes [5].

### qiskit + qiskit-aer

In Phase 10, you will implement the BB84 quantum key distribution protocol using Qiskit circuits. The `AerSimulator` backend simulates these circuits on your classical computer, producing measurement results as if you ran them on a real quantum device. Qiskit Aer's noise models can also simulate realistic imperfections [1][2].

### cryptography

The `cryptography` library provides the classical cryptographic primitives you will use in Phase 10: X25519 for key exchange, AES-GCM for symmetric encryption, RSA for public-key encryption, and Ed25519 for signatures. All operations use audited, production-grade OpenSSL bindings [3].

### liboqs-python

This library gives you access to the NIST-standardised post-quantum algorithms. In Phase 10, you will use `oqs.KeyEncapsulation("ML-KEM-768")` for post-quantum key encapsulation and `oqs.Signature("ML-DSA-65")` for post-quantum digital signatures. In Phase 11, you will benchmark these against their classical counterparts [4].

### matplotlib

In Phase 11, you will visualise experimental results: key exchange latencies, ciphertext sizes, error rates under eavesdropping, and more. Matplotlib is the standard Python plotting library [5].

### pytest

pytest is the testing framework used throughout the project. Each module you build in Phases 9-10 should have corresponding tests in the `tests/` directory. Run them with:

```bash
pytest tests/ -v
```

---

## 8.7 Common Troubleshooting

| Problem | Likely Cause | Solution |
|---------|-------------|----------|
| `ModuleNotFoundError: No module named 'oqs'` | `liboqs-python` not installed or build failed | Re-run `pip install liboqs-python`. Ensure `cmake` and a C compiler are available. |
| `ModuleNotFoundError: No module named 'qiskit_aer'` | Qiskit Aer not installed separately | Run `pip install qiskit-aer`. Qiskit does not bundle Aer by default since v1.0. |
| Build error mentioning `cmake` | CMake not found on system | Run `pip install cmake` or install via your OS package manager. |
| `RuntimeError: ... OpenSSL ...` | Incompatible system OpenSSL | Upgrade `cryptography`: `pip install --upgrade cryptography`. On macOS, `brew install openssl` may help. |
| Venv activation does nothing | Wrong shell or path | Ensure you use `source .venv/bin/activate` (not `.venv/bin/activate` alone). On Windows, use the PowerShell or cmd variant. |
| `pip install` is slow | Large downloads or compilation | Be patient on first install. Consider using `pip install --prefer-binary` to avoid compiling from source where wheels are available. |

---

## 8.8 Quick-Reference: Complete Setup Commands

For convenience, here is the entire setup sequence as a single block of commands (macOS/Linux):

```bash
cd ~/Documents/CursorProject/Quantum\ Cryptography

python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip

pip install -r requirements.txt
pip install 'qiskit>=1.0' 'qiskit-aer>=0.13'
pip install liboqs-python

python verify_setup.py
```

If all six checks pass, your environment is ready for Phase 9.

---

## 8.9 Freezing Your Environment

After verifying that everything works, it is good practice to record the exact versions of all installed packages. This makes your setup reproducible:

```bash
pip freeze > requirements-lock.txt
```

The resulting `requirements-lock.txt` will contain pinned versions like:

```
cryptography==44.0.1
liboqs-python==0.12.0
matplotlib==3.9.4
numpy==2.2.3
pytest==8.3.4
qiskit==1.3.2
qiskit-aer==0.16.1
...
```

Keep `requirements.txt` (with flexible version ranges) as the human-readable specification and `requirements-lock.txt` (with exact pinned versions) as the reproducibility record. If someone needs to recreate your exact environment:

```bash
pip install -r requirements-lock.txt
```

---

## Self-Check Questions

1. **Why venv?** Explain in your own words why you should use a virtual environment rather than installing packages globally. What could go wrong without one?

2. **Dependency chain.** When you run `pip install qiskit`, pip also installs `scipy`, `rustworkx`, and several other packages you did not ask for. Why? What is this mechanism called?

3. **Verification purpose.** The verification script tests ML-KEM-768 by performing encapsulation and decapsulation. What specific property is it checking when it asserts `shared_secret_enc == shared_secret_dec`?

4. **requirements.txt vs. lock file.** What is the difference between `requirements.txt` (with `>=` version ranges) and `requirements-lock.txt` (with `==` pinned versions)? When would you use each?

5. **Library roles.** Without looking at the table in Section 8.6, name which library you would use for each task: (a) simulate a quantum circuit for BB84, (b) perform an X25519 key exchange, (c) run ML-KEM-768 key encapsulation, (d) multiply two matrices representing quantum gates.

---

## References

1. Qiskit Installation Guide. https://docs.quantum.ibm.com/guides/install-qiskit
2. Qiskit Aer Getting Started. https://qiskit.github.io/qiskit-aer/getting_started.html
3. Python `cryptography` library — X25519. https://cryptography.io/en/latest/hazmat/primitives/asymmetric/x25519/
4. Open Quantum Safe — liboqs-python. https://github.com/open-quantum-safe/liboqs-python
5. NumPy Quickstart Tutorial. https://numpy.org/doc/stable/user/quickstart.html
