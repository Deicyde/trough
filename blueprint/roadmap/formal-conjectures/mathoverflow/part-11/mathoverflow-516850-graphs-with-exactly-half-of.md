---
declaration: theorem
origin: cited
lean: Mathoverflow516850.mathoverflow_516850
statement: formalized
---

# Mathoverflow 516850: Graphs with exactly half of their spanning subgraphs connected

> A spanning subgraph of a simple graph $G$ is a graph on the same vertex set whose edges are
> a subset of the edges of $G$. The source asks whether there are infinitely many integers $n$
> for which some simple graph on $n$ vertices has exactly half of its spanning subgraphs
> connected.
>
> *References:*
> - [mathoverflow/516850](https://mathoverflow.net/questions/516850).
> - Asked by [*Philip Weiss*](https://mathoverflow.net/users/477593/philip-weiss).

*Quoted from [FormalConjectures/Mathoverflow/516850.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516850.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow516850.mathoverflow_516850`

Open: stated without proof.

> Are there infinitely many $n$ for which some simple graph on $n$ vertices has exactly half
> of its spanning subgraphs connected?

```lean
theorem mathoverflow_516850 :
    {n : ℕ | ∃ G : SimpleGraph (Fin n),
      2 * Nat.card {H : SimpleGraph (Fin n) // H ≤ G ∧ H.Connected} =
        Nat.card {H : SimpleGraph (Fin n) // H ≤ G}}.Infinite
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Mathoverflow/516850.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516850.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/516850.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/516850.lean)
- [mathoverflow/516850](https://mathoverflow.net/questions/516850)
