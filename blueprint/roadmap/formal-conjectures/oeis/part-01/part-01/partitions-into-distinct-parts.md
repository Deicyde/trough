---
declaration: theorem
origin: cited
lean: OeisA9.strict_partition_nondivisibility
statement: formalized
---

# Partitions into distinct parts

> The strict partition number $q(n)$ counts partitions of $n$ into distinct positive integers.
> For instance, $q(4)=2$ from the partitions $4$ and $3+1$. The unrestricted count $p(n)$
> also allows repeated parts.
>
> *References:*
> - [A000009](https://oeis.org/A000009)
> - [A000041](https://oeis.org/A000041)

*Quoted from [FormalConjectures/OEIS/9.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/9.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 11 test statements and 2 API statements, counted here but not shown.

## `OeisA9.strict_partition_nondivisibility`

Open: stated without proof.

> "Conjecture: For each integer n > 7, a(n) divides none of p(n), p(n) - 1 and p(n) + 1,
> where p(n) is the number of partitions of n given by A000041."

```lean
theorem strict_partition_nondivisibility : ∀ n : ℕ, 7 < n →
    ¬ a n ∣ Nat.partitionNumber n ∧ ¬ a n ∣ Nat.partitionNumber n - 1 ∧
      ¬ a n ∣ Nat.partitionNumber n + 1
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/9.lean, line 107](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/9.lean#L107).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/9.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/9.lean)
- [A000009](https://oeis.org/A000009)
