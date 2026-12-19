---
catalog: module
lean: CompPoly.GuruswamiSudan.gsCore
statement: formalized
proof: formalized
---

# Guruswami-Sudan Core

`CompPoly.Bivariate.GuruswamiSudan.Core`, in [CompPoly/Bivariate/GuruswamiSudan/Core.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Bivariate/GuruswamiSudan/Core.lean), by Valerii Huhnin.

> End-to-end executable CompPoly Guruswami-Sudan polynomial core, following the
> interpolation-and-root-finding decomposition of [GS99].
>
> ## References
>
> * [Guruswami, V., and Sudan, M., *Improved decoding of Reed-Solomon and
>     algebraic-geometry codes*][GS99]

`CompPoly.GuruswamiSudan.gsCore` (definition, [line 29](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Bivariate/GuruswamiSudan/Core.lean#L29))

> Run interpolation, then bounded-degree root finding, using explicit backends.

```lean
def gsCore {F : Type*} [Field F] [BEq F] [LawfulBEq F] [DecidableEq F]
    (points : Array (Prod F F))
    (interpContext : GSInterpContext F)
    (rootContext : GSRootContext F)
    (params : GSInterpParams) : Array (CPolynomial F)
```

## Depends on

- [Guruswami-Sudan Backend Contexts](context.md)

## Sources

- [CompPoly/Bivariate/GuruswamiSudan/Core.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Bivariate/GuruswamiSudan/Core.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Bivariate.GuruswamiSudan.Core.json)
