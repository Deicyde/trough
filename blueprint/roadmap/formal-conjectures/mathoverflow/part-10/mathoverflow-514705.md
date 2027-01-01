---
declaration: theorem
origin: cited
lean: Mathoverflow514705.mathoverflow_514705
statement: formalized
---

# Mathoverflow 514705

> Let $0 \le m < n$, let $\mathcal{F}$ be a union-closed family of subsets of
> $[n] = \{1, \dots, n\}$, and let $x_1, \dots, x_n$ be nonnegative real numbers. The proposed
> strengthening of Frankl's conjecture asserts that some $k \in [n]$ satisfies
>
> $$\sum_{A \in \mathcal{F},\ k \in A} \sum_{B \subseteq A \setminus \{k\},\ |B| = m}
> \prod_{i \in B} x_i \ \ge \
> \sum_{A \in \mathcal{F},\ k \notin A} \sum_{B \subseteq A,\ |B| = m} \prod_{i \in B} x_i.$$
>
> For $m = 0$ this is Frankl's union-closed sets conjecture. The question asks for a counterexample.
> As in Frankl's conjecture, the family is required to contain a nonempty set, which excludes the
> degenerate family $\{\emptyset\}$.
>
> *References:*
> - [mathoverflow/514705](https://mathoverflow.net/questions/514705), asked by user
>   [*Veronica Phan*](https://mathoverflow.net/users/432274/veronica-phan).

*Quoted from [FormalConjectures/Mathoverflow/514705.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/514705.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow514705.mathoverflow_514705`

Open: stated without proof.

> Is there a counterexample to the elementary symmetric strengthening of Frankl's
> conjecture?

```lean
theorem mathoverflow_514705 : ¬ StrongConjecture
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Mathoverflow/514705.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/514705.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/514705.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/514705.lean)
- [mathoverflow/514705](https://mathoverflow.net/questions/514705)
