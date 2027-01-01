---
declaration: theorem
origin: cited
lean: KleitmanWestProblem.kleitman_west_problem
statement: formalized
---

# The Kleitman–West problem

> Two distinct $r$-element subsets $A, B \subseteq \{0, \dots, n - 1\}$ are *adjacent* in the
> Johnson graph $J(n, r)$ if $|A \cap B| = r - 1$. The Kleitman–West problem, equivalently the
> edge-isoperimetric problem on $J(n, r)$, asks for the maximum number $M_r(n, m)$ of unordered
> adjacent pairs in an $m$-element family $\mathcal{F} \subseteq \binom{[n]}{r}$ for all
> $1 \le r \le n$ and $0 \le m \le \binom{n}{r}$.
>
> *References:*
> - [AK78] R. Ahlswede and G. O. H. Katona, *Graphs with maximal number of adjacent pairs of edges*,
>   Acta Math. Acad. Sci. Hungar. 32 (1978), 97–120.
> - [Ha91] L. H. Harper, *On a problem of Kleitman and West*, Discrete Math. 93 (1991), 169–182.
> - [BL91] B. Bollobás and I. Leader, *Edge-isoperimetric inequalities in the grid*,
>   Combinatorica 11 (1991), 299–314.
> - [DGS16] S. Das, W. Gan, and B. Sudakov, *The minimum number of disjoint pairs in set systems
>   and related problems*, Combinatorica 36 (2016), 623–660.
> - [Ze26] J. Zeng, *Uniform asymptotics for the Kleitman–West problem*, arXiv:2611.05162 (2026).

*Quoted from [FormalConjectures/Paper/KleitmanWestProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/KleitmanWestProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements and 2 API statements, counted here but not shown.

## `KleitmanWestProblem.kleitman_west_problem`

Open: stated without proof.

> **The Kleitman–West problem** (Kleitman and West, c. 1978; see [Ha91, DGS16, Ze26]).
>
> Determine the maximum number $M_r(n, m)$ of unordered adjacent pairs in an $m$-element family of
> $r$-element subsets of an $n$-element set for all $1 \le r \le n$ and $0 \le m \le \binom{n}{r}$.

```lean
theorem kleitman_west_problem {n r m : ℕ} (hr : 1 ≤ r) (hrn : r ≤ n) (hm : m ≤ n.choose r) :
    kleitmanWestMax n r m = kleitman_west_problem.answer n r m
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/KleitmanWestProblem.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/KleitmanWestProblem.lean#L67).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/KleitmanWestProblem.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/KleitmanWestProblem.lean)
