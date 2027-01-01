---
declaration: theorem
origin: cited
lean: Mathoverflow343742.exists_classSum_separating
statement: formalized
---

# Irreducible representations of $S_n$ as eigenspaces of class sums

> *Reference:* [mathoverflow/343742](https://mathoverflow.net/questions/343742)
> asked by user [*Hjalmar Rosengren*](https://mathoverflow.net/users/10846/hjalmar-rosengren)
>
> For a finite group $G$ and a conjugacy class $C$, the class sum $1_C = \sum_{g \in C} g$ acts on an
> irreducible complex representation $V$ as the scalar $\lambda(C, V) = |C| \chi_V(C) / \dim V$.
> The question asks which irreducible representations $V$ of the symmetric group are eigenspaces of
> a class sum, i.e. admit a class $C$ with $\lambda(C, W) \ne \lambda(C, V)$ for all irreducible
> $W \not\cong V$. The asker checked that all of them are for $n \le 8$.
>
> Conventions:
> * Irreducible complex representations are the simple objects of `FDRep ℂ (Equiv.Perm (Fin n))`.
> * The class $C$ is given by a representative $g$; $\dim V > 0$ for simple $V$, so the division
>   is not by zero.

*Quoted from [FormalConjectures/Mathoverflow/343742.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/343742.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow343742.exists_classSum_separating`

Open: stated without proof.

> Is every irreducible complex representation $V$ of $S_n$ an eigenspace of some class sum? That is,
> is there a conjugacy class $C$ such that $\lambda(C, W) \ne \lambda(C, V)$ for every irreducible
> $W$ not isomorphic to $V$?

```lean
theorem exists_classSum_separating :
    ∀ (n : ℕ) (V : FDRep ℂ (Equiv.Perm (Fin n))), Simple V →
      ∃ g : Equiv.Perm (Fin n), ∀ (W : FDRep ℂ (Equiv.Perm (Fin n))), Simple W →
        ¬ Nonempty (W ≅ V) → classSumScalar W g ≠ classSumScalar V g
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Mathoverflow/343742.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/343742.lean#L66).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/343742.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/343742.lean)
- [mathoverflow/343742](https://mathoverflow.net/questions/343742)
