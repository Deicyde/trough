---
declaration: theorem
origin: cited
lean: Arxiv.«2306.13319».kochen_specker_minimum
statement: formalized
---

# Minimum size of a real Kochen–Specker system in dimension three

> Choose finitely many distinct lines through the origin in $\mathbb R^3$. A 010-coloring
> assigns a bit to each line so that every orthogonal pair has at most one $1$ and every
> orthogonal triple has exactly one $1$. The minimum Kochen–Specker problem asks for the
> fewest lines that have no such coloring.
>
> The original definition applies the pair rule even when the pair lies in no orthogonal
> triple of the system. There is no requirement to complete pairs to triples.
>
> *References:*
> - Z. Li, C. Bright and V. Ganesh, *A SAT Solver + Computer Algebra Attack on the Minimum
>   Kochen–Specker Problem*, [arXiv:2306.13319](https://arxiv.org/abs/2306.13319), Section 1.1
>   and Definitions 1–3.
> - Z. Li and V. Ganesh, *Climbing the SkyLadder: A Certified Lower Bound of 25 for
>   Kochen–Specker Sets in $\mathbb R^3$*, [arXiv:2611.35799](https://arxiv.org/abs/2611.35799),
>   Section 2 and Theorem 2.

*Quoted from [FormalConjectures/Arxiv/2306.13319/KochenSpeckerMinimum.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2306.13319/KochenSpeckerMinimum.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements and 1 API statement, counted here but not shown.

## `Arxiv.«2306.13319».kochen_specker_minimum`

Open: stated without proof.

> What is the minimum size of an original Kochen–Specker vector system in $\mathbb R^3$?

```lean
theorem kochen_specker_minimum :
    IsLeast {n : ℕ | ∃ v : Fin n → Fin 3 → ℝ, IsKS v} kochen_specker_minimum.answer
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [81 Quantum theory](../../by-subject/part-03/81-quantum-theory/README.md). Declared in [FormalConjectures/Arxiv/2306.13319/KochenSpeckerMinimum.lean, line 135](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2306.13319/KochenSpeckerMinimum.lean#L135).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2306.13319/KochenSpeckerMinimum.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2306.13319/KochenSpeckerMinimum.lean)
- [arXiv:2306.13319](https://arxiv.org/abs/2306.13319)
