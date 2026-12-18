---
declaration: theorem
origin: cited
lean: OeisA391791.optimal_opening
statement: formalized
---

# Optimal payout in the two-basket coin game

> Start with two empty baskets and one coin of each value $1,\ldots,n$. Each turn selects
> a basket independently and uniformly. The player then chooses a remaining coin to put
> in that basket. After the last turn the player keeps the richer basket. For $n\ge 1$,
> the optimal expected payout is $a(n)/2^{n-1}$.
>
> *References:*
> - [A391791](https://oeis.org/A391791)

*Quoted from [FormalConjectures/OEIS/391791.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/391791.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 11 test statements and 1 API statement, counted here but not shown.

## `OeisA391791.optimal_opening`

Open: stated without proof.

> "Conjecture: For n>9 the optimal strategy is to put coin floor((n+3)/2) in the first basket."
> — Ruediger Jehn, [A391791](https://oeis.org/A391791).

```lean
theorem optimal_opening (n : ℕ) (hn : 9 < n) :
    openingScore n ((n + 3) / 2) = a n
```

Category `research open`; AMS [60 Probability theory and stochastic processes](../../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md), [91 Game theory, economics, social and behavioral sciences](../../../by-subject/part-03/91-game-theory-economics-social-and-behavioral-scie/README.md). Declared in [FormalConjectures/OEIS/391791.lean, line 112](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/391791.lean#L112).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/391791.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/391791.lean)
- [A391791](https://oeis.org/A391791)
