---
declaration: theorem
origin: cited
lean: Erdos524.erdos_524, Erdos524.erdos_524.variants.upper_envelope, Erdos524.erdos_524.variants.log_lower_envelope
statement: formalized
---

# Erdős Problem 524

> *References:*
> - [erdosproblems.com/524](https://www.erdosproblems.com/524)
> - [Er61] Erdős, P., _Some unsolved problems_. Magyar Tud. Akad. Mat. Kutató Int. Közl. (1961),
>   221–254, p. 253.
> - [SaZy54] Salem, R. and Zygmund, A., _Some properties of trigonometric series whose terms have
>   random signs_. Acta Math. (1954), 245–301.
> - [LS26] Letwin, B. and Sawhney, M., _On the maxima of Littlewood polynomials on [-1,1]_.
>   [arXiv:2604.19294](https://arxiv.org/abs/2604.19294).
>
> For $t \in (0, 1)$ let $t = \sum_{k \ge 1} \epsilon_k(t) 2^{-k}$ with $\epsilon_k(t) \in \{0, 1\}$,
> and let
>
> $$M_n(t) = \max_{x \in [-1, 1]} \left| \sum_{1 \le k \le n} (-1)^{\epsilon_k(t)} x^k \right|.$$
>
> What is the correct order of magnitude of $M_n(t)$ for almost all $t$?
>
> Under Lebesgue measure the signs $(-1)^{\epsilon_k(t)}$ are independent Rademacher signs.
> Salem and Zygmund [SaZy54] showed that $\limsup_n M_n(t) / \sqrt{2 n \log\log n} = 1$ for almost
> all $t$. Letwin and Sawhney [LS26] showed that
> $\liminf_n \log(M_n(t)/\sqrt n) / (\log\log n)^{1/3} = -(3\pi^2/4)^{1/3}$ for almost all $t$.
> The linked formal proof also shows that, at the scale
> $\psi(n) = \sqrt n \exp(-(3\pi^2/4)^{1/3} (\log\log n)^{1/3})$,
> $\liminf_n M_n(t) / \psi(n)$ equals a deterministic constant $K \in (0, \infty)$ almost
> everywhere.
>
> The binary expansion is the terminating one at dyadic rationals, a null set.

*Quoted from [FormalConjectures/ErdosProblems/524.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/524.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/524](https://www.erdosproblems.com/524).

The file states 3 research or textbook statements: 3 solved.

## `Erdos524.erdos_524`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000027&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000027&version=1).

> For $t \in (0, 1)$ let $t = \sum_{k \ge 1} \epsilon_k(t) 2^{-k}$ with $\epsilon_k(t) \in \{0, 1\}$.
> What is the correct order of magnitude, for almost all $t$, of
> $M_n(t) = \max_{x \in [-1, 1]} |\sum_{1 \le k \le n} (-1)^{\epsilon_k(t)} x^k|$?
>
> Both envelopes are determined up to a constant: there is a deterministic $K > 0$ such that for
> almost all $t$, $\limsup_n M_n(t) / \sqrt{2 n \log\log n} = 1$ [SaZy54] and
> $\liminf_n M_n(t) / (\sqrt n \exp(-(3\pi^2/4)^{1/3} (\log\log n)^{1/3})) = K$.

```lean
theorem erdos_524 :
    ∃ K : ℝ, 0 < K ∧ ∀ᵐ t ∂volume.restrict (Ioo 0 1),
      limsup (fun n => polyMax (coefficients (binaryCode t)) n / lilScale n) atTop = 1 ∧
      liminf (fun n => polyMax (coefficients (binaryCode t)) n / lowerScale n) atTop = K
```

Category `research solved`; AMS [26 Real functions](../../../by-subject/part-01/26-real-functions/README.md), [60 Probability theory and stochastic processes](../../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/ErdosProblems/524.lean, line 92](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/524.lean#L92).

## `Erdos524.erdos_524.variants.upper_envelope`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000027&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000027&version=1).

> The upper envelope [SaZy54]: for almost all $t$,
> $\limsup_n M_n(t) / \sqrt{2 n \log\log n} = 1$.

```lean
theorem erdos_524.variants.upper_envelope :
    ∀ᵐ t ∂volume.restrict (Ioo 0 1),
      limsup (fun n => polyMax (coefficients (binaryCode t)) n / lilScale n) atTop = 1
```

Category `research solved`; AMS [26 Real functions](../../../by-subject/part-01/26-real-functions/README.md), [60 Probability theory and stochastic processes](../../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/ErdosProblems/524.lean, line 104](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/524.lean#L104).

## `Erdos524.erdos_524.variants.log_lower_envelope`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000027&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000027&version=1).

> The sharp logarithmic lower envelope [LS26]: for almost all $t$,
> $\liminf_n \log(M_n(t)/\sqrt n) / (\log\log n)^{1/3} = -(3\pi^2/4)^{1/3}$.

```lean
theorem erdos_524.variants.log_lower_envelope :
    ∀ᵐ t ∂volume.restrict (Ioo 0 1),
      liminf (fun n => Real.log (polyMax (coefficients (binaryCode t)) n / Real.sqrt n) /
        Real.log (Real.log n) ^ ((1 : ℝ) / 3)) atTop =
          -((3 * Real.pi ^ 2 / 4) ^ ((1 : ℝ) / 3))
```

Category `research solved`; AMS [26 Real functions](../../../by-subject/part-01/26-real-functions/README.md), [60 Probability theory and stochastic processes](../../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/ErdosProblems/524.lean, line 115](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/524.lean#L115).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/524.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/524.lean)
- [erdosproblems.com/524](https://www.erdosproblems.com/524)
