---
declaration: section
origin: cited
lean: Stacks.LocalCohomology.UniformityIII.DualSituation.exists_sum_powQuotSmul, Stacks.LocalCohomology.UniformityIII.exists_sum_powQuotSmul_blowup
statement: formalized
proof: formalized
---

# 115.4 Obsolete algebra lemmas

Section 115.4 of the Stacks Project, [Tag 088X](https://stacks.math.columbia.edu/tag/088X). 1 tag here is carried by 2 declarations of the repository (all in StacksFrontier), quoted below from [AxiomMath/Stacks](https://github.com/AxiomMath/Stacks) at commit [0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e).

## Tag 0GAC, a lemma

[Tag 0GAC](https://stacks.math.columbia.edu/tag/0GAC) in the Stacks Project.

**`Stacks.LocalCohomology.UniformityIII.DualSituation.exists_sum_powQuotSmul`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/LocalCohomology/BitUniformityIII/DivisibleMaps.lean, line 355](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/LocalCohomology/BitUniformityIII/DivisibleMaps.lean#L355). The attribute's comment: “with max(d, 1) in place of d, since at d = 0 the source's own argument reaches only level n - 2c while the source states n - c; its one open input is the level-(n-2c) section σ' of p^*(M^∨) produced by factoring through can, hypothesis `hσ`”.

> **Stacks Project, Tag 0GAC.** With `q₀ = q(S)` and `d = d(S)`, let `M` be an
> `(A, n, c)`-module and `φ : M → Iⁿ/I^{2n}` an `A`-linear map. Write `D = max(d, 1)` and assume
> `n ≥ q₀ + (1 + D)c` and `n ≥ (2 + D)c`. Then the composition
>
> `M --φ--> Iⁿ/I^{2n} → I^{n-(1+D)c}/I^{2n-(1+D)c}`
>
> is of the form `∑ aᵢψᵢ` with `aᵢ ∈ I^c` and `ψᵢ : M → I^{n-(2+D)c}/I^{2n-(2+D)c}`.
>
> The levels are carried as parameters so that no truncated subtraction appears in a type:
> `k + 1 = D`, `g + c = f`, `f + kc = e` and `e + 2c = n`, so that `f = n - (1 + D)c`,
> `g = n - (2 + D)c` and `e = n - 2c`; the two numerical hypotheses of the source are the
> existence of `g` as a natural number (`n ≥ (2 + D)c`) and `q₀ ≤ f` (`n ≥ q₀ + (1 + D)c`).
>
> **Deviation from the source, at `d = 0`.** The source writes `d` where this statement writes
> `D = max(d, 1)`, and adds for `d = 0` the hypothesis `n ≥ q₀ + 2c`. For `d ≥ 1` the two agree
> exactly. For `d = 0` the source's own argument does not reach the level it asserts: it produces
> `σ'` at level `n - 2c` — the cost of factoring through `can : p^*(M^∨) → (p^*M)^∨`, whose
> kernel and cokernel are supported on `Y_c`, and which is independent of `d` — and then applies
> clause (4) of Tag 0GAA at that level, which gives no further drop, so the argument ends at
> `n - 2c` while the statement asserts `n - (1 + 0)c = n - c`, a discrepancy of `c` in the wrong
> direction. The source's extra hypothesis `n ≥ q₀ + 2c` for `d = 0` is precisely what makes
> clause (4) applicable at `n - 2c`, which corroborates that `n - 2c` is the level reached. So
> for `d = 0` the levels stated here are the ones the argument supports, namely the `d = 1`
> numbers `2c` and `3c`; the hypothesis `n ≥ 3c` this needs is not implied by the source's `d = 0`
> hypotheses and is therefore part of `n ≥ (2 + D)c` above. Twisting the identity proved here
> down by `c` recovers the source's numbering, so the source's `d = 0` form is strictly stronger
> than what its argument establishes.
>
> **The one open input.** The level-`(n - 2c)` section `σ'` is a hypothesis, not a conclusion:
> producing it is the duality step of the source, which rests on the kernel and cokernel of `can`
> being scheme-theoretically supported on `Y_c` — a statement about the blowup situation that
> `Stacks.SheafOfModules.PullbackDual` (Tag 0GAB) explicitly does not prove. Everything after it
> is derived: the `(d-1)c` drop is Tag 0GAA clause (5) for `d ≥ 2` and clause (4) for `d ≤ 1`
> (`exists_ev_secM_eq`), and the passage from the resulting element of `I^f ⊗_A M^∨` to the sum
> `∑ aᵢψᵢ` is `ev_secM_mem_divisibleMaps`.

```lean
theorem exists_sum_powQuotSmul (M : ANCModule I n c)
    (φ : resModule I n M.val →ₗ[A] powQuot I n n) {g f e k : ℕ}
    (hgf : g + c = f) (hk : max S.d 1 = k + 1) (he : f + k * c = e) (hen : e + 2 * c = n)
    (hq : S.q₀ ≤ f) (σ' : S.H M.dual 0 (e : ℤ))
    (hσ : S.ev M e (hq.trans (Nat.le.intro he)) σ' =
      (powQuotLe I (Nat.le.intro hen)).comp φ) :
    ∃ (N : ℕ) (a : Fin N → A) (ha : ∀ i, a i ∈ I ^ c)
      (ψ : Fin N → (resModule I n M.val →ₗ[A] powQuot I g n)),
      (powQuotLe I ((Nat.le.intro he).trans (Nat.le.intro hen))).comp φ =
        ∑ i, (powQuotSmul I (ha i) hgf).comp (ψ i)
```

**`Stacks.LocalCohomology.UniformityIII.exists_sum_powQuotSmul_blowup`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/AlgebraicGeometry/LocalCohomology/BitUniformityIII/DivisibleMapsBlowup.lean, line 66](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/AlgebraicGeometry/LocalCohomology/BitUniformityIII/DivisibleMapsBlowup.lean#L66).

> Let `A` be a Noetherian ring, `I ⊆ A` an ideal, `q₀ = q(S)` and `d = d(S)` the integers
> attached to the blowing up of `Spec(A)` in `I` (`qS I` and `fibreDim I`), `M` an
> `(A, n, c)`-module and `φ : M → Iⁿ/I^{2n}` an `A`-linear map. If `n ≥ q₀ + (1 + d)c` and
> `n ≥ (2 + d)c`, then the composition `M → Iⁿ/I^{2n} → I^{n-(1+d)c}/I^{2n-(1+d)c}` is of the
> form `∑ aᵢψᵢ` with `aᵢ ∈ I^c` and `ψᵢ : M → I^{n-(2+d)c}/I^{2n-(2+d)c}`. No hypothesis
> `n ≥ q₀ + 2c` is imposed when `d = 0`.

```lean
theorem exists_sum_powQuotSmul_blowup {n c : ℕ} (M : ANCModule I n c)
    (φ : resModule I n M.val →ₗ[A] powQuot I n n)
    (hn₁ : qS I + (1 + fibreDim I) * c ≤ n) (hn₂ : (2 + fibreDim I) * c ≤ n) :
    ∃ (N : ℕ) (a : Fin N → A) (ha : ∀ i, a i ∈ I ^ c)
      (ψ : Fin N → (resModule I n M.val →ₗ[A] powQuot I (n - (2 + fibreDim I) * c) n)),
      (powQuotLe I (Nat.sub_le n ((1 + fibreDim I) * c))).comp φ =
        ∑ i, (powQuotSmul I (ha i) (show n - (2 + fibreDim I) * c + c =
          n - (1 + fibreDim I) * c by
            have := two_add_mul_eq (fibreDim I) c; omega)).comp (ψ i)
```

## Depends on

No dependencies are recorded: this chapter reads the repository's source text without running Lean, which edges between declarations need.

## Sources

- [Section 115.4, Tag 088X](https://stacks.math.columbia.edu/tag/088X)
- [AxiomMath/Stacks at 0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e)
