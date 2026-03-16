#!/usr/bin/env python3
"""Experiment: Compare BB84 QKD with and without an eavesdropper (Eve).

Runs multiple BB84 sessions and reports sifted key length and QBER.
"""

from __future__ import annotations

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from crypto.quantum.bb84 import bb84_session


def main() -> None:
    n_qubits = 2000
    seed = 42

    print("=" * 60)
    print("BB84 QKD Comparison: With vs Without Eavesdropper")
    print("=" * 60)
    print(f"  Qubits per session: {n_qubits}")
    print(f"  Seed: {seed}")
    print()

    scenarios = [
        ("No Eve (eve_intercept_prob=0.0)", 0.0),
        ("Partial Eve (eve_intercept_prob=0.5)", 0.5),
        ("Full Eve (eve_intercept_prob=1.0)", 1.0),
    ]

    for label, eve_prob in scenarios:
        result = bb84_session(n=n_qubits, eve_intercept_prob=eve_prob, seed=seed)
        sifted_len = len(result["sifted_indices"])
        qber = result["qber"]
        keys_match = result["alice_key"] == result["bob_key"]

        print(f"--- {label} ---")
        print(f"  Sifted key length : {sifted_len} / {n_qubits} "
              f"({sifted_len / n_qubits:.1%})")
        print(f"  QBER              : {qber:.4f} ({qber:.1%})")
        print(f"  Keys match        : {keys_match}")

        if qber > 0.11:
            print("  ** WARNING: QBER > 11% -- eavesdropping suspected! **")
        else:
            print("  Channel appears secure.")
        print()

    print("=" * 60)
    print("Interpretation:")
    print("  - No Eve:   QBER = 0, keys match perfectly.")
    print("  - Full Eve: QBER ~ 25%, keys diverge (eavesdropper detected).")
    print("  - BB84's security comes from the fact that eavesdropping")
    print("    introduces measurable errors due to quantum mechanics.")
    print("=" * 60)


if __name__ == "__main__":
    main()
