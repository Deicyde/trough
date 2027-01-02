---
catalog: module
lean: Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.stronglyConfluent_eta
statement: formalized
proof: formalized
---

# η-confluence for the λ-calculus

`Cslib.Languages.LambdaCalculus.LocallyNameless.Untyped.FullEtaConfluence`, in [Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullEtaConfluence.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullEtaConfluence.lean), by Maximiliano Onofre Martínez.

> ## Reference
>
> * [T. Nipkow, *More Church-Rosser Proofs (in Isabelle/HOL)*][Nipkow2001]

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.stronglyConfluent_eta` (lemma, [line 38](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullEtaConfluence.lean#L38))

```lean
lemma stronglyConfluent_eta : StronglyConfluent (@FullEta Var)
```

## Depends on

- [Relations: Definitions](../../../../foundations/relation/defs.md)
- [η-reduction for the λ-calculus](fulleta.md)

## Sources

- [Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullEtaConfluence.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullEtaConfluence.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Languages.LambdaCalculus.LocallyNameless.Untyped.FullEtaConfluence.json)
