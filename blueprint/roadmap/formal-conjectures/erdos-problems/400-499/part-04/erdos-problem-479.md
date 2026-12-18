---
declaration: theorem
origin: cited
lean: Erdos479.erdos_479, Erdos479.erdos_479.variants.neg_two_pow
statement: formalized
---

# Erdős Problem 479

> *References:*
> - [erdosproblems.com/479](https://www.erdosproblems.com/479)
> - [McD90] W. L. McDaniel, *The existence of solutions of the generalized pseudoprime congruence
>   $a^{f(n)} \equiv b^{f(n)} \pmod{n}$*, Colloq. Math. 59 (1990), 177-190.

*Quoted from [FormalConjectures/ErdosProblems/479.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/479.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/479](https://www.erdosproblems.com/479).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos479.erdos_479`

Open: stated without proof.

> Is it true that, for every integer $k\neq 1$, there are infinitely many $n$ such that
> $2^n\equiv k\pmod{n}$?

```lean
theorem erdos_479 : ∀ᵉ (k : ℤ) (k ≠ 1),
    { n : ℕ | (2 : ℤ) ^ n ≡ k [ZMOD (n : ℤ)] }.Infinite
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/479.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/479.lean#L38).

## `Erdos479.erdos_479.variants.neg_two_pow`

Solved: stated here; a Lean proof is at [https://github.com/mnn31/erdos-lean/blob/1b13018b741a8b89ec0e6ec797f1c935d6b97fd2/ErdosLean/Erdos479.lean#L336-L367](https://github.com/mnn31/erdos-lean/blob/1b13018b741a8b89ec0e6ec797f1c935d6b97fd2/ErdosLean/Erdos479.lean#L336-L367).

> For every $i \geq 1$ there are infinitely many $n$ such that $2^n \equiv -2^i \pmod{n}$, that is,
> $n \mid 2^n + 2^i$. This answers the question for $k = -2, -4, -8, -16, \ldots$. This case
> was already proved by McDaniel [McD90] (Theorem 1 with $(a, b) = (2, -1)$, by the same lifting
> argument as his Theorem 6). On the erdosproblems.com forum (December 2025), Tang recorded the
> question as open for every fixed $k$ other than $k \in \{0, -1, -2\}$ and $k = 2^i$.
>
> Starting from $n = 2^i$, replace $n$ by $np$, where $p$ is a prime for which $2$ has order
> $2(n - i)$ modulo $p$. Such a prime exists by Bang's theorem, and $np \mid 2^{np} + 2^i$ follows
> from Fermat's little theorem modulo $p$ and from $2(n - i) \mid p - 1$ modulo $n$.

```lean
theorem erdos_479.variants.neg_two_pow :
    ∀ i ≥ 1, { n : ℕ | (2 : ℤ) ^ n ≡ -(2 ^ i) [ZMOD (n : ℤ)] }.Infinite
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/479.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/479.lean#L56).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/479.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/479.lean)
- [erdosproblems.com/479](https://www.erdosproblems.com/479)
