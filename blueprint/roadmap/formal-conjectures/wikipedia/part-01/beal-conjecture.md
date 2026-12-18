---
declaration: theorem
origin: cited
lean: BealConjecture.beal_conjecture, BealConjecture.beal_conjecture.variants.eleven_eleven_five_residual, BealConjecture.beal_conjecture.variants.seventeen_seventeen_five, BealConjecture.flt_of_beal_conjecture
statement: formalized
---

# Beal conjecture

> *Reference:* [Wikipedia](https://en.wikipedia.org/wiki/Beal_conjecture)

*Quoted from [FormalConjectures/Wikipedia/BealConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/BealConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 1 open, 2 solved and 1 textbook result.

## `BealConjecture.beal_conjecture`

Open: stated without proof.

> The **Beal Conjecture**: if we are given positive integers $A, B, C, x, y, z$ such that
> $x, y, z > 2$ and $A^x + B^y = C^z$ then $A, B, C$ have a common divisor.

```lean
theorem beal_conjecture : bealConjecture
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/BealConjecture.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/BealConjecture.lean#L39).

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

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/BealConjecture.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/BealConjecture.lean#L55).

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

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/BealConjecture.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/BealConjecture.lean#L70).

## `BealConjecture.flt_of_beal_conjecture`

Textbook result, proved here.

> The Beal Conjecture implies Fermat's last theorem

```lean
theorem flt_of_beal_conjecture (H : bealConjecture) :
    FermatLastTheorem
```

Category `textbook`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/BealConjecture.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/BealConjecture.lean#L78).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/BealConjecture.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/BealConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Beal_conjecture)
