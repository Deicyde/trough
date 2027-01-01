---
declaration: theorem
origin: cited
lean: Arxiv.«2208.08809».local_irregularity_two_multigraphs
statement: formalized
---

# On decomposing multigraphs into locally irregular submultigraphs

> *Reference:* [arXiv:2208.08809](https://arxiv.org/abs/2208.08809)
> **On decomposing multigraphs into locally irregular submultigraphs**
> by *Igor Grzelec, Mariusz Woźniak*

*Quoted from [FormalConjectures/Arxiv/2208.08809/LocalIrregularity2Multigraphs.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2208.08809/LocalIrregularity2Multigraphs.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2208.08809».local_irregularity_two_multigraphs`

Open: stated without proof.

> **Local Irregularity Conjecture for 2-multigraphs** (Grzelec and Woźniak). For every connected
> graph $G$ that is not $K_2$, the multigraph obtained by doubling each edge of $G$ admits a locally
> irregular colouring with two colours, that is, $\mathrm{lir}({}^2G) \le 2$.
>
> A connected graph is $K_2$ exactly when it has $2$ vertices, so the exception is stated that way.

```lean
theorem local_irregularity_two_multigraphs (G : SimpleGraph V) (hG : G.Connected)
    (hK2 : Fintype.card V ≠ 2) :
    ∃ c : Sym2 V → Fin 2 → Fin 2, IsLocallyIrregularColouring G c
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2208.08809/LocalIrregularity2Multigraphs.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2208.08809/LocalIrregularity2Multigraphs.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2208.08809/LocalIrregularity2Multigraphs.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2208.08809/LocalIrregularity2Multigraphs.lean)
- [arXiv:2208.08809](https://arxiv.org/abs/2208.08809)
