---
declaration: theorem
origin: cited
lean: Erdos837.erdos_837
statement: formalized
---

# Erdős Problem 837

> *References:*
> - [erdosproblems.com/837](https://www.erdosproblems.com/837)
> - [JoLu14] Johnston, T. and Lu, L., *Strong Jumps and Lagrangians of Non-Uniform Hypergraphs*.
>   [arXiv:1403.1220](https://arxiv.org/abs/1403.1220) (2014).

*Quoted from [FormalConjectures/ErdosProblems/837.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/837.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/837](https://www.erdosproblems.com/837).

The file states 1 research or textbook statement: 1 open.

## `Erdos837.erdos_837`

Open: stated without proof.

> Let $k\geq 2$ and $A_k\subseteq [0,1]$ be the set of $\alpha$ such that there exists some
> $\beta(\alpha)>\alpha$ with the property that, if $G_1,G_2,\ldots$ is a sequence of $k$-uniform
> hypergraphs with
>
> $$\liminf \frac{e(G_n)}{\binom{\lvert G_n\rvert}{k}} >\alpha$$
>
> then there exist subgraphs $H_n\subseteq G_n$ such that $\lvert H_n\rvert \to \infty$ and
>
> $$\liminf \frac{e(H_n)}{\binom{\lvert H_n\rvert}{k}} >\beta,$$
>
> and further that this property does not necessarily hold if $>\alpha$ is replaced by $\geq \alpha$.
> What is $A_3$?
>
> Read literally, $\alpha = 1$ belongs to every $A_k$: no edge density exceeds $1$, so the property
> holds vacuously, and complete hypergraphs show that it fails once $>\alpha$ is replaced by
> $\geq \alpha$. So `erdos_837.answer` must contain $1$. Johnston and Lu [JoLu14] also count $1$ as
> a degenerate weak jump (their weak jumps for graphs are $0, \frac{1}{2}, \frac{2}{3}, \ldots$ and
> $1$), although the value $A_2 = \{1 - \frac{1}{k} : k \geq 1\}$ quoted on erdosproblems.com
> omits it.

```lean
theorem erdos_837 :
    {α : ℝ | α ∈ Set.Icc 0 1 ∧ ∃ β : ℝ, α < β ∧
    Hypergraph.HasDensityJump 3 α β true ∧ ¬ Hypergraph.HasDensityJump 3 α β false}
      = erdos_837.answer
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/837.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/837.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/837.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/837.lean)
- [erdosproblems.com/837](https://www.erdosproblems.com/837)
