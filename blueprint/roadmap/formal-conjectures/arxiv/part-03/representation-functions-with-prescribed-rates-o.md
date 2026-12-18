---
declaration: theorem
origin: cited
lean: Arxiv.«2405.01530».limsup_repCount_ge_one
statement: formalized
---

# Representation functions with prescribed rates of growth

> Fix $h \ge 2$ and positive integers $b_1, \dots, b_h$ with $\gcd(b_1, \dots, b_h) = 1$. For
> $A \subseteq \mathbb{Z}_{\ge 0}$ let $r_{A,h}(n)$ be the number of solutions
> $(k_1, \dots, k_h) \in A^h$ of $b_1 k_1 + \dots + b_h k_h = n$. A probabilistic heuristic (a random
> set with expected representation count $(1 - \varepsilon) \log n$ has $r(n) = 0$ infinitely often
> almost surely) suggests that if $r_{A,h}(n) > 0$ for all large $n$, then
> $\limsup_{n \to \infty} r_{A,h}(n) / \log n \ge 1$. This would strengthen the Erdős–Turán
> conjecture that $r_{A,h}$ is unbounded for every additive basis $A$ of order $h$.
>
> *Reference:*
> [Representation functions with prescribed rates of growth](https://arxiv.org/abs/2405.01530)
>
> **Representation functions with prescribed rates of growth**
> by *Christian Táfula*

*Quoted from [FormalConjectures/Arxiv/2405.01530/RepresentationFunctionLimsup.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2405.01530/RepresentationFunctionLimsup.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2405.01530».limsup_repCount_ge_one`

Open: stated without proof.

> **Conjecture 1.6**: if `repCount b A n > 0` for all large `n`, then
> `limsup repCount b A n / log n ≥ 1`. Stated without `limsup`: for every `c < 1`, the inequality
> `c * log n < repCount b A n` holds for infinitely many `n`.

```lean
theorem limsup_repCount_ge_one (h : ℕ) (hh : 2 ≤ h) (b : Fin h → ℕ) (hb : ∀ i, 0 < b i)
    (hgcd : Finset.univ.gcd b = 1) (A : Set ℕ) (hA : ∀ᶠ n in atTop, 0 < repCount b A n)
    (c : ℝ) (hc : c < 1) :
    ∃ᶠ n : ℕ in atTop, c * Real.log n < (repCount b A n : ℝ)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2405.01530/RepresentationFunctionLimsup.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2405.01530/RepresentationFunctionLimsup.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2405.01530/RepresentationFunctionLimsup.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2405.01530/RepresentationFunctionLimsup.lean)
- [Representation functions with prescribed rates of growth](https://arxiv.org/abs/2405.01530)
