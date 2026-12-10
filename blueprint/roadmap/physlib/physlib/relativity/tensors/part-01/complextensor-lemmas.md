---
declaration: module
origin: cited
lean: complexLorentzTensor.antiSymm_contr_symm
statement: formalized
proof: formalized
---

# Physlib.Relativity.Tensors.ComplexTensor.Lemmas

The module `Physlib.Relativity.Tensors.ComplexTensor.Lemmas`, [Physlib/Relativity/Tensors/ComplexTensor/Lemmas.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/ComplexTensor/Lemmas.lean): 1 declaration, none with a docstring.

## Lemmas related to complex Lorentz tensors.

**`complexLorentzTensor.antiSymm_contr_symm`**, a lemma, [line 28](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/ComplexTensor/Lemmas.lean#L28).

```lean
lemma antiSymm_contr_symm {A : ℂT[.up, .up]} {S : ℂT[.down, .down]}
    (hA : {A | μ ν = - (A | ν μ)}ᵀ) (hs : {S | μ ν = S | ν μ}ᵀ) :
    {A | μ ν ⊗ S | μ ν = - A | μ ν ⊗ S | μ ν}ᵀ
```

## Depends on

- [Physlib.Relativity.Tensors.ComplexTensor.Basic](complextensor-basic.md)

## Sources

- [Physlib/Relativity/Tensors/ComplexTensor/Lemmas.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Relativity/Tensors/ComplexTensor/Lemmas.lean)
