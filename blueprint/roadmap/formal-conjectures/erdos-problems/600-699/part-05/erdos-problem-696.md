---
declaration: theorem
origin: cited
lean: Erdos696.erdos_696, Erdos696.erdos_696.variants.normal_orders, Erdos696.erdos_696.variants.ratio_limit
statement: formalized
---

# Erdős Problem 696

> *References:*
> * [erdosproblems.com/696](https://www.erdosproblems.com/696)
> * [Turturean's original formalization](https://github.com/davidturturean/erdos-696/blob/4fa1bf2c6ff6f2e0c7024f814614c7455404fdd3/Erdos696/Main.lean#L35), assuming
>   the Siegel-Walfisz theorem, the Brun-Titchmarsh inequality, and Mertens' theorem as custom axioms.
> * [Banthia's completed proof and report](https://github.com/anotb/erdos-696-palomar/releases/tag/v0.1.0),
>   completing the analytic inputs and transporting the result to the definitions below.

*Quoted from [FormalConjectures/ErdosProblems/696.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/696.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/696](https://www.erdosproblems.com/696).

The file states 3 research or textbook statements: 3 solved. It also has 1 test statement, counted here but not shown.

## `Erdos696.erdos_696`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000053&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000053&version=1).

> Is it true that $H(n)/h(n)\to \infty$ for almost all $n$?
>
> Formalised as: for every threshold $M$, the set of $n$ with $h(n) > 0$ and $H(n)/h(n) > M$
> has natural density $1$. This is false: in fact, $H(n)/h(n) = 2 + o(1)$ for almost all $n$.

```lean
theorem erdos_696 :
    ¬ ∀ M : ℝ,
      {n : ℕ | (h n : ℝ) > 0 ∧ (H n : ℝ) / (h n : ℝ) > M}.HasDensity 1
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/696.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/696.lean#L81).

## `Erdos696.erdos_696.variants.normal_orders`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000053&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000053&version=1).

> Estimate $h(n)$ and $H(n)$.
>
> For almost all $n$, the prime and divisor chains have lengths asymptotic to
> $\frac{1}{2}\log_* n$ and $\log_* n$, respectively. Rahil Banthia completed David Turturean's
> formalization and transferred the estimates to the chain definitions above.

```lean
theorem erdos_696.variants.normal_orders :
    ∀ ε : ℝ, 0 < ε →
      {n : ℕ | |(h n : ℝ) - (logStar n : ℝ) / 2| ≤ ε * (logStar n : ℝ) ∧
        |(H n : ℝ) - (logStar n : ℝ)| ≤ ε * (logStar n : ℝ)}.HasDensity 1
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/696.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/696.lean#L105).

## `Erdos696.erdos_696.variants.ratio_limit`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000053&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000053&version=1).

> The ratio $H(n)/h(n)$ tends to $2$ in natural density, by the same formalization.

```lean
theorem erdos_696.variants.ratio_limit :
    ∀ ε : ℝ, 0 < ε →
      {n : ℕ | (h n : ℝ) > 0 ∧ |(H n : ℝ) / (h n : ℝ) - 2| < ε}.HasDensity 1
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/696.lean, line 114](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/696.lean#L114).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/696.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/696.lean)
- [erdosproblems.com/696](https://www.erdosproblems.com/696)
