---
declaration: theorem
origin: cited
lean: Arxiv.«2409.14621».hypercube_dominationNumber_lt_double
statement: formalized
---

# Strict increase of the domination gain on hypercubes

> Let $\gamma_n$ be the minimum size of a dominating set in the binary hypercube $Q_n$.
> Every vertex must belong to the set or differ from one of its members in exactly one bit.
> On each interval $2^m \le n \le 2^{m+1}-2$, DeVivo and Hladky conjecture that the gain
> $\chi_n = 1-\gamma_n 2^{m-n}$ is strictly increasing. Comparing consecutive gains gives
> the equivalent integer inequality $\gamma_{n+1}<2\gamma_n$.
>
> * [Z. DeVivo and R. K. Hladky](https://arxiv.org/abs/2409.14621), *New Upper Bounds on
>   the Minimal Domination Numbers of High-Dimensional Hypercubes*, equations (1) and (2)
>   and Conjecture 5(1).
> * [OEIS A000983](https://oeis.org/A000983) lists the domination numbers for small cubes.

*Quoted from [FormalConjectures/Arxiv/2409.14621/HypercubeDomination.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2409.14621/HypercubeDomination.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements, counted here but not shown.

## `Arxiv.«2409.14621».hypercube_dominationNumber_lt_double`

Open: stated without proof.

> DeVivo and Hladky's Conjecture 5(1). When $n$ and $n+1$ both belong to the interval
> $[2^m,2^{m+1}-2]$, the domination number of $Q_{n+1}$ is strictly less than twice that
> of $Q_n$.

```lean
theorem hypercube_dominationNumber_lt_double (m n : ℕ)
    (hl : 2 ^ m ≤ n) (hu : n + 3 ≤ 2 ^ (m + 1)) :
    (hypercube (n + 1)).dominationNumber < 2 * (hypercube n).dominationNumber
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/2409.14621/HypercubeDomination.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2409.14621/HypercubeDomination.lean#L68).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2409.14621/HypercubeDomination.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2409.14621/HypercubeDomination.lean)
