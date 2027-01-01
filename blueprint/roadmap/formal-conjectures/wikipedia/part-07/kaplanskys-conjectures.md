---
declaration: theorem
origin: cited
lean: Kaplansky.zero_divisor_conjecture, Kaplansky.idempotent_conjecture, Kaplansky.idempotent_conjecture.variants.charZero, Kaplansky.UnitConjecture.counterexamples.i, Kaplansky.UnitConjecture.counterexamples.ii, Kaplansky.counter_unit_conjecture, Kaplansky.counter_unit_conjecture_weak, Kaplansky.direct_finiteness_conjecture, Kaplansky.direct_finiteness_conjecture.variants.char_two, Kaplansky.direct_finiteness_conjecture.variants.char_zero, Kaplansky.counter_zero_divisor_conjecture
statement: formalized
---

# Kaplansky's Conjectures

> *References:*
> * [Wikipedia](https://en.wikipedia.org/wiki/Kaplansky%27s_conjectures)
> * [Ka69] I. Kaplansky, *Fields and Rings*, Chicago Lectures in Mathematics, University of
>   Chicago Press, 1969.
> * [OAI26c] OpenAI, *A Counterexample to Kaplansky's Direct-Finiteness Conjecture in
>   Characteristic Two*. OpenAI Math Release preprint (2026).
>   https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-Counterexample-to-Kaplanskys-Direct-Finiteness-Conjecture-in-Characteristic-Two-September-23-2026/paper.pdf
> * [OAI26a] OpenAI, *A Torsion-Free Group Algebra with Zero Divisors*. OpenAI Math Release
>   preprint (2026).
>   https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-Torsion-Free-Group-Algebra-with-Zero-Divisors-September-23-2026/paper.pdf
> * [OAI26b] OpenAI, *The Bass trace conjecture and the characteristic-zero Kaplansky idempotent
>   conjecture*. OpenAI Math Release preprint (2026).
>   https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Bass-trace-conjecture-for-complex-group-rings-September-24-2026/The-Bass-trace-conjecture-for-complex-group-rings-September-24-2026.pdf
>   Lean proof (`OAI.TorsionFreeBass.torsion_free_corollary`):
>   https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/RingTheory/BassTrace/TorsionFree.lean#L50
> * [OAI26d] OpenAI, *A Torsion-Free Group Algebra That Is Not Directly Finite*. OpenAI Math
>   Release preprint (2026).
>   https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-Torsion-Free-Group-Algebra-That-Is-Not-Directly-Finite-October-4-2026/direct-finiteness.pdf
> * [MD26] N. Mghirbi and S. Douglas, *Kaplansky's conjectures fail for torsion-free hyperbolic
>   groups in positive characteristic*. arXiv:2611.04599 (2026).
>
> Throughout, "torsion-free" means that the identity is the only element of finite order
> (`Monoid.IsTorsionFree`). This is weaker than Mathlib's `IsMulTorsionFree`, which asks for
> uniqueness of roots and fails for the Promislow group below.

*Quoted from [FormalConjectures/Wikipedia/Kaplansky.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Kaplansky.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 11 research or textbook statements: 11 solved. It also has 3 test statements and 2 API statements, counted here but not shown.

## `Kaplansky.zero_divisor_conjecture`

Solved: stated here; a Lean proof is at [https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Algebra/GroupRing/Main.lean#L13](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Algebra/GroupRing/Main.lean#L13).

> **The zero-divisor conjecture**
>
> If `G` is torsion-free, then the group algebra `K[G]` has no non-trivial zero divisors.
>
> This is false. It was disproved by an internal OpenAI model in September 2026 [OAI26a], which
> constructed a finitely presented torsion-free group $G$ and non-zero
> $\alpha, \beta \in \mathbb{F}_2[G]$ with $\alpha \beta = 0$; see
> `counter_zero_divisor_conjecture` and OpenAI's Lean proof.

```lean
theorem zero_divisor_conjecture :
    ¬ ∀ (K : Type) [Field K] (G : Type) [Group G], Monoid.IsTorsionFree G →
      NoZeroDivisors (MonoidAlgebra K G)
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/Kaplansky.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Kaplansky.lean#L71).

## `Kaplansky.idempotent_conjecture`

Solved: stated here without proof.

> **The idempotent conjecture**
>
> If `G` is torsion-free, then `K[G]` has no non-trivial idempotents.
>
> This is false. An internal OpenAI model constructed a finitely presented torsion-free group $G$
> and $a, b \in \mathbb{F}_2[G]$ with $ab = 1$ and $ba \neq 1$ in October 2026 [OAI26d]; then
> $e = ba$ is a non-trivial idempotent, see `idempotent_conjecture_of_not_directly_finite`.
> For every prime $p$, [MD26] constructs a finitely presented torsion-free word-hyperbolic group
> whose group algebra over a field of characteristic $p$ has a non-trivial idempotent.
>
> The case of characteristic zero was proved by an internal OpenAI model in September 2026
> [OAI26b]; see `idempotent_conjecture.variants.charZero` and
> `idempotent_conjecture_of_charZero`.

```lean
theorem idempotent_conjecture :
    ¬ ∀ (K : Type) [Field K] (G : Type) [Group G], Monoid.IsTorsionFree G →
      ∀ a : MonoidAlgebra K G, IsIdempotentElem a → a = 0 ∨ a = 1
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/Kaplansky.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Kaplansky.lean#L93).

## `Kaplansky.idempotent_conjecture.variants.charZero`

Solved: stated here without proof.

> The idempotent conjecture over every commutative domain $R$ of characteristic zero, as stated
> in the Lean proof of [OAI26b]: if every element of finite order in $G$ is the identity,
> then $R[G]$ has no idempotents other than $0$ and $1$.
>
> OpenAI's Lean theorem states more: the Bass trace of an idempotent matrix over $\mathbb{C}[G]$ is
> its augmentation rank.

```lean
theorem idempotent_conjecture.variants.charZero :
    ∀ (G : Type u) [Group G], (∀ g : G, IsOfFinOrder g → g = 1) →
      ∀ (R : Type v) [CommRing R] [IsDomain R] [CharZero R] (e : MonoidAlgebra R G),
        e ^ 2 = e → e = 0 ∨ e = 1
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/Kaplansky.lean, line 134](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Kaplansky.lean#L134).

## `Kaplansky.UnitConjecture.counterexamples.i`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000045](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000045).

> If $P$ is the Promislow group, then the group ring $\mathbb{F}_p[P]$ has a non-trivial unit.

```lean
theorem UnitConjecture.counterexamples.i (p : ℕ) [hp : Fact p.Prime] :
    ∃ (u : (MonoidAlgebra (ZMod p) PromislowGroup)ˣ), ¬IsTrivialUnit u.val
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/Kaplansky.lean, line 195](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Kaplansky.lean#L195).

## `Kaplansky.UnitConjecture.counterexamples.ii`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000045](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000045).

> If $P$ is the Promislow group, then the group ring $\mathbb{C}[P]$ has a non-trivial unit.

```lean
theorem UnitConjecture.counterexamples.ii :
    ∃ (u : (MonoidAlgebra ℂ PromislowGroup)ˣ), ¬IsTrivialUnit u.val
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/Kaplansky.lean, line 205](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Kaplansky.lean#L205).

## `Kaplansky.counter_unit_conjecture`

Proved here.

> The **Unit Conjecture** is false.
>
> At least there is a counterexample for any prime and zero characteristic:
> [Mu21] Murray, A. (2021). More Counterexamples to the Unit Conjecture for Group Rings.
> [Pa21] Passman, D. (2021). On the counterexamples to the unit conjecture for group rings.
> [Ga24] Gardam, G. (2024). Non-trivial units of complex group rings.

```lean
theorem counter_unit_conjecture :
    ∃ (G : Type) (_ : Group G) (_ : Monoid.IsTorsionFree G),
    ∀ (p : ℕ) (_ : p = 0 ∨ p.Prime),
    ∃ (K : Type) (_ : Field K) (_ :  CharP K p) (u : (MonoidAlgebra K G)ˣ), ¬IsTrivialUnit u.val
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/Kaplansky.lean, line 218](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Kaplansky.lean#L218).

## `Kaplansky.counter_unit_conjecture_weak`

Proved here.

> There is a counterexample to **Unit Conjecture** in any characteristic.

```lean
theorem counter_unit_conjecture_weak (p : ℕ) (hp : p = 0 ∨ p.Prime) :
    ∃ (G : Type) (_ : Group G) (_ : Monoid.IsTorsionFree G)
      (K : Type) (_ : Field K) (_ :  CharP K p) (u : (MonoidAlgebra K G)ˣ), ¬IsTrivialUnit u.val
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/Kaplansky.lean, line 230](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Kaplansky.lean#L230).

## `Kaplansky.direct_finiteness_conjecture`

Solved: stated here without proof.

> **Kaplansky's direct finiteness conjecture** asserts that for every field $K$ and every group
> $G$, the group algebra $K[G]$ is directly finite: $ab = 1$ implies $ba = 1$.
>
> It is false. An internal OpenAI model found a finite field $K$ of characteristic two, a finitely
> generated group $G$ and $a, b \in K[G]$ with $ab = 1$ and $ba \neq 1$ in September 2026
> [OAI26c]; see `direct_finiteness_conjecture.variants.char_two` and OpenAI's Lean proof.

```lean
theorem direct_finiteness_conjecture :
    ¬ ∀ (K : Type) [Field K] (G : Type) [Group G],
      IsDedekindFiniteMonoid (MonoidAlgebra K G)
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/Kaplansky.lean, line 247](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Kaplansky.lean#L247).

## `Kaplansky.direct_finiteness_conjecture.variants.char_two`

Solved: stated here without proof.

> The counterexample of [OAI26c], as stated in OpenAI's Lean proof: a finite field $K$ of
> characteristic two, a finitely generated group $G$ and $a, b \in K[G]$ with $ab = 1$ and
> $ba \neq 1$.

```lean
theorem direct_finiteness_conjecture.variants.char_two :
    ∃ (K : Type) (_ : Field K) (_ : Fintype K) (_ : CharP K 2),
      ∃ (G : Type) (_ : Group G) (_ : Group.FG G),
        ∃ a b : MonoidAlgebra K G, a * b = 1 ∧ b * a ≠ 1
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/Kaplansky.lean, line 258](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Kaplansky.lean#L258).

## `Kaplansky.direct_finiteness_conjecture.variants.char_zero`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000016&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-29-000016&version=1).

> Kaplansky proved the conjecture for fields of characteristic zero [Ka69].

```lean
theorem direct_finiteness_conjecture.variants.char_zero (K : Type*) [Field K] [CharZero K]
    (G : Type*) [Group G] : IsDedekindFiniteMonoid (MonoidAlgebra K G)
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/Kaplansky.lean, line 269](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Kaplansky.lean#L269).

## `Kaplansky.counter_zero_divisor_conjecture`

Solved: stated here; a Lean proof is at [https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Algebra/GroupRing/Main.lean#L13](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Algebra/GroupRing/Main.lean#L13).

> The **Zero-divisor Conjecture** is false: there is a finitely presented torsion-free group $G$
> and non-zero $\alpha, \beta \in \mathbb{F}_2[G]$ with $\alpha \beta = 0$.
>
> This was proved by an internal OpenAI model in September 2026 [OAI26a]; see OpenAI's Lean
> proof.

```lean
theorem counter_zero_divisor_conjecture :
    ∃ (G : Type) (_ : Group G) (_ : Monoid.IsTorsionFree G) (_ : Group.IsFinitelyPresented G)
      (α β : MonoidAlgebra (ZMod 2) G), α ≠ 0 ∧ β ≠ 0 ∧ α * β = 0
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Wikipedia/Kaplansky.lean, line 292](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Kaplansky.lean#L292).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/Kaplansky.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/Kaplansky.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Kaplansky%27s_conjectures)
