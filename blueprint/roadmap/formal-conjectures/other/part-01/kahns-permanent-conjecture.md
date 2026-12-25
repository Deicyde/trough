---
declaration: theorem
origin: cited
lean: KahnPermanentConjecture.kahn_permanent_conjecture, KahnPermanentConjecture.kahn_permanent_conjecture.variants.char_two, KahnPermanentConjecture.kahn_permanent_conjecture.variants.char_three, KahnPermanentConjecture.kahn_permanent_conjecture.variants.two_matrices, KahnPermanentConjecture.kahn_permanent_conjecture.variants.half, KahnPermanentConjecture.kahn_permanent_conjecture.variants.three_quarters
statement: formalized
---

# Kahn's permanent conjecture

> The permanent rank of a matrix is the size of its largest square submatrix with nonzero
> permanent. Kahn conjectured that for every nonsingular $n \times n$ matrix $A$ over any field,
> the $n \times 2n$ matrix $[A \; A]$ has permanent rank $n$, that is, some $n \times n$ submatrix
> of $[A \; A]$ has nonzero permanent [Yu99], [Ki08]. The conjecture implies the Alon–Jaeger–Tarsi
> conjecture [NP21], and it is open [ABGL26, Conjecture 26].
>
> In characteristic $2$ the permanent equals the determinant, so the conjecture holds. It also
> holds in characteristic $3$ [Yu99], [Ki08]. Yu proved that the permanent rank of a nonsingular
> $n \times n$ matrix is at least $n/2$ and that the permanent rank of $[A \; B]$ for nonsingular
> $A$ and $B$ is at least $3n/4$ [Yu99]. The Open Problem Garden page suggests the same conclusion
> for $[A \; B]$ with $A$ and $B$ both nonsingular, crediting the idea to Yu; over $\mathbb{Z}_3$
> this is a conjecture of Alon, Linial and Meshulam [ALM91], [Yu99].
>
> Theorem numbers for [Yu99] refer to the preprint version, DIMACS Technical Report 98-42, which
> assumes characteristic different from $2$; the statements below hold in characteristic $2$ as
> well, since there the permanent equals the determinant.
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/the_permanent_conjecture)
> * [AT89] Alon, N., Tarsi, M. (1989). "A nowhere-zero point in linear mappings." *Combinatorica*
>   9, pp. 393--395.
> * [ALM91] Alon, N., Linial, N., Meshulam, R. (1991). "Additive bases of vector spaces over prime
>   fields." *J. Combin. Theory Ser. A* 57, pp. 203--210.
> * [Yu99] Yu, Y. (1999). "The permanent rank of a matrix." *J. Combin. Theory Ser. A* 85,
>   pp. 237--242.
> * [Ki08] Kirkup, G. A. (2008). "Minimal primes over permanental ideals." *Trans. Amer. Math.
>   Soc.* 360, pp. 3751--3771. [arXiv:math/0510025](https://arxiv.org/abs/math/0510025)
> * [NP21] Nagy, J., Pach, P. P. (2021). "The Alon–Jaeger–Tarsi conjecture via group ring
>   identities." [arXiv:2107.03956](https://arxiv.org/abs/2107.03956)
> * [ABGL26] Anholcer, M., Bosek, B., Gutowski, G., Lasoń, M., Przybyło, J., Serra, O.,
>   Tuczyński, M., Vena, L., Zając, M. (2026). "Alon–Tarsi for hypergraphs." *Electron. J.
>   Combin.* 33. [arXiv:2501.00157](https://arxiv.org/abs/2501.00157)

*Quoted from [FormalConjectures/Other/KahnPermanentConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/KahnPermanentConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 2 open, 3 solved and 1 textbook result.

## `KahnPermanentConjecture.kahn_permanent_conjecture`

Open: stated without proof.

> **Kahn's permanent conjecture.** For every nonsingular $n \times n$ matrix $A$ over a field, some
> $n \times n$ submatrix of $[A \; A]$ has nonzero permanent [Yu99, Conjecture 2.2].

```lean
theorem kahn_permanent_conjecture :
    ∀ (F : Type) [Field F] (n : ℕ) (A : Matrix (Fin n) (Fin n) F), A.det ≠ 0 →
      ∃ c : Fin n ↪ Fin n ⊕ Fin n, ((fromCols A A).submatrix id c).permanent ≠ 0
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Other/KahnPermanentConjecture.lean, line 68](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/KahnPermanentConjecture.lean#L68).

## `KahnPermanentConjecture.kahn_permanent_conjecture.variants.char_two`

Textbook result, stated without proof.

> In characteristic $2$ the conjecture holds, since there the permanent equals the
> determinant.

```lean
theorem kahn_permanent_conjecture.variants.char_two (F : Type) [Field F] [CharP F 2] (n : ℕ)
    (A : Matrix (Fin n) (Fin n) F) (hA : A.det ≠ 0) :
    ∃ c : Fin n ↪ Fin n ⊕ Fin n, ((fromCols A A).submatrix id c).permanent ≠ 0
```

Category `textbook`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Other/KahnPermanentConjecture.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/KahnPermanentConjecture.lean#L76).

## `KahnPermanentConjecture.kahn_permanent_conjecture.variants.char_three`

Solved: stated here without proof.

> In characteristic $3$ the conjecture holds. Yu credits this case to the method of [AT89];
> it also follows from [Ki08, Proposition 20].

```lean
theorem kahn_permanent_conjecture.variants.char_three (F : Type) [Field F] [CharP F 3] (n : ℕ)
    (A : Matrix (Fin n) (Fin n) F) (hA : A.det ≠ 0) :
    ∃ c : Fin n ↪ Fin n ⊕ Fin n, ((fromCols A A).submatrix id c).permanent ≠ 0
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Other/KahnPermanentConjecture.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/KahnPermanentConjecture.lean#L84).

## `KahnPermanentConjecture.kahn_permanent_conjecture.variants.two_matrices`

Open: stated without proof.

> The two-matrix version suggested on the Open Problem Garden page: for nonsingular $A$ and $B$,
> some $n \times n$ submatrix of $[A \; B]$ has nonzero permanent. Over $\mathbb{Z}_3$ this is a
> conjecture of Alon, Linial and Meshulam [ALM91], [Yu99].

```lean
theorem kahn_permanent_conjecture.variants.two_matrices :
    ∀ (F : Type) [Field F] (n : ℕ) (A B : Matrix (Fin n) (Fin n) F), A.det ≠ 0 → B.det ≠ 0 →
      ∃ c : Fin n ↪ Fin n ⊕ Fin n, ((fromCols A B).submatrix id c).permanent ≠ 0
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Other/KahnPermanentConjecture.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/KahnPermanentConjecture.lean#L93).

## `KahnPermanentConjecture.kahn_permanent_conjecture.variants.half`

Solved: stated here without proof.

> A nonsingular $n \times n$ matrix has a $k \times k$ submatrix with nonzero permanent for
> some $k \ge n/2$ [Yu99, Theorem 1.3].

```lean
theorem kahn_permanent_conjecture.variants.half (F : Type) [Field F] (n : ℕ)
    (A : Matrix (Fin n) (Fin n) F) (hA : A.det ≠ 0) :
    ∃ k, n ≤ 2 * k ∧ ∃ r c : Fin k ↪ Fin n, (A.submatrix r c).permanent ≠ 0
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Other/KahnPermanentConjecture.lean, line 101](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/KahnPermanentConjecture.lean#L101).

## `KahnPermanentConjecture.kahn_permanent_conjecture.variants.three_quarters`

Solved: stated here without proof.

> For nonsingular $n \times n$ matrices $A$ and $B$, the matrix $[A \; B]$ has a $k \times k$
> submatrix with nonzero permanent for some $k \ge 3n/4$ [Yu99, Theorem 2.3].

```lean
theorem kahn_permanent_conjecture.variants.three_quarters (F : Type) [Field F] (n : ℕ)
    (A B : Matrix (Fin n) (Fin n) F) (hA : A.det ≠ 0) (hB : B.det ≠ 0) :
    ∃ k, 3 * n ≤ 4 * k ∧ ∃ (r : Fin k ↪ Fin n) (c : Fin k ↪ Fin n ⊕ Fin n),
      ((fromCols A B).submatrix r c).permanent ≠ 0
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md). Declared in [FormalConjectures/Other/KahnPermanentConjecture.lean, line 109](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/KahnPermanentConjecture.lean#L109).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/KahnPermanentConjecture.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/KahnPermanentConjecture.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/the_permanent_conjecture)
