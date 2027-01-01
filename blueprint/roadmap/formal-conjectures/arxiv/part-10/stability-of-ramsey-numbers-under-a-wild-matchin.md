---
declaration: theorem
origin: cited
lean: Arxiv.«2612.40025».wild_stability
statement: formalized
---

# Stability of Ramsey numbers under a wild matching

> Nicholas Crawford, Aleyah Dawkins, Emily Heath, Owen Henderschedt and Coy Schwieder,
> *Wild-matching Ramsey numbers*.
>
> *References:*
> - [arXiv:2612.40025v1, Conjecture 2.2](https://arxiv.org/pdf/2612.40025v1#page=4)

*Quoted from [FormalConjectures/Arxiv/2612.40025/WildMatching.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.40025/WildMatching.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Arxiv.«2612.40025».wild_stability`

Open: stated without proof.

> Conjecture 2.2. Let $G$ be a connected graph with at least one edge. If $G$ is not
> isomorphic to $P_2$, $P_3$ or $P_4$, the logarithms of its wild and ordinary Ramsey numbers
> are asymptotically equivalent as the number of colours tends to infinity.

```lean
theorem wild_stability {n : ℕ} (G : SimpleGraph (Fin n)) (hc : G.Connected)
    (he : G.edgeSet.Nonempty) (h₂ : ¬ Nonempty (G ≃g pathGraph 2))
    (h₃ : ¬ Nonempty (G ≃g pathGraph 3)) (h₄ : ¬ Nonempty (G ≃g pathGraph 4)) :
    Tendsto (fun k : ℕ ↦ Real.log (wildRamsey G k) / Real.log (multicolourRamsey G k))
      atTop (𝓝 1)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2612.40025/WildMatching.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.40025/WildMatching.lean#L56).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2612.40025/WildMatching.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.40025/WildMatching.lean)
- [arXiv:2612.40025v1, Conjecture 2.2](https://arxiv.org/pdf/2612.40025v1#page=4)
