---
declaration: theorem
origin: cited
lean: Kourovka.«17.107».kourovka_17_107
statement: formalized
---

# Conjecture 17.107

> by M. Sapir
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 17.107.
>
> - [CD06] D. Calegari and N. M. Dunfield, *An ascending HNN extension of a free group inside
>   $\mathrm{SL}(2,\mathbb{C})$*, Proc. Amer. Math. Soc., 134, no. 11 (2006), 3131–3136,
>   [arXiv:math/0412136](https://arxiv.org/abs/math/0412136).

*Quoted from [FormalConjectures/Kourovka/17_107.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/17_107.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«17.107».kourovka_17_107`

Open: stated without proof.

> Does $G=\mathrm{SL}_{2}(\mathbb{C})$ contain a 2-generated free subgroup that is conjugate in $G$
> to a proper subgroup of itself?
>
> The statement asks for a free subgroup of rank $2$. A free subgroup of rank $1$ with this
> property exists: the matrix $u = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ has infinite order
> and $d u d^{-1} = u^2$ for the diagonal matrix $d$ with entries $\sqrt{2}$ and $1/\sqrt{2}$, so
> $d$ conjugates $\langle u \rangle$ to its proper subgroup $\langle u^2 \rangle$.
>
> A 6-generated free subgroup with this property has been found [CD06].

```lean
theorem kourovka_17_107 :
    ∃ (F : Subgroup (Matrix.SpecialLinearGroup (Fin 2) ℂ))
      (g : Matrix.SpecialLinearGroup (Fin 2) ℂ),
      Nonempty (F ≃* FreeGroup (Fin 2)) ∧ F.map (MulAut.conj g).toMonoidHom < F
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/17_107.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/17_107.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/17_107.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Kourovka/17_107.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
