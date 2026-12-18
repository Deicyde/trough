---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture447b.conjecture447b
statement: formalized
---

# Written on the Wall II - Conjecture 447b

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture447b.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture447b.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture447b.conjecture447b`

Solved: stated here without proof.

> WOWII [Conjecture 447b](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a connected graph $G$ on $n > 3$ vertices,
>
> $$\alpha_2(G) \le A(G) + \left\lfloor \tfrac{1}{2} \mathrm{res}(G) \right\rfloor,$$
>
> where $\alpha_2(G)$ is the $2$-independence number (the order of a largest set inducing maximum
> degree at most $1$), $A(G)$ is the annihilation number, and $\mathrm{res}(G)$ is the residue.
>
> The claim is false. Take a vertex with three pendant paths of length $2$ ($7$ vertices). Here
> $\alpha_2 = 6$, while $A = 4$ and the residue is $3$, so the right side is $5$.

```lean
theorem conjecture447b :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 3 < Fintype.card α →
      G.alphaTwo ≤ G.annihilationNumber + G.residue / 2
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture447b.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture447b.lean#L46).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture447b.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture447b.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
