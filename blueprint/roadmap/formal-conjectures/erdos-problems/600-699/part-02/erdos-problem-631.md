---
declaration: theorem
origin: cited
lean: Erdos631.erdos_631.parts.i, Erdos631.erdos_631.parts.ii
statement: formalized
---

# Erdős Problem 631

> *References:*
> - [erdosproblems.com/631](https://www.erdosproblems.com/631)
> - [ERT80] Erdős, Paul and Rubin, Arthur L. and Taylor, Herbert, *Choosability in graphs*.
>   Proceedings of the West Coast Conference on Combinatorics, Graph Theory and Computing (1979),
>   Congress. Numer. XXVI (1980), 125-157. [PDF](https://www.renyi.hu/~p_erdos/1980-07.pdf)
> - [Th94] Thomassen, Carsten, *Every planar graph is $5$-choosable*. J. Combin. Theory Ser. B
>   (1994), 180-181.
> - [Vo93] Voigt, Margit, *List colourings of planar graphs*. Discrete Math. (1993), 215-219.
> - [Gu96] Gutner, Shai, *The complexity of planar graph choosability*. Discrete Math. (1996),
>   119-130.

*Quoted from [FormalConjectures/ErdosProblems/631.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/631.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/631](https://www.erdosproblems.com/631).

The file states 2 research or textbook statements: 2 solved.

## `Erdos631.erdos_631.parts.i`

Solved: stated here without proof.

> The list chromatic number $\chi_L(G)$ is defined to be the minimal $k$ such that for any
> assignment of a list of $k$ colours to each vertex of $G$ (perhaps different lists for different
> vertices) a colouring of each vertex by a colour on its list can be chosen such that adjacent
> vertices receive distinct colours. Does every planar graph $G$ have $\chi_L(G)\leq 5$?
>
> The answer is yes: Thomassen [Th94] proved that $\chi_L(G)\leq 5$ if $G$ is planar.

```lean
theorem erdos_631.parts.i :
    ∀ (n : ℕ) (G : SimpleGraph (Fin n)) (hG : HasPlanarDrawing G),
      G.listChromaticNumber ≤ 5
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/631.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/631.lean#L61).

## `Erdos631.erdos_631.parts.ii`

Solved: stated here without proof.

> Is this best possible?
>
> The answer is yes: Voigt [Vo93] constructed a planar graph with $\chi_L(G)=5$. A simpler
> construction was given by Gutner [Gu96].

```lean
theorem erdos_631.parts.ii :
    ∃ (n : ℕ) (G : SimpleGraph (Fin n)), HasPlanarDrawing G ∧ G.listChromaticNumber = 5
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/631.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/631.lean#L73).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/631.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/631.lean)
- [erdosproblems.com/631](https://www.erdosproblems.com/631)
