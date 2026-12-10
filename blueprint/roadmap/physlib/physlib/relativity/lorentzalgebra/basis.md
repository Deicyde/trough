---
declaration: module
origin: cited
lean: lorentzAlgebra.boostGenerator, lorentzAlgebra.rotationGenerator, lorentzAlgebra.boostGenerator_mem, lorentzAlgebra.rotationGenerator_mem, lorentzAlgebra.boostGenerator_transpose, lorentzAlgebra.boostGenerator_trace, lorentzAlgebra.rotationGenerator_transpose, lorentzAlgebra.rotationGenerator_trace
statement: formalized
proof: formalized
---

# Generators of the Lorentz algebra

The module `Physlib.Relativity.LorentzAlgebra.Basis`, [Physlib/Relativity/LorentzAlgebra/Basis.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean): 35 declarations, 35 with a docstring.

> Standard boost and rotation generators, the formal basis of `lorentzAlgebra`, its commutation
> relations, and the tangent of a finite boost curve.

## i. Overview

> This file defines the 6 standard generators of the Lorentz algebra `so(1,3)`:
> - **Boost generators** `K₀, K₁, K₂`: Generate Lorentz transformations (velocity changes)
> - **Rotation generators** `J₀, J₁, J₂`: Generate spatial rotations
>
> These 6 generators are orthogonal under the matrix trace form `Tr(A B)` (with values `+2` on
> boosts and `-2` on rotations), are linearly independent, and span `lorentzAlgebra`. They therefore
> form a formal `Module.Basis (Fin 2 × Fin 3) ℝ lorentzAlgebra`, establishing that
> `Module.finrank ℝ lorentzAlgebra = 6`.
>
> - `boostGenerator i` (bundled as `boost i`): Infinitesimal boost in the `i`-th spatial direction.
>   The native boost curve parametrized by rapidity has tangent `-boostGenerator i` at zero.
> - `rotationGenerator i` (bundled as `rotation i`): Infinitesimal rotation about the `i`-th axis
>   following the right-hand rule. Exponentiating this generator produces spatial rotations.
>
> Each generator satisfies the Lorentz algebra condition `Aᵀ η = -η A`, where `η` is the
> Minkowski metric with signature `(+,-,-,-)`. The boost generators are symmetric matrices with
> non-zero entries only in the time-space block, while the rotation generators are antisymmetric
> matrices acting only on spatial indices. In `lorentzAlgebra`, they satisfy the canonical `so(1,3)`
> Lie bracket relations `[Jᵢ, Jᵢ₊₁] = Jᵢ₊₂`, `[Jᵢ, Kᵢ] = 0`, `[Jᵢ, Kᵢ₊₁] = Kᵢ₊₂`,
> `[Jᵢ, Kᵢ₊₂] = -Kᵢ₊₁`, and `[Kᵢ, Kᵢ₊₁] = -Jᵢ₊₂` (indices modulo `3`).

## ii. Key results

> - `boostGenerator_mem` and `rotationGenerator_mem`: the generators lie in the Lorentz algebra.
> - `hasDerivAt_boost_tanh_zero`: the rapidity boost curve has tangent the negative boost generator.
> - `basis`: the formal `Module.Basis (Fin 2 × Fin 3) ℝ lorentzAlgebra` formed by the 3 boost and
>   3 rotation generators.
> - `finrank_eq`: `Module.finrank ℝ lorentzAlgebra = 6`.
> - `lie_rotation_rotation`, `lie_rotation_boost_self`, `lie_rotation_boost_succ`,
>   `lie_rotation_boost_add_two`, `lie_boost_boost`: the `so(1,3)` commutation relations.

## iv. References

> * Weinberg, The Quantum Theory of Fields, Vol 1, Section 2.7. [ref: weinberg\_qft1]
> * Peskin & Schroeder, An Introduction to QFT, Appendix A. [ref: peskin\_schroeder\_qft]

## A. Generator definitions

**`lorentzAlgebra.boostGenerator`**, a def, [line 93](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L93).

> The boost generator K\_i in the Lorentz algebra so(1,3).
>
> This matrix generates infinitesimal Lorentz boosts in the i-th spatial direction.
> The matrix has non-zero entries only at positions (0, i+1) and (i+1, 0) with value 1,
> where we use the index convention 0 = time, 1,2,3 = space.
>
> ## Properties
> - Symmetric: K\_iᵀ = K\_i
> - Traceless: tr(K\_i) = 0
> - Satisfies Lorentz algebra condition: K\_iᵀ η = -η K\_i
>
> ## Physical Meaning
> The native boost curve `LorentzGroup.boost i (Real.tanh r)` has tangent `-K_i` at
> rapidity zero, as proved by `hasDerivAt_boost_tanh_zero`.

