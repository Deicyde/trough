---
catalog: module
lean: Cslib.LambdaCalculus.Unscoped.Untyped.Beta, Cslib.LambdaCalculus.Unscoped.Untyped.BetaStar.appL, Cslib.LambdaCalculus.Unscoped.Untyped.BetaStar.appR, Cslib.LambdaCalculus.Unscoped.Untyped.BetaStar.app, Cslib.LambdaCalculus.Unscoped.Untyped.BetaStar.abs
statement: formalized
proof: formalized
---

# One-step β-reduction and its reflexive-transitive closure (Star)

`Cslib.Languages.LambdaCalculus.Unscoped.Untyped.BetaReduction`, in [Cslib/Languages/LambdaCalculus/Unscoped/Untyped/BetaReduction.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/BetaReduction.lean), by Zayn Wang.

> This file defines the usual compatible one-step β-reduction on de Bruijn lambda terms.
> It also introduces its reflexive-transitive closure and proves basic closure lemmas for
> application and abstraction.
>
> ## Main definitions
>
> * `Beta`: one-step β-reduction.
>
> ## Main lemmas
>
> Inside `namespace BetaStar` we provide congruence lemmas for multi-step β-reduction:
>
> * `BetaStar.appL`, `BetaStar.appR`, `BetaStar.app`, `BetaStar.abs`
>
> These lemmas are used later to compare β-reduction with parallel reduction.

`Cslib.LambdaCalculus.Unscoped.Untyped.Beta` (inductive type, [line 39](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/BetaReduction.lean#L39))

> One-step β-reduction (compatible closure).

```lean
inductive Beta : Term → Term → Prop
  /-- Reduction under an abstraction. -/
  | abs {t t'} : Beta t t' → Beta (Term.abs t) (Term.abs t')
  /-- Reduction in the function of an application. -/
  | appL {t t' u} : Beta t t' → Beta (Term.app t u) (Term.app t' u)
  /-- Reduction in the argument of an application. -/
  | appR {t u u'} : Beta u u' → Beta (Term.app t u) (Term.app t u')
  /-- Contraction of a redex: `app (abs t') s` reduces to `t'` with `s` substituted for
  index `0`. -/
  | red (t' s : Term) : Beta (Term.app (Term.abs t') s) t'[0 := s]
```

`Cslib.LambdaCalculus.Unscoped.Untyped.BetaStar.appL` (theorem, [line 53](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/BetaReduction.lean#L53))

> Multi-step β-reduction is compatible with application in the function position.

```lean
theorem appL {t t' u : Term} (h : t ↠β t') :
    (Term.app t u) ↠β (Term.app t' u)
```

`Cslib.LambdaCalculus.Unscoped.Untyped.BetaStar.appR` (theorem, [line 57](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/BetaReduction.lean#L57))

> Multi-step β-reduction is compatible with application in the argument position.

```lean
theorem appR {t u u' : Term} (h : u ↠β u') :
    (Term.app t u) ↠β (Term.app t u')
```

`Cslib.LambdaCalculus.Unscoped.Untyped.BetaStar.app` (theorem, [line 61](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/BetaReduction.lean#L61))

> Multi-step β-reduction is compatible with application.

```lean
theorem app {t t' u u'}
    (ht : t ↠β t') (hu : u ↠β u') :
    (Term.app t u) ↠β (Term.app t' u')
```

`Cslib.LambdaCalculus.Unscoped.Untyped.BetaStar.abs` (theorem, [line 66](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/BetaReduction.lean#L66))

> Multi-step β-reduction is compatible with abstraction.

```lean
theorem abs {t t' : Term} (h : t ↠β t') :
    (Term.abs t) ↠β (Term.abs t')
```

## Depends on

- [Untyped lambda calculus with de Bruijn indices](basic.md)

## Sources

- [Cslib/Languages/LambdaCalculus/Unscoped/Untyped/BetaReduction.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/BetaReduction.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Languages.LambdaCalculus.Unscoped.Untyped.BetaReduction.json)
