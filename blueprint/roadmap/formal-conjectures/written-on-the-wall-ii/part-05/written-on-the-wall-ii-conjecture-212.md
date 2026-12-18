---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture212.conjecture212
statement: formalized
---

# Written on the Wall II - Conjecture 212

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 13 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture212.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture212.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture212.conjecture212`

Solved: stated here without proof.

> WOWII [Conjecture 212](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that a simple connected graph $G$ on $n > 1$ vertices has a Hamiltonian path if
>
> $$2 \bigl(\mathrm{median}(\overline{G}) - 1\bigr) \le |N(A) \setminus A|,$$
>
> where $\mathrm{median}(\overline{G})$ is the median of the degree sequence of the complement
> $\overline{G}$ (the mean of the two middle entries when $n$ is even), $A$ is the set of vertices of
> minimum degree, and $N(A)$ is the set of vertices adjacent to a vertex of $A$.
>
> The claim is false. Take the vertices $0, \dots, 10$ and the edges $0\text{-}5$, $0\text{-}6$,
> $0\text{-}7$, $0\text{-}8$, $0\text{-}9$, $0\text{-}10$, $1\text{-}6$, $1\text{-}7$, $2\text{-}9$,
> $2\text{-}10$, $3\text{-}9$, $3\text{-}10$, $4\text{-}9$, $4\text{-}10$, $5\text{-}8$, $6\text{-}7$,
> $6\text{-}8$, $6\text{-}9$, $6\text{-}10$, $7\text{-}8$, $7\text{-}9$, $7\text{-}10$, $8\text{-}9$,
> $8\text{-}10$. Removing $9$ and $10$ leaves four components, three of them the single vertices $2$,
> $3$ and $4$, so there is no Hamiltonian path. The complement has median degree $4$, and
> $A = \{1, \dots, 5\}$ with $N(A) \setminus A = \{0, 6, 7, 8, 9, 10\}$, so the condition reads
> $6 \le 6$.

```lean
theorem conjecture212 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 1 < Fintype.card α →
      let d := degreeSequence Gᶜ
      let n := Fintype.card α
      let median : ℝ :=
        if Odd n then d.getD (n / 2) 0 else (d.getD (n / 2 - 1) 0 + d.getD (n / 2) 0) / 2
      let A := Finset.univ.filter fun v => G.degree v = G.minDegree
      let NA := Finset.univ.filter fun v => ∃ u ∈ A, G.Adj u v
      2 * (median - 1) ≤ (NA \ A).card →
        ∃ a b : α, ∃ p : G.Walk a b, p.IsHamiltonian
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture212.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture212.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture212.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture212.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
