---
catalog: module
lean: Cslib.Logic.Modal.Proposition.Context.dynDiamond, Cslib.Logic.Modal.Proposition.unary_triangle_eq_dynDiamond, Cslib.Logic.Modal.Satisfies.dynDiamond_iff_exists, Cslib.Logic.Modal.Satisfies.dynBox_iff_forall, Cslib.Logic.Modal.Satisfies.dynBox_dynDiamond_diagonalInverse₁, Cslib.Logic.Modal.Satisfies.dynBox_dynDiamond_diagonalInverse₂, Cslib.Logic.Modal.Satisfies.unary_dual
statement: formalized
proof: formalized
---

# Unary Modal Logic

`Cslib.Logics.Modal.Unary.Basic`, in [Cslib/Logics/Modal/Unary/Basic.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Modal/Unary/Basic.lean), by Fabrizio Montesi.

`Cslib.Logic.Modal.Proposition.Context.dynDiamond` (definition, [line 24](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Modal/Unary/Basic.lean#L24))

> Context constructor for the dynamic diamond modality.

```lean
def Proposition.Context.dynDiamond (c : Context τ Atom) (a : τ.A) : Context τ Atom
```

`Cslib.Logic.Modal.Proposition.unary_triangle_eq_dynDiamond` (theorem, [line 28](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Modal/Unary/Basic.lean#L28))

```lean
theorem Proposition.unary_triangle_eq_dynDiamond {a : τ.A}
    (φs : PropositionMap τ a Atom) : (Δ[a]φs) = d⟨a⟩(φs default)
```

`Cslib.Logic.Modal.Satisfies.dynDiamond_iff_exists` (theorem, [line 34](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Modal/Unary/Basic.lean#L34))

```lean
theorem Satisfies.dynDiamond_iff_exists {m : Model World τ Atom}
    {φ : Proposition τ Atom} : ⇓Modal[m,w ⊨ d⟨a⟩φ] ↔
      ∃ w', m.toFrame.diagonal a w w' ∧ ⇓Modal[m,w' ⊨ φ]
```

`Cslib.Logic.Modal.Satisfies.dynBox_iff_forall` (theorem, [line 39](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Modal/Unary/Basic.lean#L39))

```lean
theorem Satisfies.dynBox_iff_forall {m : Model World τ Atom} {φ : Proposition τ Atom} :
    ⇓Modal[m,w ⊨ d[a]φ] ↔ ∀ w', m.toFrame.diagonal a w w' → ⇓Modal[m,w' ⊨ φ]
```

`Cslib.Logic.Modal.Satisfies.dynBox_dynDiamond_diagonalInverse₁` (theorem, [line 43](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Modal/Unary/Basic.lean#L43))

> If two operators `op₁` and `op₂` have inverse diagonal relations, then `φ → d[op₁](d⟨op₂⟩φ)`.

```lean
theorem Satisfies.dynBox_dynDiamond_diagonalInverse₁ {m : Model World τ Atom}
    {op₁ op₂ : τ.A} [m.toFrame.DiagonalInverse op₁ op₂] {φ : Proposition τ Atom} :
    ⇓Modal[m,w ⊨ φ → d[op₁](d⟨op₂⟩φ)]
```

`Cslib.Logic.Modal.Satisfies.dynBox_dynDiamond_diagonalInverse₂` (theorem, [line 49](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Modal/Unary/Basic.lean#L49))

> If two operators `op₁` and `op₂` have inverse diagonal relations, then `φ → d[op₂](d⟨op₁⟩φ)`.

```lean
theorem Satisfies.dynBox_dynDiamond_diagonalInverse₂ {m : Model World τ Atom}
    {op₁ op₂ : τ.A} [m.toFrame.DiagonalInverse op₁ op₂] {φ : Proposition τ Atom} :
    ⇓Modal[m,w ⊨ φ → d[op₂](d⟨op₁⟩φ)]
```

`Cslib.Logic.Modal.Satisfies.unary_dual` (theorem, [line 56](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Modal/Unary/Basic.lean#L56))

> The dual axiom (reformulated for unary modal logic).

```lean
theorem Satisfies.unary_dual (f : Frame World τ) {a : τ.A} {φ : Proposition τ Atom} :
    Axiom f⇓(d⟨a⟩φ ↔ ¬d[a]¬φ)
```

## Depends on

- [Logical Equivalence in Modal Logic](../logicalequivalence.md)

## Sources

- [Cslib/Logics/Modal/Unary/Basic.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Logics/Modal/Unary/Basic.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Logics.Modal.Unary.Basic.json)
