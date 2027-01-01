---
declaration: theorem
origin: cited
lean: HoangMcDiarmidConjecture.hoang_mcdiarmid_conjecture
statement: formalized
---

# The Hoàng–McDiarmid conjecture on 2-divisions

> A *2-division* of a graph is a partition of its vertices into two classes such that no maximum
> clique is contained in one class. Hoàng and McDiarmid [HM02] conjectured that every graph with an
> edge and no induced odd cycle of length at least $5$ has a 2-division. They proved it for
> claw-free graphs. It is also known for perfect graphs, for banner-free graphs [Ho18] and for
> dart-free graphs [DSX22]. This is Problem 49 in Bondy and Murty's *Graph Theory* [BM08].
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/2_colouring_a_graph_without_a_monochromatic_maximum_clique)
> * [HM02] Hoàng, C. T. and McDiarmid, C. (2002). "On the divisibility of graphs."
>   *Discrete Math.* 242, pp. 145--156.
> * [BM08] Bondy, J. A. and Murty, U. S. R. (2008). *Graph Theory*. Springer.
> * [Ho18] Hoàng, C. T. (2018). "On the structure of (banner, odd hole)-free graphs."
>   *J. Graph Theory* 89, pp. 395--412. [arXiv:1510.02324](https://arxiv.org/abs/1510.02324)
> * [DSX22] Dong, W., Song, J. and Xu, B. (2022). "2-divisibility of some odd hole free graphs."
>   *Acta Math. Appl. Sin. Engl. Ser.* 38, pp. 710--718.
>   [doi:10.1007/s10255-022-1110-8](https://doi.org/10.1007/s10255-022-1110-8)

*Quoted from [FormalConjectures/Other/HoangMcDiarmidConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/HoangMcDiarmidConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 3 test statements, counted here but not shown.

## `HoangMcDiarmidConjecture.hoang_mcdiarmid_conjecture`

Open: stated without proof.

> **The Hoàng–McDiarmid conjecture** [HM02]. If $G$ is a finite graph with at least one edge and no
> induced odd cycle of length at least $5$, then the vertices of $G$ have a $2$-colouring in which
> no maximum clique is monochromatic.
>
> The graph must have an edge: in an edgeless graph every vertex is a maximum clique.

```lean
theorem hoang_mcdiarmid_conjecture (V : Type) [Fintype V] (G : SimpleGraph V) (hE : G ≠ ⊥)
    (hG : OddHoleFree G) : HasTwoDivision G
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/HoangMcDiarmidConjecture.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/HoangMcDiarmidConjecture.lean#L66).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/HoangMcDiarmidConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/HoangMcDiarmidConjecture.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/2_colouring_a_graph_without_a_monochromatic_maximum_clique)
