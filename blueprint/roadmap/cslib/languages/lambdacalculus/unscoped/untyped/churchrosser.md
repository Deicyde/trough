---
catalog: module
lean: Cslib.LambdaCalculus.Unscoped.Untyped.diamond_par, Cslib.LambdaCalculus.Unscoped.Untyped.confluent_beta, Cslib.LambdaCalculus.Unscoped.Untyped.churchRosser_beta
statement: formalized
proof: formalized
---

# The Church–Rosser theorem for β-reduction

`Cslib.Languages.LambdaCalculus.Unscoped.Untyped.ChurchRosser`, in [Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ChurchRosser.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ChurchRosser.lean), by Zayn Wang.

> This file proves confluence of β-reduction on de Bruijn lambda terms.  The proof follows
> the classical route:
>
> 1. define parallel β-reduction,
> 2. show that parallel reduction has the diamond property using complete developments,
> 3. compare parallel reduction with ordinary β-reduction via reflexive-transitive closure,
> 4. transport confluence back to β-reduction.
>
> ## Main results
>
> * `diamond_par`: parallel reduction is diamond.
> * `confluent_beta`: β-reduction is confluent.
> * `churchRosser_beta`: β-convertible terms have a common β-reduct.

`Cslib.LambdaCalculus.Unscoped.Untyped.diamond_par` (theorem, [line 37](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ChurchRosser.lean#L37))

> Parallel reduction has the diamond property.

```lean
theorem diamond_par : Diamond Par
```

`Cslib.LambdaCalculus.Unscoped.Untyped.confluent_beta` (theorem, [line 42](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ChurchRosser.lean#L42))

> β-reduction is confluent.

```lean
theorem confluent_beta : Confluent Beta
```

`Cslib.LambdaCalculus.Unscoped.Untyped.churchRosser_beta` (theorem, [line 48](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ChurchRosser.lean#L48))

> The Church–Rosser theorem: β-convertible terms have a common β-reduct.

```lean
theorem churchRosser_beta : ChurchRosser Beta
```

## Depends on

- [Relations: Definitions](../../../../foundations/relation/defs.md)
- [Parallel β-reduction and complete developments](parallelreduction.md)

## Proof depends on

- [Relations: Confluence](../../../../foundations/relation/confluence.md)

## Sources

- [Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ChurchRosser.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ChurchRosser.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Languages.LambdaCalculus.Unscoped.Untyped.ChurchRosser.json)
