---
declaration: theorem
origin: cited
lean: Erdos1015.erdos_1015, Erdos1015.erdos_1015.variants.linear, Erdos1015.erdos_1015.variants.root, Erdos1015.erdos_1015.variants.upper
statement: formalized
---

# Erdős Problem 1015

> *References:*
> - [erdosproblems.com/1015](https://www.erdosproblems.com/1015)
> - [BES75] Burr, S. A., Erdős, P. and Spencer, J. H., *Ramsey theorems for multiple copies of
>   graphs*. Trans. Amer. Math. Soc. (1975), 87-99.
> - [Er71] Erdős, P., *Some unsolved problems in graph theory and combinatorial analysis*.
>   Combinatorial Mathematics and its Applications (Proc. Conf., Oxford, 1969) (1971), 97-109.
> - [Mo66b] Moon, J. W., *Disjoint triangles in chromatic graphs*. Math. Mag. (1966), 259-261.

*Quoted from [FormalConjectures/ErdosProblems/1015.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1015.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1015](https://www.erdosproblems.com/1015).

The file states 4 research or textbook statements: 4 solved.

## `Erdos1015.erdos_1015`

Solved: stated here without proof.

> Let $f(t)$ be minimal such that, in any two-colouring of the edges of $K_n$, the vertices can be
> partitioned into vertex disjoint monochromatic copies of $K_t$ (not necessarily the same colour)
> with at most $f(t)$ vertices remaining. Estimate $f(t)$.
>
> A question of Moon [Mo66b]. The answer depends on $n$, and Erdős presumably intended $n$ to be
> sufficiently large depending on $t$. Burr, Erdős, and Spencer [BES75] proved that, for $t\geq 3$
> and $n$ sufficiently large depending on $t$, the answer is $R(t,t-1)-1+x$, where $0\leq x\lt t$ is
> such that $n\equiv R(t,t-1)-1+x\pmod{t}$.
>
> The number of remaining vertices is always congruent to $n$ modulo $t$. For $t=3$ the value is
> at most $4$, which is the result of Moon [Mo66b].

```lean
theorem erdos_1015 :
    ∀ t ≥ 3, ∀ᶠ n in atTop, f t n = erdos_1015.answer t n
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1015.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1015.lean#L83).

## `Erdos1015.erdos_1015.variants.linear`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000057](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000057).

> Is it true that $f(t)\ll t$?
>
> No: $f(t, n)\geq R(t,t-1)-1$ for all large $n$, and $R(t,t-1)$ grows exponentially in $t$.

```lean
theorem erdos_1015.variants.linear :
    ¬ ∃ C : ℝ, ∀ t ≥ 1, ∀ᶠ n in atTop, (f t n : ℝ) ≤ C * t
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1015.lean, line 94](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1015.lean#L94).

## `Erdos1015.erdos_1015.variants.root`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000057](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000057).

> Is it true that $f(t)^{1/t}\to 1$?
>
> No: $f(t, n)\geq R(t,t-1)-1$ for all large $n$, and $R(t,t-1)\geq 2^{(t-1)/2}$.

```lean
theorem erdos_1015.variants.root :
    ¬ ∀ ε > (0 : ℝ), ∀ᶠ t : ℕ in atTop, ∀ᶠ n in atTop,
      (f t n : ℝ) ^ (1 / (t : ℝ)) ≤ 1 + ε
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1015.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1015.lean#L105).

## `Erdos1015.erdos_1015.variants.upper`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000057](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000057).

> Erdős [Er71] noted that $f(t)\ll 4^t$, by comparing to the Ramsey number $R(t)$.

```lean
theorem erdos_1015.variants.upper :
    ∃ C : ℝ, ∀ t ≥ 1, ∀ᶠ n in atTop, (f t n : ℝ) ≤ C * 4 ^ t
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1015.lean, line 115](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1015.lean#L115).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1015.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1015.lean)
- [erdosproblems.com/1015](https://www.erdosproblems.com/1015)
