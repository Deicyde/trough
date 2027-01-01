---
declaration: theorem
origin: cited
lean: CayleyGraphHamiltonicity.cayley_graph_hamiltonicity
statement: formalized
---

# Hamiltonicity of Cayley graphs

> The undirected Cayley graph $\mathrm{Cay}(G, S)$ of a group $G$ with respect to a set $S$ has
> vertex set $G$, with distinct vertices $x$ and $y$ adjacent when $x^{-1} y \in S$ or
> $y^{-1} x \in S$. It is connected exactly when $S$ generates $G$. Rapaport-Strasser studied
> Hamiltonian cycles in Cayley graphs in 1959, and it is widely conjectured that every finite
> connected Cayley graph on at least three vertices is Hamiltonian. This is a special case of the
> Hamiltonian-cycle version of Lovász's conjecture, that every finite connected vertex-transitive
> graph other than the five known exceptions has a Hamiltonian cycle, since every Cayley graph is
> vertex-transitive. The conjecture is known for many classes of
> groups, including abelian groups, $p$-groups and groups of several special orders, but it is
> open in general, in particular for non-solvable groups.
>
> *References:*
> * [Open Problem Garden] *Hamiltonicity of Cayley graphs*.
>   [openproblemgarden.org](https://www.openproblemgarden.org/op/hamiltonicity_of_cayley_graphs)
> * [RS59] Rapaport-Strasser, E. (1959). "Cayley color groups and Hamilton lines." *Scripta
>   Math.* 24, pp. 51--58.
> * [CG96] Curran, S. J. and Gallian, J. A. (1996). "Hamiltonian cycles and paths in Cayley
>   graphs and digraphs — a survey." *Discrete Math.* 156, pp. 1--18.
> * [Lovász's conjecture](https://en.wikipedia.org/wiki/Lov%C3%A1sz_conjecture)

*Quoted from [FormalConjectures/Paper/CayleyGraphHamiltonicity.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/CayleyGraphHamiltonicity.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements, counted here but not shown.

## `CayleyGraphHamiltonicity.cayley_graph_hamiltonicity`

Open: stated without proof.

> **Hamiltonicity of Cayley graphs** (Rapaport-Strasser [RS59]).
>
> Every finite connected undirected Cayley graph on at least three vertices is Hamiltonian.

```lean
theorem cayley_graph_hamiltonicity :
    ∀ (G : Type) [Group G] [Fintype G] [DecidableEq G] (S : Set G),
      3 ≤ Fintype.card G → (mulCayley S).Connected →
      (mulCayley S).IsHamiltonian
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/CayleyGraphHamiltonicity.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/CayleyGraphHamiltonicity.lean#L57).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/CayleyGraphHamiltonicity.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/CayleyGraphHamiltonicity.lean)
- [openproblemgarden.org](https://www.openproblemgarden.org/op/hamiltonicity_of_cayley_graphs)
