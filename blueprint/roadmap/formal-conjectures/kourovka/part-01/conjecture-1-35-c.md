---
declaration: theorem
origin: cited
lean: Kourovka.«1.35c».kourovka_1_35c
statement: formalized
---

# Conjecture 1.35(c)

> by A. I. Mal'cev and L. Fuchs
>
> *References:*
> - [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v46)
> - [BGKM09] V. V. Bludov, A. M. W. Glass, V. M. Kopytov and N. Ya. Medvedev, *Unsolved problems in
>   ordered and orderable groups*, [arXiv:0906.2621](https://arxiv.org/abs/0906.2621) (2009).
> - [Ba25] V. Bagayoko, *Ordered groups of formal series, and a conjugacy problem*,
>   [arXiv:2509.09186](https://arxiv.org/abs/2509.09186) (2025).
> - [Lu26] M. Lupini, *Thompson's group F′ is an O\*-group*,
>   [doi:10.5281/zenodo.23419996](https://doi.org/10.5281/zenodo.23419996) (2026).

*Quoted from [FormalConjectures/Kourovka/1_35c.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/1_35c.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `Kourovka.«1.35c».kourovka_1_35c`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000108](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000108).

> Do there exist simple pro-orderable groups?
>
> Yes. [Ba25, Corollary 4.22 and Remark 4.23] constructs a linearly ordered group in which any two
> positive elements are conjugate. Such a group is simple and pro-orderable. [BGKM09, comment on
> Problem 3.31] notes that it would answer the question. [Lu26] proves that the commutator subgroup
> of Thompson's group $F$ is simple and pro-orderable. The linked Lean proof uses a third group: the
> commutator subgroup of the group of compactly supported piecewise linear homeomorphisms of
> $\mathbb{R}$ with finitely many breakpoints and all slopes in $2^{\mathbb{Z}}$.

```lean
theorem kourovka_1_35c :
    ∃ (G : Type) (_ : Group G), IsSimpleGroup G ∧ ProOrderable G
```

Category `research solved`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/1_35c.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/1_35c.lean#L68).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/1_35c.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/1_35c.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v46)
