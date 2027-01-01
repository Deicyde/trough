---
declaration: theorem
origin: cited
lean: Arxiv.«2511.19744».exists_todaPrime, Arxiv.«2511.19744».exists_two_todaPrimes
statement: formalized
---

# Toda primes

> A Toda prime of a positive integer $n$ is an odd prime $p$ such that $4 \cdot n = (p - 1) \cdot k$
> for some $k$ coprime to $p$. The paper conjectures that every positive integer has at least two Toda
> primes, and gives a partial proof that every positive integer has at least one. The author checks
> the conjecture computationally and relates Toda primes to denominators of Bernoulli numbers and to
> a generalization of Sophie Germain primes.
>
> *Reference:* [arxiv/2511.19744](https://arxiv.org/abs/2511.19744)
> **Toda primes**
> by *Stephen McKean*

*Quoted from [FormalConjectures/Arxiv/2511.19744/TodaPrimes.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2511.19744/TodaPrimes.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2511.19744».exists_todaPrime`

Open: stated without proof.

> Does every positive integer have at least one Toda prime? The paper gives only a partial
> proof.

```lean
theorem exists_todaPrime : ∀ n : ℕ, 0 < n → ∃ p, IsTodaPrime n p
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2511.19744/TodaPrimes.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2511.19744/TodaPrimes.lean#L47).

## `Arxiv.«2511.19744».exists_two_todaPrimes`

Open: stated without proof.

> **Conjecture**: every positive integer has at least two Toda primes.

```lean
theorem exists_two_todaPrimes (n : ℕ) (hn : 0 < n) :
    ∃ p q, p ≠ q ∧ IsTodaPrime n p ∧ IsTodaPrime n q
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2511.19744/TodaPrimes.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2511.19744/TodaPrimes.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2511.19744/TodaPrimes.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2511.19744/TodaPrimes.lean)
- [arxiv/2511.19744](https://arxiv.org/abs/2511.19744)
