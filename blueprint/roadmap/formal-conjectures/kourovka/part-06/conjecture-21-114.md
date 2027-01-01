---
declaration: theorem
origin: cited
lean: Kourovka.«21.114».kourovka_21_114
statement: formalized
---

# Conjecture 21.114

> by L. Sabatini
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 21.114.

*Quoted from [FormalConjectures/Kourovka/21_114.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/21_114.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«21.114».kourovka_21_114`

Open: stated without proof.

> A finite group $G$ is called weakly ab-maximal if $|H:[H,H]|\leqslant|G:[G,G]|$ for all
> $H\leqslant G$. Do weakly ab-maximal groups have bounded derived length? It is known that weakly
> ab-maximal groups are direct products of weakly ab-maximal $p$-groups (F. Lisi, L. Sabatini,
> J. Group Theory, 27 (2024), 1203–1217).
>
> Bounded derived length means that there is one $N$ such that the $N$-th derived subgroup of
> every finite weakly ab-maximal group is trivial.

```lean
theorem kourovka_21_114 :
    ∃ N : ℕ, ∀ (G : Type) (_ : Group G), Finite G → IsWeaklyAbMaximal G →
      Subgroup.derivedSeries G N = ⊥
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/21_114.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/21_114.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/21_114.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/21_114.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
