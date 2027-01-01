---
declaration: theorem
origin: cited
lean: BealConjecture.beal_conjecture, BealConjecture.beal_conjecture.variants.finite_of_abc, BealConjecture.beal_conjecture.variants.eleven_eleven_five_residual, BealConjecture.beal_conjecture.variants.seventeen_seventeen_five, BealConjecture.flt_of_beal_conjecture
statement: formalized
---

# Beal conjecture

> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Beal_conjecture)
> - [OAI26] OpenAI, *Beal's conjecture and primes of order three*, OpenAI Math Release preprint
>   (14 December 2026, not yet refereed),
>   [preprint](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf),
>   [Lean development](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/GCD.lean).

*Quoted from [FormalConjectures/Wikipedia/BealConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/BealConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 4 solved and 1 textbook result.

## `BealConjecture.beal_conjecture`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000279](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000279).

> The **Beal Conjecture**: if we are given positive integers $A, B, C, x, y, z$ such that
> $x, y, z > 2$ and $A^x + B^y = C^z$ then $A, B, C$ have a common divisor.
>
> The linked Lean proof is a port of OpenAI's Lean development [OAI26].

```lean
theorem beal_conjecture : bealConjecture
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/BealConjecture.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/BealConjecture.lean#L48).

## `BealConjecture.beal_conjecture.variants.finite_of_abc`

Proved here.

> Assuming the *abc* conjecture, only finitely many distinct triples $(A^x,B^y,C^z)$ satisfy
> $A^x+B^y=C^z$ with $A,B,C$ positive, $A,B$ coprime and $x,y,z>2$.
>
> See [Waldschmidt, §3.3](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/abcLahoreProceedings.pdf)
> for the more general Fermat–Catalan bound under *abc*.

```lean
theorem beal_conjecture.variants.finite_of_abc
    (habc : type_of% ABC.abc) :
    {t : ℕ × ℕ × ℕ | ∃ A B C x y z : ℕ, 0 < A ∧ 0 < B ∧ 0 < C ∧ A.Coprime B ∧
      2 < x ∧ 2 < y ∧ 2 < z ∧ A ^ x + B ^ y = C ^ z ∧ t = (A ^ x, B ^ y, C ^ z)}.Finite
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/BealConjecture.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/BealConjecture.lean#L59).

## `BealConjecture.beal_conjecture.variants.eleven_eleven_five_residual`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000059](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000059).

> A solved variant of the Beal conjecture for the exponents (11, 11, 5): the residual case.
> Let $a, b, c$ be integers with $abc \ne 0$, $\gcd(a, b, c) = 1$ and $a^{11} + b^{11} = c^5$.
> If $10 \mid ab$, then $11 \mid a + b$.
>
> Chen–Koutsianas [arXiv:2210.02316, Thm 1.1] and Billerey–Chen–Dieulefait–Freitas
> [arXiv:2205.15861, Thm 1.5] reduce $x^{11} + y^{11} = z^5$ to this case. The formal proof adapts
> the method of Best–Dahmen–Freitas [arXiv:2510.12092] for $x^{13} + y^{13} = z^5$. The same route
> was sketched earlier in M. Jaswal, *The generalized Fermat equation $x^{11} + y^{11} = z^5$*
> (unrefereed preprint, 2026), Remark 7.12; that preprint claims the full equation by another route.

```lean
theorem beal_conjecture.variants.eleven_eleven_five_residual (a b c : ℤ)
    (h : a * b * c ≠ 0 ∧ Int.gcd (Int.gcd a b) c = 1 ∧ a ^ 11 + b ^ 11 = c ^ 5)
    (h10 : (10 : ℤ) ∣ a * b) : (11 : ℤ) ∣ a + b
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/BealConjecture.lean, line 122](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/BealConjecture.lean#L122).

## `BealConjecture.beal_conjecture.variants.seventeen_seventeen_five`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000016](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000016).

> A solved variant of the Beal conjecture for the exponents (17, 17, 5): if $A, B, C$ are positive
> integers with $A^{17} + B^{17} = C^5$, then $A, B, C$ have a common divisor greater than $1$.
>
> The formal proof also excludes every primitive integer solution of $a^{17} + b^{17} = c^5$ with
> $abc \ne 0$. The unrefereed preprints of Mihăilescu [arXiv:2509.18275] and Zhou [arXiv:2510.05448]
> claim broader results covering this case.

```lean
theorem beal_conjecture.variants.seventeen_seventeen_five {A B C : ℕ} :
    A ≠ 0 → B ≠ 0 → C ≠ 0 → A ^ 17 + B ^ 17 = C ^ 5 → 1 < Finset.gcd {A, B, C} id
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/BealConjecture.lean, line 137](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/BealConjecture.lean#L137).

## `BealConjecture.flt_of_beal_conjecture`

Textbook result, proved here.

> The Beal Conjecture implies Fermat's last theorem

```lean
theorem flt_of_beal_conjecture (H : bealConjecture) :
    FermatLastTheorem
```

Category `textbook`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/BealConjecture.lean, line 145](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/BealConjecture.lean#L145).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/BealConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/BealConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Beal_conjecture)
