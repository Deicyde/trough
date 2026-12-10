---
declaration: module
origin: cited
lean: Matrix.exp_add_mem_of_isClosed, Matrix.lieAlgebraOfIsClosed, Matrix.mem_lieAlgebraOfIsClosed_iff, Matrix.conj_mem_lieAlgebraOfIsClosed, Matrix.commutator_mem_lieAlgebraOfIsClosed, Matrix.mem_range_of_tendsto_of_isUnit, Matrix.mem_lieAlgebraOfIsClosed_of_hasDerivAt
statement: formalized
proof: formalized
---

# The Lie algebra of a closed group of matrices

The module `PhyslibAlpha.Mathematics.ForMathlib.Analysis.Normed.Algebra.MatrixLieAlgebra`, [PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/MatrixLieAlgebra.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/MatrixLieAlgebra.lean): 7 declarations, 6 with a docstring.

> The generators of the one-parameter subgroups of a closed subgroup of `GL(κ, ℂ)`.

## i. Overview

> For a subgroup `H` of `GL(κ, ℂ)`, the generators of its one-parameter subgroups are the
> matrices `X` with `exp (t X) ∈ H` for every real `t`. When `H` is closed they form a real
> subspace `lieAlgebraOfIsClosed H hH`, its Lie algebra:
>
> * closure under real multiples is immediate;
> * closure under addition is the Lie product formula: `exp (t (X + Y))` is the limit of
>   `(exp (t X / n) exp (t Y / n)) ^ n`, a sequence in `H` whose inverses also converge, so the
>   limit lies in `H` because `H` is closed.
>
> The Lie algebra is invariant under conjugation by `H`, and it is closed under the
> commutator: it is a closed subspace containing the conjugates `exp (t X) Y exp (−t X)`, and
> so their derivative `X Y − Y X` at `t = 0`. It also contains the derivative `X` at `0` of every
> curve `γ` in `H` with `γ 0 = 1`: the powers `γ (t / n) ^ n` lie in `H` and converge to
> `exp (t X)`, which lies in `H` because `H` is closed.

## ii. Key results

> - `Matrix.exp_add_mem_of_isClosed` : the one-parameter subgroups of a closed group of
>   matrices are closed under adding generators.
> - `Matrix.lieAlgebraOfIsClosed` : the Lie algebra of a closed group of matrices.
> - `Matrix.conj_mem_lieAlgebraOfIsClosed` : it is invariant under conjugation by the group.
> - `Matrix.commutator_mem_lieAlgebraOfIsClosed` : it is closed under the commutator.
> - `Matrix.mem_lieAlgebraOfIsClosed_of_hasDerivAt` : the derivative of a curve through the
>   identity in the group lies in its Lie algebra.

## iv. References

> * B. C. Hall, *Lie Groups, Lie Algebras, and Representations*, 2nd ed., Springer (2015).

## A. Closure under addition

