---
catalog: module
lean: Cslib.LambdaCalculus.Unscoped.Untyped.Par, Cslib.LambdaCalculus.Unscoped.Untyped.par_refl, Cslib.LambdaCalculus.Unscoped.Untyped.beta_subset_par, Cslib.LambdaCalculus.Unscoped.Untyped.par_subset_betaStar, Cslib.LambdaCalculus.Unscoped.Untyped.incre_par, Cslib.LambdaCalculus.Unscoped.Untyped.par_subst, Cslib.LambdaCalculus.Unscoped.Untyped.Term.dev, Cslib.LambdaCalculus.Unscoped.Untyped.par_dev, Cslib.LambdaCalculus.Unscoped.Untyped.par_to_dev
statement: formalized
proof: formalized
---

# Parallel β-reduction and complete developments

`Cslib.Languages.LambdaCalculus.Unscoped.Untyped.ParallelReduction`, in [Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ParallelReduction.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ParallelReduction.lean), by Zayn Wang.

> This file defines parallel β-reduction on de Bruijn lambda terms. Parallel reduction
> contracts β-redexes across a term in a syntax-directed way, and it is the key technical
> device used later to prove the Church–Rosser theorem.
>
> The file also defines the complete development `Term.dev` of a term and proves that every
> parallel reduct further reduces in parallel to this complete development.
>
> ## Main definitions
>
> * `Par`: parallel β-reduction.
> * `Term.dev`: the complete development of a term.
>
> ## Main lemmas
>
> * `par_refl`: reflexivity of parallel reduction.
> * `beta_subset_par`: every β-step is a parallel step.
> * `par_subset_betaStar`: every parallel step induces a β-reduction sequence.
> * `incre_par`: parallel reduction is preserved by increment.
> * `par_subst`: parallel reduction is preserved by substitution.
> * `par_dev`: every term parallel-reduces to its complete development.
> * `par_to_dev`: every parallel reduct of a term further parallel-reduces to the complete
>   development of the original term.
>
> These results provide the diamond argument used in the final Church–Rosser proof.

`Cslib.LambdaCalculus.Unscoped.Untyped.Par` (inductive type, [line 47](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ParallelReduction.lean#L47))

> Parallel β-reduction (syntax-directed).

```lean
inductive Par : Term → Term → Prop
  /-- A variable reduces to itself. -/
  | var (n) : Par (var n) (var n)
  /-- Reduction under an abstraction. -/
  | abs {t t'} : Par t t' → Par (abs t) (abs t')
  /-- Function and argument of an application reduce at the same time. -/
  | app {t t' u u'} : Par t t' → Par u u' → Par (app t u) (app t' u')
  /-- Contraction of a redex after its body and its argument have reduced. -/
  | red {t t' s s'} : Par t t' → Par s s' → Par (app (abs t) s) t'[0 := s']
```

`Cslib.LambdaCalculus.Unscoped.Untyped.par_refl` (theorem, [line 58](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ParallelReduction.lean#L58))

> Parallel reduction is reflexive.

```lean
theorem par_refl {t} : t ⭢∥ t
```

`Cslib.LambdaCalculus.Unscoped.Untyped.beta_subset_par` (theorem, [line 65](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ParallelReduction.lean#L65))

> `Beta ⊆ Par`.

```lean
theorem beta_subset_par {a b} (h : a ⭢β b) : a ⭢∥ b
```

`Cslib.LambdaCalculus.Unscoped.Untyped.par_subset_betaStar` (theorem, [line 73](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ParallelReduction.lean#L73))

> Simulation lemma: `Par ⊆ BetaStar`.

```lean
theorem par_subset_betaStar {a b} (h : a ⭢∥ b) : a ↠β b
```

`Cslib.LambdaCalculus.Unscoped.Untyped.incre_par` (theorem, [line 82](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ParallelReduction.lean#L82))

> Incrementing preserves parallel reduction.

```lean
theorem incre_par {a b i l} (h : a ⭢∥ b) :
    incre i l a ⭢∥ incre i l b
```

`Cslib.LambdaCalculus.Unscoped.Untyped.par_subst` (lemma, [line 97](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ParallelReduction.lean#L97))

> Parallel reduction is preserved by substitution: if `t` reduces to `t'` and `u` to `u'`,
> then `t[n := u]` reduces to `t'[n := u']`.

```lean
lemma par_subst {t t' u u'} (ht : t ⭢∥ t') (hu : u ⭢∥ u') (n : Nat) :
    t[n := u] ⭢∥ t'[n := u']
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.dev` (definition, [line 114](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ParallelReduction.lean#L114))

> Complete development (maximal Par) for a term.

```lean
def Term.dev : Term → Term
```

`Cslib.LambdaCalculus.Unscoped.Untyped.par_dev` (theorem, [line 121](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ParallelReduction.lean#L121))

> Every term parallel-reduces to its complete development.

```lean
theorem par_dev (t : Term) : t ⭢∥ t.dev
```

`Cslib.LambdaCalculus.Unscoped.Untyped.par_to_dev` (theorem, [line 129](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ParallelReduction.lean#L129))

> Every parallel reduct of `t` further parallel-reduces to the complete development of `t`.

```lean
theorem par_to_dev {t u} (h : t ⭢∥ u) : u ⭢∥ t.dev
```

## Depends on

- [One-step β-reduction and its reflexive-transitive closure (Star)](betareduction.md)

## Sources

- [Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ParallelReduction.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/ParallelReduction.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Languages.LambdaCalculus.Unscoped.Untyped.ParallelReduction.json)
