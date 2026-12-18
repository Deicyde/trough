---
declaration: theorem
origin: cited
lean: Arxiv.«2609.04980».generalized_erdos_sierpinski, Arxiv.«2609.04980».erdos_sierpinski
statement: formalized
---

# A generalized Erdős–Sierpiński conjecture

> Let $\sigma$ be the sum-of-divisors function. The classical Erdős–Sierpiński conjecture asserts that
> $\sigma(n + 1) = \sigma(n)$ has infinitely many solutions $n$. Fatehizadeh and Luca conjecture that
> for all positive integers $h$ and $k$ the equation $\sigma(n + h) = k \cdot \sigma(n)$ has
> infinitely many solutions. The case $h = k = 1$ is the classical conjecture.
>
> For comparison, they show that for each fixed $h$ the number of solutions up to $x$ of
> $\sigma(n) \mid \sigma(n + h)$ is $O_h(x / (\log x)^2)$, and that the set of solutions of
> $\sigma(n + 1) = 2 \cdot \sigma(n)$ is infinite under Schinzel's Hypothesis H.
>
> *Reference:* [arxiv/2609.04980](https://arxiv.org/abs/2609.04980)
> **On the Divisibility Relation $\sigma(n) \mid \sigma(n + h)$ and a Generalized Erdős–Sierpiński
> Conjecture**
> by *Amirali Fatehizadeh and Florian Luca*

*Quoted from [FormalConjectures/Arxiv/2609.04980/ErdosSierpinskiGeneralized.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2609.04980/ErdosSierpinskiGeneralized.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2609.04980».generalized_erdos_sierpinski`

Open: stated without proof.

> **Generalized Erdős–Sierpiński conjecture.** For all positive integers $h$ and $k$, there are
> infinitely many positive integers $n$ with $\sigma(n + h) = k \cdot \sigma(n)$.

```lean
theorem generalized_erdos_sierpinski (h k : ℕ) (hh : 0 < h) (hk : 0 < k) :
    {n : ℕ | 0 < n ∧ σ 1 (n + h) = k * σ 1 n}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2609.04980/ErdosSierpinskiGeneralized.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2609.04980/ErdosSierpinskiGeneralized.lean#L50).

## `Arxiv.«2609.04980».erdos_sierpinski`

Open: stated without proof.

> The classical **Erdős–Sierpiński conjecture**, the case $h = k = 1$: there are infinitely many
> positive integers $n$ with $\sigma(n + 1) = \sigma(n)$.

```lean
theorem erdos_sierpinski :
    {n : ℕ | 0 < n ∧ σ 1 (n + 1) = σ 1 n}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2609.04980/ErdosSierpinskiGeneralized.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2609.04980/ErdosSierpinskiGeneralized.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2609.04980/ErdosSierpinskiGeneralized.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2609.04980/ErdosSierpinskiGeneralized.lean)
- [arxiv/2609.04980](https://arxiv.org/abs/2609.04980)
