---
catalog: module
lean: Cslib.LambdaCalculus.Unscoped.Untyped.Term, Cslib.LambdaCalculus.Unscoped.Untyped.Term.incre, Cslib.LambdaCalculus.Unscoped.Untyped.Term.subst, Cslib.LambdaCalculus.Unscoped.Untyped.Term.decre, Cslib.LambdaCalculus.Unscoped.Untyped.Term.sub, Cslib.LambdaCalculus.Unscoped.Untyped.Term.sub_def, Cslib.LambdaCalculus.Unscoped.Untyped.Term.incre_zero, Cslib.LambdaCalculus.Unscoped.Untyped.Term.decre_incre, Cslib.LambdaCalculus.Unscoped.Untyped.Term.var_sub_self, Cslib.LambdaCalculus.Unscoped.Untyped.Term.var_sub_of_lt, Cslib.LambdaCalculus.Unscoped.Untyped.Term.var_sub_of_gt, Cslib.LambdaCalculus.Unscoped.Untyped.Term.incre_incre, Cslib.LambdaCalculus.Unscoped.Untyped.Term.incre_comm, Cslib.LambdaCalculus.Unscoped.Untyped.Term.incre_comm_zero, Cslib.LambdaCalculus.Unscoped.Untyped.Term.abs_sub, Cslib.LambdaCalculus.Unscoped.Untyped.Term.app_sub, Cslib.LambdaCalculus.Unscoped.Untyped.Term.incre_sub, Cslib.LambdaCalculus.Unscoped.Untyped.Term.sub_incre, Cslib.LambdaCalculus.Unscoped.Untyped.Term.sub_comm
statement: formalized
proof: formalized
---

# Untyped lambda calculus with de Bruijn indices

`Cslib.Languages.LambdaCalculus.Unscoped.Untyped.Basic`, in [Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean), by Zayn Wang, Maksym Radziwill.

> This file defines the syntax of untyped lambda terms using de Bruijn indices, together
> with the basic operations on terms needed for β-reduction.  Using de Bruijn indices avoids
> explicit reasoning about α-conversion and variable names.
>
> ## Main definitions
>
> * `Term`: the type of lambda terms.
> * `Term.incre`: lifting (shifting) of free variables above a cutoff.
> * `Term.subst`: raw substitution at a de Bruijn index.
> * `Term.decre`: lowering of free variables above a cutoff.
> * `Term.sub`: the substitution operation implementing β-contraction.
>
> ## Main lemmas
>
> * `Term.incre_zero`: incrementing by `0` is the identity.
> * `Term.decre_incre`: lowering cancels a corresponding increment.
> * `Term.var_sub_self`, `Term.var_sub_of_lt`, `Term.var_sub_of_gt`: basic computations for
>   substitution on variables.
> * `Term.sub_comm`: two substitutions commute (the substitution lemma).
>
> ## Notes
>
> The definitions in this file are tailored to the later development of one-step β-reduction,
> parallel reduction, and the Church–Rosser theorem.
>
> The definition of `Term.sub` generalizes the substitution used in the β-reduction rule of
> [Pierce2002, §6.3] from index `0` to an arbitrary index `n`. Nipkow [Nipkow2001] combines
> substitution and index lowering in a single structural recursion.
>
> ## References
>
> * [T. Nipkow, More Church-Rosser Proofs (in Isabelle/HOL)][Nipkow2001]
> * [B. C. Pierce, Types and Programming Languages][Pierce2002]

`Cslib.LambdaCalculus.Unscoped.Untyped.Term` (inductive type, [line 54](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L54))

> Terms of the untyped lambda calculus, with variables as de Bruijn indices.

```lean
inductive Term : Type where
  /-- The variable with index `n`. Under `d` abstractions, it refers to the `n`-th enclosing
  abstraction counted from `0` for the innermost if `n < d`, and is free otherwise. -/
  | var : Nat → Term
  /-- Lambda abstraction. In its body, index `0` refers to this abstraction. -/
  | abs : Term → Term
  /-- Application of the first term to the second. -/
  | app : Term → Term → Term
deriving DecidableEq, Repr
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.incre` (definition, [line 67](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L67))

> `incre i l t` adds `i` to every free variable `≥ l` of `t`.

```lean
def incre (i : Nat) (l : Nat) : Term → Term
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.subst` (definition, [line 73](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L73))

> `subst j s t` substitutes `j` with term `s` in `t`.

```lean
def subst (j : Nat) (s : Term) : Term → Term
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.decre` (definition, [line 81](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L81))

