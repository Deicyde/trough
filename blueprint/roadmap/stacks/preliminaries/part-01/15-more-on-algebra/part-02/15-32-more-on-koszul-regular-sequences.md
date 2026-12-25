---
declaration: section
origin: cited
lean: Cech.cechComplex_homology_isZero_of_isKoszulRegular, Koszul.exists_affineBlowup_algEquiv_mvPolynomial_quotient_of_isH1Regular
statement: formalized
proof: formalized
---

# 15.32 More on Koszul regular sequences

Section 15.32 of the Stacks Project, [Tag 0CEN](https://stacks.math.columbia.edu/tag/0CEN). 2 tags here are carried by 2 declarations of the repository (all in StacksFrontier), quoted below from [AxiomMath/Stacks](https://github.com/AxiomMath/Stacks) at commit [d759079e](https://github.com/AxiomMath/Stacks/tree/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e).

## Tag 0G6L, a lemma

[Tag 0G6L](https://stacks.math.columbia.edu/tag/0G6L) in the Stacks Project.

**`Cech.cechComplex_homology_isZero_of_isKoszulRegular`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Cech/KoszulResolution.lean, line 184](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/RingTheory/Cech/KoszulResolution.lean#L184).

> The extended alternating Čech complex of a Koszul-regular sequence has zero cohomology in
> every degree other than the length of the sequence.

```lean
public theorem cechComplex_homology_isZero_of_isKoszulRegular
    {R : Type u} [CommRing R] {r : ℕ} (f : Fin r → R) (hf : Koszul.IsKoszulRegular f)
    (p : ℕ) (hp : p ≠ r) :
    CategoryTheory.Limits.IsZero ((Cech.cechComplex f R).homology p)
```

## Tag 0BIQ, a lemma

[Tag 0BIQ](https://stacks.math.columbia.edu/tag/0BIQ) in the Stacks Project.

**`Koszul.exists_affineBlowup_algEquiv_mvPolynomial_quotient_of_isH1Regular`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/RingTheory/Koszul/Blowup.lean, line 199](https://github.com/AxiomMath/Stacks/blob/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e/StacksFrontier/RingTheory/Koszul/Blowup.lean#L199).

> **Stacks Project, Tag 0BIQ.** The affine blowup algebra associated to an `H₁`-regular
> sequence is the polynomial algebra on the ratios of the remaining terms by the first term,
> modulo the evident linear relations.

```lean
public theorem exists_affineBlowup_algEquiv_mvPolynomial_quotient_of_isH1Regular
    {R : Type u} [CommRing R] {n : ℕ} (f : Fin (n + 1) → R)
    (hf : Koszul.IsH1Regular f) :
    Nonempty
      (affineBlowupAlgebraAway (Ideal.span (Set.range f)) (f 0) ≃ₐ[R]
        MvPolynomial (Fin n) R ⧸
          Ideal.span
            (Set.range fun i : Fin n ↦
              MvPolynomial.C (f 0) * MvPolynomial.X i - MvPolynomial.C (f i.succ)))
```

## Depends on

No dependencies are recorded: this chapter reads the repository's source text without running Lean, which edges between declarations need.

## Sources

- [Section 15.32, Tag 0CEN](https://stacks.math.columbia.edu/tag/0CEN)
- [AxiomMath/Stacks at d759079e](https://github.com/AxiomMath/Stacks/tree/d759079eeb1f37f8ae49e7c725b6b6838ac64a9e)
