---
declaration: theorem
origin: cited
lean: OeisA174221.primelatz
statement: formalized
---

# The PrimeLatz map

> For even $n$, the map returns $n/2$. For odd $n$, it returns $n+p+q+r$, where
> $p\lt q\lt r$ are the three smallest primes strictly greater than $n$.
>
> *References:*
> - [A174221](https://oeis.org/A174221)
> - [A193230](https://oeis.org/A193230) gives the orbit of $1$.

*Quoted from [FormalConjectures/OEIS/174221.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/174221.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 8 test statements and 1 API statement, counted here but not shown.

## `OeisA174221.primelatz`

Open: stated without proof.

> "Related to the PrimeLatz conjecture, which states that if this map k -> a(k) is iterated,
> starting at any n >= 0, then the trajectory will eventually enter a loop."
> — [A174221](https://oeis.org/A174221).

```lean
theorem primelatz : ∀ n : ℕ, ∃ i j : ℕ, i < j ∧ a^[i] n = a^[j] n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/174221.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/174221.lean#L85).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/174221.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/174221.lean)
- [A174221](https://oeis.org/A174221)
