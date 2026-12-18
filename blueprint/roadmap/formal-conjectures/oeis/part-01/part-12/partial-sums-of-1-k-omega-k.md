---
declaration: theorem
origin: cited
lean: OeisA212496.conjecture_1, OeisA212496.conjecture_2, OeisA212496.conjecture_3, OeisA212496.conjecture_4, OeisA212496.conjecture_5, OeisA212496.conjecture_6
statement: formalized
---

# Partial sums of $(-1)^{k - \Omega(k)}$

> The sequence $a(n) = \sum_{k=1}^n (-1)^{k - \Omega(k)}$, where $\Omega(k)$ is the total number of
> prime factors of $k$ counted with multiplicity.
>
> *References:*
> - [A212496](https://oeis.org/A212496)
> - [MoTr21] Mossinghoff, M. J. and Trudgian, T. S., *Oscillations in weighted arithmetic sums*.
>   Int. J. Number Theory 17 (2021), 1697-1716. [arXiv:2007.14537](https://arxiv.org/abs/2007.14537)

*Quoted from [FormalConjectures/OEIS/212496.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/212496.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 6 research or textbook statements: 2 open and 4 solved. It also has 5 test statements, counted here but not shown.

## `OeisA212496.conjecture_1`

Solved: stated here without proof.

> "On May 16 2012, Zhi-Wei Sun conjectured that $a(n)$ is positive for each $n > 4$."
> - _Zhi-Wei Sun_, May 19 2012
>
> This is false: $a(n) < -0.019349\sqrt{n}$ for infinitely many $n$ [MoTr21, Theorem 1.3]. No
> explicit such $n$ is known.

```lean
theorem conjecture_1 : ¬ ∀ n : ℕ, 4 < n → 0 < a n
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/212496.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/212496.lean#L74).

## `OeisA212496.conjecture_2`

Solved: stated here without proof.

> "Moreover, he guessed that $a(n) > \sqrt{n}$ for any $n > 324$."
> - _Zhi-Wei Sun_, May 19 2012
>
> This is false. The smallest $n \geq 325$ with $a(n) \leq \sqrt{n}$ is $n = 702469704523413$, where
> $a(n) = 26504145$ [MoTr21, Theorem 1.2(a)].

```lean
theorem conjecture_2 : ¬ ∀ n : ℕ, 324 < n → Real.sqrt (n : ℝ) < (a n : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/212496.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/212496.lean#L85).

## `OeisA212496.conjecture_3`

Open: stated without proof.

> "He also guessed that $a(n) < \sqrt{n}\log(\log(n))$ for $n > 5892$."
> - _Zhi-Wei Sun_, May 19 2012

```lean
theorem conjecture_3 (n : ℕ) (hn : 5892 < n) :
    (a n : ℝ) < Real.sqrt (n : ℝ) * Real.log (Real.log (n : ℝ))
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/212496.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/212496.lean#L93).

## `OeisA212496.conjecture_4`

Solved: stated here without proof.

> "Sun also conjectured that $b(n) = \sum_{k=1}^n (-1)^{k-\Omega(k)}/k < 0$ for all $n=1,2,3,\dots$"
> - _Zhi-Wei Sun_, May 19 2012
>
> This is false: $b(n)\sqrt{n} > 0.019349$ for infinitely many $n$ [MoTr21, Theorem 1.3]. No explicit
> such $n$ is known.

```lean
theorem conjecture_4 : ¬ ∀ n : ℕ, 0 < n → b n < 0
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/212496.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/212496.lean#L105).

## `OeisA212496.conjecture_5`

Solved: stated here without proof.

> "Moreover, he guessed that $b(n) < -1/\sqrt{n}$ for all $n > 1$."
> - _Zhi-Wei Sun_, May 19 2012
>
> This is false, since $b(n)$ is positive for infinitely many $n$ [MoTr21, Theorem 1.3].

```lean
theorem conjecture_5 : ¬ ∀ n : ℕ, 1 < n → (b n : ℝ) < -1 / Real.sqrt (n : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/212496.lean, line 115](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/212496.lean#L115).

## `OeisA212496.conjecture_6`

Open: stated without proof.

> "He also guessed that $b(n) > -\log(\log(n))/\sqrt{n}$ for $n > 2008$."
> - _Zhi-Wei Sun_, May 19 2012

```lean
theorem conjecture_6 (n : ℕ) (hn : 2008 < n) :
    -Real.log (Real.log (n : ℝ)) / Real.sqrt (n : ℝ) < (b n : ℝ)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/212496.lean, line 123](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/212496.lean#L123).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/212496.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/212496.lean)
- [A212496](https://oeis.org/A212496)
