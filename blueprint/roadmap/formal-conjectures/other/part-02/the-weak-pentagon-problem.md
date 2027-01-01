---
declaration: theorem
origin: cited
lean: WeakPentagonProblem.weak_pentagon_problem, WeakPentagonProblem.weak_pentagon_problem.variants.clebsch
statement: formalized
---

# The weak pentagon problem

> Šámal conjectured that the edges of every triangle-free cubic graph can be coloured with five
> colours so that the complement of each colour class is bipartite. Equivalently, every such graph
> has a homomorphism to the Clebsch graph. This is a weaker version of Nešetřil's pentagon problem:
> a homomorphism to $C_5$ gives such a colouring. DeVos and Šámal [DS11] proved the conclusion for
> graphs of maximum degree at most $3$ and girth at least $17$.
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/weak_pentagon_problem)
> * [DS11] DeVos, M., Šámal, R. (2011). "High-girth cubic graphs are homomorphic to the Clebsch
>   graph." *J. Graph Theory* 66, pp. 241--259.
>   [arXiv:math/0602580](https://arxiv.org/abs/math/0602580)

*Quoted from [FormalConjectures/Other/WeakPentagonProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/WeakPentagonProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 3 test statements and 1 API statement, counted here but not shown.

## `WeakPentagonProblem.weak_pentagon_problem`

Open: stated without proof.

> **The weak pentagon problem.** The edges of every triangle-free cubic graph can be coloured with
> five colours so that the complement of every colour class is a bipartite graph.

```lean
theorem weak_pentagon_problem (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hG : G.IsRegularOfDegree 3) (hT : G.CliqueFree 3) : HasCutComplementColoring G
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/WeakPentagonProblem.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/WeakPentagonProblem.lean#L54).

## `WeakPentagonProblem.weak_pentagon_problem.variants.clebsch`

Open: stated without proof.

> The equivalent form of the conjecture: every triangle-free cubic graph has a homomorphism to
> the Clebsch graph.

```lean
theorem weak_pentagon_problem.variants.clebsch (V : Type) [Fintype V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (hG : G.IsRegularOfDegree 3) (hT : G.CliqueFree 3) :
    Nonempty (G →g clebschGraph)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/WeakPentagonProblem.lean, line 134](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/WeakPentagonProblem.lean#L134).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/WeakPentagonProblem.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/WeakPentagonProblem.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/weak_pentagon_problem)
