---
declaration: theorem
origin: cited
lean: Erdos510.erdos_510, Erdos510.erdos_510.variants.ruzsa, Erdos510.erdos_510.variants.bedert
statement: formalized
---

# Erdős Problem 510

> *References:*
> - [erdosproblems.com/510](https://www.erdosproblems.com/510)
> - [Ben Green's Open Problem 81](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#section.11)
> - [Ru04] Ruzsa, Imre Z., Negative values of cosine sums. Acta Arith. (2004), 179-186.
> - [Be25c] B. Bedert, Polynomial bounds for the Chowla Cosine Problem. arXiv:2509.05260 (2025).
> - [Zh26] *A prime-square counterexample to Chowla's cosine conjecture*, manuscript (2026) in
>   [shengtongz/chowla-cosine-counterexample](https://github.com/shengtongz/chowla-cosine-counterexample).

*Quoted from [FormalConjectures/ErdosProblems/510.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/510.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/510](https://www.erdosproblems.com/510).

The file states 3 research or textbook statements: 3 solved.

## `Erdos510.erdos_510`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000032&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000032&version=1).

> **Chowla's cosine problem**
>
> If $A\subset \mathbb{N}$ is a finite set of positive integers of size $N > 0$ then is there some
> absolute constant $c>0$ and $\theta$ such that
>
> $$\sum_{n\in A}\cos(n\theta) < -cN^{1/2}?$$
>
> The answer is no: [Zh26] shows that for every $\varepsilon > 0$ there are arbitrarily large
> sets $A$ of positive integers with $\sum_{n\in A}\cos(n\theta) > -\varepsilon |A|^{1/2}$ for
> every $\theta$.

```lean
theorem erdos_510 :
    ¬ ∃ (c : ℝ) (hc : 0 < c),
      ∀ᶠ N in atTop, ∀ (A : Finset ℕ), 0 ∉ A → #A = N →
      ∃ θ, ∑ n ∈ A, cos (n * θ) < -c * sqrt N
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/510.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/510.lean#L52).

## `Erdos510.erdos_510.variants.ruzsa`

Solved: stated here without proof.

> Ruzsa [Ru04] proved an upper bound of $-\exp(O(\sqrt{\log N})$.

```lean
theorem erdos_510.variants.ruzsa :
    ∃ (c : ℝ) (hc : 0 < c),
      ∀ᶠ N in atTop, ∀ (A : Finset ℕ), 0 ∉ A → #A = N →
      ∃ θ, ∑ n ∈ A, cos (n * θ) < - exp (c * sqrt (log N))
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/510.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/510.lean#L62).

## `Erdos510.erdos_510.variants.bedert`

Solved: stated here without proof.

> Bedert [Be25c] proved an upper bound of $-c N^{1/7}$.

```lean
theorem erdos_510.variants.bedert :
    ∃ (c : ℝ) (hc : 0 < c),
      ∀ᶠ N in atTop, ∀ (A : Finset ℕ), 0 ∉ A → #A = N →
      ∃ θ, ∑ n ∈ A, cos (n * θ) < - c * N ^ (1 / 7 : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/510.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/510.lean#L72).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/510.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/510.lean)
- [erdosproblems.com/510](https://www.erdosproblems.com/510)
