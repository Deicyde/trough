---
catalog: module
lean: BF64.ext2Poly, BF64.ext2Poly_natDegree, BF64.ext2Poly_degree, BF64.ext2Poly_monic, BF64.ext2TraceIter, BF64.ext2TraceIter_eq, BF64.ext2_x_mul_inv, BF64.ext2TraceIter_inv_sq, BF64.trace_sq_add_self, BF64.ext2Poly_no_root, BF64.ext2Poly_irreducible, BF64.ext2Params, BF64.ext2Params_d, BF64.ext2Params_q, BF64.ext2Params_poly, BF64.Ext2, BF64.ext2Gen, BF64.ext2Gen_eq_gen, BF64.toQuot_ext2Gen, BF64.aeval_ext2Gen, BF64.ext2Gen_sq, BF64.nat_card_ext2, BF64.card_ext2
statement: formalized
proof: formalized
---

# The degree-2 extension of `GF(2^64)`

`CompPoly.Fields.Binary.BF64.Ext2`, in [CompPoly/Fields/Binary/BF64/Ext2.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean), by CompPoly Contributors.

> ```text
> GF(2^64)[y] / (y^2 + x·y + 1),   giving GF(2^128)
> ```
>
> Here `x` is the polynomial-basis element of `BF64`, the word `0x2`. An element is
> `c0 + c1 * y` with each coefficient in `BF64`. The carrier comes from the computable extension
> framework in `CompPoly/Fields/Extension/`. Its coefficient vector is `Vector BF64 2`, with the
> limbs ordered as `c0` and `c1`. This is the field `E` of leanVM (`formal/Statement/Field.lean`
> in <https://github.com/leanEthereum/leanVM>): `ext2Params` has the same degree, lower
> coefficients `#v[1, x]` and base cardinality `2 ^ 64` as leanVM's `eParams`.
>
> At degree two the framework compiles a product to Karatsuba (`Ext.mulQuad`, five `BF64`
> multiplications) and the field inverse to the norm formula (`Ext.invQuad`, six `BF64`
> multiplications and one `BF64` inverse). This module therefore needs no fast path of its own.
>
> ## Main definitions
>
> * `ext2Poly` — the modulus `y^2 + x·y + 1` over `BF64`.
> * `ext2Params` — its `CompPoly.Extension.ExtensionParams`.
> * `Ext2` — the extension field itself.
>
> ## Main statements
>
> * `ext2Poly_irreducible` — the quadratic is irreducible over `BF64`.
> * `ext2Params_poly` — the coefficient vector `#v[1, x]` denotes that quadratic.
> * `nat_card_ext2` — `Nat.card Ext2 = 2 ^ 128`.
>
> ## Implementation notes
>
> A quadratic is irreducible exactly when it has no root. The substitution `y = x·t` turns a root
> of `y^2 + x·y + 1` into a solution of `t^2 + t = x⁻²`. In characteristic two the absolute trace
> `Tr(s) = ∑_{i < 64} s^(2^i)` vanishes on every `t^2 + t`, and the kernel evaluates
> `Tr(x⁻²) = 1`, so no root exists. The two kernel checks use `decide +kernel` on `BF64`
> multiplication. The argument and its proof follow `formal/Statement/Lemmas/FieldModulus.lean` of
> leanVM.
>
> `ext2Params_poly` ties the coefficient vector `#v[1, x]` to `y^2 + x·y + 1`. A wrong vector
> would still compile and give a different ring, so
> `tests/CompPolyTests/Fields/Binary/BF64/Ext2.lean` also checks reference products computed
> outside Lean.

> ## The defining quadratic

`BF64.ext2Poly` (definition, [line 67](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L67))

> The extension modulus `y^2 + x·y + 1` over `GF(2^64)`, with `x` the word `0x2`.

```lean
noncomputable def ext2Poly : Polynomial BF64
```

`BF64.ext2Poly_natDegree` (theorem, [line 70](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L70))

> The quadratic has degree `2`.

```lean
theorem ext2Poly_natDegree : ext2Poly.natDegree = 2
```

`BF64.ext2Poly_degree` (theorem, [line 74](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L74))

> `ext2Poly_natDegree` in `degree` form.

```lean
theorem ext2Poly_degree : ext2Poly.degree = (2 : ℕ)
```

`BF64.ext2Poly_monic` (theorem, [line 78](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L78))

> The quadratic is monic, as the extension framework requires.

```lean
theorem ext2Poly_monic : ext2Poly.Monic
```

> ## Irreducibility
>
> Write `s = x⁻²`. A root `a` of `y^2 + x·y + 1` gives `t = a·x⁻¹` with `t^2 + t = s`. The
> absolute trace `Tr(r) = ∑_{i < 64} r^(2^i)` is additive with `Tr(r^2) = Tr(r)`, so
> `Tr(t^2 + t) = t^(2^64) + t = 0`. The kernel computes `Tr(s) = 1`, a contradiction.

`BF64.ext2TraceIter` (definition, [line 90](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L90))

> `n` terms of the trace sum `∑ t^(2^i)`, added to `acc` by repeated squaring. This is the form
> the kernel evaluates.

```lean
def ext2TraceIter : ℕ → BF64 → BF64 → BF64
```

`BF64.ext2TraceIter_eq` (theorem, [line 95](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L95))

> `ext2TraceIter` computes the partial trace sum.

```lean
theorem ext2TraceIter_eq (n : ℕ) (t acc : BF64) :
    ext2TraceIter n t acc = acc + ∑ i ∈ Finset.range n, t ^ 2 ^ i
```

`BF64.ext2_x_mul_inv` (theorem, [line 106](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L106))

> `x⁻¹ = x^63 + x^3 + x^2 + 1`, since `x^64 + x^4 + x^3 + x = 1` modulo the base polynomial.

```lean
theorem ext2_x_mul_inv :
    ofBitVec 0x2 * ofBitVec 0x800000000000000D = 1
```

`BF64.ext2TraceIter_inv_sq` (theorem, [line 111](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L111))

> The absolute trace of `x⁻²` is one.

```lean
theorem ext2TraceIter_inv_sq :
    ext2TraceIter 64 (ofBitVec 0x800000000000000D * ofBitVec 0x800000000000000D) 0 = 1
```

`BF64.trace_sq_add_self` (theorem, [line 117](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L117))

> In characteristic two the trace of `t^2 + t` vanishes: the sum telescopes to
> `t^(2^64) + t = 0`.

```lean
theorem trace_sq_add_self (t : BF64) : ∑ i ∈ Finset.range 64, (t ^ 2 + t) ^ 2 ^ i = 0
```

`BF64.ext2Poly_no_root` (theorem, [line 140](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L140))

> The quadratic has no root in `GF(2^64)`.
>
> A root `a` gives `t = a·x⁻¹` with `t^2 + t = x⁻²`. The trace of the left side is zero
> (`trace_sq_add_self`), and the kernel computes the trace of the right side to be one.

```lean
theorem ext2Poly_no_root (a : BF64) : ¬ext2Poly.IsRoot a
```

`BF64.ext2Poly_irreducible` (theorem, [line 161](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L161))

> The quadratic `y^2 + x·y + 1` is irreducible over `GF(2^64)`.

```lean
theorem ext2Poly_irreducible : Irreducible ext2Poly
```

> ## The extension field

`BF64.ext2Params` (definition, [line 171](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L171))

> Parameters of `GF(2^64)[y] / (y^2 + x·y + 1)`: degree two, with lower coefficients
> `(1, x)` encoding `x·y + 1` below the leading `y^2`.

```lean
def ext2Params : ExtensionParams BF64
```

`BF64.ext2Params_d` (theorem, [line 181](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L181))

> The extension has degree two.

```lean
theorem ext2Params_d : ext2Params.d = 2
```

`BF64.ext2Params_q` (theorem, [line 183](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L183))

> The base field has `2 ^ 64` elements.

```lean
theorem ext2Params_q : ext2Params.q = 2 ^ 64
```

`BF64.ext2Params_poly` (theorem, [line 186](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L186))

> The parameters' defining polynomial is the quadratic.

```lean
theorem ext2Params_poly : ext2Params.poly = ext2Poly
```

`BF64.Ext2` (abbreviation, [line 203](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L203))

> `GF(2^128)`, the degree-two extension `GF(2^64)[y] / (y^2 + x·y + 1)`.
>
> Its coefficient vector has two limbs representing `c0 + c1 * y` in that order.

```lean
abbrev Ext2 : Type
```

`BF64.ext2Gen` (definition, [line 210](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L210))

> The adjoined root `y` of `y^2 + x·y + 1`, as an element of `Ext2`.

```lean
def ext2Gen : Ext2
```

`BF64.ext2Gen_eq_gen` (theorem, [line 218](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L218))

> `ext2Gen` is the framework's `Ext.gen`.
>
> Deliberately **not** `@[simp]`: as a rewrite it fires before `ext2Gen_sq` can match, which
> would knock that lemma out of the simp set.

```lean
theorem ext2Gen_eq_gen : ext2Gen = Ext.gen
```

`BF64.toQuot_ext2Gen` (theorem, [line 221](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L221))

> `ext2Gen` maps to the adjoined root of the specification.

```lean
theorem toQuot_ext2Gen : Ext.toQuot ext2Gen = Ext.rt ext2Params
```

`BF64.aeval_ext2Gen` (theorem, [line 224](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L224))

> `ext2Gen` is a root of `y^2 + x·y + 1`, in the form `aeval` expects.

```lean
theorem aeval_ext2Gen : aeval ext2Gen ext2Params.poly = 0
```

`BF64.ext2Gen_sq` (theorem, [line 227](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L227))

> **The defining relation**: the adjoined root satisfies `y^2 = x·y + 1`.

```lean
theorem ext2Gen_sq : ext2Gen ^ 2 = Ext.ofBase (ofBitVec 0x2) * ext2Gen + 1
```

`BF64.nat_card_ext2` (theorem, [line 235](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L235))

> `Ext2` has `2 ^ 128` elements, independently of an enumeration.

```lean
theorem nat_card_ext2 : Nat.card Ext2 = 2 ^ 128
```

`BF64.card_ext2` (theorem, [line 241](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean#L241))

> Any enumeration of `Ext2` has `2 ^ 128` elements.

```lean
theorem card_ext2 [Fintype Ext2] : Fintype.card Ext2 = 2 ^ 128
```

## Depends on

- [The computable `GF(2^64)` carrier](impl.md)
- [The field structure on an extension](../../extension/field.md)

## Sources

- [CompPoly/Fields/Binary/BF64/Ext2.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Binary/BF64/Ext2.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Fields.Binary.BF64.Ext2.json)
