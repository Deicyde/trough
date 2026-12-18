---
declaration: theorem
origin: cited
lean: Arxiv.«2612.09732».knrs_conjecture
statement: formalized
---

# The Kohayakawa–Nagle–Rödl–Schacht conjecture

> A graph $G$ is $(\varepsilon, p)$-locally dense if $|E(G[U])| \ge (p / 2) |U|^2$ for every vertex
> set $U$ with $|U| \ge \varepsilon |V(G)|$. The Kohayakawa–Nagle–Rödl–Schacht (KNRS) conjecture says
> that for every graph $H$ and all $p, \eta \in (0, 1)$ there is $\varepsilon \in (0, 1]$ such that
> the homomorphism density of $H$ in every $(\varepsilon, p)$-locally dense graph is at least
> $(1 - \eta) p^{e(H)}$. A graph $H$ is *KNRS* if this holds for $H$.
>
> Cliques are KNRS by induction on the order, and Reiher proved that odd cycles are KNRS. Li proves
> that every graph whose blocks are cliques or cycles is KNRS.
>
> *Reference:* [arxiv/2612.09732](https://arxiv.org/abs/2612.09732)
> **Some advances on the Kohayakawa-Nagle-Rödl-Schacht conjecture**
> by *Ruonan Li*

*Quoted from [FormalConjectures/Arxiv/2612.09732/KNRSConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.09732/KNRSConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2612.09732».knrs_conjecture`

Open: stated without proof.

> The KNRS conjecture: every finite graph is KNRS.

```lean
theorem knrs_conjecture {V : Type} [Fintype V] (H : SimpleGraph V) : IsKNRS H
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2612.09732/KNRSConjecture.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.09732/KNRSConjecture.lean#L63).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2612.09732/KNRSConjecture.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.09732/KNRSConjecture.lean)
- [arxiv/2612.09732](https://arxiv.org/abs/2612.09732)
