---
declaration: theorem
origin: cited
lean: PropertyBNumber.propertyBNumber_one, PropertyBNumber.propertyBNumber_two, PropertyBNumber.propertyBNumber_three, PropertyBNumber.propertyBNumber_four, PropertyBNumber.propertyBNumber_five_bounds, PropertyBNumber.erdos_lovasz_conjecture
statement: formalized
---

# The Property B Number

> For an `n`-uniform finite hypergraph, Property B means that the vertices admit a two-colouring
> with no monochromatic edge. The number `m(n)` is the minimum number of edges in an `n`-uniform
> hypergraph without Property B.
>
> *References:*
> - [Wikipedia: Property B](https://en.wikipedia.org/wiki/Property_B)
> - [EL75] Erdős, Paul, and László Lovász. "Problems and results on 3-chromatic hypergraphs and some
>   related questions." Infinite and Finite Sets (1975), 609-627.
>   https://www.renyi.hu/~p_erdos/1975-34.pdf
> - [GL24] Grill, Karl, and Daniel Linzmayer. "Improved Lower Bounds for Property B."
>   https://arxiv.org/abs/2403.05674
> - [Erdős Problems: Property B](https://mathweb.ucsd.edu/~erdosproblems/erdos/newproblems/PropertyB.html)

*Quoted from [FormalConjectures/Wikipedia/PropertyB.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/PropertyB.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 1 open and 5 solved. It also has 2 API statements, counted here but not shown.

## `PropertyBNumber.propertyBNumber_one`

Proved here.

> The first Property B number is `m(1) = 1`.

```lean
theorem propertyBNumber_one : propertyBNumber 1 = 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/PropertyB.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/PropertyB.lean#L67).

## `PropertyBNumber.propertyBNumber_two`

Proved here.

> The second Property B number is `m(2) = 3`.

```lean
theorem propertyBNumber_two : propertyBNumber 2 = 3
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/PropertyB.lean, line 108](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/PropertyB.lean#L108).

## `PropertyBNumber.propertyBNumber_three`

Solved: stated here without proof.

> The third Property B number is `m(3) = 7`.

```lean
theorem propertyBNumber_three : propertyBNumber 3 = 7
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/PropertyB.lean, line 123](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/PropertyB.lean#L123).

## `PropertyBNumber.propertyBNumber_four`

Solved: stated here without proof.

> The fourth Property B number is `m(4) = 23`.

```lean
theorem propertyBNumber_four : propertyBNumber 4 = 23
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/PropertyB.lean, line 128](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/PropertyB.lean#L128).

## `PropertyBNumber.propertyBNumber_five_bounds`

Solved: stated here without proof.

> Bounds for the fifth Property B number using the earlier lower bound of 29.
> [GL24, Theorem 1] improves the lower bound to 32.

```lean
theorem propertyBNumber_five_bounds :
    29 ≤ propertyBNumber 5 ∧ propertyBNumber 5 ≤ 51
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/PropertyB.lean, line 134](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/PropertyB.lean#L134).

## `PropertyBNumber.erdos_lovasz_conjecture`

Open: stated without proof.

> Erdős and Lovász conjectured that `m(n) = Θ(n * 2^n)`.

```lean
theorem erdos_lovasz_conjecture :
    (fun n : ℕ ↦ (propertyBNumber n : ℝ)) =Θ[atTop]
      (fun n : ℕ ↦ (n : ℝ) * 2 ^ n)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/PropertyB.lean, line 140](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/PropertyB.lean#L140).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/PropertyB.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/PropertyB.lean)
- [Wikipedia: Property B](https://en.wikipedia.org/wiki/Property_B)
