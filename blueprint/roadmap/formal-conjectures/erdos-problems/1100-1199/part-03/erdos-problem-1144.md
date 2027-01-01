---
declaration: theorem
origin: cited
lean: Erdos1144.erdos_1144, Erdos1144.erdos_1144.variants.atherfold
statement: formalized
---

# Erdős Problem 1144

> *References:*
> - [erdosproblems.com/1144](https://www.erdosproblems.com/1144)
> - [520](https://www.erdosproblems.com/520)
> - [At25] Atherfold, C., *Almost sure bounds for weighted sums of Rademacher random multiplicative
>   functions*. [arXiv:2501.11076](https://arxiv.org/abs/2501.11076) (2025).
> - [GoXu26] Gou, H. and Xu, M. W., *Large fluctuations of extended Rademacher random multiplicative
>   functions*. [arXiv:2609.12940](https://arxiv.org/abs/2609.12940) (2026).

*Quoted from [FormalConjectures/ErdosProblems/1144.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1144.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1144](https://www.erdosproblems.com/1144).

The file states 2 research or textbook statements: 2 solved.

## `Erdos1144.erdos_1144`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000057](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000057).

> Let `f` be a random completely multiplicative function, where for each prime $p$ we independently
> choose `f $p$` in {−1,1} uniformly at random. Is it true that
>
> $$\limsup_{N \to \infty} \frac{\sum_{m \leq N} f(m)}{\sqrt{N}} = \infty$$
>
> with probability 1?
>
> Gou and Xu [GoXu26] proved this holds almost surely in Theorem 1.1 using independent uniform prime
> signs extended completely multiplicatively.

```lean
theorem erdos_1144 {Ω : Type*} [MeasureSpace Ω] {f : Ω → ℕ → ℝ}
    (hf : RandomMultiplicative f) :
    ∀ᵐ ω ∂volume,
      limsup (fun N : ℕ => ((∑ m ∈ Finset.Icc 1 N, f ω m) / Real.sqrt N : EReal)) atTop = ⊤
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [60 Probability theory and stochastic processes](../../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/ErdosProblems/1144.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1144.lean#L71).

## `Erdos1144.erdos_1144.variants.atherfold`

Solved: stated here without proof.

> Atherfold [At25] proved that, almost surely,
>
> $$\sum_{m \leq N} f(m) \ll N^{1/2} (\log N)^{1 + o(1)}.$$
>
> Formulated here as: for every $\varepsilon > 0$, almost surely
> $\sum_{m \leq N} f(m) = O(N^{1/2} (\log N)^{1 + \varepsilon})$ as $N \to \infty$.

```lean
theorem erdos_1144.variants.atherfold {Ω : Type*} [MeasureSpace Ω] {f : Ω → ℕ → ℝ}
    (hf : RandomMultiplicative f) (ε : ℝ) (hε : 0 < ε) :
    ∀ᵐ ω ∂volume,
      (fun N : ℕ => ∑ m ∈ Finset.Icc 1 N, f ω m) =O[atTop]
        (fun N : ℕ => (N : ℝ) ^ ((1 : ℝ) / 2) * (Real.log N) ^ (1 + ε))
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md), [60 Probability theory and stochastic processes](../../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/ErdosProblems/1144.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1144.lean#L84).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1144.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1144.lean)
- [erdosproblems.com/1144](https://www.erdosproblems.com/1144)
