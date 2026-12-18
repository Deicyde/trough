---
declaration: theorem
origin: cited
lean: Erdos201.erdos_201.parts.i, Erdos201.erdos_201.parts.ii, Erdos201.erdos_201.variants.G_le_R, Erdos201.erdos_201.variants.comparison, Erdos201.erdos_201.variants.G_three_five, Erdos201.erdos_201.variants.R_three_five, Erdos201.erdos_201.variants.strict_inequality, Erdos201.erdos_201.variants.R_three_fourteen, Erdos201.erdos_201.variants.G_three_fourteen
statement: formalized
---

# Erdős Problem 201

> *Reference:* [erdosproblems.com/201](https://www.erdosproblems.com/201)

*Quoted from [FormalConjectures/ErdosProblems/201.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/201.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/201](https://www.erdosproblems.com/201).

The file states 9 research or textbook statements: 2 open and 7 solved. It also has 25 API statements, counted here but not shown.

## `Erdos201.erdos_201.parts.i`

Open: stated without proof.

> Let $G_k(N)$ be such that any set of $N$ integers contains a subset of size at least
> $G_k(N)$ which does not contain a $k$-term arithmetic progression. Determine the size of $G_k(N)$.
> How does it relate to $R_k(N)$, the size of the largest subset of $\{1,\ldots,N\}$
> without a $k$-term arithmetic progression?

```lean
theorem erdos_201.parts.i : erdos_201.parts.i.answer = G
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/201.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/201.lean#L49).

## `Erdos201.erdos_201.parts.ii`

Open: stated without proof.

> Is it true that $\lim_{N\to\infty} R_3(N)/G_3(N)=1$?

```lean
theorem erdos_201.parts.ii :
    Tendsto (fun N : ℕ => (R 3 N : ℝ) / (G 3 N : ℝ)) atTop (𝓝 1)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/201.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/201.lean#L54).

## `Erdos201.erdos_201.variants.G_le_R`

Proved here.

> It is trivial that $G_k(N)\leq R_k(N)$.

```lean
theorem erdos_201.variants.G_le_R (k N : ℕ) : G k N ≤ R k N
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/201.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/201.lean#L93).

## `Erdos201.erdos_201.variants.comparison`

Solved: stated here without proof.

> Komlós, Sulyok, and Szemerédi have shown that $R_k(N)\ll_k G_k(N)$.

```lean
theorem erdos_201.variants.comparison :
    ∀ k : ℕ, 2 ≤ k →
      (fun N : ℕ => (R k N : ℝ)) =O[atTop] (fun N : ℕ => (G k N : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/201.lean, line 273](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/201.lean#L273).

## `Erdos201.erdos_201.variants.G_three_five`

Proved here.

> $G_3(5)=3$.

```lean
theorem erdos_201.variants.G_three_five : G 3 5 = 3
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/201.lean, line 280](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/201.lean#L280).

## `Erdos201.erdos_201.variants.R_three_five`

Proved here.

> $R_3(5)=4$.

```lean
theorem erdos_201.variants.R_three_five : R 3 5 = 4
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/201.lean, line 290](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/201.lean#L290).

## `Erdos201.erdos_201.variants.strict_inequality`

Proved here.

> The general guarantee can be strictly smaller than the interval extremal size.

```lean
theorem erdos_201.variants.strict_inequality : G 3 5 < R 3 5
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/201.lean, line 297](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/201.lean#L297).

## `Erdos201.erdos_201.variants.R_three_fourteen`

Proved here.

> $R_3(14)=8$.

```lean
theorem erdos_201.variants.R_three_fourteen : R 3 14 = 8
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/201.lean, line 320](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/201.lean#L320).

## `Erdos201.erdos_201.variants.G_three_fourteen`

Proved here.

> $G_3(14)\leq7$.

```lean
theorem erdos_201.variants.G_three_fourteen : G 3 14 ≤ 7
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/201.lean, line 339](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/201.lean#L339).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/201.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/201.lean)
- [erdosproblems.com/201](https://www.erdosproblems.com/201)
