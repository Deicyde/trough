---
declaration: theorem
origin: cited
lean: Arxiv.«2311.15334».conjecture_1
statement: formalized
---

# Linek's question and Conjecture 1 on independent sets of trees

> For a graph $G$, let $i(G)$ be the number of independent sets of $G$, including the empty set. This
> is the Merrifield–Simmons index, also called the Fibonacci number of a graph. Section 3.1 of the
> paper credits Linek with asking whether infinitely many positive integers are not of the form
> $i(T)$ for a tree $T$. The paper separately states, as its Conjecture 1, that all but finitely many
> positive integers are of this form. It notes that this was posed as a conjecture attributed to
> Wagner, who attributes it to Li, Li and Wang, and says the authors believe it is false. The Lean
> statement below is Conjecture 1 as written. Law checked by computer that, among the integers up to
> $832040$, only $823$ are not of this form (see
> [Chan, Heilman and Panova, §1](https://arxiv.org/abs/2604.19094)).
>
> *Reference:* [The number of independent sets in bipartite graphs and benzenoids](https://arxiv.org/abs/2311.15334)
>
> **The number of independent sets in bipartite graphs and benzenoids**
> by *Michael Han, Sycamore Herlihy, Kirsti Kuenzel, Daniel Martin and Rachel Schmidt*

*Quoted from [FormalConjectures/Arxiv/2311.15334/LinekProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2311.15334/LinekProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2311.15334».conjecture_1`

Open: stated without proof.

> **Conjecture 1** of Han et al., attributed there to Wagner and to Li, Li and Wang. Han et al.
> believe it is false. It is related to a question of Linek. All but finitely many positive integers
> are the number of independent sets of some tree.

```lean
theorem conjecture_1 :
    {n : ℕ | 0 < n ∧
      ¬ ∃ (m : ℕ) (T : SimpleGraph (Fin m)), T.IsTree ∧ indepCount T = n}.Finite
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2311.15334/LinekProblem.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2311.15334/LinekProblem.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2311.15334/LinekProblem.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2311.15334/LinekProblem.lean)
- [The number of independent sets in bipartite graphs and benzenoids](https://arxiv.org/abs/2311.15334)
