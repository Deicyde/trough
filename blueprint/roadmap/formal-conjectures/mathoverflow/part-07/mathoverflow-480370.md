---
declaration: theorem
origin: cited
lean: Mathoverflow480370.mathoverflow_480370, Mathoverflow480370.mathoverflow_480370.variants.implied
statement: formalized
---

# Mathoverflow 480370

> Consider a union-closed family $\mathcal{F}$ of more than one finite set. It is conjectured that
> there exist $A, B \in \mathcal{F}$ such that $A \setminus B$ is nonempty and is contained in at
> least half of the members of $\mathcal{F}$. This implies the union-closed sets conjecture.
> The question asks whether there is a counterexample and, otherwise, whether the union-closed
> sets conjecture implies this stronger statement.
>
> *References:*
> - [mathoverflow/480370](https://mathoverflow.net/questions/480370), asked by user
>   [*Fabius Wiesner*](https://mathoverflow.net/users/136218/fabius-wiesner).

*Quoted from [FormalConjectures/Mathoverflow/480370.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/480370.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow480370.mathoverflow_480370`

Open: stated without proof.

> Is there a counterexample to the proposed strengthening of the union-closed sets
> conjecture?

```lean
theorem mathoverflow_480370 : ¬ StrongConjecture
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Mathoverflow/480370.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/480370.lean#L57).

## `Mathoverflow480370.mathoverflow_480370.variants.implied`

Open: stated without proof.

> Does the union-closed sets conjecture imply the proposed strengthening?

```lean
theorem mathoverflow_480370.variants.implied :
    UnionClosedConjecture → StrongConjecture
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Mathoverflow/480370.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/480370.lean#L62).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/480370.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/480370.lean)
- [mathoverflow/480370](https://mathoverflow.net/questions/480370)
