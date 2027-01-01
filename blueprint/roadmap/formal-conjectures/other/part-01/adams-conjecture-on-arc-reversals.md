---
declaration: theorem
origin: cited
lean: AdamConjecture.adam_conjecture.variants.tournament
statement: formalized
---

# Ádám's conjecture on arc reversals

> *References:*
> * [Open Problem Garden](http://www.openproblemgarden.org/op/adams_conjecture)
> * [Ad64] Ádám, A. (1964). "Problem 2." In *Theory of Graphs and its Applications*
>   (M. Fiedler, ed.), Proc. Symp. Smolenice 1963, Publishing House of the Czechoslovak Academy
>   of Sciences, Prague.
> * [Th87] Thomassen, C. (1987). "Counterexamples to Ádám's conjecture on arc reversals in
>   directed graphs." *J. Combin. Theory Ser. B* 42, pp. 128--130.
> * [BR79] Beineke, L. W. and Reid, K. B. (1979). "Tournaments." In *Selected Topics in Graph
>   Theory*, Academic Press, pp. 169--204.
> * [BG09] Bang-Jensen, J. and Gutin, G. (2009). *Digraphs: Theory, Algorithms and Applications*,
>   2nd edition, Springer.
> * [Th23] Thomassen, C. (2023). "Ádám's conjecture." *J. Combin. Theory Ser. B* 161,
>   pp. 15--20. [doi:10.1016/j.jctb.2023.01.005](https://doi.org/10.1016/j.jctb.2023.01.005)
>
> Ádám [Ad64] conjectured that every directed graph with a directed cycle has an arc whose
> reversal decreases the number of directed cycles. Thomassen's first counterexamples [Th87]
> used parallel arcs. He later constructed infinitely many strongly $2$-connected oriented graphs
> in which reversing any arc preserves or increases the number of directed cycles
> [Th23, Theorem 1]. The restriction to tournaments [BR79], [BG09] remains open.

*Quoted from [FormalConjectures/Other/AdamConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/AdamConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements and 2 API statements, counted here but not shown.

## `AdamConjecture.adam_conjecture.variants.tournament`

Open: stated without proof.

> **Ádám's conjecture for tournaments.**
>
> Every tournament with at least one directed cycle, that is, every tournament that is not
> transitive, has an arc whose reversal decreases the number of directed cycles.
>
> *References:* [BR79], [BG09], [Th23].

```lean
theorem adam_conjecture.variants.tournament :
    ∀ {V : Type} [Fintype V] (G : Digraph V),
      G.IsTournament → 0 < numDirectedCycles G →
        ∃ u v, G.Adj u v ∧ numDirectedCycles (reverseArc G u v) < numDirectedCycles G
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/AdamConjecture.lean, line 139](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/AdamConjecture.lean#L139).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/AdamConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/AdamConjecture.lean)
- [Open Problem Garden](http://www.openproblemgarden.org/op/adams_conjecture)
