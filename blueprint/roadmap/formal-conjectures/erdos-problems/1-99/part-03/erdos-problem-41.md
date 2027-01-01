---
declaration: theorem
origin: cited
lean: Erdos41.erdos_41, Erdos41.erdos_41.variants.pairwise, Erdos41.erdos_41.variants.even
statement: formalized
---

# Erdős Problem 41

> *References:*
> - [erdosproblems.com/41](https://www.erdosproblems.com/41)
> - [Na89] Nash, John C. M., *On $B_4$-sequences*. Canad. Math. Bull. (1989), 446--449.
> - [Ch93] Chen, Sheng, *On Sidon sequences of even orders*. Acta Arith. (1993), 325--330.
> - [Ch96b] Chen, Sheng, *A note on $B_{2k}$ sequences*. J. Number Theory (1996), 1--3.

*Quoted from [FormalConjectures/ErdosProblems/41.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/41.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/41](https://www.erdosproblems.com/41).

The file states 3 research or textbook statements: 1 open and 2 solved.

## `Erdos41.erdos_41`

Open: stated without proof.

> Let $A \subset \mathbb{N}$ be an infinite set such that the triple sums $a+b+c$ are all distinct
> for $a,b,c \in A$ (aside from the trivial coincidences). Is it true that
>
> $$\liminf_{N \to \infty} \frac{\lvert A \cap \{1,\ldots,N\}\rvert}{N^{1/3}}=0?$$

```lean
theorem erdos_41 (A : Set ℕ) (h_triple : NtupleCondition A 3) (h_infinite : A.Infinite) :
    Filter.atTop.liminf (fun N => (A ∩ Icc 1 N).ncard / (N : ℝ)^(1/3 : ℝ)) = 0
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/41.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/41.lean#L59).

## `Erdos41.erdos_41.variants.pairwise`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000008](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000008).

> Erdős proved that if the pairwise sums $a+b$ are all distinct aside from the trivial
> coincidences, then
>
> $$\liminf_{N \to \infty} \frac{\lvert A \cap \{1,\ldots,N\}\rvert}{N^{1/2}}=0.$$

```lean
theorem erdos_41.variants.pairwise (A : Set ℕ) (hA₂ : NtupleCondition A 2) (hA : A.Infinite) :
    Filter.atTop.liminf (fun N => (A ∩ Icc 1 N).ncard / (N : ℝ).sqrt) = 0
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/41.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/41.lean#L70).

## `Erdos41.erdos_41.variants.even`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000127&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000127&version=1).

> Let $k \geq 1$. If $A \subset \mathbb{N}$ is an infinite set such that the sums of $2k$ elements
> of $A$ are all distinct aside from the trivial coincidences, then
>
> $$\liminf_{N \to \infty} \frac{\lvert A \cap \{1,\ldots,N\}\rvert}{N^{1/(2k)}}=0.$$
>
> This was proved for $2k = 4$ by Nash [Na89] and for all even $2k$ by Chen [Ch93] [Ch96b].

```lean
theorem erdos_41.variants.even (k : ℕ) (hk : 1 ≤ k) (A : Set ℕ)
    (hA : NtupleCondition A (2 * k)) (h_infinite : A.Infinite) :
    Filter.atTop.liminf (fun N => (A ∩ Icc 1 N).ncard / (N : ℝ) ^ (1 / (2 * k : ℝ))) = 0
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/41.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/41.lean#L83).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/41.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/41.lean)
- [erdosproblems.com/41](https://www.erdosproblems.com/41)
