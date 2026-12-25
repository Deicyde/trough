---
declaration: theorem
origin: cited
lean: Erdos555.erdos_555, Erdos555.erdos_555.variants.chung_graham
statement: formalized
---

# Erdős Problem 555

> *References:*
> - [erdosproblems.com/555](https://www.erdosproblems.com/555)
> - [ChGr75] Chung, F. R. K. and Graham, R. L., *On multicolor Ramsey numbers for complete bipartite
>   graphs*. Journal of Combinatorial Theory, Series B **18** (1975), 164-169.

*Quoted from [FormalConjectures/ErdosProblems/555.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/555.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/555](https://www.erdosproblems.com/555).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos555.erdos_555`

Open: stated without proof.

> Let $R_k(G)$ be the least $m$ such that every $k$-colouring of the edges of $K_m$ contains a
> monochromatic copy of $G$. Determine $R_k(C_{2n})$.

```lean
theorem erdos_555 : EvenCycleRamseyFunction erdos_555.answer
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/555.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/555.lean#L70).

## `Erdos555.erdos_555.variants.chung_graham`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000142&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000142&version=1).

> Chung and Graham [ChGr75, Corollary 1]: $R_k(C_4) \le k^2 + k + 1$ for $k \ge 2$. That is, for
> every $m \ge k^2 + k + 1$, every $k$-colouring of the edges of $K_m$ contains a monochromatic
> $C_4$. The problem page states the bound for all $k$, but it fails for $k = 1$, since
> $R_1(C_4) = 4$.

```lean
theorem erdos_555.variants.chung_graham (k : ℕ) (hk : 2 ≤ k) (m : ℕ) (hm : k ^ 2 + k + 1 ≤ m)
    (χ : EdgeColoring m k) : ContainsMonochromaticCopy (EvenCycleAdj 2) χ
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/555.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/555.lean#L81).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/555.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/555.lean)
- [erdosproblems.com/555](https://www.erdosproblems.com/555)
