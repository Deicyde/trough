---
declaration: theorem
origin: cited
lean: Kourovka.«12.63».kourovka_12_63
statement: formalized
---

# Conjecture 12.63

> by P. M. Neumann
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 12.63.

*Quoted from [FormalConjectures/Kourovka/12_63.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/12_63.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«12.63».kourovka_12_63`

Open: stated without proof.

> Does there exist a soluble permutation group of infinite degree that has only finitely many orbits
> on triples? Conjecture: No.
>
> Comment of 2001: It is proved (D. Macpherson, in: Advances in algebra and model theory (Algebra
> Logic Appl., 9), Gordon & Breach, Amsterdam, 1997, 87–92) that every infinite soluble permutation
> group has infinitely many orbits on quadruples.
>
> We state the conjectured answer. Triples are read as ordered triples `Fin 3 → Ω`.

```lean
theorem kourovka_12_63 :
    ∀ (Ω : Type), Infinite Ω → ∀ G : Subgroup (Equiv.Perm Ω), Group.IsSolvable G →
      Infinite (MulAction.orbitRel.Quotient G (Fin 3 → Ω))
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/12_63.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/12_63.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/12_63.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/12_63.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
