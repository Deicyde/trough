---
declaration: theorem
origin: cited
lean: Erdos1153.erdos_1153
statement: formalized
---

# Erdős Problem 1153

> *References:*
> - [erdosproblems.com/1153](https://www.erdosproblems.com/1153)
> - [ErTu61] Erdős, P. and Turán, P., *An extremal problem in the theory of interpolation*.
>   Acta Math. Acad. Sci. Hungar. (1961), 221--234.
> - [Ta26b] Tao, T., *Local Bernstein theory, and lower bounds for Lebesgue constants*.
>   [arXiv:2603.21453](https://arxiv.org/abs/2603.21453) (2026).
> - [Ya26] Yang, E., *A Lean formalisation of Erdős problem 1153* (2026).
>   [GitHub](https://github.com/ethn-y/erdos-1153-lean).

*Quoted from [FormalConjectures/ErdosProblems/1153.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/1153.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1153](https://www.erdosproblems.com/1153).

The file states 1 research or textbook statement: 1 solved.

## `Erdos1153.erdos_1153`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000196](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000196).

> For $x_1,\ldots,x_n\in [-1,1]$ let
>
> $$
> l_k(x)=\frac{\prod_{i\neq k}(x-x_i)}{\prod_{i\neq k}(x_k-x_i)},
> $$
>
> which are such that $l_k(x_k)=1$ and $l_k(x_i)=0$ for $i\neq k$. Let
>
> $$
> \lambda(x)=\sum_k \lvert l_k(x)\rvert.
> $$
>
> Is it true that, for any fixed $-1\leq a\lt b\leq 1$,
>
> $$
> \max_{x\in [a,b]}\lambda(x)>
> \left(\frac{2}{\pi}-o(1)\right)\log n?
> $$
>
> This was resolved by Tao [Ta26b], who proved the stronger lower bound
> $\max_{x\in[a,b]}\lambda(x)\geq \frac{2}{\pi}\log n-O(1)$.

```lean
theorem erdos_1153 :
    ∀ a b : ℝ,
      -1 ≤ a → a < b → b ≤ 1 →
      ∀ ε : ℝ, 0 < ε →
        ∃ N : ℕ, 2 ≤ N ∧
          ∀ n : ℕ, N ≤ n → ∀ nodes : NodeFamily n,
            ∃ x ∈ Set.Icc a b,
              (2 / Real.pi - ε) * Real.log (n : ℝ) < lebesgueFunction nodes x
```

Category `research solved`; AMS [41 Approximations and expansions](../../../by-subject/part-02/41-approximations-and-expansions/README.md). Declared in [FormalConjectures/ErdosProblems/1153.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/1153.lean#L75).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1153.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/1153.lean)
- [erdosproblems.com/1153](https://www.erdosproblems.com/1153)
