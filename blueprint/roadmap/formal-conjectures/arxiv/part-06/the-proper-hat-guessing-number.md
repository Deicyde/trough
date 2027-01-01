---
declaration: theorem
origin: cited
lean: Arxiv.«2603.04909».properHatGuessingNumber_completeGraphMinusEdge
statement: formalized
---

# The proper hat guessing number

> In the hat guessing game on a graph $G$, an adversary gives every vertex a hat colour from $q$
> colours. Each vertex sees the colours of its neighbours and guesses its own colour. The players
> choose their strategy in advance and win if at least one vertex guesses correctly. In the proper
> version the adversary may only use proper colourings, so adjacent vertices get different colours.
> The proper hat guessing number $\mathrm{HG}_P(G)$ is the largest $q$ for which the players have a
> winning strategy.
>
> The paper shows $\mathrm{HG}_P(K_n) = 2n - 1$ for $n \ge 2$. For $K_n - e$, the complete graph minus
> an edge, it shows that $\mathrm{HG}_P$ is $2n - 3$ or $2n - 2$, and asks which.
>
> This problem is solved: $\mathrm{HG}_P(K_n - e) = 2n - 2$ for every $n \ge 3$. A complete Lean
> proof of the statement below is in
> [lean-proofs/hat-guessing](https://github.com/TomaszHoogendijk/lean-proofs/tree/8eeaf343c1e22f9caa0dbb8af83230982ceef493/hat-guessing).
>
> *Reference:* [arxiv/2603.04909](https://arxiv.org/abs/2603.04909)
> **Hat guessing with proper colorings**
> by *Sam Adriaensen, Peter Bentley, Anurag Bishnoi, Wouter Cames van Batenburg, Michael Kreiger,
> Lars van der Kuil, Saptarshi Mandal, Anurag Ramachandran and James Tuite*

*Quoted from [FormalConjectures/Arxiv/2603.04909/ProperHatGuessing.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2603.04909/ProperHatGuessing.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `Arxiv.«2603.04909».properHatGuessingNumber_completeGraphMinusEdge`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000319](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000319).

> **Problem 7.4.** What is the proper hat guessing number of $K_n - e$, the complete graph minus
> an edge? The paper shows that it is either $2n - 3$ or $2n - 2$.

```lean
theorem properHatGuessingNumber_completeGraphMinusEdge {n : ℕ} (hn : 3 ≤ n) :
    properHatGuessingNumber (completeGraphMinusEdge n) =
      properHatGuessingNumber_completeGraphMinusEdge.answer n
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Arxiv/2603.04909/ProperHatGuessing.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2603.04909/ProperHatGuessing.lean#L74).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2603.04909/ProperHatGuessing.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2603.04909/ProperHatGuessing.lean)
- [arxiv/2603.04909](https://arxiv.org/abs/2603.04909)
