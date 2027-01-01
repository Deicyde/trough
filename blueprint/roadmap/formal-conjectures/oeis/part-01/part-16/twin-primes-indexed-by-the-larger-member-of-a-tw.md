---
declaration: theorem
origin: cited
lean: OeisA236457.infinite
statement: formalized
---

# Twin primes indexed by the larger member of a twin prime pair

> The sequence lists primes $p$ such that $q = p + 2$ is prime and the $q$-th prime
> is the smaller member of a twin prime pair.
>
> *References:*
> - [A236457](https://oeis.org/A236457)
> - [A236456](https://oeis.org/A236456)

*Quoted from [FormalConjectures/OEIS/236457.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/236457.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements, counted here but not shown.

## `OeisA236457.infinite`

Open: stated without proof.

> "According to the conjecture in A236456, this sequence should have infinitely many terms."
> — Zhi-Wei Sun, [A236457].

```lean
theorem infinite : {p | A p}.Infinite
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/236457.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/236457.lean#L74).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/236457.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/236457.lean)
- [A236457](https://oeis.org/A236457)
