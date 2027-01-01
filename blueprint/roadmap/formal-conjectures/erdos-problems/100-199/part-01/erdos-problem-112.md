---
declaration: theorem
origin: cited
lean: Erdos112.erdos_112, Erdos112.erdos_112.variants.erdos_rado, Erdos112.erdos_112.variants.larson_mitchell, Erdos112.erdos_112.variants.ramsey_le, Erdos112.erdos_112.variants.le_ramsey3, Erdos112.erdos_112.variants.le_three_pow
statement: formalized
---

# Erdős Problem 112

> *References:*
> - [erdosproblems.com/112](https://www.erdosproblems.com/112)
> - [ErRa67] Erdős, P. and Rado, R., *Partition relations and transitivity domains of binary
>   relations*. J. London Math. Soc. (1967), 624-633.
>   [Paper](https://users.renyi.hu/~p_erdos/1967-19.pdf)
> - [LaMi97] Larson, Jean A. and Mitchell, William J., *On a problem of Erdős and Rado*. Ann.
>   Comb. (1997), 245-252. [DOI](https://doi.org/10.1007/BF02558478)
> - [IRW21] Ihringer, F., Rajendraprasad, D. and Weinert, T., *New bounds on the Ramsey number
>   $r(I_m,L_n)$*. Discrete Math. 344 (2021), 112268. [arXiv:1707.09556](https://arxiv.org/abs/1707.09556)
>
> A directed graph is a `Digraph`. Loops and 2-cycles are allowed. This does not change
> $k(n,m)$: deleting one arc of every 2-cycle keeps the independent sets and can only destroy
> transitive tournaments.

*Quoted from [FormalConjectures/ErdosProblems/112.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/112.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/112](https://www.erdosproblems.com/112).

The file states 6 research or textbook statements: 1 open and 5 solved.

## `Erdos112.erdos_112`

Open: stated without proof.

> Let $k=k(n,m)$ be the minimum number such that any directed graph on $k$ vertices must contain
> either an independent set of size $n$ or a transitive tournament of size $m$. Determine
> $k(n,m)$.

```lean
theorem erdos_112 : dirRamsey = erdos_112.answer
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/112.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/112.lean#L83).

## `Erdos112.erdos_112.variants.erdos_rado`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000257](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000257).

> Erdős and Rado [ErRa67] proved
>
> $$k(n,m) \leq \frac{2^{m-1}(n-1)^m+n-2}{2n-3}.$$

```lean
theorem erdos_112.variants.erdos_rado (n m : ℕ) (hn : 2 ≤ n) :
    (dirRamsey n m : ℝ) ≤ (2 ^ (m - 1) * ((n : ℝ) - 1) ^ m + n - 2) / (2 * n - 3)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/112.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/112.lean#L92).

## `Erdos112.erdos_112.variants.larson_mitchell`

Solved: stated here without proof.

> Larson and Mitchell [LaMi97] proved $k(n,3) \leq n^2$; see also [IRW21].

```lean
theorem erdos_112.variants.larson_mitchell (n : ℕ) : dirRamsey n 3 ≤ n ^ 2
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/112.lean, line 98](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/112.lean#L98).

## `Erdos112.erdos_112.variants.ramsey_le`

Solved: stated here without proof.

> Hunter observed the lower bound $R(n,m) \leq k(n,m)$.

```lean
theorem erdos_112.variants.ramsey_le (n m : ℕ) : SimpleGraph.classicalRamsey n m ≤ dirRamsey n m
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/112.lean, line 103](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/112.lean#L103).

## `Erdos112.erdos_112.variants.le_ramsey3`

Solved: stated here without proof.

> Hunter observed the upper bound $k(n,m) \leq R(n,m,m)$.

```lean
theorem erdos_112.variants.le_ramsey3 (n m : ℕ) : dirRamsey n m ≤ ramsey3 n m m
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/112.lean, line 108](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/112.lean#L108).

## `Erdos112.erdos_112.variants.le_three_pow`

Solved: stated here without proof.

> Hunter's bound $k(n,m) \leq R(n,m,m)$ gives $k(n,m) \leq 3^{n+2m}$.

```lean
theorem erdos_112.variants.le_three_pow (n m : ℕ) : dirRamsey n m ≤ 3 ^ (n + 2 * m)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/112.lean, line 113](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/112.lean#L113).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/112.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/112.lean)
- [erdosproblems.com/112](https://www.erdosproblems.com/112)
