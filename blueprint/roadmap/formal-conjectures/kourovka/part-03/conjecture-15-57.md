---
declaration: theorem
origin: cited
lean: Kourovka.«15.57».kourovka_15_57
statement: formalized
---

# Conjecture 15.57

> by J. McKay, J.-P. Serre
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 15.57.

*Quoted from [FormalConjectures/Kourovka/15_57.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/15_57.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«15.57».kourovka_15_57`

Open: stated without proof.

> Suppose that $H$ is a subgroup of $SL_{2}({\mathbb{Q}})$ that is dense in the Zariski topology and
> has no nontrivial finite quotients. Is then $H=SL_{2}({\mathbb{Q}})$?
>
> Density means that every polynomial with rational coefficients in the four matrix entries which
> vanishes on $H$ also vanishes on $SL_2(\mathbb{Q})$.

```lean
theorem kourovka_15_57 :
    ∀ H : Subgroup (Matrix.SpecialLinearGroup (Fin 2) ℚ),
      (∀ f : MvPolynomial (Fin 2 × Fin 2) ℚ,
        (∀ g ∈ H, MvPolynomial.eval (fun q ↦ (g : Matrix (Fin 2) (Fin 2) ℚ) q.1 q.2) f = 0) →
          ∀ g : Matrix.SpecialLinearGroup (Fin 2) ℚ,
            MvPolynomial.eval (fun q ↦ (g : Matrix (Fin 2) (Fin 2) ℚ) q.1 q.2) f = 0) →
      (∀ N : Subgroup H, N.Normal → N.FiniteIndex → N = ⊤) →
        H = ⊤
```

Category `research open`; AMS [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Kourovka/15_57.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/15_57.lean#L40).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/15_57.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/15_57.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
