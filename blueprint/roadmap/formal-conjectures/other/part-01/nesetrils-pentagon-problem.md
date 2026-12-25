---
declaration: theorem
origin: cited
lean: PentagonProblem.pentagon_problem, PentagonProblem.pentagon_problem.variants.three_cycle, PentagonProblem.pentagon_problem.variants.petersen
statement: formalized
---

# Nešetřil's pentagon problem

> Nešetřil asked whether every cubic graph of sufficiently large girth has a homomorphism to the
> $5$-cycle $C_5$ [Ne99]. Brooks' theorem gives a positive answer for $C_3$. Hatami [Ha05] proved
> that there are cubic graphs of arbitrarily large girth with no homomorphism to $C_7$. These
> graphs also admit no homomorphism to $C_n$ for any odd $n \ge 7$, since $C_n$ maps to $C_7$.
> Thus $C_5$ is the only open case among odd cycles [DS11].
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/pentagon_problem)
> * [Ne99] Nešetřil, J. (1999). "Aspects of structural combinatorics (graph homomorphisms and their
>   use)." *Taiwanese J. Math.* 3, pp. 381--423.
> * [Ha05] Hatami, H. (2005). "Random cubic graphs are not homomorphic to the cycle of size 7."
>   *J. Combin. Theory Ser. B* 93, pp. 319--325.
>   [arXiv:math/0701013](https://arxiv.org/abs/math/0701013)
> * [DS11] DeVos, M., Šámal, R. (2011). "High-girth cubic graphs are homomorphic to the Clebsch
>   graph." *J. Graph Theory* 66, pp. 241--259.
>   [arXiv:math/0602580](https://arxiv.org/abs/math/0602580)

*Quoted from [FormalConjectures/Other/PentagonProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/PentagonProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 2 open and 1 textbook result.

## `PentagonProblem.pentagon_problem`

Open: stated without proof.

> **Nešetřil's pentagon problem.** Is there a $g$ such that every cubic graph of girth at least
> $g$ has a homomorphism to the $5$-cycle $C_5$ [Ne99]?

```lean
theorem pentagon_problem :
    ∃ g : ℕ, ∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      G.IsRegularOfDegree 3 → (g : ℕ∞) ≤ G.egirth → Nonempty (G →g cycleGraph 5)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/PentagonProblem.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/PentagonProblem.lean#L52).

## `PentagonProblem.pentagon_problem.variants.three_cycle`

Textbook result, stated without proof.

> By Brooks' theorem, every cubic graph of girth at least $4$ is $3$-colourable, that is, it
> has a homomorphism to $C_3 = K_3$.

```lean
theorem pentagon_problem.variants.three_cycle (V : Type) [Fintype V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (hG : G.IsRegularOfDegree 3) (hg : 4 ≤ G.egirth) :
    Nonempty (G →g cycleGraph 3)
```

Category `textbook`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/PentagonProblem.lean, line 60](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/PentagonProblem.lean#L60).

## `PentagonProblem.pentagon_problem.variants.petersen`

Open: stated without proof.

> A weaker question from the Open Problem Garden: is there a $g$ such that every cubic graph of
> girth at least $g$ has a homomorphism to the Petersen graph? A positive answer to the pentagon
> problem implies it, since $C_5$ is a subgraph of the Petersen graph.

```lean
theorem pentagon_problem.variants.petersen :
    ∃ g : ℕ, ∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      G.IsRegularOfDegree 3 → (g : ℕ∞) ≤ G.egirth → Nonempty (G →g petersenGraph)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/PentagonProblem.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/PentagonProblem.lean#L69).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/PentagonProblem.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/PentagonProblem.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/pentagon_problem)
