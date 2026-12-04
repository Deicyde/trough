---
declaration: theorem
origin: cited
lean: Arxiv.«2106.03214».StabilizerRank.superpolynomial_stabilizer_rank
statement: formalized
---

# Stabilizer rank of magic-state tensor powers

> The stabilizer rank of a quantum state is the least number of stabilizer states whose complex
> linear span contains it. On the Boolean cube, stabilizer states are quadratic phases supported
> on affine subspaces. Tensor powers of the qubit $T$ magic state have amplitudes proportional
> to $\exp(\pi i/4)^{|x|}$, where $|x|$ is Hamming weight. Their rank controls classical simulation
> methods for circuits with non-Clifford gates.
>
> *References:*
> - S. Peleg, A. Shpilka and B. L. Volk,
>   [Lower Bounds on Stabilizer Rank](https://arxiv.org/abs/2106.03214), Sections 1.4, 1.5 and 2.1.
> - P. Sinha and B. Lovitz,
>   [Improved bounds on stabilizer extent and Clifford rank](https://arxiv.org/abs/2610.06819).

*Quoted from [FormalConjectures/Arxiv/2106.03214/StabilizerRank.lean](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Arxiv/2106.03214/StabilizerRank.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [9eff2f0c](https://github.com/google-deepmind/formal-conjectures/tree/9eff2f0c9a99a20a3509096edee655025c1c44f1), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 11 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«2106.03214».StabilizerRank.superpolynomial_stabilizer_rank`

Open: stated without proof.

> Does the stabilizer rank of $T^{\otimes n}$ grow faster than every polynomial? This is the
> super-polynomial lower-bound problem in [Peleg–Shpilka–Volk, Sections 1.1 and 1.5]. Its
> normalization and its Clifford-equivalent $H$-state formulation have the same rank.

```lean
theorem superpolynomial_stabilizer_rank :
    ∀ d C : ℕ, ∃ N : ℕ, ∀ n ≥ N, ∀ r : ℕ,
      HasStabilizerDecomposition r (magicState n) → C * n ^ d < r
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [81 Quantum theory](../../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/Arxiv/2106.03214/StabilizerRank.lean, line 205](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Arxiv/2106.03214/StabilizerRank.lean#L205).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2106.03214/StabilizerRank.lean at 9eff2f0c](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Arxiv/2106.03214/StabilizerRank.lean)
- [Lower Bounds on Stabilizer Rank](https://arxiv.org/abs/2106.03214)