```lean
def boostGenerator (i : Fin 3) : Matrix (Fin 1 ⊕ Fin 3) (Fin 1 ⊕ Fin 3) ℝ
```

**`lorentzAlgebra.rotationGenerator`**, a def, [line 117](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L117).

> The rotation generator J\_i in the Lorentz algebra so(1,3).
>
> This matrix generates infinitesimal rotations about the i-th axis following the right-hand rule.
> The matrix acts only on spatial indices in the antisymmetric pattern characteristic of
> angular momentum generators.
>
> ## Properties
> - Antisymmetric: J\_iᵀ = -J\_i
> - Traceless: tr(J\_i) = 0
> - Satisfies Lorentz algebra condition: J\_iᵀ η = -η J\_i
>
> ## Structure
> - J\_0 (rotation about x-axis) : Acts on (y,z) components
> - J\_1 (rotation about y-axis) : Acts on (z,x) components
> - J\_2 (rotation about z-axis) : Acts on (x,y) components
>
> ## Physical Meaning
> Exponentiating θ·J\_i produces a finite rotation by angle θ about axis i.

```lean
def rotationGenerator (i : Fin 3) : Matrix (Fin 1 ⊕ Fin 3) (Fin 1 ⊕ Fin 3) ℝ
```

## B. Algebraic properties

**`lorentzAlgebra.boostGenerator_mem`**, a lemma, [line 133](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L133).

> The boost generator K\_i is in the Lorentz algebra.

```lean
lemma boostGenerator_mem (i : Fin 3) : boostGenerator i ∈ lorentzAlgebra
```

**`lorentzAlgebra.rotationGenerator_mem`**, a lemma, [line 140](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L140).

> The rotation generator J\_i is in the Lorentz algebra.

```lean
lemma rotationGenerator_mem (i : Fin 3) : rotationGenerator i ∈ lorentzAlgebra
```

**`lorentzAlgebra.boostGenerator_transpose`**, a lemma, [line 148](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L148).

> The boost generators are symmetric.

```lean
lemma boostGenerator_transpose (i : Fin 3) :
    (boostGenerator i)ᵀ = boostGenerator i
```

**`lorentzAlgebra.boostGenerator_trace`**, a lemma, [line 155](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L155).

> The boost generators are traceless.

```lean
lemma boostGenerator_trace (i : Fin 3) :
    Matrix.trace (boostGenerator i) = 0
```

**`lorentzAlgebra.rotationGenerator_transpose`**, a lemma, [line 161](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L161).

> The rotation generators are antisymmetric.

```lean
lemma rotationGenerator_transpose (i : Fin 3) :
    (rotationGenerator i)ᵀ = -rotationGenerator i
```

**`lorentzAlgebra.rotationGenerator_trace`**, a lemma, [line 168](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L168).

> The rotation generators are traceless.

```lean
lemma rotationGenerator_trace (i : Fin 3) :
    Matrix.trace (rotationGenerator i) = 0
```

## C. Rapidity derivatives

**`lorentzAlgebra.hasDerivAt_boost_tanh_zero`**, a lemma, [line 178](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L178).

> The tangent at zero of the finite boost curve parametrized by rapidity
> is the negative of the named boost generator.

```lean
lemma hasDerivAt_boost_tanh_zero (i : Fin 3) :
    HasDerivAt (fun r : ℝ => (LorentzGroup.boost i (Real.tanh r) (Real.abs_tanh_lt_one r)).1)
      (-boostGenerator i) 0
```

## D. Basis and dimension of the Lorentz algebra

### D.1. Bundled generators and trace orthogonality

**`lorentzAlgebra.boost`**, a def, [line 201](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L201).

> The boost generator `Kᵢ` bundled as an element of `lorentzAlgebra`.

```lean
def boost (i : Fin 3) : lorentzAlgebra
```

**`lorentzAlgebra.boost_val`**, a lemma, [line 206](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L206).

> The underlying matrix of `boost i` is `boostGenerator i`.

```lean
lemma boost_val (i : Fin 3) : (boost i).1 = boostGenerator i
```

**`lorentzAlgebra.rotation`**, a def, [line 209](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L209).

