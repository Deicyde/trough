---
declaration: theorem
origin: cited
lean: Mathoverflow450161.mathoverflow_450161, Mathoverflow450161.mathoverflow_450161.variants.with_multiplicity, Mathoverflow450161.mathoverflow_450161.variants.at_most_two
statement: formalized
---

# Mathoverflow 450161: Numbers $n! + 1$ with boundedly many prime factors

> It is conjectured that there are infinitely many primes of the form $n! + 1$. Iwaniec showed
> that $n^2 + 1$ is a product of at most two primes for infinitely many $n$. The question asks
> whether an analogous result holds for $n! + 1$, in particular whether there is a fixed bound on
> $\omega(n! + 1)$ for infinitely many $n$, where $\omega$ counts distinct prime factors.
>
> *References:*
> - [mathoverflow/450161](https://mathoverflow.net/questions/450161).
> - [OEIS A002583](https://oeis.org/A002583).

*Quoted from [FormalConjectures/Mathoverflow/450161.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/450161.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open.

## `Mathoverflow450161.mathoverflow_450161`

Open: stated without proof.

> Is there a constant $K$ such that $n! + 1$ has at most $K$ distinct prime factors for
> infinitely many $n$?

```lean
theorem mathoverflow_450161 :
    ∃ K : ℕ,
      {n : ℕ | ArithmeticFunction.cardDistinctFactors (n.factorial + 1) ≤ K}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/450161.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/450161.lean#L41).

## `Mathoverflow450161.mathoverflow_450161.variants.with_multiplicity`

Open: stated without proof.

> Is there a constant $K$ such that $n! + 1$ has at most $K$ prime factors, counted with
> multiplicity, for infinitely many $n$?

```lean
theorem mathoverflow_450161.variants.with_multiplicity :
    ∃ K : ℕ, {n : ℕ | ArithmeticFunction.cardFactors (n.factorial + 1) ≤ K}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/450161.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/450161.lean#L49).

## `Mathoverflow450161.mathoverflow_450161.variants.at_most_two`

Open: stated without proof.

> Is $n! + 1$ a product of at most two primes, counted with multiplicity, for infinitely
> many $n$?

```lean
theorem mathoverflow_450161.variants.at_most_two :
    {n : ℕ | ArithmeticFunction.cardFactors (n.factorial + 1) ≤ 2}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/450161.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/450161.lean#L56).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/450161.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/450161.lean)
- [mathoverflow/450161](https://mathoverflow.net/questions/450161)
