---
declaration: theorem
origin: cited
lean: SzymanskiConjecture.szymanski_conjecture
statement: formalized
---

# Szymanski's conjecture

> Szymanski's conjecture says that every permutation $\sigma$ of the vertices of the
> $n$-dimensional hypercube $Q_n$ can be routed with edge-disjoint paths in the doubly directed
> hypercube. That is, each vertex $v$ gets a path from $v$ to $\sigma(v)$, and no two paths for
> different vertices use the same edge in the same direction.
>
> Computer search verified the conjecture for $n \le 4$ [BFH01]. For $n \ge 1$, the vertices can be
> split into two sets of equal size, each of which can be routed [GT97]. For $n \ge 5$, some
> permutation cannot be routed with edge-disjoint shortest paths [Lu90].
>
> *References:*
> - [Wikipedia](https://en.wikipedia.org/wiki/Szymanski%27s_conjecture)
> - [Sz89] Szymanski, T. H., *On the permutation capability of a circuit-switched hypercube*.
>   Proc. Internat. Conf. on Parallel Processing, Vol. 1 (1989), 103-110.
> - [Lu90] Lubiw, A., *Counterexample to a conjecture of Szymanski on hypercube routing*.
>   Inform. Process. Lett. 35 (1990), 57-61.
> - [GT97] Gu, Q.-P. and Tamaki, H., *Routing a permutation in the hypercube by two sets of edge
>   disjoint paths*. J. Parallel Distrib. Comput. 44 (1997), 147-152.
> - [BFH01] Baudon, O., Fertin, G. and Havel, I., *Routing permutations and 2-1 routing requests in
>   the hypercube*. Discrete Appl. Math. 113 (2001), 43-58.

*Quoted from [FormalConjectures/Wikipedia/SzymanskiConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/SzymanskiConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `SzymanskiConjecture.szymanski_conjecture`

Open: stated without proof.

> **Szymanski's conjecture** [Sz89]. Every permutation of the vertices of the hypercube $Q_n$ can be
> routed with paths that are edge-disjoint in the doubly directed hypercube.

```lean
theorem szymanski_conjecture :
    ∀ n (σ : Equiv.Perm (Fin n → Bool)), RoutesOn n σ Set.univ
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/SzymanskiConjecture.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/SzymanskiConjecture.lean#L67).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/SzymanskiConjecture.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/SzymanskiConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Szymanski%27s_conjecture)