**`Matrix.exp_add_mem_of_isClosed`**, a lemma, [line 75](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/MatrixLieAlgebra.lean#L75).

> In a closed group of matrices, if the one-parameter subgroups of `X` and of `Y` lie in
> the group, then so does `exp (X + Y)`: it is the limit of the products
> `(exp (X / n) exp (Y / n)) ^ n` of group elements, by the Lie product formula.

```lean
lemma exp_add_mem_of_isClosed {H : Subgroup (GeneralLinearGroup κ ℂ)}
    (hH : IsClosed (H : Set (GeneralLinearGroup κ ℂ))) {X Y : Matrix κ κ ℂ}
    (hX : ∀ t : ℝ, exp (t • X) ∈ Set.range fun g : H => (g.1 : Matrix κ κ ℂ))
    (hY : ∀ t : ℝ, exp (t • Y) ∈ Set.range fun g : H => (g.1 : Matrix κ κ ℂ)) :
    exp (X + Y) ∈ Set.range fun g : H => (g.1 : Matrix κ κ ℂ)
```

## B. The Lie algebra

**`Matrix.lieAlgebraOfIsClosed`**, a def, [line 122](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/MatrixLieAlgebra.lean#L122).

> The Lie algebra of a closed subgroup of `GL(κ, ℂ)`: the real subspace of matrices whose
> one-parameter subgroups lie in the group.

```lean
def lieAlgebraOfIsClosed (H : Subgroup (GeneralLinearGroup κ ℂ))
    (hH : IsClosed (H : Set (GeneralLinearGroup κ ℂ))) : Submodule ℝ (Matrix κ κ ℂ)
```

**`Matrix.mem_lieAlgebraOfIsClosed_iff`**, a lemma, [line 137](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/MatrixLieAlgebra.lean#L137).

```lean
lemma mem_lieAlgebraOfIsClosed_iff {H : Subgroup (GeneralLinearGroup κ ℂ)}
    {hH : IsClosed (H : Set (GeneralLinearGroup κ ℂ))} {X : Matrix κ κ ℂ} :
    X ∈ lieAlgebraOfIsClosed H hH ↔
      ∀ t : ℝ, exp (t • X) ∈ Set.range fun g : H => (g.1 : Matrix κ κ ℂ)
```

## C. Conjugation and the commutator

**`Matrix.conj_mem_lieAlgebraOfIsClosed`**, a lemma, [line 153](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/MatrixLieAlgebra.lean#L153).

> The Lie algebra is invariant under conjugation by the group: the one-parameter subgroup
> of the conjugate of a generator by a group element is the conjugate of the one-parameter
> subgroup of the generator.

```lean
lemma conj_mem_lieAlgebraOfIsClosed (g : H) {X : Matrix κ κ ℂ}
    (hX : X ∈ lieAlgebraOfIsClosed H hH) :
    (g.1 : Matrix κ κ ℂ) * X * (↑g.1⁻¹ : Matrix κ κ ℂ) ∈ lieAlgebraOfIsClosed H hH
```

**`Matrix.commutator_mem_lieAlgebraOfIsClosed`**, a lemma, [line 168](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/MatrixLieAlgebra.lean#L168).

> The Lie algebra is closed under the commutator. The conjugates
> `exp (t X) Y exp (−t X)` lie in the Lie algebra, a closed subspace, and so does their
> derivative `X Y − Y X` at `t = 0`.

```lean
lemma commutator_mem_lieAlgebraOfIsClosed {X Y : Matrix κ κ ℂ}
    (hX : X ∈ lieAlgebraOfIsClosed H hH) (hY : Y ∈ lieAlgebraOfIsClosed H hH) :
    X * Y - Y * X ∈ lieAlgebraOfIsClosed H hH
```

## D. Derivatives of curves in the group

**`Matrix.mem_range_of_tendsto_of_isUnit`**, a lemma, [line 199](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/MatrixLieAlgebra.lean#L199).

> An invertible matrix which is the limit of a sequence of matrices eventually in a closed
> group of matrices lies in the group. Convergence of the matrices gives convergence in
> `GL(κ, ℂ)`, since inversion is continuous at an invertible matrix.

```lean
lemma mem_range_of_tendsto_of_isUnit (hH : IsClosed (H : Set (GeneralLinearGroup κ ℂ)))
    {a : ℕ → Matrix κ κ ℂ} {A : Matrix κ κ ℂ} (hA : IsUnit A)
    (ha : ∀ᶠ n in atTop, a n ∈ Set.range fun g : H => (g.1 : Matrix κ κ ℂ))
    (hlim : Tendsto a atTop (𝓝 A)) :
    A ∈ Set.range fun g : H => (g.1 : Matrix κ κ ℂ)
```

**`Matrix.mem_lieAlgebraOfIsClosed_of_hasDerivAt`**, a lemma, [line 225](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/MatrixLieAlgebra.lean#L225).

> The derivative at `0` of a curve of matrices through the identity at `0`, which lies in a
> closed group of matrices near `0`, lies in the Lie algebra of the group. The powers
> `γ (t / n) ^ n` lie in the group and converge to `exp (t X)`.

```lean
lemma mem_lieAlgebraOfIsClosed_of_hasDerivAt {γ : ℝ → Matrix κ κ ℂ} {X : Matrix κ κ ℂ}
    (hγH : ∀ᶠ s in 𝓝 0, γ s ∈ Set.range fun g : H => (g.1 : Matrix κ κ ℂ))
    (h1 : γ 0 = 1) (hγ : HasDerivAt γ X 0) : X ∈ lieAlgebraOfIsClosed H hH
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Proof depends on

- [The Lie product formula](analysis-normed-algebra-lieproductformula.md)

## Sources

- [PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/MatrixLieAlgebra.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/Mathematics/ForMathlib/Analysis/Normed/Algebra/MatrixLieAlgebra.lean)
