---
declaration: theorem
origin: cited
lean: Erdos850.erdos_850, Erdos850.erdos_850.variants.two_consecutive, Erdos850.erdos_850.variants.erdos_woods
statement: formalized
---

# Erdős Problem 850

> *Reference:* [erdosproblems.com/850](https://www.erdosproblems.com/850)

*Quoted from [FormalConjectures/ErdosProblems/850.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/850.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/850](https://www.erdosproblems.com/850).

The file states 3 research or textbook statements: 2 open and 1 solved.

## `Erdos850.erdos_850`

Open: stated without proof.

> Can there exist two distinct integers $x$ and $y$ such that $x,y$ have the same prime factors,
> $x+1,y+1$ have the same prime factors, and $x+2,y+2$ also have the same prime factors?

```lean
theorem erdos_850 :
    ∃ x y : ℕ, x ≠ y ∧ x.primeFactors = y.primeFactors
      ∧ (x + 1).primeFactors = (y + 1).primeFactors
      ∧ (x + 2).primeFactors = (y + 2).primeFactors
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/850.lean, line 34](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/850.lean#L34).

## `Erdos850.erdos_850.variants.two_consecutive`

Proved here.

> For two consecutive values the answer is yes: Makowski observed that $x = 75$ and $y = 1215$
> work, since $75 = 3 \cdot 5^2$, $1215 = 3^5 \cdot 5$, $76 = 2^2 \cdot 19$ and
> $1216 = 2^6 \cdot 19$.
>
> [Ma68] Makowski, A., _On a problem of Erdős_. Enseign. Math. (2) (1968), 193.

```lean
theorem erdos_850.variants.two_consecutive :
    ∃ x y : ℕ, x ≠ y ∧ x.primeFactors = y.primeFactors
      ∧ (x + 1).primeFactors = (y + 1).primeFactors
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/850.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/850.lean#L48).

## `Erdos850.erdos_850.variants.erdos_woods`

Open: stated without proof.

> **Erdős–Woods conjecture.** There is a $k$ such that if $x, y$ are positive integers and
> $x + i$ and $y + i$ have the same prime factors for every $0 \le i < k$, then $x = y$.
> A negative answer to the main problem is this statement with $k = 3$. Shorey and Tijdeman
> show that the explicit abc-conjecture implies it.
>
> [ShTi16] Shorey, T. N. and Tijdeman, R., _Arithmetic properties of blocks of consecutive
> integers_. arXiv:1612.05438 (2016), Section 7.

```lean
theorem erdos_850.variants.erdos_woods :
    ∃ k : ℕ, ∀ x y : ℕ, 0 < x → 0 < y →
      (∀ i < k, (x + i).primeFactors = (y + i).primeFactors) → x = y
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/850.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/850.lean#L63).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/850.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/850.lean)
- [erdosproblems.com/850](https://www.erdosproblems.com/850)
