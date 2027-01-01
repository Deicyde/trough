---
declaration: theorem
origin: cited
lean: Green20.green_20, Green20.green_20.variants.integer_squares, Green20.green_20.variants.three_dimensional_corners, Green20.green_20.variants.integer_squares_qualitative, Green20.green_20.variants.jaber_liu_lovett_ostuni_sawhney, Green20.green_20.variants.peluse
statement: formalized
---

# Ben Green's Open Problem 20

> Find reasonable density bounds for instances of the multidimensional Szemerédi theorem.
> Green singles out axis-parallel squares in finite vector spaces and three-dimensional corners.
>
> *References:*
> - [Gr26] [Ben Green's Open Problem 20](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.20)
> - [So04] J. Solymosi, [A note on a question of Erdős and Graham](https://personal.math.ubc.ca/~solymosi/sajatcikkek/square.pdf).
> - [JLLOS25] M. Jaber, Y. P. Liu, S. Lovett, A. Ostuni and M. Sawhney,
>   [Quasipolynomial bounds for the corners theorem](https://arxiv.org/abs/2504.07006).
> - [Pe24] S. Peluse, [Subsets of $\mathbb{F}_p^n\times\mathbb{F}_p^n$ without L-shaped
>   configurations](https://doi.org/10.1112/S0010437X2300756X).

*Quoted from [FormalConjectures/GreensOpenProblems/20.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/20.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 3 open and 3 solved. It also has 2 test statements and 4 API statements, counted here but not shown.

## `Green20.green_20`

Open: stated without proof.

> For each fixed prime $p$, does the largest square-free subset of $(\mathbb F_p^n)^2$
> have density of finite logarithmic type as $n$ tends to infinity? This is the first open
> instance singled out in [Gr26].

```lean
theorem green_20 : ∀ (p : ℕ) [Fact p.Prime],
    FiniteLogBound (rField p) (fun n ↦ ((p : ℝ) ^ n) ^ 2)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/20.lean, line 134](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/20.lean#L134).

## `Green20.green_20.variants.integer_squares`

Open: stated without proof.

> Does the largest subset of $[N]^2$ avoiding axis-parallel squares of positive integer
> side length have density of finite logarithmic type?

```lean
theorem green_20.variants.integer_squares :
    FiniteLogBound rBox (fun N ↦ (N : ℝ) ^ 2)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/20.lean, line 141](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/20.lean#L141).

## `Green20.green_20.variants.three_dimensional_corners`

Open: stated without proof.

> For each fixed prime $p$, does the largest subset of $(\mathbb F_p^n)^3$ avoiding
> three-dimensional corners have density of finite logarithmic type [Gr26]?

```lean
theorem green_20.variants.three_dimensional_corners : ∀ (p : ℕ) [Fact p.Prime],
    FiniteLogBound (rCorner3 p) (fun n ↦ ((p : ℝ) ^ n) ^ 3)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/20.lean, line 158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/20.lean#L158).

## `Green20.green_20.variants.integer_squares_qualitative`

Proved here.

> The integer-grid square theorem [So04, Theorem 1.1] gives $r_\square(N)=o(N^2)$.

```lean
theorem green_20.variants.integer_squares_qualitative :
    (fun N : ℕ ↦ (rBox N : ℝ)) =o[atTop] (fun N : ℕ ↦ (N : ℝ) ^ 2)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/20.lean, line 164](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/20.lean#L164).

## `Green20.green_20.variants.jaber_liu_lovett_ostuni_sawhney`

Solved: stated here without proof.

> Theorem 1.1 of [JLLOS25] bounds the density of a corner-free set in $G^2$ by
> $\exp(-c(\log |G|)^{1/600})$ with an absolute $c>0$.

```lean
theorem green_20.variants.jaber_liu_lovett_ostuni_sawhney :
    ∃ c > (0 : ℝ), ∀ {G : Type*} [AddCommGroup G] [Fintype G] [DecidableEq G],
      ∀ A : Finset (G × G), IsCornerFree (A : Set (G × G)) →
        let q : ℝ := Fintype.card G
        (A.card : ℝ) ≤ q ^ 2 * Real.exp (-c * (Real.log q) ^ (1 / 600 : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/20.lean, line 182](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/20.lean#L182).

## `Green20.green_20.variants.peluse`

Solved: stated here without proof.

> Theorem 1.2 of [Pe24] gives an $O_p(1/\log_m(p^n))$ density bound for sets avoiding
> the L-shape in $(\mathbb F_p^n)^2$ for primes $p \ge 11$.

```lean
theorem green_20.variants.peluse :
    ∃ m : ℕ, 0 < m ∧ ∀ (p : ℕ) [Fact p.Prime], 11 ≤ p → ∃ C > (0 : ℝ),
      ∀ᶠ n : ℕ in atTop, ∀ A : Finset (𝔽 p n × 𝔽 p n), LShapeFree A →
        let q := (p : ℝ) ^ n
        (A.card : ℝ) ≤ C * q ^ 2 / (Real.log^[m]) q
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/20.lean, line 196](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/20.lean#L196).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/20.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/GreensOpenProblems/20.lean)
- [Ben Green's Open Problem 20](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.20)
