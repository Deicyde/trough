---
declaration: theorem
origin: cited
lean: Erdos8.erdos_8
statement: formalized
---

# Erdős Problem 8

> *Reference:* [erdosproblems.com/8](https://www.erdosproblems.com/8)

*Quoted from [FormalConjectures/ErdosProblems/8.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/8.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/8](https://www.erdosproblems.com/8).

The file states 1 research or textbook statement: 1 solved.

## `Erdos8.erdos_8`

Solved: stated here without proof.

> If $\mathbb{Z}$ is finitely coloured, must there exist a covering system - a finite collection of
> congruences $a_i \pmod{d_i}$ with distinct moduli that together cover all of $\mathbb{Z}$ - all of
> whose moduli $d_i$ have the same colour?
>
> The answer is no. Hough's [Ho15] solution of the minimum modulus problem (cf. `Erdos2`) bounds the
> least modulus of any distinct covering system; consequently colouring all integers below $10^{18}$
> with distinct colours and all remaining integers with one further colour is a finite colouring for
> which no monochromatic covering system exists.
>
> [Ho15] Hough, B., _Solution of the minimum modulus problem for covering systems_.
> Ann. of Math. (2) 181 (2015), 361-382.

```lean
theorem erdos_8 :
    ¬ (∀ (n : ℕ) (color : ℤ → Fin n), ∃ (c : StrictCoveringSystem ℤ) (col : Fin n),
        ∀ i, ∃ m : ℕ, c.moduli i = Ideal.span {(m : ℤ)} ∧ color (m : ℤ) = col)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/8.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/8.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/8.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/8.lean)
- [erdosproblems.com/8](https://www.erdosproblems.com/8)