> `decre i l t` subtracts `i` from every free variable `≥ l + i` of `t`. The bound `l + i`
> fits its use in `sub`: after the variable `l` has been substituted away, `decre 1 l` closes
> the gap it leaves.

```lean
def decre (i : Nat) (l : Nat) : Term → Term
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.sub` (definition, [line 87](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L87))

> Substitute `s` for index `n` in `t` and close the gap left by the removed variable.

```lean
def sub (t : Term) (n : Nat) (s : Term) : Term
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.sub_def` (lemma, [line 94](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L94))

> Unfolds the substitution notation: increment `s`, substitute, then lower.

```lean
lemma sub_def {t s : Term} {n : Nat} :
    t[n := s] = decre 1 n (subst n (incre 1 n s) t)
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.incre_zero` (theorem, [line 98](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L98))

> Incrementing by `0` is the identity.

```lean
theorem incre_zero {l t} : incre 0 l t = t
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.decre_incre` (theorem, [line 102](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L102))

> Lowering cancels an increment by one at the same cutoff.

```lean
theorem decre_incre {l t} : decre 1 l (incre 1 l t) = t
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.var_sub_self` (theorem, [line 106](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L106))

> Substitution replaces the variable at the given index.

```lean
theorem var_sub_self {n : Nat} {s : Term} : (var n)[n := s] = s
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.var_sub_of_lt` (theorem, [line 110](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L110))

> Variables below the substitution index are unchanged.

```lean
theorem var_sub_of_lt {k n : Nat} {s : Term} (hk : k < n) :
    (var k)[n := s] = var k
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.var_sub_of_gt` (theorem, [line 115](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L115))

> Variables above the substitution index are decremented by one.

```lean
theorem var_sub_of_gt {k n : Nat} {s : Term} (hk : n < k) :
    (var k)[n := s] = var (k - 1)
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.incre_incre` (theorem, [line 120](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L120))

> Two increments at the same cutoff add up.

```lean
theorem incre_incre {i j n t} :
    incre i n (incre j n t) = incre (i + j) n t
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.incre_comm` (theorem, [line 125](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L125))

> Increments at two cutoffs commute, with the higher cutoff adjusted by the first increment.

```lean
theorem incre_comm {i j k l t} :
    incre j (k + l + i) (incre i l t) = incre i l (incre j (k + l) t)
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.incre_comm_zero` (theorem, [line 131](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L131))

> Incrementing by one at cutoff `0` commutes with incrementing by one at cutoff `n`, provided
> the latter cutoff is adjusted to `n + 1`.

```lean
theorem incre_comm_zero {n s} :
    incre 1 (n + 1) (incre 1 0 s) = incre 1 0 (incre 1 n s)
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.abs_sub` (theorem, [line 137](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L137))

> Substitution under a lambda abstraction increments the substitution
> index and lifts the substituting term to avoid variable capture.

```lean
theorem abs_sub {t : Term} {n : Nat} {s : Term} :
    (abs t)[n := s] = abs (t[n + 1 := incre 1 0 s])
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.app_sub` (theorem, [line 142](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L142))

> Substitution distributes over application.

```lean
theorem app_sub {t u s : Term} {n : Nat} :
    (app t u)[n := s] = app (t[n := s]) (u[n := s])
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.incre_sub` (theorem, [line 151](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L151))

> Incrementing commutes with substitution when the cutoff accounts for the removed variable.

```lean
theorem incre_sub {i l n : Nat} {t s : Term} :
    (incre i (l + n + 1) t)[n := incre i (l + n) s] = incre i (l + n) (t[n := s])
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.sub_incre` (theorem, [line 165](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L165))

> Incrementing by one at cutoff `i` commutes with substitution at or above `i`,
> provided the substitution index is incremented accordingly.

```lean
theorem sub_incre {i : Nat} {t : Term} {n : Nat} {u : Term} :
    (incre 1 i t)[n + i + 1 := incre 1 i u] = incre 1 i (t[n + i := u])
```

`Cslib.LambdaCalculus.Unscoped.Untyped.Term.sub_comm` (theorem, [line 180](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean#L180))

> Two substitutions commute after adjusting the indices and the substituted terms.
> Substitution composition lemma for de Bruijn indices.

```lean
theorem sub_comm {t : Term} {n m : Nat} {s u : Term} :
    t[n + m + 1 := incre 1 m u][m := s[n + m := u]] = t[m := s][n + m := u]
```

## Depends on

- [HasSubstitution](../../../../foundations/syntax/hassubstitution.md)

## Sources

- [Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/Unscoped/Untyped/Basic.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Languages.LambdaCalculus.Unscoped.Untyped.Basic.json)
