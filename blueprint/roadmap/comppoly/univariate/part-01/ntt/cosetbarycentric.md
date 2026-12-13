---
catalog: module
lean: CompPoly.CPolynomial.NTT.Domain.cosetNode, CompPoly.CPolynomial.NTT.Domain.cosetNode_pow_n, CompPoly.CPolynomial.NTT.Domain.cosetNode_injective, CompPoly.CPolynomial.NTT.Domain.cosetNodal_eq, CompPoly.CPolynomial.NTT.Domain.natCast_n_ne_zero, CompPoly.CPolynomial.NTT.Domain.cosetNodalWeight_eq, CompPoly.CPolynomial.NTT.Domain.aeval_eq_cosetBarycentric
statement: formalized
proof: formalized
---

# Barycentric evaluation from a coset into an extension field

`CompPoly.Univariate.NTT.CosetBarycentric`, in [CompPoly/Univariate/NTT/CosetBarycentric.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTT/CosetBarycentric.lean), by Gregor Mitscha-Baude.

> A polynomial `p` over `F` of degree below `n` is determined by its values on the coset `s · H` of
> the order-`n` subgroup `H = ⟨ω⟩`. At any point `z` of an extension field `E` outside the coset,
>
> `p(z) = (zⁿ - sⁿ) / (n sⁿ) · ∑ᵢ (s ωⁱ) / (z - s ωⁱ) · p(s ωⁱ)`.
>
> This is the formula of Plonky3's `interpolate_coset`. The nodal polynomial of the coset is
> `Xⁿ - sⁿ`, so the barycentric weight of the node `x = s ωⁱ` is `x / (n sⁿ)`.
>
> ## Main results
>
> * `NTT.Domain.cosetNodal_eq`: the nodal polynomial of the coset, over `E`, is `Xⁿ - sⁿ`.
> * `NTT.Domain.cosetNodalWeight_eq`: the barycentric weight of `s ωⁱ` is `s ωⁱ / (n sⁿ)`.
> * `NTT.Domain.aeval_eq_cosetBarycentric`: the evaluation formula.

`CompPoly.CPolynomial.NTT.Domain.cosetNode` (definition, [line 40](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTT/CosetBarycentric.lean#L40))

> The coset node `s ωⁱ`, mapped into `E`.

```lean
def cosetNode (D : Domain F) (s : F) (i : D.Idx) : E
```

`CompPoly.CPolynomial.NTT.Domain.cosetNode_pow_n` (theorem, [line 42](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTT/CosetBarycentric.lean#L42))

```lean
theorem cosetNode_pow_n (D : Domain F) (s : F) (i : D.Idx) :
    (D.cosetNode s i : E) ^ D.n = algebraMap F E s ^ D.n
```

`CompPoly.CPolynomial.NTT.Domain.cosetNode_injective` (theorem, [line 46](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTT/CosetBarycentric.lean#L46))

```lean
theorem cosetNode_injective (D : Domain F) {s : F} (hs : s ≠ 0) :
    Function.Injective (D.cosetNode s : D.Idx → E)
```

`CompPoly.CPolynomial.NTT.Domain.cosetNodal_eq` (theorem, [line 51](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTT/CosetBarycentric.lean#L51))

> The nodal polynomial of a coset of the order-`n` subgroup is `Xⁿ - sⁿ`.

```lean
theorem cosetNodal_eq (D : Domain F) {s : F} (hs : s ≠ 0) :
    Lagrange.nodal Finset.univ (D.cosetNode s : D.Idx → E) =
      Polynomial.X ^ D.n - Polynomial.C (algebraMap F E s ^ D.n)
```

`CompPoly.CPolynomial.NTT.Domain.natCast_n_ne_zero` (theorem, [line 70](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTT/CosetBarycentric.lean#L70))

> `n` is invertible in `E`.

```lean
theorem natCast_n_ne_zero (D : Domain F) : ((D.n : ℕ) : E) ≠ 0
```

`CompPoly.CPolynomial.NTT.Domain.cosetNodalWeight_eq` (theorem, [line 75](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTT/CosetBarycentric.lean#L75))

> The barycentric weight of the coset node `x = s ωⁱ` is `x / (n sⁿ)`.

```lean
theorem cosetNodalWeight_eq (D : Domain F) {s : F} (hs : s ≠ 0) (i : D.Idx) :
    Lagrange.nodalWeight Finset.univ (D.cosetNode s : D.Idx → E) i =
      D.cosetNode s i * ((D.n : E) * algebraMap F E s ^ D.n)⁻¹
```

`CompPoly.CPolynomial.NTT.Domain.aeval_eq_cosetBarycentric` (theorem, [line 93](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTT/CosetBarycentric.lean#L93))

> **Barycentric evaluation on a coset.** A polynomial of degree below `n` evaluates at a point
> `z` of the extension field outside the coset as `(zⁿ - sⁿ) / (n sⁿ) · ∑ᵢ xᵢ / (z - xᵢ) · p(xᵢ)`,
> where `xᵢ = s ωⁱ`.

```lean
theorem aeval_eq_cosetBarycentric (D : Domain F) {s : F} (hs : s ≠ 0) (p : F[X])
    (hp : p.degree < D.n) (z : E) (hz : z ^ D.n ≠ algebraMap F E s ^ D.n) :
    Polynomial.aeval z p =
      (z ^ D.n - algebraMap F E s ^ D.n) * ((D.n : E) * algebraMap F E s ^ D.n)⁻¹ *
        ∑ i : D.Idx, D.cosetNode s i * (z - D.cosetNode s i)⁻¹ *
          algebraMap F E (p.eval (s * D.node i))
```

## Depends on

- [NTT Domain](domain.md)

## Proof depends on

- [Barycentric Interpolation on an NTT Domain](barycentric.md)

## Sources

- [CompPoly/Univariate/NTT/CosetBarycentric.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Univariate/NTT/CosetBarycentric.lean)
- [Declaration ledger](../../../../../sources/comppoly/CompPoly.Univariate.NTT.CosetBarycentric.json)
