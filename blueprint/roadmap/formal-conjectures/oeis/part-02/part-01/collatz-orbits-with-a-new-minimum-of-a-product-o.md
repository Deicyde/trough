---
declaration: theorem
origin: cited
lean: OeisA391017.conjecture, OeisA391017.sInf_orbitProducts_digits
statement: formalized
---

# Collatz orbits with a new minimum of a product over terms $\equiv 4 \pmod 6$

> A391017 lists the starting values $k$ of Collatz ($3x+1$) orbits that achieve a new minimum of
> $\prod_{j \equiv 4 \pmod 6} (j-1)/j$, the product over the terms $j$ of the orbit of $k$:
> $1, 3, 7, 9, 25, 27, 33, \dots$. The orbit runs from $k$ to the first time it reaches $1$.
>
> A391016 is the decimal expansion $0.515204833419\dots$ of "an observed ratio". Sigg (§2) defines
> $\sigma_0$ as the infimum of these orbit products, so a bound by $\sigma_0$ itself would be
> automatic; neither the OEIS entries nor the paper give $\sigma_0$ in closed form. The numerical
> content of the conjecture is therefore stated with the listed twelve digits: the main statement
> says the products never fall below $0.515204833419$, which is weaker than a bound by the exact
> constant, and the variant `sInf_orbitProducts_digits` says that the infimum has exactly these
> first twelve digits.
>
> *References:*
> - [A391017](https://oeis.org/A391017)
> - [A391016](https://oeis.org/A391016)

*Quoted from [FormalConjectures/OEIS/391017.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/391017.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 2 test statements, counted here but not shown.

## `OeisA391017.conjecture`

Open: stated without proof.

> "It is conjectured that A391016 is a lower bound of these products."
>
> Numerical form: the products never fall below the twelve listed digits $0.515204833419$ of
> A391016. This is weaker than a bound by the exact (undefined in closed form) constant. The
> statement quantifies over the starting values whose orbit reaches $1$, first at step $N$.

```lean
theorem conjecture (k N : ℕ) (hk : 1 ≤ k) (hN : collatz^[N] k = 1)
    (hfirst : ∀ i < N, collatz^[i] k ≠ 1) : a391016 ≤ orbitProduct k N
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/391017.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/391017.lean#L74).

## `OeisA391017.sInf_orbitProducts_digits`

Open: stated without proof.

> Stronger form: the infimum $\sigma_0$ of the orbit products (Sigg, §2) begins with the twelve
> listed digits of A391016, that is $0.515204833419 \le \sigma_0 < 0.515204833420$.

```lean
theorem sInf_orbitProducts_digits :
    (a391016 : ℝ) ≤ sInf orbitProducts ∧ sInf orbitProducts < (a391016 : ℝ) + 1 / 10 ^ 12
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/391017.lean, line 88](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/391017.lean#L88).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/391017.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/391017.lean)
- [A391017](https://oeis.org/A391017)
