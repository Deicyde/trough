---
declaration: theorem
origin: cited
lean: Erdos1039.erdos_1039, Erdos1039.erdos_1039.variants.roots_of_unity, Erdos1039.erdos_1039.variants.pommerenke, Erdos1039.erdos_1039.variants.klr
statement: formalized
---

# Erdős Problem 1039

> *References:*
> - [erdosproblems.com/1039](https://www.erdosproblems.com/1039)
> - [EHP58] P. Erdős, F. Herzog and G. Piranian, *Metric properties of polynomials*,
>   J. Analyse Math. 6 (1958), 125–148.
> - [Po61] Ch. Pommerenke, *On metric properties of complex polynomials*, Michigan Math. J. 8
>   (1961), 97–115.
> - [KLR25] M. Krishnapur, E. Lundberg and K. Ramachandran, *On the area of polynomial
>   lemniscates*, [arXiv:2503.18270](https://arxiv.org/abs/2503.18270) (2025).

*Quoted from [FormalConjectures/ErdosProblems/1039.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1039.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1039](https://www.erdosproblems.com/1039).

The file states 4 research or textbook statements: 1 open and 3 solved.

## `Erdos1039.erdos_1039`

Open: stated without proof.

> Let $f(z) = \prod_{i=1}^n (z - z_i) \in \mathbb{C}[z]$ with $\lvert z_i\rvert \le 1$ for all $i$.
> Let $\rho(f)$ be the radius of the largest disc contained in $\{z : \lvert f(z)\rvert < 1\}$.
> Is $\rho(f) \gg 1/n$?

```lean
theorem erdos_1039 : ∃ c : ℝ, 0 < c ∧ ∀ n : ℕ, 1 ≤ n →
    ∀ z : Fin n → ℂ, (∀ i, ‖z i‖ ≤ 1) → c / n ≤ ρ z
```

Category `research open`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/1039.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1039.lean#L48).

## `Erdos1039.erdos_1039.variants.roots_of_unity`

Solved: stated here without proof.

> Erdős, Herzog and Piranian [EHP58]: for $f(z) = z^n - 1$, $\rho(f) \le (\pi/2)/n$. Here the
> $z_i$ are the $n$-th roots of unity. So $1/n$ would be the right order.

```lean
theorem erdos_1039.variants.roots_of_unity (n : ℕ) (hn : 1 ≤ n) :
    ρ (fun i : Fin n => Complex.exp (2 * Real.pi * Complex.I * i / n)) ≤ Real.pi / 2 / n
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/1039.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1039.lean#L55).

## `Erdos1039.erdos_1039.variants.pommerenke`

Solved: stated here without proof.

> Pommerenke [Po61]: $\rho(f) \ge \frac{1}{2en^2}$.

```lean
theorem erdos_1039.variants.pommerenke (n : ℕ) (hn : 1 ≤ n) (z : Fin n → ℂ)
    (hz : ∀ i, ‖z i‖ ≤ 1) : 1 / (2 * Real.exp 1 * n ^ 2) ≤ ρ z
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/1039.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1039.lean#L61).

## `Erdos1039.erdos_1039.variants.klr`

Solved: stated here without proof.

> Krishnapur, Lundberg and Ramachandran [KLR25]: $\rho(f) \gg \frac{1}{n\sqrt{\log n}}$.

```lean
theorem erdos_1039.variants.klr : ∃ c : ℝ, 0 < c ∧ ∀ n : ℕ, 2 ≤ n →
    ∀ z : Fin n → ℂ, (∀ i, ‖z i‖ ≤ 1) → c / (n * Real.sqrt (Real.log n)) ≤ ρ z
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/1039.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1039.lean#L67).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1039.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1039.lean)
- [erdosproblems.com/1039](https://www.erdosproblems.com/1039)
