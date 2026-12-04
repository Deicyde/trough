---
declaration: theorem
origin: cited
lean: UnitaryOrbitAmplification.unitary_orbit_amplification, UnitaryOrbitAmplification.unitary_orbit_amplification.variants.order_two, UnitaryOrbitAmplification.unitary_orbit_amplification.variants.selfAdjoint, UnitaryOrbitAmplification.unitary_orbit_amplification.variants.strict_decrease
statement: formalized
---

# Unitary-orbit distance under finite matrix amplification

> L. W. Marcoux and Y. Zhang, *On Specht's Theorem in UHF C*-algebras*,
> [J. Funct. Anal. 280 (2021), §5](https://doi.org/10.1016/j.jfa.2020.108778),
> Question 5.4 and Theorems 5.1 and 5.3.
>
> L. W. Marcoux, P. Sarkowicz and Y. Zhang, *Kaplansky's problem and unitary orbits
> in matrix amplifications*, [Corollary 3.5](https://arxiv.org/html/2508.13834v1#S3.SS5).

*Quoted from [FormalConjectures/Paper/UnitaryOrbitAmplification.lean](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Paper/UnitaryOrbitAmplification.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [9eff2f0c](https://github.com/google-deepmind/formal-conjectures/tree/9eff2f0c9a99a20a3509096edee655025c1c44f1), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 1 open and 3 solved. It also has 12 API statements, counted here but not shown.

## `UnitaryOrbitAmplification.unitary_orbit_amplification`

Open: stated without proof.

> Marcoux and Zhang, Question 5.4. For normal matrices of order $n\ge 3$, does the
> operator-norm distance between their unitary orbits stay the same after $k\ge 2$ repetitions?

```lean
theorem unitary_orbit_amplification :
    ∀ n ≥ 3, ∀ k ≥ 2, ∀ A B : Mat (Fin n), IsStarNormal A → IsStarNormal B →
      orbitDist (amplify k A) (amplify k B) = orbitDist A B
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Paper/UnitaryOrbitAmplification.lean, line 214](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Paper/UnitaryOrbitAmplification.lean#L214).

## `UnitaryOrbitAmplification.unitary_orbit_amplification.variants.order_two`

Solved: stated here without proof.

> Marcoux and Zhang, Theorem 5.3. Finite repetition preserves the orbit distance of
> two normal matrices of order two.

```lean
theorem unitary_orbit_amplification.variants.order_two (k : ℕ) (hk : 0 < k)
    (A B : Mat (Fin 2)) (hA : IsStarNormal A) (hB : IsStarNormal B) :
    orbitDist (amplify k A) (amplify k B) = orbitDist A B
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Paper/UnitaryOrbitAmplification.lean, line 222](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Paper/UnitaryOrbitAmplification.lean#L222).

## `UnitaryOrbitAmplification.unitary_orbit_amplification.variants.selfAdjoint`

Solved: stated here without proof.

> Marcoux, Sarkowicz and Zhang, Corollary 3.5. Finite repetition preserves the orbit
> distance of self-adjoint matrices of every positive order.

```lean
theorem unitary_orbit_amplification.variants.selfAdjoint {n k : ℕ} (hn : 0 < n) (hk : 0 < k)
    (A B : Mat (Fin n)) (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B) :
    orbitDist (amplify k A) (amplify k B) = orbitDist A B
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Paper/UnitaryOrbitAmplification.lean, line 230](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Paper/UnitaryOrbitAmplification.lean#L230).

## `UnitaryOrbitAmplification.unitary_orbit_amplification.variants.strict_decrease`

Solved: stated here without proof.

> Marcoux and Zhang, Theorem 5.1. Some pairs of complex matrices have strictly closer
> unitary orbits after a finite repetition.

```lean
theorem unitary_orbit_amplification.variants.strict_decrease :
    ∃ n > 0, ∃ k > 0, ∃ A B : Mat (Fin n),
      orbitDist (amplify k A) (amplify k B) < orbitDist A B
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Paper/UnitaryOrbitAmplification.lean, line 238](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Paper/UnitaryOrbitAmplification.lean#L238).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/UnitaryOrbitAmplification.lean at 9eff2f0c](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/Paper/UnitaryOrbitAmplification.lean)
