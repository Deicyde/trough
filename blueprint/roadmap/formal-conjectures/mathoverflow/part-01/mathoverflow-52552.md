---
declaration: theorem
origin: cited
lean: Mathoverflow52552.mathoverflow_52552
statement: formalized
---

# Mathoverflow 52552

> Does there exist a positive integer $N$ such that every finite group $G$ with
> $H_i(G, \mathbb{Z}) = 0$ for all $1 \leq i \leq N$ is trivial?
>
> The direct sum of these homology groups is zero if and only if each of them is zero.
>
> *References:*
> - [mathoverflow/52552](https://mathoverflow.net/questions/52552), asked by user
>   [*Chris Gerig*](https://mathoverflow.net/users/12310/chris-gerig).

*Quoted from [FormalConjectures/Mathoverflow/52552.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/52552.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow52552.mathoverflow_52552`

Open: stated without proof.

> Is there a positive integer $N$ such that a finite group whose integral homology vanishes
> in degrees $1, \dots, N$ must be trivial?

```lean
theorem mathoverflow_52552 :
    ∃ N : ℕ, 0 < N ∧ ∀ (G : Type) [Group G] [Finite G],
      (∀ i : ℕ, 1 ≤ i → i ≤ N →
        Subsingleton (groupHomology (Rep.trivial ℤ G ℤ) i)) →
      Subsingleton G
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Mathoverflow/52552.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/52552.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/52552.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/52552.lean)
- [mathoverflow/52552](https://mathoverflow.net/questions/52552)
