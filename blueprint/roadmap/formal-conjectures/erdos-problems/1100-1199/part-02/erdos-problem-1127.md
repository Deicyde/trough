---
declaration: theorem
origin: cited
lean: Erdos1127.erdos_1127, Erdos1127.erdos_1127.variants.kunen, Erdos1127.erdos_1127.variants.davies, Erdos1127.erdos_1127.variants.erdos_kakutani, Erdos1127.erdos_1127.variants.erdos_hajnal
statement: formalized
---

# Erdős Problem 1127

> *References:*
> - [erdosproblems.com/1127](https://www.erdosproblems.com/1127)
> - [ErKa43] Erdős, P. and Kakutani, S., _On non-denumerable graphs_,
>   Bull. Amer. Math. Soc. 49 (1943), 457–461.
> - [Da72] Davies, R. O., _Partitioning the plane into denumerably many sets
>   without repeated distances_, Proc. Cambridge Philos. Soc. 72 (1972), 179–183.
> - [Ku87] Kunen, K., _Partitioning Euclidean space_,
>   Math. Proc. Cambridge Philos. Soc. 102 (1987), 379–383.
> - [Er81b] Erdős, P., _My Scottish Book ‘Problems’_, in *The Scottish Book*,
>   pp. 31–32 (second-edition numbering).

*Quoted from [FormalConjectures/ErdosProblems/1127.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1127.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1127](https://www.erdosproblems.com/1127).

The file states 5 research or textbook statements: 5 solved. It also has 1 test statement, counted here but not shown.

## `Erdos1127.erdos_1127`

Solved: stated here without proof.

> **Erdős Problem 1127:**
> Can $\mathbb{R}^n$ be decomposed into countably many sets such that all the
> pairwise distances within each set are distinct?
>
> The answer is independent of ZFC: it is yes under the continuum hypothesis
> (Kunen [Ku87], building on Erdős–Kakutani [ErKa43] for $n = 1$ and
> Davies [Da72] for $n = 2$), while Erdős and Hajnal showed that if the continuum
> hypothesis fails then even a decomposition of $\mathbb{R}$ into countably many
> such sets is impossible.

```lean
theorem erdos_1127 : (𝔠 = ℵ_ 1) ↔ ∀ n : ℕ, Decomposable n
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1127.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1127.lean#L63).

## `Erdos1127.erdos_1127.variants.kunen`

Solved: stated here without proof.

> Kunen [Ku87] proved that, assuming the continuum hypothesis, $\mathbb{R}^n$ can be
> decomposed into countably many sets within each of which all pairwise distances
> are distinct, for every $n$.

```lean
theorem erdos_1127.variants.kunen (hCH : 𝔠 = ℵ_ 1) : ∀ n, Decomposable n
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1127.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1127.lean#L72).

## `Erdos1127.erdos_1127.variants.davies`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000011](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-20-000011).

> Davies [Da72] proved that, assuming the continuum hypothesis, the plane
> $\mathbb{R}^2$ can be decomposed into countably many sets without repeated
> distances.

```lean
theorem erdos_1127.variants.davies (hCH : 𝔠 = ℵ_ 1) : Decomposable 2
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1127.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1127.lean#L82).

## `Erdos1127.erdos_1127.variants.erdos_kakutani`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000239](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000239).

> Erdős and Kakutani [ErKa43] proved that the continuum hypothesis is equivalent
> to the statement that $\mathbb{R} \setminus \{0\}$ is the union of countably many sets, each of
> which is linearly independent over $\mathbb{Q}$. In particular, the continuum
> hypothesis implies the case $n = 1$ of Erdős Problem 1127.

```lean
theorem erdos_1127.variants.erdos_kakutani :
    (𝔠 = ℵ_ 1) ↔ ∃ A : ℕ → Set ℝ,
      (⋃ i, A i) = ({0} : Set ℝ)ᶜ ∧ ∀ i, LinearIndepOn ℚ id (A i)
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1127.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1127.lean#L93).

## `Erdos1127.erdos_1127.variants.erdos_hajnal`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000239](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000239).

> Erdős and Hajnal proved that if the continuum hypothesis fails, then in any
> decomposition of $\mathbb{R}$ into countably many sets, one of the sets contains
> four points determining only four distances. In particular, $\mathbb{R}$ cannot
> be decomposed into countably many sets within each of which all pairwise
> distances are distinct.

```lean
theorem erdos_1127.variants.erdos_hajnal (hCH : ℵ_ 1 < 𝔠) :
    ¬ ∃ A : ℕ → Set ℝ,
      (⋃ i, A i) = Set.univ ∧ ∀ i, PairwiseDistinctDistances (A i)
```

Category `research solved`; AMS [03 Mathematical logic and foundations](../../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [52 Convex and discrete geometry](../../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/ErdosProblems/1127.lean, line 107](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1127.lean#L107).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1127.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1127.lean)
- [erdosproblems.com/1127](https://www.erdosproblems.com/1127)
