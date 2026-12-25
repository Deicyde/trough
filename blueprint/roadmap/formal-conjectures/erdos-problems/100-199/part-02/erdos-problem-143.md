---
declaration: theorem
origin: cited
lean: Erdos143.erdos_143.parts.i, Erdos143.erdos_143.parts.ii, Erdos143.erdos_143.parts.iii, Erdos143.erdos_143.variants.behrend_bound
statement: formalized
---

# Erdős Problem 143

> *References:*
> - [erdosproblems.com/143](https://www.erdosproblems.com/143)
> - [Be35] Behrend, F., *On sequences of numbers not divisible one by another*. J. London Math. Soc.
>   (1935), 42-44.
> - [KLL25] Koukoulopoulos, D., Lamzouri, Y. and Lichtman, J. D., *Erdős's integer dilation
>   approximation problem and GCD graphs*. [arXiv:2502.09539](https://arxiv.org/abs/2502.09539)
>   (2025).

*Quoted from [FormalConjectures/ErdosProblems/143.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/143.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/143](https://www.erdosproblems.com/143).

The file states 4 research or textbook statements: 2 open and 2 solved.

## `Erdos143.erdos_143.parts.i`

Solved: stated here without proof.

> Does this imply that
>
> $$
> \liminf \frac{|A \cap [1,x]|}{x} = 0?
> $$
>
> The answer is yes: Koukoulopoulos, Lamzouri and Lichtman proved that every such $A$ satisfies
> $\sum_{x \in A,\, x < n} \frac{1}{x} = o(\log n)$
> ([arXiv:2502.09539](https://arxiv.org/abs/2502.09539), Theorem 1), and this implies
> $\liminf \frac{|A \cap [1,x]|}{x} = 0$ by partial summation.

```lean
theorem erdos_143.parts.i : ∀ (A : Set ℝ), WellSeparatedSet A →
    liminf (fun x => (A ∩ (Set.Icc 1 x)).ncard / x) atTop = 0
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/143.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/143.lean#L59).

## `Erdos143.erdos_143.parts.ii`

Open: stated without proof.

> Or
>
> $$
> \sum_{x \in A} \frac{1}{x \log x} < \infty,
> $$

```lean
theorem erdos_143.parts.ii (A : Set ℝ) (h : WellSeparatedSet A) :
    Summable fun (x : A) ↦ 1 / (x * Real.log x)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/143.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/143.lean#L70).

## `Erdos143.erdos_143.parts.iii`

Solved: stated here without proof.

> Or
>
> $$
> \sum_{\substack{x < n \\ x \in A}} \frac{1}{x} = o(\log n)?
> $$
>
> This was proved by Koukoulopoulos, Lamzouri, and Lichtman [KLL25].

```lean
theorem erdos_143.parts.iii : ∀ (A : Set ℝ), WellSeparatedSet A →
    (fun n : ℕ ↦ ∑ᶠ x ∈ A ∩ Set.Iio (n : ℝ), 1 / x) =o[atTop] (fun n : ℕ ↦ Real.log n)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/143.lean, line 83](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/143.lean#L83).

## `Erdos143.erdos_143.variants.behrend_bound`

Open: stated without proof.

> Over the years Erdős asked for various different quantitative estimates, for example
>
> $$
> \liminf \frac{\lvert A\cap [1,x]\rvert}{x}=0
> $$
>
> or even (motivated by Behrend's bound [Be35])
>
> $$
> \sum_{\substack{x < n \\ x \in A}} \frac{1}{x} \ll \frac{\log x}{\sqrt{\log\log x}}.
> $$
>
> The variable $x$ on the right-hand side is read as $n$.

```lean
theorem erdos_143.variants.behrend_bound : ∀ (A : Set ℝ), WellSeparatedSet A →
    (fun n : ℕ ↦ ∑ᶠ x ∈ A ∩ Set.Iio (n : ℝ), 1 / x) =O[atTop]
      (fun n : ℕ ↦ Real.log n / Real.sqrt (Real.log (Real.log n)))
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/143.lean, line 100](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/143.lean#L100).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/143.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/ErdosProblems/143.lean)
- [erdosproblems.com/143](https://www.erdosproblems.com/143)
