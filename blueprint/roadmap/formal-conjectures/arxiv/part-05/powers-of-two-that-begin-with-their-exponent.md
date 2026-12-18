---
declaration: theorem
origin: cited
lean: Arxiv.«2607.23662».selfPrefixSet_infinite, Arxiv.«2607.23662».selfPrefixSet_count_asymptotic
statement: formalized
---

# Powers of two that begin with their exponent

> Let $S$ be the set of positive integers $m$ such that the decimal expansion of $2^m$ begins with
> the decimal expansion of $m$, that is, $m \cdot 10^k \le 2^m < (m + 1) \cdot 10^k$ for some
> $k \ge 0$. The first elements are $6$, $10$ and $1542$, and this set is recorded as OEIS A100129 and
> was studied by van de Lune.
>
> Computations suggest that $S$ is infinite and that the number of elements of $S$ up to $X$ is
> asymptotic to $\log_{10} X$, but neither assertion is known. The paper proves partial results for
> the general condition $m \cdot b^k \le c^m < (m + 1) \cdot b^k$ and states that the infinitude of
> $S$ and the logarithmic law remain open.
>
> *Reference:* [arxiv/2607.23662](https://arxiv.org/abs/2607.23662)
> **Self-Referential Leading Digits of Exponential Sequences:
> Arithmetic Structure and Certified Search**
> by *Zihang Fang*

*Quoted from [FormalConjectures/Arxiv/2607.23662/SelfPrefixPowersOfTwo.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2607.23662/SelfPrefixPowersOfTwo.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2607.23662».selfPrefixSet_infinite`

Open: stated without proof.

> **Infinitude.** There are infinitely many $m$ such that $2^m$ begins with $m$ in decimal.

```lean
theorem selfPrefixSet_infinite : selfPrefixSet.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2607.23662/SelfPrefixPowersOfTwo.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2607.23662/SelfPrefixPowersOfTwo.lean#L53).

## `Arxiv.«2607.23662».selfPrefixSet_count_asymptotic`

Open: stated without proof.

> **Logarithmic law.** The number of $m \le X$ such that $2^m$ begins with $m$ in decimal is
> asymptotic to $\log_{10} X$.

```lean
theorem selfPrefixSet_count_asymptotic :
    (fun X : ℕ => ((selfPrefixSet ∩ Set.Icc 1 X).ncard : ℝ)) ~[atTop]
      fun X : ℕ => Real.logb 10 X
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2607.23662/SelfPrefixPowersOfTwo.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2607.23662/SelfPrefixPowersOfTwo.lean#L59).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2607.23662/SelfPrefixPowersOfTwo.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2607.23662/SelfPrefixPowersOfTwo.lean)
- [arxiv/2607.23662](https://arxiv.org/abs/2607.23662)
