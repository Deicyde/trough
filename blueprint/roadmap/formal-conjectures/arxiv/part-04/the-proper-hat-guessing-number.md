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
> *Reference:* [arxiv/2603.04909](https://arxiv.org/abs/2603.04909)
> **Hat guessing with proper colorings**
> by *Sam Adriaensen, Peter Bentley, Anurag Bishnoi, Wouter Cames van Batenburg, Michael Kreiger,
> Lars van der Kuil, Saptarshi Mandal, Anurag Ramachandran and James Tuite*

*Quoted from [FormalConjectures/Arxiv/2603.04909/ProperHatGuessing.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.04909/ProperHatGuessing.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2603.04909».properHatGuessingNumber_completeGraphMinusEdge`

Open: stated without proof.

> **Problem 7.4.** What is the proper hat guessing number of $K_n - e$, the complete graph minus
> an edge? The paper shows that it is either $2n - 3$ or $2n - 2$.

```lean
theorem properHatGuessingNumber_completeGraphMinusEdge {n : ℕ} (hn : 3 ≤ n) :
    properHatGuessingNumber (completeGraphMinusEdge n) =
      properHatGuessingNumber_completeGraphMinusEdge.answer n
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [91 Game theory, economics, social and behavioral sciences](../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/Arxiv/2603.04909/ProperHatGuessing.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.04909/ProperHatGuessing.lean#L69).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2603.04909/ProperHatGuessing.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2603.04909/ProperHatGuessing.lean)
- [arxiv/2603.04909](https://arxiv.org/abs/2603.04909)
