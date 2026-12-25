---
declaration: theorem
origin: cited
lean: Arxiv.«2605.14229».lm_diameter_attains_gap_bound
statement: formalized
---

# Linear-multiplicity rulers

> An LM ruler is a finite set of integer marks in which a positive difference $d$ occurs at most
> $d-1$ times. Its diameter is at least the sum of the first $n-1$ entries of
> $2,3,3,4,4,4,\ldots$, where $n$ is the number of marks. The open question asks whether this
> integer lower bound is attained for every positive $n$.
>
> *References:*
> * A. Gupta and K. O'Bryant,
>   [Optimal Diameters of High Multiplicity $g$-Golomb Rulers](https://arxiv.org/abs/2605.14229),
>   version 2, Sections 5.1 and 7, Problem 7.
> * [OEIS A392517](https://oeis.org/A392517).

*Quoted from [FormalConjectures/Arxiv/2605.14229/LinearMultiplicityRulers.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2605.14229/LinearMultiplicityRulers.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 12 test statements and 3 API statements, counted here but not shown.

## `Arxiv.«2605.14229».lm_diameter_attains_gap_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000067](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000067).

> Is the integer adjacent-gap lower bound for an LM ruler attained for every positive number
> of marks? The rulers are translated so that their least mark is zero.
>
> The answer is yes: Brown gave a Lean proof, registered as
> [PALOMAR-2026-12-21-000067](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000067).

```lean
theorem lm_diameter_attains_gap_bound :
    ∀ n : ℕ, 1 ≤ n → ∃ A : Finset ℕ,
      0 ∈ A ∧ A.card = n ∧ IsLMRuler A ∧ A.sup id = gapLowerBound n
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/2605.14229/LinearMultiplicityRulers.lean, line 147](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2605.14229/LinearMultiplicityRulers.lean#L147).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2605.14229/LinearMultiplicityRulers.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2605.14229/LinearMultiplicityRulers.lean)
- [Optimal Diameters of High Multiplicity $g$-Golomb Rulers](https://arxiv.org/abs/2605.14229)
