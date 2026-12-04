---
declaration: theorem
origin: cited
lean: OeisA189409.conjecture_1, OeisA189409.conjecture_2
statement: formalized
---

# Primorial squared plus one

> The sequence $a(n)$ is defined by $a(n) = (p_n\#)^2 + 1$, where $p_n\# = \prod_{k=0}^{n-1} p_k$
> is the $n$-th primorial (A002110).
>
> *References:*
> - [A189409](https://oeis.org/A189409)

*Quoted from [FormalConjectures/OEIS/189409.lean](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/OEIS/189409.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [9eff2f0c](https://github.com/google-deepmind/formal-conjectures/tree/9eff2f0c9a99a20a3509096edee655025c1c44f1), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 5 test statements, counted here but not shown.

## `OeisA189409.conjecture_1`

Solved: stated here without proof.

> It is unknown whether or not numbers in this sequence are always squarefree.
> - _John M. Campbell_, Apr 21 2011
>
> The answer is no: $a(9) = 223092870^2 + 1 = 49770428644836901 = 29^2 \cdot 53 \cdot 1116604864937$.
> Indeed $223092870 \equiv 800 \pmod{841}$ and $800^2 + 1 = 640001 = 841 \cdot 761$.
> For $n \le 1000$ and primes $q < 2 \cdot 10^7$ this is the only case of $q^2 \mid a(n)$.
> This was first shown in the OEIS Open project, see T. Adamczewski, OEIS Open: How many
> conjectures can language models turn into theorems?,
> [arXiv:2608.11941](https://arxiv.org/abs/2608.11941). A kernel-checked Lean proof of exactly
> this statement is at [oeis-a189409](https://github.com/DevSingh05/oeis-a189409).

```lean
theorem conjecture_1 : ¬ ∀ n : ℕ, Squarefree (a n)
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/189409.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/OEIS/189409.lean#L66).

## `OeisA189409.conjecture_2`

Open: stated without proof.

> It is unknown whether or not there exist infinitely many primes in this sequence.
> - _John M. Campbell_, Apr 21 2011

```lean
theorem conjecture_2 : Set.Infinite {n : ℕ | (a n).Prime}
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/189409.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/OEIS/189409.lean#L74).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/189409.lean at 9eff2f0c](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/OEIS/189409.lean)
- [A189409](https://oeis.org/A189409)
