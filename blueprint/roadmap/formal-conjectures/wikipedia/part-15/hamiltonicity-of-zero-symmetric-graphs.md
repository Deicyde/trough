---
declaration: theorem
origin: cited
lean: ZeroSymmetricGraph.zero_symmetric_hamiltonian
statement: formalized
---

# Hamiltonicity of zero-symmetric graphs

> *Reference:* [Wikipedia](https://en.wikipedia.org/wiki/Zero-symmetric_graph)

*Quoted from [FormalConjectures/Wikipedia/ZeroSymmetricGraph.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ZeroSymmetricGraph.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `ZeroSymmetricGraph.zero_symmetric_hamiltonian`

Open: stated without proof.

> Does every finite zero-symmetric graph have a Hamiltonian cycle?

```lean
theorem zero_symmetric_hamiltonian :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
      IsZeroSymmetric G → G.IsHamiltonian
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/ZeroSymmetricGraph.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ZeroSymmetricGraph.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/ZeroSymmetricGraph.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/ZeroSymmetricGraph.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Zero-symmetric_graph)
