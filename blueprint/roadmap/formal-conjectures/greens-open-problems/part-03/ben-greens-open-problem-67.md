---
declaration: theorem
origin: cited
lean: Green67.green_67, Green67.green_67.variants.small_prime_linear
statement: formalized
---

# Ben Green's Open Problem 67

> For $k \ge 2$ and a prime $p$ with $k < p < 2k$, how many $k$-th powers suffice to represent every
> polynomial $f \in \mathbb{F}_p[T]$ of sufficiently large degree $d$ as $\sum_{i=1}^s a_i^k$
> with $\deg a_i \le \lceil d / k \rceil$?
>
> *Degree convention:* If Green's printed bound $\deg a_i \le d/k$ were read literally as
> $\lfloor d / k \rfloor$, then every summand $a_i^k$ would have degree at most
> $k \lfloor d / k \rfloor < d$ whenever $k \nmid d$, so no sum of $k$-th powers could represent a
> polynomial of degree $d$ in that case. Liu and Wooley [LW10, pp. 2–3] (see also [Sa, Problem 1.1])
> explicitly use the ceiling $\lceil d / k \rceil$ in this characteristic range.
>
> *References:*
> - [Gr26] [Ben Green's Open Problem 67](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.67)
> - [LW10] Y.-R. Liu and T. D. Wooley,
>   [Waring's problem in function fields](https://doi.org/10.1515/crelle.2010.001),
>   pp. 2–3 and Theorem 1.1.
> - [Sa] W. Sawin,
>   [The asymptotic in Waring's problem over function fields via a singular locus in the circle method](https://arxiv.org/abs/2412.14053),
>   Problem 1.1, Theorem 1.2, and Lemma 3.11.
> - [HL] M. Hase-Liu,
>   [The asymptotic in Waring's problem over function fields beyond twice the degree](https://arxiv.org/abs/2609.11888),
>   Theorem 1.

*Quoted from [FormalConjectures/GreensOpenProblems/67.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/GreensOpenProblems/67.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 3 test statements and 2 API statements, counted here but not shown.

## `Green67.green_67`

Open: stated without proof.

> For $k \ge 2$ and a prime $p$ with $k < p < 2k$, what is the least number of $k$-th powers
> needed to strictly represent every polynomial of sufficiently large degree over $\mathbb{F}_p$
> [Gr26, Problem 67]?

```lean
theorem green_67 (k : ℕ) (hk : 2 ≤ k) (p : ℕ) [Fact p.Prime] (hkp : k < p) (hp2k : p < 2 * k) :
    IsLeast {s : ℕ | IsStrictBasis (ZMod p) k s} (green_67.answer k p)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/67.lean, line 137](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/GreensOpenProblems/67.lean#L137).

## `Green67.green_67.variants.small_prime_linear`

Open: stated without proof.

> Does a uniform linear bound hold over the prime field for every $k\lt p<2k$?
> This open strengthening isolates Green's original prime window [Gr26, Problem 67].

```lean
theorem green_67.variants.small_prime_linear :
    ∃ C > (0 : ℕ), ∀ k : ℕ, 2 ≤ k → ∀ (p : ℕ) [Fact p.Prime],
      k < p → p < 2 * k → IsStrictBasis (ZMod p) k (C * k)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/GreensOpenProblems/67.lean, line 144](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/GreensOpenProblems/67.lean#L144).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/GreensOpenProblems/67.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/GreensOpenProblems/67.lean)
- [Ben Green's Open Problem 67](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.67)
