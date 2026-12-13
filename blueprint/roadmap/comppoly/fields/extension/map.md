---
catalog: module
lean: CompPoly.Extension.irreducible_map_ringEquiv, CompPoly.Extension.ExtensionParams.map, CompPoly.Extension.ExtensionParams.map_d, CompPoly.Extension.ExtensionParams.map_q, CompPoly.Extension.ExtensionParams.map_poly, CompPoly.Extension.ExtensionParams.irreducible_map_poly, CompPoly.Extension.Ext.ringEquivOfMapPoly
statement: formalized
proof: formalized
---

# Base change of extension parameters

`CompPoly.Fields.Extension.Map`, in [CompPoly/Fields/Extension/Map.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Extension/Map.lean), by Gregor Mitscha-Baude.

> `ExtensionParams.map e P` maps the coefficients of `P`'s modulus along a ring homomorphism
> `e : F →+* G`, and `ExtensionParams.map_poly` shows that its polynomial is `P.poly.map e`. Along a
> ring isomorphism irreducibility transfers (`irreducible_map_ringEquiv`), so an irreducibility
> certificate proved over one presentation of a field, such as `ZMod p`, serves every isomorphic
> one, such as a Montgomery carrier.

`CompPoly.Extension.irreducible_map_ringEquiv` (theorem, [line 29](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Extension/Map.lean#L29))

> Irreducibility transfers along a ring isomorphism of the coefficients.

```lean
theorem irreducible_map_ringEquiv (e : F ≃+* G) {f : F[X]} (h : Irreducible f) :
    Irreducible (f.map (e : F →+* G))
```

`CompPoly.Extension.ExtensionParams.map` (definition, [line 36](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Extension/Map.lean#L36))

> The parameters with the modulus' coefficients mapped along `e`.

```lean
def map (e : F →+* G) (P : ExtensionParams F) : ExtensionParams G
```

`CompPoly.Extension.ExtensionParams.map_d` (theorem, [line 42](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Extension/Map.lean#L42))

```lean
theorem map_d (e : F →+* G) (P : ExtensionParams F) : (P.map e).d = P.d
```

`CompPoly.Extension.ExtensionParams.map_q` (theorem, [line 43](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Extension/Map.lean#L43))

```lean
theorem map_q (e : F →+* G) (P : ExtensionParams F) : (P.map e).q = P.q
```

`CompPoly.Extension.ExtensionParams.map_poly` (theorem, [line 45](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Extension/Map.lean#L45))

```lean
theorem map_poly (e : F →+* G) (P : ExtensionParams F) : (P.map e).poly = P.poly.map e
```

`CompPoly.Extension.ExtensionParams.irreducible_map_poly` (theorem, [line 52](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Extension/Map.lean#L52))

```lean
theorem irreducible_map_poly (e : F ≃+* G) (P : ExtensionParams F) (h : Irreducible P.poly) :
    Irreducible (P.map (e : F →+* G)).poly
```

`CompPoly.Extension.Ext.ringEquivOfMapPoly` (definition, [line 60](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Extension/Map.lean#L60))

> Transport an extension along a base-field isomorphism when its modulus maps to the
> target modulus.

```lean
noncomputable def Ext.ringEquivOfMapPoly (e : F ≃+* G) (P : ExtensionParams F)
    (Q : ExtensionParams G) (h : P.poly.map e = Q.poly) : Ext P ≃+* Ext Q
```

## Depends on

- [The field structure on an extension](field.md)

## Sources

- [CompPoly/Fields/Extension/Map.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Extension/Map.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Fields.Extension.Map.json)
