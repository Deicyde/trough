---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture210.conjecture210
statement: formalized
---

# Written on the Wall II - Conjecture 210

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture210.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture210.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture210.conjecture210`

Solved: stated here without proof.

> WOWII [Conjecture 210](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that a simple connected graph $G$ on $n > 1$ vertices has a Hamiltonian path if
>
> $$\tfrac{2}{3} \, \text{lower median}(\overline{G}) \le \lambda_{\min}(\overline{G}),$$
>
> where the lower median is the entry $d_{\lceil n/2 \rceil}$ of the degree sequence
> $d_1 \le \dots \le d_n$ of the complement $\overline{G}$, and $\lambda_{\min}(\overline{G})$ is the
> smallest independence number of the subgraph of $\overline{G}$ induced by the neighbours of a
> vertex. The statement writes the condition as a bound for every vertex.
>
> The claim is false. Take $K_6$ and a new vertex $c$ adjacent to four of its vertices, and attach to
> $c$ a leaf and a path with two new vertices ($10$ vertices). Three branches meet at $c$, so there is
> no Hamiltonian path. The lower median degree of the complement is $3$ and
> $\lambda_{\min}(\overline{G}) = 2$.

```lean
theorem conjecture210 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 1 < Fintype.card α →
      (∀ v, (2 / 3 : ℝ) * (degreeSequence Gᶜ).getD ((Fintype.card α - 1) / 2) 0 ≤
          indepNeighborsCard Gᶜ v) →
        ∃ a b : α, ∃ p : G.Walk a b, p.IsHamiltonian
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture210.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture210.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture210.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture210.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
