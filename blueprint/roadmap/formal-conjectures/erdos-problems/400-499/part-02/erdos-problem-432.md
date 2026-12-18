---
declaration: theorem
origin: cited
lean: Erdos432.erdos_432
statement: formalized
---

# Erdős Problem 432

> *References:*
> - [erdosproblems.com/432](https://www.erdosproblems.com/432)
> - [ErGr80] Erdős, P. and Graham, R., *Old and new problems and results in combinatorial
>   number theory*. Monographies de L'Enseignement Mathematique (1980), p. 85.

*Quoted from [FormalConjectures/ErdosProblems/432.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/432.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/432](https://www.erdosproblems.com/432).

The file states 1 research or textbook statement: 1 open. It also has 2 test statements, counted here but not shown.

## `Erdos432.erdos_432`

Open: stated without proof.

> Let $A,B\subseteq \mathbb{N}$ be two infinite sets. How dense can $A+B$ be if all elements
> of $A+B$ are pairwise relatively prime?
>
> Asked by Straus, inspired by a problem of Ostmann (see Problem 431).
>
> Here density is measured by the counting function $|(A+B)\cap\{1,\ldots,n\}|$.
> The answer specifies the attainable asymptotic orders, up to positive constant factors,
> represented by eventually nonnegative functions $f\colon\mathbb{N}\to\mathbb{R}$.

```lean
theorem erdos_432 :
    (erdos_432.answer : Set (ℕ → ℝ)) =
      {f | (∀ᶠ n in atTop, 0 ≤ f n) ∧
        ∃ A B : Set ℕ, A.Infinite ∧ B.Infinite ∧ (A + B).Pairwise Nat.Coprime ∧
          (fun n ↦ (sumsetCounting A B n : ℝ)) =Θ[atTop] f}
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/432.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/432.lean#L64).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/432.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/432.lean)
- [erdosproblems.com/432](https://www.erdosproblems.com/432)
