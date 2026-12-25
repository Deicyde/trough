---
declaration: theorem
origin: cited
lean: Kourovka.«18.4a».kourovka_18_4a
statement: formalized
---

# Conjecture 18.4(a)

> by B. Amberg
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 18.4.

*Quoted from [FormalConjectures/Kourovka/18_4a.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/18_4a.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«18.4a».kourovka_18_4a`

Open: stated without proof.

> (A. Rhemtulla, S. Sidki). Is a group of the form $G=ABA$ with cyclic subgroups $A$ and $B$ always
> soluble? (This is known to be true if $G$ is finite.)
>
> With $A=\langle a\rangle$ and $B=\langle b\rangle$, every element of $G$ is $a^{i}b^{j}a^{k}$ with
> integers $i,j,k$. Part (b), where $A$ and $B$ are also conjugate, is not stated here.

```lean
theorem kourovka_18_4a :
    ∀ (G : Type) (_ : Group G) (a b : G),
      (∀ g : G, ∃ i j k : ℤ, g = a ^ i * b ^ j * a ^ k) → Group.IsSolvable G
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/18_4a.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/18_4a.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/18_4a.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/18_4a.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
