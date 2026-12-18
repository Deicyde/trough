---
declaration: theorem
origin: cited
lean: Arxiv.«2303.02832».iteratedHarmonic_intCast_iff
statement: formalized
---

# Iterated harmonic numbers

> *Reference:* [arxiv/2303.02832](https://arxiv.org/abs/2303.02832)
> **Iterated harmonic numbers**
> by *J Marshall Ash, Michael Ash, Rafael Ash, Ángel Plaza*
>
> The paper sets $h_1(n) = \sum_{k=1}^{n} 1/k$ and, for every integer $j \ge 2$, defines
>
> $$h_j(n) := \sum_{k=1}^{n} \frac{1}{k\,h_1(k)\,h_2(k)\cdots h_{j-1}(k)}.$$
>
> It notes that $h_j(1) = 1$ for every $j \ge 1$, and conjectures that for each $j \ge 2$
> the only $j$th iterated harmonic number that is an integer is $h_j(1)$.
>
> ## Formalisation
>
> The denominator of the $k$-th summand is $D_j(k) = k\,h_1(k)\cdots h_{j-1}(k)$, defined
> recursively by $D_0(k) = 1$ and $D_{j+1}(k) = D_j(k)\,h_j(k)$. The index $0$ is an
> auxiliary starting point that is not in the paper: it gives $D_1(k) = k$, so that
> `iteratedHarmonic 1 n` is $h_1(n)$. Then `iteratedHarmonic j n` is
> $h_j(n) = \sum_{k=1}^{n} 1/D_j(k)$.
>
> `iteratedHarmonicDenom_eq_prod` recovers $D_{j+1}(k) = k\,h_1(k)\cdots h_j(k)$ and
> `iteratedHarmonic_eq_sum` recovers the displayed formula for $h_{j+1}(n)$. The lemma
> `iteratedHarmonic_one` records $h_j(1) = 1$. The conjecture itself is only stated.

*Quoted from [FormalConjectures/Arxiv/2303.02832/IteratedHarmonic.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2303.02832/IteratedHarmonic.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 4 API statements, counted here but not shown.

## `Arxiv.«2303.02832».iteratedHarmonic_intCast_iff`

Open: stated without proof.

> **Conjecture** (Ash, Ash, Ash and Plaza): for every $j \ge 2$,
> the only $j$th iterated harmonic number that is an integer is $h_j(1) = 1$.
> Equivalently, for positive $n$, the number $h_j(n)$ is an integer if and only if $n = 1$.
>
> The hypothesis `1 ≤ n` restricts to the positive integers, as in the paper. Without it the
> statement fails at $n = 0$, where the empty sum $h_j(0)$ is the integer $0$.

```lean
theorem iteratedHarmonic_intCast_iff (j n : ℕ) (hj : 2 ≤ j) (hn : 1 ≤ n) :
    (∃ m : ℤ, iteratedHarmonic j n = (m : ℚ)) ↔ n = 1
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2303.02832/IteratedHarmonic.lean, line 122](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2303.02832/IteratedHarmonic.lean#L122).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2303.02832/IteratedHarmonic.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2303.02832/IteratedHarmonic.lean)
- [arxiv/2303.02832](https://arxiv.org/abs/2303.02832)
