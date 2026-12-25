---
declaration: theorem
origin: cited
lean: Kourovka.«19.13».kourovka_19_13
statement: formalized
---

# Conjecture 19.13

> by A. V. Borovik
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 19.13.

*Quoted from [FormalConjectures/Kourovka/19_13.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/19_13.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«19.13».kourovka_19_13`

Open: stated without proof.

> The well-known Baer–Suzuki theorem states that if every two conjugates of an element $a$ of a
> finite group $G$ generate a finite $p$-subgroup, then $a$ is contained in a normal $p$-subgroup.
> Does such a theorem hold in the class of periodic groups for $p>2$? A counterexample is known for
> $p=2$; see Archive 11.11a).
>
> Two conjugates $a^x, a^y$ generate a conjugate of $\langle a, a^{yx^{-1}}\rangle$, so it is enough
> to look at $\langle a, g^{-1}ag\rangle$. The normal $p$-subgroup is not required to be locally
> finite.

```lean
theorem kourovka_19_13 :
    ∀ (p : ℕ), p.Prime → 2 < p → ∀ (G : Type) (_ : Group G), IsMulTorsion G → ∀ a : G,
      (∀ g : G, Finite (Subgroup.closure {a, g⁻¹ * a * g}) ∧
        IsPGroup p (Subgroup.closure {a, g⁻¹ * a * g})) →
          ∃ N : Subgroup G, N.Normal ∧ IsPGroup p N ∧ a ∈ N
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/19_13.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/19_13.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/19_13.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Kourovka/19_13.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
