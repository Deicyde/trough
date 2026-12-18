---
declaration: theorem
origin: cited
lean: OeisA105720.conjecture, OeisA105720.conjecture.variants.infinitely_many_squares
statement: formalized
---

# Triangular matchstick numbers in the class of prime numbers

> $a(n) = \sum_{k = n}^{2n} p_k$, where $p_k$ is the $k$-th prime.
>
> *References:*
> - [A105720](https://oeis.org/A105720)

*Quoted from [FormalConjectures/OEIS/105720.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/105720.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved. It also has 5 test statements and 3 API statements, counted here but not shown.

## `OeisA105720.conjecture`

Solved: stated here without proof.

> Terms are squares at only(?) three values of $n = 3, 6, 4072$:
> corresponding terms are 6^2, 13^2, and 15735^2.
>
> Disproved: for $n = 111008771$, with $p_n = 2274652151$ and $p_{2n} = 4711447171$,
> $a(n) = 387024194082134596 = 622112686^2$. This is the only further square for $0 < n < 3 \cdot 10^8$.
> See [a105720-counterexample](https://github.com/David-glitc/a105720-counterexample), which
> reduces this statement in Lean to the computed value of $a(111008771)$. Two programs compute
> the sum, and SymPy independently checks the endpoint primes and their indices.

```lean
theorem conjecture :
    ¬ ∀ n : ℕ, 0 < n → (IsSquare (a n) ↔ (n = 3 ∨ n = 6 ∨ n = 4072))
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/105720.lean, line 114](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/105720.lean#L114).

## `OeisA105720.conjecture.variants.infinitely_many_squares`

Open: stated without proof.

> Are there infinitely many $n$ such that $a(n)$ is a square?
> Heuristically $a(n) \approx 1.5 n^2 \log n$, so the expected number of squares up to $N$ grows like
> $\sqrt{\log N}$.

```lean
theorem conjecture.variants.infinitely_many_squares :
    Set.Infinite {n : ℕ | IsSquare (a n)}
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/105720.lean, line 124](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/105720.lean#L124).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/105720.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/105720.lean)
- [A105720](https://oeis.org/A105720)
