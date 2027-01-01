---
declaration: theorem
origin: cited
lean: AcyclicEdgeColoringConjecture.acyclic_edge_coloring_conjecture, AcyclicEdgeColoringConjecture.acyclic_edge_coloring_conjecture.variants.maxDegree_le_three
statement: formalized
---

# The acyclic edge coloring conjecture

> *References:*
> * [Fi78] J. Fiamčík, *The acyclic chromatic class of a graph* (in Russian),
>   Math. Slovaca 28 (1978), 139–145.
> * [Bu79] M. I. Burnstein, *Every 4-valent graph has an acyclic 5-coloring* (in Russian),
>   Soobšč. Akad. Nauk Gruzin. SSR 93 (1979), 21–24.
> * [ASZ01] N. Alon, B. Sudakov, A. Zaks, *Acyclic edge colorings of graphs*,
>   J. Graph Theory 37 (2001), 157–167. [doi:10.1002/jgt.1010](https://doi.org/10.1002/jgt.1010)
> * Tao's optimization constant 55a:
>   <https://teorth.github.io/optimizationproblems/constants/55a.html>,
>   the asymptotic version $a'(G) \le C\Delta + o(\Delta)$, with known bounds.

*Quoted from [FormalConjectures/Paper/AcyclicEdgeColoringConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/AcyclicEdgeColoringConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved.

## `AcyclicEdgeColoringConjecture.acyclic_edge_coloring_conjecture`

Open: stated without proof.

> **The acyclic edge coloring conjecture (Fiamčík 1978 and Alon, Sudakov and Zaks 2001).**
>
> Every finite simple graph $G$ with maximum degree $\Delta$ has an acyclic edge coloring with at most
> $\Delta + 2$ colors, i.e. a proper edge coloring with no 2-colored cycle.
>
> *Reference:* [ASZ01, Conjecture 1].

```lean
theorem acyclic_edge_coloring_conjecture :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      AcyclicEdgeColoringConjectureFor G
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/AcyclicEdgeColoringConjecture.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/AcyclicEdgeColoringConjecture.lean#L58).

## `AcyclicEdgeColoringConjecture.acyclic_edge_coloring_conjecture.variants.maxDegree_le_three`

Solved: stated here without proof.

> **The acyclic edge coloring conjecture holds for graphs with maximum degree at most 3.**
>
> For maximum degree at most 2, the conjecture is trivial. For maximum degree 3, it follows from
> [Bu79] applied to the line graph, as noted in [ASZ01].
>
> *Reference:* [ASZ01, p. 159].

```lean
theorem acyclic_edge_coloring_conjecture.variants.maxDegree_le_three :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      G.maxDegree ≤ 3 →
        AcyclicEdgeColoringConjectureFor G
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/AcyclicEdgeColoringConjecture.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/AcyclicEdgeColoringConjecture.lean#L72).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/AcyclicEdgeColoringConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/AcyclicEdgeColoringConjecture.lean)
- [doi:10.1002/jgt.1010](https://doi.org/10.1002/jgt.1010)
