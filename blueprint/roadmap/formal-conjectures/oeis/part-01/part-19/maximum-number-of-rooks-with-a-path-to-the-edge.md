---
declaration: theorem
origin: cited
lean: OeisA335445.rook_escape
statement: formalized
---

# Maximum number of rooks with a path to the edge

> On an $n \times n$ board, each rook must be able to reach an edge while all other rooks
> stay in place. The rook may turn and may only enter empty squares. A rook on an edge
> can leave immediately. The maximum number of rooks is $a(n)$.
>
> *References:*
> - [A335445](https://oeis.org/A335445)
> - Andrew Howroyd, [Construction giving a lower bound](https://oeis.org/A335445/a335445.txt).

*Quoted from [FormalConjectures/OEIS/335445.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/335445.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements and 3 API statements, counted here but not shown.

## `OeisA335445.rook_escape`

Open: stated without proof.

> "a(3*k) >= 2*k*(3*k + 1); a(3*k+1) >= 6*k^2 + 6*k + 1; a(3*k+2) >= (2*k + 1)*(3*k + 4).
> Conjecturally these inequalities hold with equality."
> - Andrew Howroyd, Nov 29 2026, [A335445](https://oeis.org/A335445).
>
> The three constructions are conjectured to be optimal for every positive board size.

```lean
theorem rook_escape :
    (∀ k : ℕ, 1 ≤ k → a (3 * k) = 2 * k * (3 * k + 1)) ∧
    (∀ k : ℕ, a (3 * k + 1) = 6 * k ^ 2 + 6 * k + 1) ∧
    (∀ k : ℕ, a (3 * k + 2) = (2 * k + 1) * (3 * k + 4))
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/OEIS/335445.lean, line 133](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/335445.lean#L133).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/335445.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/335445.lean)
- [A335445](https://oeis.org/A335445)
