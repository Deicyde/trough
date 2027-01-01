---
declaration: theorem
origin: cited
lean: Arxiv.«2010.14273».rall_half_conjecture, Arxiv.«2010.14273».half_conjecture_min_degree_two
statement: formalized
---

# 1/2-conjectures on the domination game and claw-free graphs

> *Reference:* [arXiv:2010.14273](https://arxiv.org/abs/2010.14273)
> **1/2-conjectures on the domination game and claw-free graphs**
> by *Csilla Bujtás, Vesna Iršič, Sandi Klavžar*

*Quoted from [FormalConjectures/Arxiv/2010.14273/DominationGame.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2010.14273/DominationGame.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Arxiv.«2010.14273».rall_half_conjecture`

Open: stated without proof.

> **Rall's 1/2-conjecture.** If $G$ is a traceable graph on $n$ vertices, then
> $\gamma_g(G) \le \lceil n / 2\rceil$.

```lean
theorem rall_half_conjecture (G : SimpleGraph V) [DecidableRel G.Adj] (hG : IsTraceable G) :
    gameDominationNumber G ≤ ⌈(Fintype.card V : ℚ) / 2⌉₊
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Arxiv/2010.14273/DominationGame.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2010.14273/DominationGame.lean#L69).

## `Arxiv.«2010.14273».half_conjecture_min_degree_two`

Open: stated without proof.

> **Second 1/2-conjecture** (Conjecture 1.2). If $G$ has minimum degree at least $2$, then
> $\gamma_g(G) \le \lceil n / 2\rceil$.

```lean
theorem half_conjecture_min_degree_two (G : SimpleGraph V) [DecidableRel G.Adj]
    (hG : ∀ v, 2 ≤ G.degree v) :
    gameDominationNumber G ≤ ⌈(Fintype.card V : ℚ) / 2⌉₊
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Arxiv/2010.14273/DominationGame.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2010.14273/DominationGame.lean#L76).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2010.14273/DominationGame.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2010.14273/DominationGame.lean)
- [arXiv:2010.14273](https://arxiv.org/abs/2010.14273)
