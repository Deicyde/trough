---
declaration: theorem
origin: cited
lean: Erdos404.erdos_404.parts.i, Erdos404.erdos_404.parts.ii, Erdos404.erdos_404.parts.iii, Erdos404.erdos_404.variants.eventual_lower_bound
statement: formalized
---

# Erdős Problem 404

> *References:*
> - [erdosproblems.com/404](https://www.erdosproblems.com/404)
> - [ErGr80] Erdős, P. and Graham, R., *Old and new problems and results in combinatorial
>   number theory*. Monographies de L'Enseignement Mathématique (1980), p. 79.

*Quoted from [FormalConjectures/ErdosProblems/404.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/404.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/404](https://www.erdosproblems.com/404).

The file states 4 research or textbook statements: 3 open and 1 textbook result. It also has 6 API statements, counted here but not shown.

## `Erdos404.erdos_404.parts.i`

Open: stated without proof.

> For which integers $a\geq 1$ and primes $p$ is there a finite upper bound on those $k$
> such that there are $a=a_1\lt \cdots\lt a_n$ with
>
> $$p^k \mid (a_1!+\cdots+a_n!)?$$

```lean
theorem erdos_404.parts.i :
    {(a, p) : ℕ × ℕ | 1 ≤ a ∧ p.Prime ∧
      ∃ K : ℕ, ∀ k : ℕ, Achievable a p k → k ≤ K} = erdos_404.parts.i.answer
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/404.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/404.lean#L74).

## `Erdos404.erdos_404.parts.ii`

Open: stated without proof.

> If $f(a,p)$ is the greatest such $k$, how does this function behave?
>
> The function takes values in $\mathbb{N}\cup\{\infty\}$, allowing unbounded exponents.

```lean
theorem erdos_404.parts.ii :
    (fun (a : ℕ+) (p : Nat.Primes) => f a p) = erdos_404.parts.ii.answer
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/404.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/404.lean#L87).

## `Erdos404.erdos_404.parts.iii`

Open: stated without proof.

> Is there a prime $p$ and an infinite sequence $a_1\lt a_2\lt \cdots$ such that if $p^{m_k}$
> is the highest power of $p$ dividing $\sum_{i\leq k}a_i!$ then $m_k\to \infty$?
>
> The sequence consists of positive integers, indexed from $0$ in Lean.

```lean
theorem erdos_404.parts.iii : ∃ p : ℕ, p.Prime ∧ ∃ u : ℕ → ℕ,
      StrictMono u ∧ 1 ≤ u 0 ∧
        Tendsto (fun n => padicValNat p (partialSum u n)) atTop atTop
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/404.lean, line 108](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/404.lean#L108).

## `Erdos404.erdos_404.variants.eventual_lower_bound`

Textbook result, proved here.

> For every prime $p$, the maximum exponent tends to infinity as the start tends to infinity.

```lean
theorem erdos_404.variants.eventual_lower_bound (p : ℕ) (hp : p.Prime) (K : ℕ) :
    ∃ A : ℕ, ∀ a : ℕ, A ≤ a → (K : ℕ∞) ≤ f a p
```

Category `textbook`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/404.lean, line 123](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/404.lean#L123).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/404.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/404.lean)
- [erdosproblems.com/404](https://www.erdosproblems.com/404)
