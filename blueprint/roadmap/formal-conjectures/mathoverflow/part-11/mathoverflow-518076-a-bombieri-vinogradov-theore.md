---
declaration: theorem
origin: cited
lean: Mathoverflow518076.mathoverflow_518076
statement: formalized
---

# Mathoverflow 518076: A Bombieri–Vinogradov theorem for primes of the form $x^2+y^4$

> Let $\Lambda$ be the von Mangoldt function and $\varphi$ Euler's totient function. Define
>
> $$\psi_{2,4}(X;q,a)=\sum_{\substack{x,y\ge 1\\ x^2+y^4\le X\\ x^2+y^4\equiv a\pmod q}}
> \Lambda(x^2+y^4),\qquad \kappa=\int_0^1(1-t^4)^{1/2}\,dt.$$
>
> The question asks whether these weighted representations have a positive level of distribution
> over moduli $q$ whose prime divisors are all congruent to $3$ modulo $4$.
>
> *References:*
> - [mathoverflow/518076](https://mathoverflow.net/questions/518076).
> - Asked by [*tianyi_ye*](https://mathoverflow.net/users/600188/tianyi-ye).

*Quoted from [FormalConjectures/Mathoverflow/518076.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518076.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow518076.mathoverflow_518076`

Open: stated without proof.

> Does there exist a fixed $\theta>0$ such that for every $A>0$ there is $B>0$ for which,
> with $Q=X^\theta(\log X)^{-B}$, the sum of the maximal discrepancies over $1\le q\le Q$
> whose prime factors are all $3$ modulo $4$ is $O_A(X^{3/4}/(\log X)^A)$?

```lean
theorem mathoverflow_518076 :
    ∃ θ : ℝ, 0 < θ ∧ ∀ A : ℝ, 0 < A → ∃ B : ℝ, 0 < B ∧
      ∃ C X₀ : ℝ, 2 ≤ X₀ ∧ ∀ X : ℝ, X₀ ≤ X →
        (∑ q ∈ (Finset.Icc 1 ⌊X ^ θ * (Real.log X) ^ (-B)⌋₊).filter
            (fun q => ∀ p ∈ q.primeFactors, p % 4 = 3),
          discrepancy X q) ≤
        C * X ^ (3 / 4 : ℝ) / (Real.log X) ^ A
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/518076.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518076.lean#L60).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/518076.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518076.lean)
- [mathoverflow/518076](https://mathoverflow.net/questions/518076)
