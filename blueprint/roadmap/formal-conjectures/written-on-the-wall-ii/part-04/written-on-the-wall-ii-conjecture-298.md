---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture298.conjecture298
statement: formalized
---

# Written on the Wall II - Conjecture 298

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 9 December 2026) lists this conjecture as open. It holds when the minimum
> degree is at least 3, and for trees it is the theorem of Desormeaux, Haynes and Henning that
> $\gamma_t \le A + 1$. Jakovac proved $\gamma_t \le A + 1$ for minimum degree 2 (arXiv:2609.10795),
> which settles the hBcfree graphs of minimum degree 2.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture298.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture298.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `WrittenOnTheWallII.GraphConjecture298.conjecture298`

Open: stated without proof.

> WOWII [Conjecture 298](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html):
>
> For a simple connected graph $G$ on $n > 2$ vertices,
>
> $$\gamma_t(G) \le A(G) + \chi_{C_4}(G),$$
>
> where $\gamma_t(G)$ is the total domination number, $A(G)$ is the annihilation number, and
> $\chi_{C_4}(G)$ is $1$ if $G$ contains no $4$-cycle (induced or not) and $0$ otherwise.

```lean
theorem conjecture298 (G : SimpleGraph α) [DecidableRel G.Adj] (h : G.Connected)
    (hn : 2 < Fintype.card α) :
    G.totalDominationNumber ≤ G.annihilationNumber +
      if ∃ a b c d : α, a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d ∧
        G.Adj a b ∧ G.Adj b c ∧ G.Adj c d ∧ G.Adj d a then 0 else 1
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture298.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture298.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture298.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/WrittenOnTheWallII/GraphConjecture298.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
