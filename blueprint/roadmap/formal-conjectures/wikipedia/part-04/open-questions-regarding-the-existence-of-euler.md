---
declaration: theorem
origin: cited
lean: EulerBrick.perfect_euler_brick_existence, EulerBrick.four_dim_euler_brick_existence, EulerBrick.n_dim_euler_brick_existence, EulerBrick.IsEulerBrick.three_dvd, EulerBrick.IsEulerBrick.five_dvd, EulerBrick.IsEulerBrick.eleven_dvd, EulerBrick.IsPerfectCuboid.seven_dvd, EulerBrick.IsPerfectCuboid.nineteen_dvd, EulerBrick.IsPerfectCuboid.thirteen_dvd, EulerBrick.cuboidOne, EulerBrick.cuboidTwo, EulerBrick.cuboidThree, EulerBrick.cuboid_perfect_euler_brick
statement: formalized
---

# Open questions regarding the existence of Euler bricks

> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Euler_brick)
> - [stackexchange](https://math.stackexchange.com/questions/2264401/euler-bricks-and-the-4th-dimension)
> - [Sh12] Sharipov, Ruslan. Perfect cuboids and irreducible polynomials. https://arxiv.org/abs/1108.5348

*Quoted from [FormalConjectures/Wikipedia/EulerBrick.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerBrick.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 13 research or textbook statements: 5 open, 2 solved and 6 textbook results. It also has 2 test statements and 3 API statements, counted here but not shown.

## `EulerBrick.perfect_euler_brick_existence`

Open: stated without proof.

> Is there a perfect Euler brick?

```lean
theorem perfect_euler_brick_existence :
    ∃ a b c : ℕ+, IsPerfectCuboid a b c
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/EulerBrick.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerBrick.lean#L55).

## `EulerBrick.four_dim_euler_brick_existence`

Open: stated without proof.

> Is there an Euler brick in $4$-dimensional space?

```lean
theorem four_dim_euler_brick_existence :
    ∃ sides : Fin 4 → ℕ+, IsEulerHyperBrick 4 sides
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/EulerBrick.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerBrick.lean#L63).

## `EulerBrick.n_dim_euler_brick_existence`

Open: stated without proof.

> Is there an Euler brick in $n$-dimensional space for any $n > 3$?

```lean
theorem n_dim_euler_brick_existence :
∀ n > 3, ∃ sides : Fin n → ℕ+, IsEulerHyperBrick n sides
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/EulerBrick.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerBrick.lean#L71).

## `EulerBrick.IsEulerBrick.three_dvd`

Textbook result, proved here.

> At least two edges of an Euler brick are divisible by $3$ [Si62].

```lean
theorem IsEulerBrick.three_dvd {a b c : ℕ+} (h : IsEulerBrick a b c) :
    (3 ∣ (a : ℕ) ∧ 3 ∣ (b : ℕ)) ∨ (3 ∣ (a : ℕ) ∧ 3 ∣ (c : ℕ)) ∨ (3 ∣ (b : ℕ) ∧ 3 ∣ (c : ℕ))
```

Category `textbook`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/EulerBrick.lean, line 126](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerBrick.lean#L126).

## `EulerBrick.IsEulerBrick.five_dvd`

Textbook result, proved here.

> At least one edge of an Euler brick is divisible by $5$. [Kr45] states this for perfect
> cuboids; the space diagonal is not needed.

```lean
theorem IsEulerBrick.five_dvd {a b c : ℕ+} (h : IsEulerBrick a b c) :
    5 ∣ (a : ℕ) ∨ 5 ∣ (b : ℕ) ∨ 5 ∣ (c : ℕ)
```

Category `textbook`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/EulerBrick.lean, line 138](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerBrick.lean#L138).

## `EulerBrick.IsEulerBrick.eleven_dvd`

Textbook result, proved here.

> At least one edge of an Euler brick is divisible by $11$ [Si62].

```lean
theorem IsEulerBrick.eleven_dvd {a b c : ℕ+} (h : IsEulerBrick a b c) :
    11 ∣ (a : ℕ) ∨ 11 ∣ (b : ℕ) ∨ 11 ∣ (c : ℕ)
```

Category `textbook`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/EulerBrick.lean, line 149](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerBrick.lean#L149).

## `EulerBrick.IsPerfectCuboid.seven_dvd`

Textbook result, proved here.

> At least one edge of a perfect cuboid is divisible by $7$ [Kr45].

```lean
theorem IsPerfectCuboid.seven_dvd {a b c : ℕ+} (h : IsPerfectCuboid a b c) :
    7 ∣ (a : ℕ) ∨ 7 ∣ (b : ℕ) ∨ 7 ∣ (c : ℕ)
```

Category `textbook`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/EulerBrick.lean, line 160](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerBrick.lean#L160).

## `EulerBrick.IsPerfectCuboid.nineteen_dvd`

Textbook result, proved here.

> At least one edge of a perfect cuboid is divisible by $19$ [Kr45].

```lean
theorem IsPerfectCuboid.nineteen_dvd {a b c : ℕ+} (h : IsPerfectCuboid a b c) :
    19 ∣ (a : ℕ) ∨ 19 ∣ (b : ℕ) ∨ 19 ∣ (c : ℕ)
```

Category `textbook`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/EulerBrick.lean, line 171](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerBrick.lean#L171).

## `EulerBrick.IsPerfectCuboid.thirteen_dvd`

Textbook result, proved here.

> In a perfect cuboid, $13$ divides an edge or the space diagonal [Kr45]. Here the space
> diagonal appears through its square $a^2 + b^2 + c^2$, which $13$ divides exactly when it
> divides the space diagonal, since $13$ is prime.

```lean
theorem IsPerfectCuboid.thirteen_dvd {a b c : ℕ+} (h : IsPerfectCuboid a b c) :
    13 ∣ (a : ℕ) ∨ 13 ∣ (b : ℕ) ∨ 13 ∣ (c : ℕ) ∨ 13 ∣ (a : ℕ) ^ 2 + (b : ℕ) ^ 2 + (c : ℕ) ^ 2
```

Category `textbook`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/EulerBrick.lean, line 183](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerBrick.lean#L183).

## `EulerBrick.cuboidOne`

Solved: stated here; a Lean proof is at [https://github.com/google-deepmind/formal-conjectures/blob/34c93bbad127a9a5354b9d53478d338eb65edb88/FormalConjectures/Wikipedia/EulerBrick.lean#L1804](https://github.com/google-deepmind/formal-conjectures/blob/34c93bbad127a9a5354b9d53478d338eb65edb88/FormalConjectures/Wikipedia/EulerBrick.lean#L1804); a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-08-20-000005](https://palomar-registry.org/entry.html?id=PALOMAR-2026-08-20-000005).

> The first Cuboid conjecture
>
> The DeepMind prover agent has found a formal proof of this statement.
>
> An (independent) informal solution can be found here:
> *Reference:* [arxiv/2510.11768](https://arxiv.org/abs/2510.11768) **Irreducibility of the Cuboid Polynomial P_{a,u}(t) via a Rank-Zero Elliptic Curve** by *Valery Asiryan*

```lean
theorem cuboidOne : CuboidOne
```

Category `research solved`; AMS [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Wikipedia/EulerBrick.lean, line 229](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerBrick.lean#L229).

## `EulerBrick.cuboidTwo`

Open: stated without proof.

> The second Cuboid conjecture

```lean
theorem cuboidTwo : CuboidTwo
```

Category `research open`; AMS [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Wikipedia/EulerBrick.lean, line 247](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerBrick.lean#L247).

## `EulerBrick.cuboidThree`

Open: stated without proof.

> The third Cuboid conjecture

```lean
theorem cuboidThree : CuboidThree
```

Category `research open`; AMS [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Wikipedia/EulerBrick.lean, line 269](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerBrick.lean#L269).

## `EulerBrick.cuboid_perfect_euler_brick`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000047](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000047).

> In [Sh12], Ruslan notes that a perfect Euler brick does not exist
> if all three Cuboid conjectures hold.

```lean
theorem cuboid_perfect_euler_brick (h₁ : CuboidOne) (h₂ : CuboidTwo) (h₃ : CuboidThree) :
    ¬ ∃ a b c : ℕ+, IsPerfectCuboid a b c
```

Category `research solved`; AMS [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Wikipedia/EulerBrick.lean, line 276](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerBrick.lean#L276).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/EulerBrick.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/EulerBrick.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Euler_brick)
