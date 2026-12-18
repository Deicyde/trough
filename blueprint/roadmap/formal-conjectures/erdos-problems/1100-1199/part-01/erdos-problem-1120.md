---
declaration: theorem
origin: cited
lean: Erdos1120.erdos_1120, Erdos1120.erdos_1120.variants.tendsto_top, Erdos1120.erdos_1120.variants.exists_path
statement: formalized
---

# Erdős Problem 1120

> *References:*
> - [erdosproblems.com/1120](https://www.erdosproblems.com/1120)
> - [Ha74] Hayman, W. K., *Research problems in function theory: new problems*. Proceedings of
>   the Symposium on Complex Analysis (Canterbury, 1973), London Math. Soc. Lecture Note Ser. 12
>   (1974), 155--180.

*Quoted from [FormalConjectures/ErdosProblems/1120.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1120.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1120](https://www.erdosproblems.com/1120).

The file states 3 research or textbook statements: 2 open and 1 solved.

## `Erdos1120.erdos_1120`

Open: stated without proof.

> Let $f \in \mathbb{C}[z]$ be monic of degree $n$, with all roots satisfying $\lvert z\rvert \le 1$.
> Let $E = \{z : \lvert f(z)\rvert \le 1\}$. What is the shortest length of a path in $E$ joining
> $z = 0$ to $\lvert z\rvert = 1$?
>
> This is Problem 4.22 of [Ha74], where it is attributed to Erdős. We formalize the worst case over
> all such $f$ of degree $n$, which is the quantity of interest on the problem page.

```lean
theorem erdos_1120 (n : ℕ) : W n = erdos_1120.answer n
```

Category `research open`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/1120.lean, line 62](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1120.lean#L62).

## `Erdos1120.erdos_1120.variants.tendsto_top`

Open: stated without proof.

> Erdős wrote that the worst-case length "presumably tends to infinity with $n$".

```lean
theorem erdos_1120.variants.tendsto_top : Tendsto W atTop (𝓝 ⊤)
```

Category `research open`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/1120.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1120.lean#L67).

## `Erdos1120.erdos_1120.variants.exists_path`

Solved: stated here without proof.

> Clunie and Netanyahu (personal communication, reported in [Ha74]): $E$ always contains a path
> joining $0$ to the unit circle.

```lean
theorem erdos_1120.variants.exists_path (f : ℂ[X]) (hf : f.Monic)
    (hroots : f.rootSet ℂ ⊆ Metric.closedBall 0 1) :
    ∃ w : ℂ, ‖w‖ = 1 ∧ ∃ γ : Path (0 : ℂ) w, Set.range γ ⊆ {z | ‖f.eval z‖ ≤ 1}
```

Category `research solved`; AMS [30 Functions of a complex variable](../../../by-subject/part-01/30-functions-of-a-complex-variable/README.md). Declared in [FormalConjectures/ErdosProblems/1120.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1120.lean#L73).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1120.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1120.lean)
- [erdosproblems.com/1120](https://www.erdosproblems.com/1120)
