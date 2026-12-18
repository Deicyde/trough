---
declaration: theorem
origin: cited
lean: TightHamiltonDecomposition.bailey_stevens_conjecture
statement: formalized
---

# Tight Hamiltonian decompositions of complete uniform hypergraphs

> A (tight) Hamiltonian cycle in the complete $k$-uniform hypergraph $K_n^{(k)}$ is a cyclic
> ordering $v_0, \dots, v_{n-1}$ of its vertices. Its edges are the $n$ sets
> $\{v_i, v_{i+1}, \dots, v_{i+k-1}\}$ of $k$ consecutive vertices, with indices mod $n$. A
> Hamiltonian decomposition of $K_n^{(k)}$ is a partition of all $k$-subsets of the vertices into
> the edge sets of Hamiltonian cycles [BS10].
>
> Such a decomposition can exist only if $n$ divides $\binom{n}{k}$. Bailey and Stevens conjectured
> that this condition is also sufficient when $n \ge 5$ and $2 \le k \le n - 2$ [BS10], [MR09]. For
> $k = 2$ this is Walecki's theorem that $K_n$ has a Hamiltonian decomposition for every odd $n$.
> For $k = 3$, decompositions are known for all admissible $n \le 32$ [MR09].
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Hamiltonian_decomposition)
> - [BS10] Bailey, R. F. and Stevens, B., *Hamiltonian decompositions of complete k-uniform
>   hypergraphs*. Discrete Math. 310 (2010), 3088-3095.
> - [MR09] Meszka, M. and Rosa, A., *Decomposing complete 3-uniform hypergraphs into Hamiltonian
>   cycles*. Australas. J. Combin. 45 (2009), 291-302.

*Quoted from [FormalConjectures/Wikipedia/TightHamiltonDecomposition.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/TightHamiltonDecomposition.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `TightHamiltonDecomposition.bailey_stevens_conjecture`

Open: stated without proof.

> **Bailey–Stevens conjecture.** Let $n \ge 5$ and $2 \le k \le n - 2$. Then $K_n^{(k)}$ has a
> Hamiltonian decomposition into tight cycles if and only if $n$ divides $\binom{n}{k}$
> [BS10], [MR09].

```lean
theorem bailey_stevens_conjecture (n k : ℕ) (hn : 5 ≤ n) (hk : 2 ≤ k) (hkn : k ≤ n - 2) :
    (∃ (m : ℕ) (c : Fin m → Fin n → Fin n), IsTightHamiltonDecomposition k c) ↔
      n ∣ n.choose k
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/TightHamiltonDecomposition.lean, line 71](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/TightHamiltonDecomposition.lean#L71).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/TightHamiltonDecomposition.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/TightHamiltonDecomposition.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Hamiltonian_decomposition)
