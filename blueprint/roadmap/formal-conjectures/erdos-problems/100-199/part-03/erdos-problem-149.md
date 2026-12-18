---
declaration: theorem
origin: cited
lean: Erdos149.erdos_149, Erdos149.erdos_149.variants.trivial, Erdos149.erdos_149.variants.hjk22, Erdos149.erdos_149.variants.max_degree_le_three, Erdos149.erdos_149.variants.sharp
statement: formalized
---

# Erdős Problem 149

> *References:*
> - [erdosproblems.com/149](https://www.erdosproblems.com/149)
> - [FGST89] Faudree, R. J., Gyárfás, A., Schelp, R. H. and Tuza, Zs., Induced matchings in
>   bipartite graphs. Discrete Math. (1989), 83-87.
> - [An92] Andersen, L. D., The strong chromatic index of a cubic graph is at most 10. Discrete
>   Math. (1992), 231-252.
> - [HHT93] Horák, P., He, Q. and Trotter, W. T., Induced matchings in cubic graphs. J. Graph
>   Theory (1993), 151-160.
> - [HJK22] Hurley, E., de Joannis de Verclos, R. and Kang, R. J., An improved procedure for
>   colouring graphs of bounded local density. Adv. Comb. (2022).

*Quoted from [FormalConjectures/ErdosProblems/149.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/149.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/149](https://www.erdosproblems.com/149).

The file states 5 research or textbook statements: 1 open, 2 solved and 2 textbook results. It also has 5 API statements, counted here but not shown.

## `Erdos149.erdos_149`

Open: stated without proof.

> Let $G$ be a finite graph with maximum degree $\Delta$. Is it true that
> $sq(G) \le \frac{5}{4}\Delta^2$?
>
> Here $sq(G)$ is the strong chromatic index: the least $k$ such that the edges of $G$ can be
> partitioned into $k$ sets of strongly independent edges. A question of Erdős and Nešetřil.

```lean
theorem erdos_149 :
    ∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      (G.strongChromaticIndex : ℝ) ≤ 5 / 4 * (G.maxDegree : ℝ) ^ 2
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/149.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/149.lean#L49).

## `Erdos149.erdos_149.variants.trivial`

Textbook result, proved here.

> The trivial greedy bound $sq(G) \le 2\Delta^2 - 2\Delta + 1$.

```lean
theorem erdos_149.variants.trivial (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V)
    [DecidableRel G.Adj] :
    G.strongChromaticIndex ≤ 2 * G.maxDegree ^ 2 - 2 * G.maxDegree + 1
```

Category `textbook`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/149.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/149.lean#L56).

## `Erdos149.erdos_149.variants.hjk22`

Solved: stated here without proof.

> Hurley, de Joannis de Verclos and Kang [HJK22] proved $sq(G) \le 1.772\Delta^2$ for all
> graphs with sufficiently large maximum degree $\Delta$.

```lean
theorem erdos_149.variants.hjk22 :
    ∃ D₀ : ℕ, ∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      D₀ ≤ G.maxDegree →
        (G.strongChromaticIndex : ℝ) ≤ 1.772 * (G.maxDegree : ℝ) ^ 2
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/149.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/149.lean#L64).

## `Erdos149.erdos_149.variants.max_degree_le_three`

Solved: stated here without proof.

> Andersen [An92] and Horák, He and Trotter [HHT93] proved $sq(G) \le 10$ when
> $\Delta \le 3$. This agrees with the conjectured bound $\frac{5\Delta^2 - 2\Delta + 1}{4}$ for
> odd $\Delta$.

```lean
theorem erdos_149.variants.max_degree_le_three (V : Type) [Fintype V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (hG : G.maxDegree ≤ 3) :
    G.strongChromaticIndex ≤ 10
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/149.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/149.lean#L74).

## `Erdos149.erdos_149.variants.sharp`

Textbook result, proved here.

> The constant $\frac{5}{4}$ in `erdos_149` cannot be lowered: the blow-up $C_5[t]$, in which
> every vertex of $C_5$ is replaced by $t$ independent vertices, has $\Delta = 2t$ and
> $sq(C_5[t]) = 5t^2 = \frac{5}{4}\Delta^2$.

```lean
theorem erdos_149.variants.sharp (t : ℕ) :
    ((c5Blowup t).strongChromaticIndex : ℝ) = 5 / 4 * ((c5Blowup t).maxDegree : ℝ) ^ 2
```

Category `textbook`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/149.lean, line 156](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/149.lean#L156).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/149.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/149.lean)
- [erdosproblems.com/149](https://www.erdosproblems.com/149)
