---
declaration: theorem
origin: cited
lean: Kourovka.«15.95».kourovka_15_95
statement: formalized
---

# Conjecture 15.95

> by E. I. Khukhro
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 15.95.
>
> - [MP96] A. Mann and C. E. Praeger, *Transitive permutation groups of minimal movement*,
>   J. Algebra, 181 (1996), 903–911.
> - [HKKP99] A. Hassani, M. Khayaty, E. I. Khukhro and C. E. Praeger, *Transitive permutation
>   groups with bounded movement having maximal degree*, J. Algebra, 214, no. 1 (1999), 317–337.

*Quoted from [FormalConjectures/Kourovka/15_95.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/15_95.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«15.95».kourovka_15_95`

Open: stated without proof.

> (A. Mann, Ch. Praeger). Suppose that all fixed-point-free elements of a transitive permutation
> group $G$ have prime order $p$. If $G$ is a finite $p$-group, must $G$ have exponent $p$?
>
> A permutation group on a set $\Omega$ is a subgroup of the symmetric group of $\Omega$. The set
> $\Omega$ has at least two points. The trivial group acting on one point has no fixed-point-free
> elements and its exponent is $1$, so the problem does not include this case.
>
> This is true for $p=2,\,3$ [MP96]; it is also known that the exponent of $G$ is bounded in terms
> of $p$ [HKKP99].

```lean
theorem kourovka_15_95 :
    ∀ (Ω : Type) (_ : Nontrivial Ω) (G : Subgroup (Equiv.Perm Ω)) (p : ℕ), p.Prime →
      Finite G → IsPGroup p G → MulAction.IsPretransitive G Ω →
      (∀ g : G, (∀ ω : Ω, g • ω ≠ ω) → orderOf g = p) →
      Monoid.exponent G = p
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/15_95.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/15_95.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/15_95.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/15_95.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
