---
declaration: theorem
origin: cited
lean: WrittenOnTheWallII.GraphConjecture214.conjecture214
statement: formalized
---

# Written on the Wall II - Conjecture 214

> *Reference:*
> [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
>
> The register (checked 11 December 2026) lists this conjecture as closed by a counterexample.

*Quoted from [FormalConjectures/WrittenOnTheWallII/GraphConjecture214.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture214.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved.

## `WrittenOnTheWallII.GraphConjecture214.conjecture214`

Solved: stated here without proof.

> WOWII [Conjecture 214](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
> claims that a simple connected graph $G$ on $n > 1$ vertices has a Hamiltonian path if $3
> \gamma_2(\overline{G}) \le |M|$, where $\gamma_2(\overline{G})$ is the $2$-domination number of the
> complement, $M = \{v : \lambda(v) = \lambda_{\max}(G)\}$, $\lambda(v)$ is the independence number of
> the subgraph induced by the neighbours of $v$, and $\lambda_{\max}(G)$ is its largest value.
>
> The claim is false. Take a triangle and attach a path with three new vertices at each of its
> vertices ($12$ vertices). Every Hamiltonian path would have to contain all three attached paths,
> which is impossible. Here $\lambda_{\max} = 2$ is attained by $9$ vertices, and
> $\gamma_2(\overline{G}) = 3$.

```lean
theorem conjecture214 :
    ¬ ∀ (α : Type) [Fintype α] [DecidableEq α] (G : SimpleGraph α) [DecidableRel G.Adj],
      G.Connected → 1 < Fintype.card α →
      let M := Finset.univ.filter fun v => ∀ w, indepNeighborsCard G w ≤ indepNeighborsCard G v
      3 * Gᶜ.kDominationNumber 2 ≤ M.card →
        ∃ a b : α, ∃ p : G.Walk a b, p.IsHamiltonian
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/WrittenOnTheWallII/GraphConjecture214.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture214.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/WrittenOnTheWallII/GraphConjecture214.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/WrittenOnTheWallII/GraphConjecture214.lean)
- [E. DeLaVina, Written on the Wall II, Conjectures of Graffiti.pc](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html)
