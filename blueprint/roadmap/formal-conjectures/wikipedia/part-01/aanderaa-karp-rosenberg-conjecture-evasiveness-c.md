---
declaration: theorem
origin: cited
lean: AanderaaKarpRosenbergConjecture.aanderaa_karp_rosenberg_conjecture
statement: formalized
---

# Aanderaa–Karp–Rosenberg conjecture (Evasiveness conjecture)

> A graph property $P$ on $n$-vertex simple graphs is *monotone* if adding edges preserves $P$,
> *isomorphism-invariant* if it depends only on the isomorphism class of the graph, and *nontrivial*
> if it holds for at least one graph and fails for at least one graph.
>
> A deterministic edge-query decision tree decides $P$ by adaptively querying whether pairs of
> distinct vertices are adjacent. The property $P$ is *evasive* if every such decision tree has
> worst-case query depth at least $\binom{n}{2}$.
>
> Rosenberg [Ro73] conjectured that every nontrivial monotone graph property requires $\Omega(n^2)$
> queries; after Aanderaa disproved an earlier directed-graph formulation, Rivest and Vuillemin
> [RV75] proved the $\Omega(n^2)$ bound for undirected graphs. The stronger *evasiveness conjecture*
> (also known as the Aanderaa–Karp–Rosenberg conjecture), proposed independently by Karp and
> Rosenberg, asserts that every nontrivial monotone graph property on $n$ vertices is evasive.
> Kahn, Saks, and Sturtevant [KSS84] proved the conjecture whenever $n$ is a prime power (and for
> $n = 6$), but the general conjecture remains open.
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Aanderaa%E2%80%93Karp%E2%80%93Rosenberg_conjecture)
> - [Ro73] Rosenberg, A. L., *On the time required to recognize properties of graphs: a problem*.
>   SIGACT News 5 (4) (1973), 15–16.
> - [RV75] Rivest, R. L. and Vuillemin, J., *A generalization and proof of the Aanderaa–Rosenberg
>   conjecture*. Proc. 7th ACM Symposium on Theory of Computing (STOC 1975), 6–11.
> - [KSS84] Kahn, J., Saks, M., and Sturtevant, D., *A topological approach to evasiveness*.
>   Combinatorica 4 (1984), 297–306.

*Quoted from [FormalConjectures/Wikipedia/AanderaaKarpRosenbergConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/AanderaaKarpRosenbergConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 4 test statements, counted here but not shown.

## `AanderaaKarpRosenbergConjecture.aanderaa_karp_rosenberg_conjecture`

Open: stated without proof.

> **Aanderaa–Karp–Rosenberg conjecture (Evasiveness conjecture).**
>
> Every nontrivial, monotone, isomorphism-invariant property of simple graphs on $n$ vertices is
> evasive: any deterministic edge-query decision tree deciding it must make at least $\binom{n}{2}$
> queries in the worst case.

```lean
theorem aanderaa_karp_rosenberg_conjecture (n : ℕ) (P : SimpleGraph (Fin n) → Prop)
    (hprop : IsGraphProperty P) (hmono : IsMonotoneProperty P)
    (hnontriv : IsNontrivialProperty P) :
    IsEvasive P
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/AanderaaKarpRosenbergConjecture.lean, line 222](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/AanderaaKarpRosenbergConjecture.lean#L222).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/AanderaaKarpRosenbergConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/AanderaaKarpRosenbergConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Aanderaa%E2%80%93Karp%E2%80%93Rosenberg_conjecture)
