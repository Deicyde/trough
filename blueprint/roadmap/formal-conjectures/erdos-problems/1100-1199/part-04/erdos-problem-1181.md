---
declaration: theorem
origin: cited
lean: Erdos1181.erdos_1181
statement: formalized
---

# Erdős Problem 1181

> *References:*
> - [erdosproblems.com/1181](https://www.erdosproblems.com/1181)
> - [Er79d] Erdős, P., *Some unconventional problems in number theory*. Acta Math. Acad. Sci.
>   Hungar. (1979), 71--80.

*Quoted from [FormalConjectures/ErdosProblems/1181.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1181.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1181](https://www.erdosproblems.com/1181).

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Erdos1181.erdos_1181`

Open: stated without proof.

> Let $q(n,k)$ denote the least prime which does not divide $\prod_{1\leq i\leq k}(n+i)$. Is it
> true that there exists some $c>0$ such that, for all large $n$,
>
> $$q(n,\log n)<(1-c)(\log n)^2?$$
>
> The upper bound $q(n,\log n)\leq (1+o(1))(\log n)^2$ follows from observing that every prime
> strictly below $q(n,k)$ divides $\prod_{1\leq i\leq k}(n+i)$, so the product of the primes
> strictly below $q(n,k)$ is at most $\prod_{1\leq i\leq k}(n+i)$. (The primorial through
> $q(n,k)$ itself can exceed the product: for $n=3$ and $k=1$ the product is $4$, $q(3,1)=3$, and
> the primorial through $3$ is $6$.)
>
> Probabilistic heuristics described by Tao in the comments of [457] suggest that
>
> $$q(n,\log n)\ll \frac{\log\log n}{\log\log\log n}{\log n}$$
>
> for all $n$. [457] concerns lower bounds for $q(n,\log n)$: the construction described there
> (an elaboration sketched by Tao) gives
>
> $$q(n,\log n) > \frac{1-o(1)}{2}\frac{\log\log n}{\log\log\log n}\log n$$
>
> for infinitely many $n$, so it matches the heuristic $\log n\,\log\log n/\log\log\log n$
> scale up to constants along infinitely many $n$. In this sense the heuristic upper bound, not
> the $(1+o(1))(\log n)^2$ bound, would be best possible.
>
> This is the same statement as `Erdos457.erdos_457.variants.one_sub`, with $q$ as defined there.

```lean
theorem erdos_1181 :
    ∃ c > (0 : ℝ), ∀ᶠ n : ℕ in atTop, (q n (Real.log n) : ℝ) < (1 - c) * Real.log n ^ 2
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/1181.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1181.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1181.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1181.lean)
- [erdosproblems.com/1181](https://www.erdosproblems.com/1181)
