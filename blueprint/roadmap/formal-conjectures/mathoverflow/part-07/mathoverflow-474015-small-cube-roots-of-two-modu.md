---
declaration: theorem
origin: cited
lean: Mathoverflow474015.mathoverflow_474015
statement: formalized
---

# Mathoverflow 474015: Small cube roots of two modulo completely split primes

> Consider the primes $p$ for which $X^3-2$ splits into linear factors over $\mathbb F_p$.
> Identify the roots with their representatives in $\{0,\ldots,p-1\}$. The question is whether
> it is impossible that the smallest root, divided by $p$, tends to zero along these primes.
>
> *References:*
> - [mathoverflow/474015](https://mathoverflow.net/questions/474015).
> - Asked by [*Jakub Konieczny*](https://mathoverflow.net/users/14988/jakub-konieczny).

*Quoted from [FormalConjectures/Mathoverflow/474015.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/474015.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow474015.mathoverflow_474015`

Open: stated without proof.

> Is there $\varepsilon>0$ such that for infinitely many primes $p$, the polynomial $X^3-2$
> splits completely over $\mathbb F_p$ but has no root in
> $\{0,1,\ldots,\lfloor\varepsilon p\rfloor\}$?

```lean
theorem mathoverflow_474015 :
    ∃ ε : ℝ, 0 < ε ∧
      {p : ℕ | p.Prime ∧ (Polynomial.X ^ 3 - 2 : Polynomial (ZMod p)).Splits ∧
        ∀ a : ℕ, a ≤ ⌊ε * p⌋₊ → ¬ (a : ZMod p) ^ 3 = 2}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/474015.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/474015.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/474015.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/474015.lean)
- [mathoverflow/474015](https://mathoverflow.net/questions/474015)
