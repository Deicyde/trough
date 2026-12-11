---
declaration: theorem
origin: cited
lean: Koethe.KotheConjecture, Koethe.KotherConjecture.variants.le_KotherRadical, Koethe.KotherConjecture.variants.general_matrix, Koethe.KotherConjecture.variants.two_by_two_matrix, Koethe.KotherConjecture.variants.matrixOver_KotherRadical, Koethe.KotherConjecture.variants.general_matrix_of_KotheConjecture, Koethe.KotherConjecture.variants.KotheConjecture_of_le_KotherRadical, Koethe.KotherConjecture.variants.le_KotherRadical_of_KotheConjecture, Koethe.KotherConjecture.variants.general_matrix_of_le_KotherRadical, Koethe.KotherConjecture.variants.general_matrix_of_two_by_two_matrix, Koethe.KotherConjecture.variants.general_matrix_of_matrixOver_KotherRadical, Koethe.KotherConjecture.variants.matrixOver_KotherRadical_of_general_matrix, Koethe.amitsur_conjecture
statement: formalized
---

# Köthe conjecture

> Köthe's conjecture asks whether the sum of two nil left ideals of a ring is nil. Krempa showed that
> it is equivalent to several matrix forms. The conjecture is false [Ad26, ABM26, GKV26].
>
> *References:*
> * [Wikipedia](https://en.wikipedia.org/wiki/K%C3%B6the_conjecture)
> * [Ad26] T. Adamczewski, *Machine-checked disproof of the Köthe conjecture in Lean 4*,
>   <https://github.com/tadamcz/koethe> (2026).
> * [ABM26] T. Adamczewski, B. Böhmler and R. Marczinzik, *A counterexample to Köthe's conjecture
>   and a question of Rowen*, [arXiv:2609.07996](https://arxiv.org/abs/2609.07996) (2026).
> * [GKV26] B. Greenfeld, B. King and L. Vendramin, *The Köthe conjecture via point modules*,
>   [arXiv:2609.15080](https://arxiv.org/abs/2609.15080) (2026).
> * [Kr72] J. Krempa, *Logical connections between some open problems concerning nil rings*,
>   Fund. Math. 76 (1972), 121-130,
>   [doi:10.4064/fm-76-2-121-130](https://doi.org/10.4064/fm-76-2-121-130).

*Quoted from [FormalConjectures/Wikipedia/Koethe.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Koethe.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 13 research or textbook statements: 13 solved. It also has 1 test statement and 12 API statements, counted here but not shown.

## `Koethe.KotheConjecture`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000015&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000015&version=1).

> The **Köthe conjecture**: in any ring, the sum of two nil left ideals is nil.
>
> This is false. Adamczewski, Böhmler and Marczinzik [ABM26] construct, over any countable field
> $F$, a nil algebra $N$ such that the two column ideals of $M_2(N)$ are nil left ideals of
> $M_2(F1 + N)$ whose sum is not nil. Greenfeld, King and Vendramin [GKV26] give an independent
> counterexample. The formal proof derives it from `KotherConjecture.variants.general_matrix` and the
> implication `KotherConjecture.variants.general_matrix_of_KotheConjecture` [Kr72].

```lean
theorem KotheConjecture : ¬ KotheConjectureStatement.{u}
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/Koethe.lean, line 168](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Koethe.lean#L168).

## `Koethe.KotherConjecture.variants.le_KotherRadical`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000015&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000015&version=1).

> The **Köthe conjecture**: every nil left ideal is contained in the Köthe radical.
>
> This is false, since it implies the general matrix form
> (`KotherConjecture.variants.general_matrix_of_le_KotherRadical`, through
> `KotherConjecture.variants.KotheConjecture_of_le_KotherRadical` [Kr72]), which [Ad26] refutes.

```lean
theorem KotherConjecture.variants.le_KotherRadical : ¬ LeKotheRadicalStatement.{u}
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/Koethe.lean, line 178](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Koethe.lean#L178).

## `Koethe.KotherConjecture.variants.general_matrix`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000015&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000015&version=1).

> The **Köthe conjecture**: for any nil ideal `I` of `R`, the matrix ideal `M_n(I)` is a nil ideal
> of the matrix ring `M_n(R)`.
>
> This is false. Adamczewski [Ad26] gives a Lean 4 disproof of this statement, found by a
> pre-release version of GPT-6 Astra in an Epoch AI evaluation run. It gives a nil ideal `I` of an
> algebra over $\overline{\mathbb{F}_2}$ and a $2 \times 2$ matrix with entries in `I` that is not
> nilpotent. [ABM26] gives a human-written account over any countable field.

```lean
theorem KotherConjecture.variants.general_matrix : ¬ GeneralMatrixStatement.{u, v}
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/Koethe.lean, line 190](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Koethe.lean#L190).

## `Koethe.KotherConjecture.variants.two_by_two_matrix`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000015&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000015&version=1).

> The **Köthe conjecture**: for any nil ideal `I` of `R`, the matrix ideal `M_2(I)` is a nil ideal
> of the matrix ring `M_2(R)`.
>
> This is false: the counterexamples of [Ad26] and [ABM26] are $2 \times 2$ matrices. The formal
> proof derives it from `KotherConjecture.variants.general_matrix` through
> `KotherConjecture.variants.general_matrix_of_two_by_two_matrix` [Kr72].

```lean
theorem KotherConjecture.variants.two_by_two_matrix : ¬ TwoByTwoMatrixStatement.{u}
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/Koethe.lean, line 201](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Koethe.lean#L201).

## `Koethe.KotherConjecture.variants.matrixOver_KotherRadical`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000015&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000015&version=1).

> The **Köthe conjecture**: for any finite index type `n`, the Köthe radical of the matrix
> ring `M_n(R)` is the ideal `M_n(Nil*(R))` of matrices with entries in the Köthe radical of `R`.
>
> This is false, since it implies the general matrix form
> (`KotherConjecture.variants.general_matrix_of_matrixOver_KotherRadical` [Kr72]), which [Ad26]
> refutes.

```lean
theorem KotherConjecture.variants.matrixOver_KotherRadical :
    ¬ MatrixOverKotheRadicalStatement.{u, v}
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/Koethe.lean, line 212](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Koethe.lean#L212).

## `Koethe.KotherConjecture.variants.general_matrix_of_KotheConjecture`

Proved here.

> The Köthe conjecture (for rings in universe `max u v`) implies the general matrix
> formulation for rings in universe `u` and index types in universe `v`.

```lean
theorem KotherConjecture.variants.general_matrix_of_KotheConjecture
    (h : KotheConjectureStatement.{max u v}) :
    GeneralMatrixStatement.{u, v}
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/Koethe.lean, line 302](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Koethe.lean#L302).

## `Koethe.KotherConjecture.variants.KotheConjecture_of_le_KotherRadical`

Proved here.

> If every nil left ideal is contained in the Köthe radical, then the Köthe conjecture holds.

```lean
theorem KotherConjecture.variants.KotheConjecture_of_le_KotherRadical
    (h : LeKotheRadicalStatement.{u}) :
    KotheConjectureStatement.{u}
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/Koethe.lean, line 312](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Koethe.lean#L312).

## `Koethe.KotherConjecture.variants.le_KotherRadical_of_KotheConjecture`

Proved here.

> The Köthe conjecture implies that every nil left ideal is contained in the Köthe radical.

```lean
theorem KotherConjecture.variants.le_KotherRadical_of_KotheConjecture
    (h : KotheConjectureStatement.{u}) :
    LeKotheRadicalStatement.{u}
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/Koethe.lean, line 322](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Koethe.lean#L322).

## `Koethe.KotherConjecture.variants.general_matrix_of_le_KotherRadical`

Proved here.

> If every nil left ideal is contained in the Köthe radical (for rings in universe `max u v`),
> then the general matrix formulation holds.

```lean
theorem KotherConjecture.variants.general_matrix_of_le_KotherRadical
    (h : LeKotheRadicalStatement.{max u v}) :
    GeneralMatrixStatement.{u, v}
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/Koethe.lean, line 349](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Koethe.lean#L349).

## `Koethe.KotherConjecture.variants.general_matrix_of_two_by_two_matrix`

Proved here.

> The `2 × 2` matrix formulation of the Köthe conjecture (for rings in universe `u`) implies
> the general matrix formulation (Krempa): one first deduces the case of `2 ^ k × 2 ^ k` matrices
> by induction and then embeds `M_n(R)` in a corner of `M_{2 ^ k}(R)`.

```lean
theorem KotherConjecture.variants.general_matrix_of_two_by_two_matrix
    (h : TwoByTwoMatrixStatement.{u}) :
    GeneralMatrixStatement.{u, v}
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/Koethe.lean, line 412](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Koethe.lean#L412).

## `Koethe.KotherConjecture.variants.general_matrix_of_matrixOver_KotherRadical`

Proved here.

> The formulation of the Köthe conjecture in terms of the Köthe radical of matrix rings implies
> the general matrix formulation.

```lean
theorem KotherConjecture.variants.general_matrix_of_matrixOver_KotherRadical
    (h : MatrixOverKotheRadicalStatement.{u, v}) :
    GeneralMatrixStatement.{u, v}
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/Koethe.lean, line 434](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Koethe.lean#L434).

## `Koethe.KotherConjecture.variants.matrixOver_KotherRadical_of_general_matrix`

Proved here.

> The general matrix formulation of the Köthe conjecture implies the formulation in terms of
> the Köthe radical of matrix rings.

```lean
theorem KotherConjecture.variants.matrixOver_KotherRadical_of_general_matrix
    (h : GeneralMatrixStatement.{u, v}) :
    MatrixOverKotheRadicalStatement.{u, v}
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/Koethe.lean, line 446](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Koethe.lean#L446).

## `Koethe.amitsur_conjecture`

Solved: stated here without proof.

> The **Amitsur Conjecture**: If `J` is a nil ideal in `R`, then `J[x]` is a nil ideal of the polynomial ring `R[x]`.
> This is known to be false, see Agata Smoktunowicz, _Polynomial rings over nil rings need not be nil_.

```lean
theorem amitsur_conjecture : ¬ ∀ (R : Type) [Ring R] (J : TwoSidedIdeal R), IsNil J →
    IsNil (TwoSidedIdeal.map (Polynomial.C) J)
```

Category `research solved`; AMS [16 Associative rings and algebras](../../by-subject/part-01/16-associative-rings-and-algebras/README.md). Declared in [FormalConjectures/Wikipedia/Koethe.lean, line 492](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Koethe.lean#L492).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/Koethe.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/Koethe.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/K%C3%B6the_conjecture)
