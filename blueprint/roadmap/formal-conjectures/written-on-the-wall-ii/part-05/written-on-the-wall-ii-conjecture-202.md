---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture202.conjecture202
statement: formalized
---

# Written on the Wall II - Conjecture 202

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture202.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture202.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture202.conjecture202`

Solved: stated here without proof.

> WOWII [Conjecture 202](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that a simple connected graph $G$ on $n > 1$ vertices has a Hamiltonian path if
> $\lambda_{\max}(G) \le \kappa(G)$, where $\lambda(v)$ is the independence number of the subgraph
> induced by the neighbours of $v$, and $\lambda_{\max}(G)$ is its largest value, and $\kappa(G)$ is
> the vertex connectivity.
>
> The claim is false. Take two copies of the $8$-cycle $u_0 \dots u_7$ with the chords $u_1 u_7$ and
> $u_3 u_5$. Join the two copies of $u_0$ by a path of length $2$, and do the same for the two copies
> of $u_4$ ($18$ vertices). This graph has no Hamiltonian path. Here $\lambda_{\max} = 2 = \kappa$.

```lean
theorem conjecture202 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 1 < Fintype.card α →
      Finset.univ.sup (fun v => indepNeighborsCard G v) ≤ G.vertexConnectivity →
        ∃ a b : α, ∃ p : G.Walk a b, p.IsHamiltonian
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture202.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture202.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture202.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture202.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
