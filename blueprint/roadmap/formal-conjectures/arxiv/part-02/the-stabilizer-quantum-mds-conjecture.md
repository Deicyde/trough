---
declaration: theorem
origin: cited
lean: Arxiv.«1907.07733».QuantumMDS.quantum_mds
statement: formalized
---

# The stabilizer quantum MDS conjecture

> A quantum maximum distance separable (QMDS) code attains the quantum Singleton bound.
> Huber and Grassl conjecture that a stabilizer QMDS code of distance at least three on
> $q$-level systems has length at most $q^2+1$, except for one family in even characteristic.
>
> In the additive model, each site carries a pair of elements of the field of order $q$.
> The stabilizer labels form an additive subgroup orthogonal to itself for the trace-symplectic
> pairing. They need not form a vector space over the full field.
>
> *References:*
> - F. Huber and M. Grassl, *Quantum Codes of Maximal Distance and Highly Entangled Subspaces*,
>   [arXiv:1907.07733](https://arxiv.org/abs/1907.07733), Section 11, Conjecture 12, and Appendix C.
> - A. Ketkar, A. Klappenecker, S. Kumar and P. K. Sarvepalli,
>   [Nonbinary Stabilizer Codes over Finite Fields](https://arxiv.org/abs/quant-ph/0508070),
>   Theorem 13 and Lemma 14.

*Quoted from [FormalConjectures/Arxiv/1907.07733/QuantumMDS.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1907.07733/QuantumMDS.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 11 test statements, counted here but not shown.

## `Arxiv.«1907.07733».QuantumMDS.quantum_mds`

Open: stated without proof.

> **Huber–Grassl, Conjecture 12.** For $d\ge 3$ a stabilizer QMDS code over the field of
> order $q$ has $n\le q^2+1$, except for $[[q^2+2,q^2-4,4]]_q$ when $q$ is even.

```lean
theorem quantum_mds (p : ℕ) [Finite F] [Algebra (ZMod p) F] [DecidableEq F]
    (C : AddSubgroup (PauliWord F n)) (k d : ℕ) :
    p.Prime → 3 ≤ d → IsStabilizerQMDS p C k d → WithinBound (Nat.card F) n k d
```

Category `research open`; AMS [81 Quantum theory](../../by-subject/part-03/81-quantum-theory/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/1907.07733/QuantumMDS.lean, line 148](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1907.07733/QuantumMDS.lean#L148).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/1907.07733/QuantumMDS.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/1907.07733/QuantumMDS.lean)
- [arXiv:1907.07733](https://arxiv.org/abs/1907.07733)
