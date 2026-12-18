---
declaration: theorem
origin: cited
lean: Arxiv.«2606.06831».d_chromatic_index_le
statement: formalized
---

# Proper edge colorings with rainbow diamonds

> A *diamond* is the graph $K_4$ minus an edge. A *D-coloring* of a graph $G$ is a proper edge
> coloring such that every diamond subgraph of $G$ is rainbow, meaning that its five edges get
> distinct colors. The *D-chromatic index* $\chi'_D(G)$ is the least number of colors in a D-coloring
> of $G$. This is a weakening of the B-coloring of Gyárfás and Sárközy.
>
> In analogy with the Erdős–Nešetřil conjecture on the strong chromatic index, the paper conjectures
> that $\chi'_D(G) \le \Delta^2 / 2 + \Delta / 2$ for every graph of maximum degree $\Delta$. The
> bound would be sharp, since $K_{\Delta+1}$ needs $\binom{\Delta + 1}{2}$ colors. The paper verifies
> the conjecture for $\Delta \le 5$ and proves the general upper bound $9 \Delta^2 / 16 + \Delta / 2$.
>
> *Reference:* [arxiv/2606.06831](https://arxiv.org/abs/2606.06831)
> **Proper edge coloring with rainbow diamonds**

*Quoted from [FormalConjectures/Arxiv/2606.06831/DiamondEdgeColoring.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2606.06831/DiamondEdgeColoring.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2606.06831».d_chromatic_index_le`

Open: stated without proof.

> **Conjecture 1.4** of the paper: every finite graph of maximum degree $\Delta$ has D-chromatic index
> at most $\Delta^2 / 2 + \Delta / 2 = \binom{\Delta + 1}{2}$.

```lean
theorem d_chromatic_index_le [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] :
    dChromaticIndex G ≤ (G.maxDegree + 1).choose 2
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2606.06831/DiamondEdgeColoring.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2606.06831/DiamondEdgeColoring.lean#L70).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2606.06831/DiamondEdgeColoring.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2606.06831/DiamondEdgeColoring.lean)
- [arxiv/2606.06831](https://arxiv.org/abs/2606.06831)
