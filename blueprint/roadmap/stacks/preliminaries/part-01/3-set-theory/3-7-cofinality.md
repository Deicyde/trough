---
declaration: section
origin: cited
lean: Ordinal.exists_factorization_of_mk_lt_cof
statement: formalized
proof: formalized
---

# 3.7 Cofinality

Section 3.7 of the Stacks Project, [Tag 000E](https://stacks.math.columbia.edu/tag/000E). 1 tag here is carried by 1 declaration of the repository (in StacksFrontier), quoted below from [AxiomMath/Stacks](https://github.com/AxiomMath/Stacks) at commit [0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e).

## Tag 05N2, a lemma

[Tag 05N2](https://stacks.math.columbia.edu/tag/05N2) in the Stacks Project.

**`Ordinal.exists_factorization_of_mk_lt_cof`**, a theorem in StacksFrontier (drafted, not yet reviewed), declared in [StacksFrontier/SetTheory/Cardinal/Cofinality.lean, line 54](https://github.com/AxiomMath/Stacks/blob/0fda22615cc667db43a1f335ab21abba659c976e/StacksFrontier/SetTheory/Cardinal/Cofinality.lean#L54).

> **Stacks 05N2.** Let `β` be an ordinal and `(F_α)_{α < β}` an ordinal-indexed direct
> system with colimit `DirectLimit F f` and canonical maps `ι_α : F_α → DirectLimit F f`,
> `x ↦ ⟦⟨α, x⟩⟧`. Let `S` be a set and `φ : S → DirectLimit F f` a function. If the
> cofinality of `β` exceeds the cardinality of `S`, then `φ` factors through a single stage:
> there are an `α < β` and a `φ_α : S → F_α` with `ι_α ∘ φ_α = φ`.

```lean
theorem exists_factorization_of_mk_lt_cof {β : Ordinal.{u}}
    {F : {α : Ordinal.{u} // α < β} → Type u}
    {T : ∀ ⦃i j : {α : Ordinal.{u} // α < β}⦄, i ≤ j → Sort v}
    (f : ∀ i j (h : i ≤ j), T h)
    [∀ ⦃i j : {α : Ordinal.{u} // α < β}⦄ (h : i ≤ j), FunLike (T h) (F i) (F j)]
    [DirectedSystem F (f · · ·)]
    {S : Type u} (φ : S → DirectLimit F f)
    (hcof : Cardinal.mk S < β.cof) :
    ∃ (i : {α : Ordinal.{u} // α < β}) (φi : S → F i),
      (fun s => (⟦⟨i, φi s⟩⟧ : DirectLimit F f)) = φ
```

## Depends on

No dependencies are recorded: this chapter reads the repository's source text without running Lean, which edges between declarations need.

## Sources

- [Section 3.7, Tag 000E](https://stacks.math.columbia.edu/tag/000E)
- [AxiomMath/Stacks at 0fda2261](https://github.com/AxiomMath/Stacks/tree/0fda22615cc667db43a1f335ab21abba659c976e)
