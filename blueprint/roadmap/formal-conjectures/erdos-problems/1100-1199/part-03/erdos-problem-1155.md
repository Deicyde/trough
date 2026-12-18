---
declaration: theorem
origin: cited
lean: Erdos1155.erdos_1155.parts.i, Erdos1155.erdos_1155.parts.ii, Erdos1155.erdos_1155.variants.bfl15
statement: formalized
---

# Erdős Problem 1155

> *Reference:* [erdosproblems.com/1155](https://www.erdosproblems.com/1155)
>
> Construct a random graph on $n$ vertices in the following way: begin with the complete graph
> $K_n$. At each stage, choose uniformly a random triangle in the graph and delete all the edges
> of this triangle. Repeat until the graph is triangle-free. If $f(n)$ is the number of edges
> remaining, is it true that $\mathbb{E}[f(n)] \asymp n^{3/2}$ and that $f(n) \ll n^{3/2}$
> almost surely?
>
> A problem of Bollobás and Erdős [Bo98, p.231][Va99, 3.61].
>
> Bohman, Frieze, and Lubetzky [BFL15] proved that $f(n) = n^{3/2 + o(1)}$ a.s.
>
> [Bo98] Bollobás, B., *To prove and conjecture: Paul Erdős and his mathematics*.
> Amer. Math. Monthly (1998), 209–237.
>
> [Va99] Various, *Some of Paul’s favorite problems*. Conference booklet (1999), Problem 3.61.
>
> [Gr97] Grable, D. A., _On random greedy triangle packing_, Electronic Journal of
> Combinatorics 4 (1997), Research Paper 11.
>
> [BFL15] Bohman, T., Frieze, A., and Lubetzky, E., _Random triangle removal_,
> Advances in Mathematics 280 (2015), 379--438.

*Quoted from [FormalConjectures/ErdosProblems/1155.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1155.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1155](https://www.erdosproblems.com/1155).

The file states 3 research or textbook statements: 2 open and 1 solved. It also has 5 API statements, counted here but not shown.

## `Erdos1155.erdos_1155.parts.i`

Open: stated without proof.

> Erdős Problem #1155, Part 1 [Bo98, p.231]:
>
> $\mathbb{E}[f(n)] \asymp n^{3/2}$, i.e., there exist constants $c_1, c_2 > 0$ such that for all
> sufficiently large $n$, $c_1 \cdot n^{3/2} \leq \mathbb{E}[f(n)] \leq c_2 \cdot n^{3/2}$.

```lean
theorem erdos_1155.parts.i :
    ∃ c₁ c₂ : ℝ, 0 < c₁ ∧ 0 < c₂ ∧
      ∃ N₀ : ℕ, ∀ n : ℕ, n ≥ N₀ →
        c₁ * (n : ℝ) ^ ((3 : ℝ) / 2) ≤ triangleRemovalExpectedEdges n ∧
        triangleRemovalExpectedEdges n ≤ c₂ * (n : ℝ) ^ ((3 : ℝ) / 2)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/ErdosProblems/1155.lean, line 143](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1155.lean#L143).

## `Erdos1155.erdos_1155.parts.ii`

Open: stated without proof.

> Erdős Problem #1155, Part 2 [Bo98, p.231]:
>
> $f(n) \ll n^{3/2}$ almost surely, i.e., there exists $C > 0$ such that with
> probability tending to $1$, $f(n) \leq C \cdot n^{3/2}$.

```lean
theorem erdos_1155.parts.ii :
    ∃ C : ℝ, 0 < C ∧
      Tendsto (fun n : ℕ =>
        triangleRemovalEdgeProb n (fun k => (k : ℝ) ≤ C * (n : ℝ) ^ ((3 : ℝ) / 2)))
        atTop (nhds 1)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/ErdosProblems/1155.lean, line 157](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1155.lean#L157).

## `Erdos1155.erdos_1155.variants.bfl15`

Solved: stated here without proof.

> Erdős Problem #1155, Variant (Bohman–Frieze–Lubetzky [BFL15]):
>
> $f(n) = n^{3/2 + o(1)}$ almost surely, i.e., for every $\varepsilon > 0$, the probability that
> $n^{3/2 - \varepsilon} \leq f(n) \leq n^{3/2 + \varepsilon}$ tends to $1$ as $n \to \infty$.
> This gives the exponent $3/2$ but does not establish the constant-factor upper bound in Part 2.

```lean
theorem erdos_1155.variants.bfl15 :
    ∀ ε : ℝ, 0 < ε →
      Tendsto (fun n : ℕ =>
        triangleRemovalEdgeProb n (fun k =>
          (n : ℝ) ^ ((3 : ℝ) / 2 - ε) ≤ (k : ℝ) ∧
          (k : ℝ) ≤ (n : ℝ) ^ ((3 : ℝ) / 2 + ε)))
        atTop (nhds 1)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/ErdosProblems/1155.lean, line 172](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1155.lean#L172).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1155.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1155.lean)
- [erdosproblems.com/1155](https://www.erdosproblems.com/1155)
