---
declaration: theorem
origin: cited
lean: UnitaryOrbitAmplification.exists_simple_disjoint_spectra_with_matching_gap, UnitaryOrbitAmplification.unitary_orbit_amplification, UnitaryOrbitAmplification.unitary_orbit_amplification.variants.three_spectral_values, UnitaryOrbitAmplification.unitary_orbit_amplification.variants.order_two, UnitaryOrbitAmplification.unitary_orbit_amplification.variants.two_spectral_values, UnitaryOrbitAmplification.unitary_orbit_amplification.variants.selfAdjoint, UnitaryOrbitAmplification.unitary_orbit_amplification.variants.strict_decrease, UnitaryOrbitAmplification.unitary_orbit_amplification.variants.order_four_bound
statement: formalized
---

# Unitary-orbit distance under finite matrix amplification

> L. W. Marcoux and Y. Zhang, *On Specht's Theorem in UHF C*-algebras*,
> [J. Funct. Anal. 280 (2021), §5](https://doi.org/10.1016/j.jfa.2020.108778),
> Question 5.4 and Theorems 5.1 and 5.3.
>
> L. W. Marcoux, P. Sarkowicz and Y. Zhang, *Kaplansky's problem and unitary orbits
> in matrix amplifications*, [Corollary 3.5](https://arxiv.org/html/2508.13834v1#S3.SS5).
>
> S. Holden, *Exact orbit distance when one spectrum has two points*,
> [Corollary 2](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/ecc57b82bbcb33aa37dd403530669f74bdf2ec30/references/holden-spectral-2026-09-12/SP-09/proof.md#corollary-2).

*Quoted from [FormalConjectures/Paper/UnitaryOrbitAmplification.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/UnitaryOrbitAmplification.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 8 research or textbook statements: 1 open and 7 solved. It also has 14 API statements, counted here but not shown.

## `UnitaryOrbitAmplification.exists_simple_disjoint_spectra_with_matching_gap`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000022&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000022&version=1).

> In every order at least three, two diagonal matrices with simple, disjoint spectra have
> unitary-orbit distance $36$ at every positive copy count. Every permutation of their eigenvalues
> has maximum error strictly greater than $36$ in this normalization.
> [Construction extending Krause's example](https://github.com/frido22/formal-conjectures/blob/7ea730ba676ad249ce5ccb09a32d2955e988f738/AmplificationProof/KrauseExtension.lean#L111-L169).

```lean
theorem exists_simple_disjoint_spectra_with_matching_gap (n : ℕ) :
    ∃ a b : Fin (3 + n) → ℂ, Function.Injective a ∧ Function.Injective b ∧
      (∀ i j, a i ≠ b j) ∧
      (∀ k : ℕ, 0 < k →
        orbitDist (amplify k (Matrix.diagonal a)) (amplify k (Matrix.diagonal b)) = 36) ∧
      ∀ σ : Equiv.Perm (Fin (3 + n)), ∃ i, 36 < ‖a i - b (σ i)‖
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Paper/UnitaryOrbitAmplification.lean, line 248](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/UnitaryOrbitAmplification.lean#L248).

## `UnitaryOrbitAmplification.unitary_orbit_amplification`

Open: stated without proof.

> Marcoux and Zhang, Question 5.4. For normal matrices of order $n\ge 3$, does the
> operator-norm distance between their unitary orbits stay the same after $k\ge 2$ repetitions?

```lean
theorem unitary_orbit_amplification :
    ∀ n ≥ 3, ∀ k ≥ 2, ∀ A B : Mat (Fin n), IsStarNormal A → IsStarNormal B →
      orbitDist (amplify k A) (amplify k B) = orbitDist A B
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Paper/UnitaryOrbitAmplification.lean, line 259](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/UnitaryOrbitAmplification.lean#L259).

## `UnitaryOrbitAmplification.unitary_orbit_amplification.variants.three_spectral_values`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000006&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000006&version=1).

> Finite repetition preserves the orbit distance of two normal matrices when each has at most
> three distinct eigenvalues, with arbitrary multiplicities.
> [Three-eigenvalue statement](https://github.com/frido22/formal-conjectures/blob/4e41c9f7fde66a34126922d1e5828a6c62ccfbd5/AmplificationProof.lean#L31-L36).

```lean
theorem unitary_orbit_amplification.variants.three_spectral_values {n k : ℕ} (hn : 0 < n) (hk : 0 < k)
    (A B : Mat (Fin n)) (hA : IsStarNormal A) (hB : IsStarNormal B)
    (ha : (spectrum ℂ A).ncard ≤ 3) (hb : (spectrum ℂ B).ncard ≤ 3) :
    orbitDist (amplify k A) (amplify k B) = orbitDist A B
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Paper/UnitaryOrbitAmplification.lean, line 269](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/UnitaryOrbitAmplification.lean#L269).

## `UnitaryOrbitAmplification.unitary_orbit_amplification.variants.order_two`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000291](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000291).

> Marcoux and Zhang, Theorem 5.3. Finite repetition preserves the orbit distance of
> two normal matrices of order two.

```lean
theorem unitary_orbit_amplification.variants.order_two (k : ℕ) (hk : 0 < k)
    (A B : Mat (Fin 2)) (hA : IsStarNormal A) (hB : IsStarNormal B) :
    orbitDist (amplify k A) (amplify k B) = orbitDist A B
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Paper/UnitaryOrbitAmplification.lean, line 279](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/UnitaryOrbitAmplification.lean#L279).

## `UnitaryOrbitAmplification.unitary_orbit_amplification.variants.two_spectral_values`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000020&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000020&version=1).

> Holden, Corollary 2. Finite repetition preserves the orbit distance of normal matrices
> when either matrix has at most two distinct eigenvalues.

```lean
theorem unitary_orbit_amplification.variants.two_spectral_values {n k : ℕ} (hn : 0 < n) (hk : 0 < k)
    (A B : Mat (Fin n)) (hA : IsStarNormal A) (hB : IsStarNormal B)
    (h : (spectrum ℂ A).ncard ≤ 2 ∨ (spectrum ℂ B).ncard ≤ 2) :
    orbitDist (amplify k A) (amplify k B) = orbitDist A B
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Paper/UnitaryOrbitAmplification.lean, line 288](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/UnitaryOrbitAmplification.lean#L288).

## `UnitaryOrbitAmplification.unitary_orbit_amplification.variants.selfAdjoint`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000053](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-07-000053).

> Marcoux, Sarkowicz and Zhang, Corollary 3.5. Finite repetition preserves the orbit
> distance of self-adjoint matrices of every positive order.

```lean
theorem unitary_orbit_amplification.variants.selfAdjoint {n k : ℕ} (hn : 0 < n) (hk : 0 < k)
    (A B : Mat (Fin n)) (hA : IsSelfAdjoint A) (hB : IsSelfAdjoint B) :
    orbitDist (amplify k A) (amplify k B) = orbitDist A B
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Paper/UnitaryOrbitAmplification.lean, line 299](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/UnitaryOrbitAmplification.lean#L299).

## `UnitaryOrbitAmplification.unitary_orbit_amplification.variants.strict_decrease`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000291](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000291).

> Marcoux and Zhang, Theorem 5.1. Some pairs of complex matrices have strictly closer
> unitary orbits after a finite repetition.

```lean
theorem unitary_orbit_amplification.variants.strict_decrease :
    ∃ n > 0, ∃ k > 0, ∃ A B : Mat (Fin n),
      orbitDist (amplify k A) (amplify k B) < orbitDist A B
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Paper/UnitaryOrbitAmplification.lean, line 308](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/UnitaryOrbitAmplification.lean#L308).

## `UnitaryOrbitAmplification.unitary_orbit_amplification.variants.order_four_bound`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000067](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000067).

> The orbit distance of two normal matrices of order four is at most $\sqrt{2}$ times their
> orbit distance after any positive number of repetitions.

```lean
theorem unitary_orbit_amplification.variants.order_four_bound (k : ℕ) (hk : 0 < k)
    (A B : Mat (Fin 4)) (hA : IsStarNormal A) (hB : IsStarNormal B) :
    orbitDist A B ≤ Real.sqrt 2 * orbitDist (amplify k A) (amplify k B)
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [47 Operator theory](../../by-subject/part-02/47-operator-theory/README.md). Declared in [FormalConjectures/Paper/UnitaryOrbitAmplification.lean, line 317](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/UnitaryOrbitAmplification.lean#L317).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/UnitaryOrbitAmplification.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/UnitaryOrbitAmplification.lean)