> The rotation generator `Jᵢ` bundled as an element of `lorentzAlgebra`.

```lean
def rotation (i : Fin 3) : lorentzAlgebra
```

**`lorentzAlgebra.rotation_val`**, a lemma, [line 214](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L214).

> The underlying matrix of `rotation i` is `rotationGenerator i`.

```lean
lemma rotation_val (i : Fin 3) : (rotation i).1 = rotationGenerator i
```

**`lorentzAlgebra.generator`**, a def, [line 219](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L219).

> The six standard generators of `lorentzAlgebra`, indexed by `Fin 2 × Fin 3`:
> `(0, i)` indexes the boost generator `boost i` and `(1, i)` indexes the rotation
> generator `rotation i`.

```lean
def generator (p : Fin 2 × Fin 3) : lorentzAlgebra
```

**`lorentzAlgebra.generator_boost`**, a lemma, [line 226](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L226).

> The `(0, i)` generator is `boost i`.

```lean
lemma generator_boost (i : Fin 3) : generator (0, i) = boost i
```

**`lorentzAlgebra.generator_rotation`**, a lemma, [line 230](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L230).

> The `(1, i)` generator is `rotation i`.

```lean
lemma generator_rotation (i : Fin 3) : generator (1, i) = rotation i
```

**`lorentzAlgebra.trace_boostGenerator_mul_boostGenerator`**, a lemma, [line 233](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L233).

> Trace orthogonality of boost generators: `Tr(Kᵢ Kⱼ) = 2 δᵢⱼ`.

```lean
lemma trace_boostGenerator_mul_boostGenerator (i j : Fin 3) :
    Matrix.trace (boostGenerator i * boostGenerator j) = if i = j then 2 else 0
```

**`lorentzAlgebra.trace_rotationGenerator_mul_rotationGenerator`**, a lemma, [line 240](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L240).

> Trace orthogonality of rotation generators: `Tr(Jᵢ Jⱼ) = -2 δᵢⱼ`.

```lean
lemma trace_rotationGenerator_mul_rotationGenerator (i j : Fin 3) :
    Matrix.trace (rotationGenerator i * rotationGenerator j) = if i = j then -2 else 0
```

**`lorentzAlgebra.trace_boostGenerator_mul_rotationGenerator`**, a lemma, [line 247](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L247).

> Boost and rotation generators are orthogonal under the matrix trace: `Tr(Kᵢ Jⱼ) = 0`.

```lean
lemma trace_boostGenerator_mul_rotationGenerator (i j : Fin 3) :
    Matrix.trace (boostGenerator i * rotationGenerator j) = 0
```

**`lorentzAlgebra.trace_rotationGenerator_mul_boostGenerator`**, a lemma, [line 254](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L254).

> Rotation and boost generators are orthogonal under the matrix trace: `Tr(Jᵢ Kⱼ) = 0`.

```lean
lemma trace_rotationGenerator_mul_boostGenerator (i j : Fin 3) :
    Matrix.trace (rotationGenerator i * boostGenerator j) = 0
```

### D.2. Linear independence, spanning, and the formal basis

**`lorentzAlgebra.eq_sum_generators`**, a lemma, [line 263](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L263).

> Every element of `lorentzAlgebra` expands explicitly in the six boost and rotation
> generators, with boost coefficients `A_{0, i}` and rotation coefficients `A_{i+2, i+1}`
> (spatial indices modulo `3`).

```lean
lemma eq_sum_generators (A : lorentzAlgebra) :
    A = ∑ i : Fin 3, A.1 (Sum.inl 0) (Sum.inr i) • boost i +
      ∑ i : Fin 3, A.1 (Sum.inr (i + 2)) (Sum.inr (i + 1)) • rotation i
```

**`lorentzAlgebra.linearIndependent_generator`**, a lemma, [line 280](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L280).

> The six standard generators of `lorentzAlgebra` are linearly independent over `ℝ`.

```lean
lemma linearIndependent_generator : LinearIndependent ℝ generator
```

**`lorentzAlgebra.span_generator_eq_top`**, a lemma, [line 305](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L305).

> The six standard generators span `lorentzAlgebra`.

```lean
lemma span_generator_eq_top : Submodule.span ℝ (Set.range generator) = ⊤
```

**`lorentzAlgebra.basis`**, a def, [line 316](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L316).

> The formal basis of `lorentzAlgebra` over `ℝ` formed by the three boost generators
> `boost i` (at index `(0, i)`) and three rotation generators `rotation i` (at index `(1, i)`).

