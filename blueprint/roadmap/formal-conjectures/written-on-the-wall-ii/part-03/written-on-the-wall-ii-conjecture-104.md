---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture104.conjecture104
statement: formalized
---

# Written on the Wall II - Conjecture 104

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture104.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture104.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture104.conjecture104`

Solved: stated here without proof.

> WOWII [Conjecture 104](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that for a simple connected graph $G$,
>
> $$\alpha(G) \le \mathrm{rad}(G) + \lambda_{\max}(G) + |N_{\overline{G}}(S) \setminus S| - 1,$$
>
> where $\alpha(G)$ is the independence number, $\mathrm{rad}(G)$ is the radius, $\lambda_{\max}(G)$
> is the largest $\lambda(v)$, where $\lambda(v)$ is the independence number of the subgraph induced
> by the neighbours of $v$, $S$ is the set of vertices of minimum degree in the complement
> $\overline{G}$, and $N_{\overline{G}}(S)$ is the set of vertices adjacent in $\overline{G}$ to a
> vertex of $S$. The statement assumes two vertices, since $K_1$ gives $1 \le -1$.
>
> The claim is false. Take the vertices $0, \dots, 17$ and the edges $0\text{-}1$, $0\text{-}2$,
> $0\text{-}3$, $1\text{-}4$, $1\text{-}5$, $2\text{-}6$, $2\text{-}7$, $3\text{-}8$, $3\text{-}9$,
> $4\text{-}10$, $4\text{-}15$, $5\text{-}10$, $5\text{-}15$, $6\text{-}11$, $6\text{-}12$,
> $7\text{-}11$, $7\text{-}12$, $8\text{-}13$, $8\text{-}14$, $9\text{-}13$, $9\text{-}14$,
> $10\text{-}16$, $11\text{-}16$, $12\text{-}17$, $13\text{-}17$, $14\text{-}16$ and $15\text{-}17$.
> This graph is cubic, so $S$ is the whole vertex set and $N_{\overline{G}}(S) \setminus S$ is empty.
> Here $\alpha = 9$, $\mathrm{rad} = 4$ and $\lambda_{\max} = 3$, so the right side is $6$.

```lean
theorem conjecture104 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] [Nontrivial α]
      (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected →
      let S := Finset.univ.filter fun v => Gᶜ.degree v = Gᶜ.minDegree
      let NS := Finset.univ.filter fun v => ∃ u ∈ S, Gᶜ.Adj u v
      (G.indepNum : ℤ) ≤
        G.radius.toNat + Finset.univ.sup (fun v => indepNeighborsCard G v) + (NS \ S).card - 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture104.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture104.lean#L55).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture104.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture104.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
