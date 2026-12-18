---
declaration: theorem
origin: cited
lean: Arxiv.«2611.22656».real_and_integer_optima_agree
statement: formalized
---

# Golomb rulers with real marks

> An integer Golomb ruler measures a different distance with each pair of marks.
> Notik allows real marks, requiring all distances to be at least one and any two of them
> to differ by at least one. Can this relaxation ever shorten the best ruler?
>
> *References:*
> * E. Notik, [Golomb rulers with real marks](https://arxiv.org/abs/2611.22656v3),
>   Definition 1 and Section 10, first question.
> * [OEIS A003022](https://oeis.org/A003022), optimal integer lengths.

*Quoted from [FormalConjectures/Arxiv/2611.22656/RealGolombRulers.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.22656/RealGolombRulers.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 7 test statements and 3 API statements, counted here but not shown.

## `Arxiv.«2611.22656».real_and_integer_optima_agree`

Open: stated without proof.

> Is $G_{\mathbb R}(n)=G_{\mathbb Z}(n)$ for every $n$? Equivalently, for every real
> ruler, is there an integer ruler with the same number of marks and no greater length?
> Here $n=k+1$, so the last mark has index $k$.

```lean
theorem real_and_integer_optima_agree :
    ∀ (k : ℕ) (x : Fin (k + 1) → ℝ), IsRuler x →
      ∃ y : Fin (k + 1) → ℤ, IsRuler y ∧ (y (Fin.last k) : ℝ) ≤ x (Fin.last k)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2611.22656/RealGolombRulers.lean, line 111](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.22656/RealGolombRulers.lean#L111).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2611.22656/RealGolombRulers.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2611.22656/RealGolombRulers.lean)
- [Golomb rulers with real marks](https://arxiv.org/abs/2611.22656v3)
