---
declaration: theorem
origin: cited
lean: OeisA399658.return_time_lower_bound
statement: formalized
---

# Return times for a walk with jumps determined by visit counts

> The walk starts at $0$. On its $j$th visit to $x\in\mathbb Z$ it jumps to $x-j$ if $x>0$
> and to $x+j$ otherwise. The starting position is the first visit to $0$. Each subsequent
> landing on $0$ is a return. The term $a(n)$ counts jumps through the $n$th return.
>
> *References:*
> - [A399658](https://oeis.org/A399658)
> - Alper Ferudun, [Proofs of the return-time bounds](https://oeis.org/A399658/a399658.txt).

*Quoted from [FormalConjectures/OEIS/399658.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/399658.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements and 1 API statement, counted here but not shown.

## `OeisA399658.return_time_lower_bound`

Open: stated without proof.

> "Conjecture: a(n) >= n^2 - 5*n (verified for n <= 100000)."
> — Alper Ferudun, [A399658](https://oeis.org/A399658).
>
> For each $n\ge 1$, the return time $t$ exists within the proved search bound
> and satisfies $t+5n\ge n^2$.

```lean
theorem return_time_lower_bound :
    ∀ n : ℕ, 1 ≤ n → ∃ t : ℕ, a n = some t ∧ n ^ 2 ≤ t + 5 * n
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/399658.lean, line 109](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/399658.lean#L109).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/399658.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/399658.lean)
- [A399658](https://oeis.org/A399658)
