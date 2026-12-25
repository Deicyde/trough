---
declaration: theorem
origin: cited
lean: BergmanToeplitzZeroProductProblem.bergman_toeplitz_zero_product_problem
statement: formalized
---

# The zero-product problem for Bergman Toeplitz operators

> On the Hardy space, the product of two Toeplitz operators vanishes only when one symbol vanishes.
> The corresponding statement on the Bergman space is known for harmonic symbols and for several
> further classes. It remains open for general bounded measurable symbols.
>
> *References:*
> - [BH64] A. Brown and P. R. Halmos, *Algebraic properties of Toeplitz operators*,
>   J. Reine Angew. Math. **213** (1964), 89–102.
> - [AC01] P. Ahern and Ž. Čučković, *A theorem of Brown--Halmos type for Bergman space Toeplitz
>   operators*, J. Funct. Anal. **187** (2001), 200–210.
> - [LRY09] I. Louhichi, N. V. Rao and A. Yousef, *Two questions on products of Toeplitz operators
>   on the Bergman space*, Complex Anal. Oper. Theory **3** (2009), 881–889.
>
> *AMS classification:* 30H20, 47B35.

*Quoted from [FormalConjectures/Paper/BergmanToeplitzZeroProductProblem.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/BergmanToeplitzZeroProductProblem.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 6 test statements, counted here but not shown.

## `BergmanToeplitzZeroProductProblem.bergman_toeplitz_zero_product_problem`

Open: stated without proof.

> The zero-product problem for Toeplitz operators on the Bergman space. If $f,g \in L^\infty(\mathbb{D})$
> and $T_f T_g = 0$ on $A^2(\mathbb{D})$, must $f = 0$ or $g = 0$ almost everywhere?

```lean
theorem bergman_toeplitz_zero_product_problem :
    ∀ f g : ℂ → ℂ, MemLp f ⊤ diskAreaMeasure → MemLp g ⊤ diskAreaMeasure →
      (∀ h : ℂ → ℂ, IsInBergmanSpace h → ∀ z ∈ unitDisk,
        bergmanToeplitz f (bergmanToeplitz g h) z = 0) →
          f =ᵐ[diskAreaMeasure] 0 ∨ g =ᵐ[diskAreaMeasure] 0
```

Category `research open`; AMS [30 Functions of a complex variable](../../by-subject/part-01/30-functions-of-a-complex-variable/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Paper/BergmanToeplitzZeroProductProblem.lean, line 122](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/BergmanToeplitzZeroProductProblem.lean#L122).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/BergmanToeplitzZeroProductProblem.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/BergmanToeplitzZeroProductProblem.lean)
