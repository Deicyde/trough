---
declaration: theorem
origin: cited
lean: Erdos282.erdos_282, Erdos282.erdos_282.variants.general, Erdos282.erdos_282.variants.fibonacci, Erdos282.erdos_282.variants.graham, Erdos282.erdos_282.variants.sq
statement: formalized
---

# Erdős Problem 282

> *Reference:* [erdosproblems.com/282](https://www.erdosproblems.com/282)

*Quoted from [FormalConjectures/ErdosProblems/282.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/282.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/282](https://www.erdosproblems.com/282).

The file states 5 research or textbook statements: 4 open and 1 textbook result. It also has 3 test statements, counted here but not shown.

## `Erdos282.erdos_282`

Open: stated without proof.

> Let $A\subseteq \mathbb{N}$ be an infinite set and consider the following
> greedy algorithm for a rational $x\in (0,1)$: choose the minimal $n\in A$ not used
> so far such that $n\geq 1/x$ and repeat with $x$ replaced by $x-\frac{1}{n}$. If this
> terminates after finitely many steps then this produces a representation of
> $x$ as the sum of distinct unit fractions with denominators from $A$.
>
> Does this process always terminate if $x$ has odd denominator and $A$ is the
> set of odd numbers?

```lean
theorem erdos_282 :
    ∀ x : ℚ, x ∈ Set.Ioo 0 1 → Odd x.den →
      greedyUnitFractionRem { n | Odd n } x =ᶠ[atTop] 0
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/282.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/282.lean#L67).

## `Erdos282.erdos_282.variants.general`

Open: stated without proof.

> More generally, for which pairs $x$ and $A$ does this process terminate?
> As above, $x$ is rational with $0 < x < 1$ and $A$ is an infinite subset of $\mathbb{N}$.

```lean
theorem erdos_282.variants.general :
    {(x, A) : ℚ × Set ℕ | x ∈ Set.Ioo 0 1 ∧ A.Infinite ∧ greedyUnitFractionRem A x =ᶠ[atTop] 0} =
      erdos_282.variants.general.answer
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/282.lean, line 77](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/282.lean#L77).

## `Erdos282.erdos_282.variants.fibonacci`

Textbook result, stated without proof. A Lean proof is at [https://github.com/aimer-qz/erdos-406-lean4-certified/blob/0fcaacaf4d1c1a6d726cfb287b4ee78f4e07060c/Erdos282.lean#L232](https://github.com/aimer-qz/erdos-406-lean4-certified/blob/0fcaacaf4d1c1a6d726cfb287b4ee78f4e07060c/Erdos282.lean#L232).

> In 1202 Fibonacci observed that this process terminates for any $x$ when $A=\mathbb{N}$.

```lean
theorem erdos_282.variants.fibonacci {x : ℚ} (hx : x ∈ Set.Ioo 0 1) :
    greedyUnitFractionRem .univ x =ᶠ[atTop] 0
```

Category `textbook`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/282.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/282.lean#L86).

## `Erdos282.erdos_282.variants.graham`

Open: stated without proof.

> Graham has shown that $\frac{m}{n}$ is the sum of distinct unit fractions
> with denominators $\equiv a\pmod{d}$ if and only if
>
> $$\left(\frac{n}{(n,a,d)},\frac{d}{(a,d)}\right)=1.$$
>
> Does the greedy algorithm always
> terminate in such cases?

```lean
theorem erdos_282.variants.graham :
    ∀ x : ℚ, x ∈ Set.Ioo 0 1 → ∀ a d : ℕ, 1 < d →
      (x.den / x.den.gcd (a.gcd d)).gcd (d / a.gcd d) = 1 →
      greedyUnitFractionRem { n | n ≡ a [MOD d] } x =ᶠ[atTop] 0
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/282.lean, line 98](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/282.lean#L98).

## `Erdos282.erdos_282.variants.sq`

Open: stated without proof.

> Graham has also shown that $x$ is the sum of distinct unit fractions with
> square denominators if and only if $x\in [0,\pi^2/6-1)\cup [1,\pi^2/6)$. Does the
> greedy algorithm for this always terminate? Erdős and Graham believe not - indeed, perhaps it
> fails to terminate almost always.

```lean
theorem erdos_282.variants.sq :
    ∀ x : ℚ, (x : ℝ) ∈ Set.Ico 0 (π ^ 2 / 6 - 1) ∪ Set.Ico 1 (π ^ 2 / 6) →
      greedyUnitFractionRem { n | IsSquare n } x =ᶠ[atTop] 0
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/282.lean, line 116](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/282.lean#L116).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/282.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/282.lean)
- [erdosproblems.com/282](https://www.erdosproblems.com/282)
