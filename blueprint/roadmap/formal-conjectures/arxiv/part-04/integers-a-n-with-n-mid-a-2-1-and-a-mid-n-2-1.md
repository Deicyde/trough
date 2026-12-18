---
declaration: theorem
origin: cited
lean: Arxiv.«2603.17434».card_A_le_three
statement: formalized
---

# Integers $a < n$ with $n \mid a^2 - 1$ and $a \mid n^2 - 1$

> For a positive integer $n$, let $\mathcal{A}(n)$ be the set of integers $a$ with $1 \le a < n$,
> $n \mid a^2 - 1$ and $a \mid n^2 - 1$. The paper shows $|\mathcal{A}(n)| < \log_2 n + 2$ for
> composite $n$, that $|\mathcal{A}(n)| = 2$ for odd prime powers $n$, and that $|\mathcal{A}(n)|$ is
> $2$ on average. It conjectures that $|\mathcal{A}(n)| \le 3$ for every $n$, and checks this for all
> $n < 10^{15}$.
>
> *Reference:* [arxiv/2603.17434](https://arxiv.org/abs/2603.17434)
> **On the size of $\{a : 1 \le a < n, n \mid a^2 - 1, a \mid n^2 - 1\}$ for number $n$:
> Connections to Fibonacci-like Sequences and Twin Primes**
> by *Srikanth Cherukupally*

*Quoted from [FormalConjectures/Arxiv/2603.17434/SquareRootsOfUnityChains.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.17434/SquareRootsOfUnityChains.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2603.17434».card_A_le_three`

Open: stated without proof.

> For every $n$ there are at most three integers $a$ with $1 \le a < n$, $n \mid a^2 - 1$ and
> $a \mid n^2 - 1$.

```lean
theorem card_A_le_three (n : ℕ) : (A n).card ≤ 3
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2603.17434/SquareRootsOfUnityChains.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.17434/SquareRootsOfUnityChains.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2603.17434/SquareRootsOfUnityChains.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.17434/SquareRootsOfUnityChains.lean)
- [arxiv/2603.17434](https://arxiv.org/abs/2603.17434)
