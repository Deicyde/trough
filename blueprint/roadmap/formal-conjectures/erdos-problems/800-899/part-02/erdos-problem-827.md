---
declaration: theorem
origin: cited
lean: Erdos827.erdos_827, Erdos827.erdos_827.variants.martinez_roldan_pensado, Erdos827.erdos_827.variants.n_four_le, Erdos827.erdos_827.variants.n_five_le, Erdos827.erdos_827.variants.rectangular_hyperbola_sharp
statement: formalized
---

# Erdős Problem 827

> *References:*
> - [erdosproblems.com/827](https://www.erdosproblems.com/827)
> - [Er75h] Erdős, P., *Some problems on elementary geometry*. Austral. Math. Soc. Gaz. 2 (1975),
>   2-3.
> - [Er78c] Erdős, P., *Some more problems on elementary geometry*. Austral. Math. Soc. Gaz. 5
>   (1978), 52-54.
> - [MaRo15] Martínez, L. and Roldán-Pensado, E., *Points defining triangles with distinct
>   circumradii*. Acta Math. Hungar. 145 (2015), 136-141.
>   [arXiv:1402.6276](https://arxiv.org/abs/1402.6276)
> - [MRR15] Martínez-Sandoval, L., Raggi, M., and Roldán-Pensado, E., *A sunflower anti-Ramsey
>   theorem and its applications*. [arXiv:1505.05170](https://arxiv.org/abs/1505.05170) (2015).

*Quoted from [FormalConjectures/ErdosProblems/827.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/827.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/827](https://www.erdosproblems.com/827).

The file states 5 research or textbook statements: 1 open and 4 solved. It also has 1 API statement, counted here but not shown.

## `Erdos827.erdos_827`

Open: stated without proof.

> Let $n_k$ be minimal such that if $n_k$ points in $\mathbb{R}^2$ are in general position then
> there exists a subset of $k$ points such that all $\binom{k}{3}$ triples determine circles of
> different radii.
>
> Determine $n_k$.
>
> General position means that no three points are collinear and no four are concyclic, as in
> [Er75h] (quoted in [MaRo15]).

```lean
theorem erdos_827 : n = erdos_827.answer
```

Category `research open`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/827.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/827.lean#L83).

## `Erdos827.erdos_827.variants.martinez_roldan_pensado`

Solved: stated here without proof.

> In [Er78c] Erdős gave an argument for $n_k \leq k+2\binom{k-1}{2}\binom{k-1}{3}$, but this
> argument is incorrect, as explained by Martínez and Roldán-Pensado [MaRo15], who give a corrected
> argument that proves $n_k\ll k^9$. Martínez-Sandoval, Raggi, and Roldán-Pensado
> [MRR15, Corollary 1(1)] subsequently improved this to $n_k \ll k^5 / \log k$.
>
> [MaRo15, Theorem 1.1] assumes only that no four points lie on a line or a circle. That class
> contains the sets in general position, so the bound holds for $n_k$ as defined here.

```lean
theorem erdos_827.variants.martinez_roldan_pensado :
    (fun k : ℕ ↦ (n k : ℝ)) =O[atTop] fun k : ℕ ↦ (k : ℝ) ^ 9
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/827.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/827.lean#L96).

## `Erdos827.erdos_827.variants.n_four_le`

Solved: stated here without proof.

> Martínez and Roldán-Pensado [MaRo15, Theorem 1.2] show that $n_4 \leq 9$. Under the general
> position convention used here (no three collinear, no four concyclic), the exact value $n_4 = 7$
> was later established computationally and independently machine-checked in Lean 4 (see
> [erdosproblems.com/forum/thread/827](https://www.erdosproblems.com/forum/thread/827) and
> [Kiichi's Lean 4 write-up](https://computoergosum.com/en/principia/erdos-827-n4.html)).

```lean
theorem erdos_827.variants.n_four_le : n 4 ≤ 9
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/827.lean, line 108](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/827.lean#L108).

## `Erdos827.erdos_827.variants.n_five_le`

Solved: stated here without proof.

> Martínez and Roldán-Pensado [MaRo15, Theorem 1.2] show that $n_5 \leq 37$.

```lean
theorem erdos_827.variants.n_five_le : n 5 ≤ 37
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/827.lean, line 115](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/827.lean#L115).

## `Erdos827.erdos_827.variants.rectangular_hyperbola_sharp`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000003&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000003&version=1).

> For points in general position on the rectangular hyperbola $xy=1$, the least size
> guaranteeing five points with ten pairwise distinct triangle circumradii is $13$.
>
> evstki [announced the same bound](https://lefttosolve.com/api/desk/board?problem=Erdos827.erdos_827.variants.n_five_le&since=1019934)
> before the independent Lean proof linked below. The unrestricted planar case remains open.

```lean
theorem erdos_827.variants.rectangular_hyperbola_sharp :
    IsLeast
      {m : ℕ | ∀ S : Finset ℝ², S.card = m → InGeneralPosition (S : Set ℝ²) →
        (∀ p ∈ S, p 0 * p 1 = 1) → ∃ T ⊆ S, T.card = 5 ∧ HasDistinctCircumradii T} 13
```

Category `research solved`; AMS [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/827.lean, line 127](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/827.lean#L127).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/827.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/827.lean)
- [erdosproblems.com/827](https://www.erdosproblems.com/827)
