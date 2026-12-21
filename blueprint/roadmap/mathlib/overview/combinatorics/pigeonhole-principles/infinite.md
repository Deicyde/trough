# Infinite

The strong pigeonhole principle for infinitely many pigeons in
finitely many pigeonholes.  If there are infinitely many pigeons in
finitely many pigeonholes, then there is a pigeonhole with infinitely
many pigeons.

See also: `Finite.exists_ne_map_eq_of_infinite`

```lean
Finite.exists_infinite_fiber.{u_1, u_2} {α : Type u_1} {β : Type u_2} [Infinite α] [Finite β]
  (f : α → β) : ∃ y, Infinite ↑(f ⁻¹' {y})
```

## Depends on

- [Natural number](../../general-algebra/numbers/natural-number.md)

## Proof depends on

- [Finite set](../../data-structures/sets/finite-set.md)

## Sources

- [Mathlib documentation: `Finite.exists_infinite_fiber`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Fintype/Pigeonhole.html#Finite.exists_infinite_fiber)
- [Source of `Finite.exists_infinite_fiber` in Mathlib/Data/Fintype/Pigeonhole.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Data/Fintype/Pigeonhole.lean#L84)
- [Mathlib overview: Combinatorics › Pigeonhole principles](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/overview.yaml#L500)