```lean
noncomputable def basis : Module.Basis (Fin 2 × Fin 3) ℝ lorentzAlgebra
```

**`lorentzAlgebra.basis_apply`**, a lemma, [line 321](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L321).

> Evaluating `basis` at `p` returns `generator p`.

```lean
lemma basis_apply (p : Fin 2 × Fin 3) : basis p = generator p
```

**`lorentzAlgebra.basis_boost`**, a lemma, [line 325](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L325).

> The `(0, i)` basis vector is the boost generator `boost i`.

```lean
lemma basis_boost (i : Fin 3) : basis (0, i) = boost i
```

**`lorentzAlgebra.basis_rotation`**, a lemma, [line 329](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L329).

> The `(1, i)` basis vector is the rotation generator `rotation i`.

```lean
lemma basis_rotation (i : Fin 3) : basis (1, i) = rotation i
```

**`lorentzAlgebra.basis_repr_boost`**, a lemma, [line 333](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L333).

> The boost coordinate of `A : lorentzAlgebra` in `basis` is the matrix entry `A_{0, i}`.

```lean
lemma basis_repr_boost (A : lorentzAlgebra) (i : Fin 3) :
    basis.repr A (0, i) = A.1 (Sum.inl 0) (Sum.inr i)
```

**`lorentzAlgebra.basis_repr_rotation`**, a lemma, [line 345](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L345).

> The rotation coordinate of `A : lorentzAlgebra` in `basis` is the matrix entry
> `A_{i+2, i+1}` (spatial indices modulo `3`).

```lean
lemma basis_repr_rotation (A : lorentzAlgebra) (i : Fin 3) :
    basis.repr A (1, i) = A.1 (Sum.inr (i + 2)) (Sum.inr (i + 1))
```

**`lorentzAlgebra.finrank_eq`**, a lemma, [line 356](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L356).

> The Lorentz algebra `so(1,3)` has real dimension `6`.

```lean
lemma finrank_eq : Module.finrank ℝ lorentzAlgebra = 6
```

## E. Lie bracket commutation relations

**`lorentzAlgebra.lie_rotation_rotation`**, a lemma, [line 364](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L364).

> The rotation generators satisfy the `so(3)` commutation relations
> `[Jᵢ, Jᵢ₊₁] = Jᵢ₊₂` (indices modulo `3`).

```lean
lemma lie_rotation_rotation (i : Fin 3) :
    ⁅rotation i, rotation (i + 1)⁆ = rotation (i + 2)
```

**`lorentzAlgebra.lie_rotation_boost_self`**, a lemma, [line 373](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L373).

> A rotation generator commutes with the boost generator along the same axis:
> `[Jᵢ, Kᵢ] = 0`.

```lean
lemma lie_rotation_boost_self (i : Fin 3) :
    ⁅rotation i, boost i⁆ = 0
```

**`lorentzAlgebra.lie_rotation_boost_succ`**, a lemma, [line 383](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L383).

> Boost generators transform as a spatial vector under rotations:
> `[Jᵢ, Kᵢ₊₁] = Kᵢ₊₂` (indices modulo `3`).

```lean
lemma lie_rotation_boost_succ (i : Fin 3) :
    ⁅rotation i, boost (i + 1)⁆ = boost (i + 2)
```

**`lorentzAlgebra.lie_rotation_boost_add_two`**, a lemma, [line 393](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L393).

> Boost generators transform as a spatial vector under rotations:
> `[Jᵢ, Kᵢ₊₂] = -Kᵢ₊₁` (indices modulo `3`).

```lean
lemma lie_rotation_boost_add_two (i : Fin 3) :
    ⁅rotation i, boost (i + 2)⁆ = -boost (i + 1)
```

**`lorentzAlgebra.lie_boost_boost`**, a lemma, [line 403](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean#L403).

> The commutator of two distinct boost generators is a negative rotation generator:
> `[Kᵢ, Kᵢ₊₁] = -Jᵢ₊₂` (indices modulo `3`).

```lean
lemma lie_boost_boost (i : Fin 3) :
    ⁅boost i, boost (i + 1)⁆ = -rotation (i + 2)
```

## Depends on

- [The Lorentz Algebra](basic.md)
- [Boosts in the Lorentz group](../lorentzgroup/boosts-basic.md)

## Sources

- [Physlib/Relativity/LorentzAlgebra/Basis.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/LorentzAlgebra/Basis.lean)
