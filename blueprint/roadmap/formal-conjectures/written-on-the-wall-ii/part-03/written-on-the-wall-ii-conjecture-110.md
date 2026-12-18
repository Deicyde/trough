---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture110.conjecture110
statement: formalized
---

# Written on the Wall II - Conjecture 110

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture110.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture110.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture110.conjecture110`

Solved: stated here without proof.

> WOWII [Conjecture 110](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\alpha(G) \le \lfloor (\mathrm{residue}(G) + 1) \, \lambda_{\mathrm{avg}}(G) - 1 \rfloor,$$
>
> where $\alpha(G)$ is the independence number, $\mathrm{residue}(G)$ is the Havel--Hakimi residue,
> and $\lambda_{\mathrm{avg}}(G)$ is the average of $\lambda(v)$, where $\lambda(v)$ is the
> independence number of the subgraph induced by the neighbours of $v$. The statement assumes two
> vertices, since $K_1$ gives $1 \le -1$.
>
> The claim is false. Take the vertices $0, \dots, 9$ and the edges $0\text{-}4$, $0\text{-}6$,
> $0\text{-}9$, $1\text{-}4$, $1\text{-}7$, $1\text{-}8$, $2\text{-}5$, $2\text{-}6$, $2\text{-}8$,
> $3\text{-}5$, $3\text{-}7$, $3\text{-}9$, $4\text{-}6$, $4\text{-}7$, $4\text{-}8$, $4\text{-}9$,
> $5\text{-}6$, $5\text{-}7$, $5\text{-}8$, $5\text{-}9$, $6\text{-}8$, $6\text{-}9$, $7\text{-}8$ and
> $7\text{-}9$. Here $\alpha = 4$, $\mathrm{residue} = 2$ and $\lambda_{\mathrm{avg}} = 8/5$, so the
> right side is $\lfloor 19/5 \rfloor = 3$.

```lean
theorem conjecture110 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] [Nontrivial α]
      (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let lamAvg := (∑ v, (indepNeighborsCard G v : ℝ)) / Fintype.card α
      (G.indepNum : ℤ) ≤ ⌊((residue G : ℝ) + 1) * lamAvg - 1⌋
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture110.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture110.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture110.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture110.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
