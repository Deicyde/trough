---
declaration: theorem
origin: cited
lean: Mathoverflow515697.mathoverflow_515697
statement: formalized
---

# Mathoverflow 515697: Complex polynomials dividing their convolution squares

> For a complex polynomial $A$, let $H_A(x)=\int_0^x A(t)A(x-t)\,dt$. Every nonzero monomial $cx^d$
> divides $H_A$. The question asks whether these are the only such polynomials. The source establishes
> the statement when $2d+1$ is a prime power and, by computation, for all degrees $d\le 572$.
>
> *References:*
> - [mathoverflow/515697](https://mathoverflow.net/questions/515697).
> - Asked by [*user679205*](https://mathoverflow.net/users/600502/user679205).

*Quoted from [FormalConjectures/Mathoverflow/515697.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515697.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow515697.mathoverflow_515697`

Open: stated without proof.

> If a nonzero complex polynomial $A$ divides its convolution square in $\mathbb{C}[x]$,
> must $A$ be a monomial $cx^d$?

```lean
theorem mathoverflow_515697 :
    ∀ A : ℂ[X], A ≠ 0 → A ∣ convolutionSquare A →
      ∃ (c : ℂ) (d : ℕ), A = C c * X ^ d
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Mathoverflow/515697.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515697.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/515697.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515697.lean)
- [mathoverflow/515697](https://mathoverflow.net/questions/515697)
