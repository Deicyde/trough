---
declaration: theorem
origin: cited
lean: Erdos566.erdos_566
statement: formalized
---

# Erdős Problem 566

> *References*:
> - [erdosproblems.com/566](https://www.erdosproblems.com/566)
> - [EFRS93] Erdős, Faudree, Rousseau and Schelp, _Ramsey size linear graphs_.
>   Combin. Probab. Comput. (1993), 389-399.
> - [HHKK26] Howe, W., Huffman, G., Kohlmeyer, J., and Kruer, L.,
>   _A locally sparse graph with superlinear Ramsey growth_,
>   [hexagon:2611.00786v1](https://hexagonmath.org/2611.00786v1) (2026).

*Quoted from [FormalConjectures/ErdosProblems/566.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/566.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/566](https://www.erdosproblems.com/566).

The file states 1 research or textbook statement: 1 solved.

## `Erdos566.erdos_566`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000004&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000004&version=1).

> Let $G$ be such that any subgraph on $k$ vertices has at most $2k-3$ edges.
> Is it true that, if $H$ has $m$ edges and no isolated vertices, then $R(G,H) \ll m$?
>
> In other words: if $G$ is sparse (every induced subgraph on $k$ vertices has $≤ 2k-3$ edges),
> is $G$ Ramsey size linear?
>
> Disproved by Howe, Huffman, Kohlmeyer, and Kruer [HHKK26].

```lean
theorem erdos_566 :
    ¬ ∀ (p : ℕ) (G : SimpleGraph (Fin p)),
      (∀ S : Finset (Fin p), 2 ≤ S.card → (G.induce S).edgeSet.ncard ≤ 2 * S.card - 3) →
      G.IsRamseySizeLinear
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/566.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/566.lean#L50).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/566.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/566.lean)
- [erdosproblems.com/566](https://www.erdosproblems.com/566)
