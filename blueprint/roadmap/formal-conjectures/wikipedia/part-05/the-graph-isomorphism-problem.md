---
declaration: theorem
origin: cited
lean: GraphIsomorphism.isPolyTime_graphIsomorphic
statement: formalized
---

# The graph isomorphism problem

> The graph isomorphism problem asks whether two given finite simple graphs are isomorphic.
> It is not known whether this problem can be solved in polynomial time.
> It is in NP, but it is not known to be NP-complete.
> Babai (2016) gave a quasi-polynomial time algorithm.
>
> *References:*
> - [Wikipedia: Graph isomorphism problem](https://en.wikipedia.org/wiki/Graph_isomorphism_problem)
> - [Wikipedia: List of unsolved problems in computer science](https://en.wikipedia.org/wiki/List_of_unsolved_problems_in_computer_science)
> - László Babai, *Graph isomorphism in quasipolynomial time*, STOC 2016.
>   [arXiv:1512.03547](https://arxiv.org/abs/1512.03547)

*Quoted from [FormalConjectures/Wikipedia/GraphIsomorphism.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/GraphIsomorphism.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `GraphIsomorphism.isPolyTime_graphIsomorphic`

Open: stated without proof.

> **The graph isomorphism problem**: Can it be decided in polynomial time whether two finite
> simple graphs are isomorphic?
>
> The input is encoded by `BitstringEncoding`: the number of vertices $n$ in binary, then each
> graph as its finite set of vertices together with its finite set of edges.
>
> *Reference:* [Wikipedia](https://en.wikipedia.org/wiki/Graph_isomorphism_problem)

```lean
theorem isPolyTime_graphIsomorphic : IsPolyTime graphIsomorphic
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [68 Computer science](../../by-subject/part-02/68-computer-science/README.md). Declared in [FormalConjectures/Wikipedia/GraphIsomorphism.lean, line 56](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/GraphIsomorphism.lean#L56).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/GraphIsomorphism.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Wikipedia/GraphIsomorphism.lean)
- [Wikipedia: Graph isomorphism problem](https://en.wikipedia.org/wiki/Graph_isomorphism_problem)
