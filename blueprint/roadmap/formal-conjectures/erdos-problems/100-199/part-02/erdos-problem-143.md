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

*Quoted from [FormalConjectures/ErdosProblems/143.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/143.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/143](https://www.erdosproblems.com/143).

The file states 4 research or textbook statements: 1 open and 3 solved.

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

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/143.lean, line 59](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/143.lean#L59).

## `Erdos143.erdos_143.parts.ii`

Solved: stated here without proof.

> Or
>
> $$
> \sum_{x \in A} \frac{1}{x \log x} < \infty?
> $$
>
> The answer is no. Apicella constructed a countable set $A \subset [2, \infty)$ of rationals such
> that $|kx - y| \geq 1$ for all $x \neq y \in A$ and integers $k \geq 1$, and
> $\sum_{x \in A} \frac{1}{x \log x} = \infty$
> ([proof claim](https://www.erdosproblems.com/forum/thread/143/proof-claims),
> [Lean proof](https://github.com/mapice/erdos-143-candidate-disproof/tree/0f4b96940c97c7e0c36d17b584ec2bf1d842c02a)).

```lean
theorem erdos_143.parts.ii :
    ¬ ∀ (A : Set ℝ), WellSeparatedSet A → Summable fun (x : A) ↦ 1 / (x * Real.log x)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/143.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/143.lean#L76).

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

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/143.lean, line 89](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/143.lean#L89).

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

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/143.lean, line 106](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/143.lean#L106).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/143.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/143.lean)
- [erdosproblems.com/143](https://www.erdosproblems.com/143)
