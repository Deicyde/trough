---
declaration: theorem
origin: cited
lean: Kourovka.«15.102».kourovka_15_102
statement: formalized
---

# Conjecture 15.102

> by V. E. Shpilrain
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 15.102.

*Quoted from [FormalConjectures/Kourovka/15_102.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/15_102.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«15.102».kourovka_15_102`

Open: stated without proof.

> (W. Magnus). An element $r$ of a free group $F_{n}$ is called a normal root of an element
> $u\in F_{n}$ if $u$ belongs to the normal closure of $r$ in $F_{n}$. Can an element $u$ that lies
> outside the commutator subgroup $[F_{n},\,F_{n}]$ have infinitely many non-conjugate normal roots?

```lean
theorem kourovka_15_102 :
    ∃ (n : ℕ) (u : FreeGroup (Fin n)), u ∉ commutator (FreeGroup (Fin n)) ∧
      (ConjClasses.mk '' {r | u ∈ Subgroup.normalClosure {r}}).Infinite
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/15_102.lean, line 38](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/15_102.lean#L38).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/15_102.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/15_102.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
