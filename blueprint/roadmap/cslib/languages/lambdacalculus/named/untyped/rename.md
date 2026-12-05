---
catalog: module
lean: Cslib.LambdaCalculus.Named.Untyped.Term.rename_of_notMem_vars, Cslib.LambdaCalculus.Named.Untyped.Term.rename_self, Cslib.LambdaCalculus.Named.Untyped.Term.vars_rename_of_mem, Cslib.LambdaCalculus.Named.Untyped.Term.notMem_vars_rename, Cslib.LambdaCalculus.Named.Untyped.Term.vars_rename, Cslib.LambdaCalculus.Named.Untyped.Term.fv_rename, Cslib.LambdaCalculus.Named.Untyped.Term.rename_rename, Cslib.LambdaCalculus.Named.Untyped.Term.rename_comm_of_ne, Cslib.LambdaCalculus.Named.Untyped.Term.rename_comm, Cslib.LambdaCalculus.Named.Untyped.Term.permute_refl, Cslib.LambdaCalculus.Named.Untyped.Term.permute_permute, Cslib.LambdaCalculus.Named.Untyped.Term.sizeOf_permute, Cslib.LambdaCalculus.Named.Untyped.Term.fv_permute, Cslib.LambdaCalculus.Named.Untyped.Term.vars_permute, Cslib.LambdaCalculus.Named.Untyped.Term.permute_rename, Cslib.LambdaCalculus.Named.Untyped.Term.permute_eq_of_eqOn_vars, Cslib.LambdaCalculus.Named.Untyped.Term.permute_swap, Cslib.LambdaCalculus.Named.Untyped.Term.swap_self, Cslib.LambdaCalculus.Named.Untyped.Term.swap_comm, Cslib.LambdaCalculus.Named.Untyped.Term.swap_swap, Cslib.LambdaCalculus.Named.Untyped.Term.sizeOf_swap, Cslib.LambdaCalculus.Named.Untyped.Term.swap_of_notMem_vars, Cslib.LambdaCalculus.Named.Untyped.Term.swap_eq_rename_of_notMem_vars, Cslib.LambdaCalculus.Named.Untyped.Term.fv_swap, Cslib.LambdaCalculus.Named.Untyped.Term.notMem_fv_swap, Cslib.LambdaCalculus.Named.Untyped.Term.vars_swap, Cslib.LambdaCalculus.Named.Untyped.Term.notMem_vars_swap, Cslib.LambdaCalculus.Named.Untyped.Term.swap_rename_comm, Cslib.LambdaCalculus.Named.Untyped.Term.swap_comp_eq_of_notMem_vars, Cslib.LambdaCalculus.Named.Untyped.Term.swap_comp_eq_of_ne
statement: formalized
proof: formalized
---

# Properties of rename and permute

`Cslib.Languages.LambdaCalculus.Named.Untyped.Rename`, in [Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean), by Haoxuan Yin, Fabrizio Montesi, Chris Anto Fröschl.

> The untyped λ-calculus, with a named representation of variables. This file contains properties of
> the renaming `m.rename x y`, of the permutation action `m.permute π`, and of its special case, the
> swap `m.swap x y`. Unlike renaming, swapping exchanges `x` and `y` in both directions, so it is
> invertible; using it to define α-equivalence goes back to [Gabbay2002].
>
> ## Main results
>
> - `permute_eq_of_eqOn_vars`: Lemma 6.2 part 1 of [Crole2012], permutations that agree on the
>   variables of a term act on it in the same way
> - `swap_eq_rename_of_notMem_vars`: swapping with an atom that does not occur in a term is renaming
>
> ## References
>
> * [Roy L. Crole, *Alpha equivalence equalities*][Crole2012], Sections 2 and 6
> * [M. Gabbay and A. Pitts, *A New Approach to Abstract Syntax with Variable
>   Binding*][Gabbay2002], Section 2

`Cslib.LambdaCalculus.Named.Untyped.Term.rename_of_notMem_vars` (theorem, [line 43](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L43))

> Renaming an unused variable has no effect.

```lean
theorem rename_of_notMem_vars {m : Term Var} {x y : Var} (hx : x ∉ m.vars) :
    m.rename x y = m
```

`Cslib.LambdaCalculus.Named.Untyped.Term.rename_self` (theorem, [line 49](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L49))

> Renaming a variable to itself has no effect.

```lean
theorem rename_self {m : Term Var} {x : Var} : m.rename x x = m
```

`Cslib.LambdaCalculus.Named.Untyped.Term.vars_rename_of_mem` (theorem, [line 53](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L53))

> Renaming a used variable changes the set of variables.

```lean
theorem vars_rename_of_mem {m : Term Var} {x y : Var} (hx : x ∈ m.vars) :
    (m.rename x y).vars = m.vars.erase x ∪ {y}
```

`Cslib.LambdaCalculus.Named.Untyped.Term.notMem_vars_rename` (theorem, [line 64](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L64))

> Renaming removes the variable.

```lean
theorem notMem_vars_rename {m : Term Var} {x y : Var} (hxy : x ≠ y) :
    x ∉ (m.rename x y).vars
```

`Cslib.LambdaCalculus.Named.Untyped.Term.vars_rename` (theorem, [line 70](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L70))

> The set of variables after renaming.

```lean
theorem vars_rename {m : Term Var} {x y : Var} :
    (m.rename x y).vars = m.vars.erase x ∪ (if x ∈ m.vars then {y} else ∅)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.fv_rename` (theorem, [line 75](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L75))

> The set of free variables after renaming.

```lean
theorem fv_rename {m : Term Var} {x y : Var} (hy : y ∉ m.vars) :
    (m.rename x y).fv = m.fv.erase x ∪ (if x ∈ m.fv then {y} else ∅)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.rename_rename` (theorem, [line 84](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L84))

> Concatenation of renaming.

```lean
theorem rename_rename {m : Term Var} {x y z : Var} (hy : y ∉ m.vars) :
    (m.rename x y).rename y z = m.rename x z
```

`Cslib.LambdaCalculus.Named.Untyped.Term.rename_comm_of_ne` (theorem, [line 89](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L89))

> Commutativity of renaming distinct variables.

```lean
theorem rename_comm_of_ne {m : Term Var} {x y z w : Var} (hxz : x ≠ z)
    (hy : y ∉ m.vars ∪ {x, z}) (hw : w ∉ m.vars ∪ {x, z}) :
    (m.rename x y).rename z w = (m.rename z w).rename x y
```

`Cslib.LambdaCalculus.Named.Untyped.Term.rename_comm` (theorem, [line 95](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L95))

> Commutativity of renaming.

```lean
theorem rename_comm {m : Term Var} {x y z w : Var} (hy : y ∉ m.vars ∪ {x, z})
    (hw : w ∉ m.vars ∪ {x, y, z}) :
    (m.rename x y).rename (if z = x then y else z) w = (m.rename z w).rename x y
```

`Cslib.LambdaCalculus.Named.Untyped.Term.permute_refl` (lemma, [line 103](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L103))

> The identity permutation acts trivially.

```lean
lemma permute_refl (m : Term Var) : m.permute (Equiv.refl Var) = m
```

`Cslib.LambdaCalculus.Named.Untyped.Term.permute_permute` (lemma, [line 108](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L108))

> Permuting successively by `π` and `π'` is permutation by their composition.

```lean
lemma permute_permute (m : Term Var) (π π' : Equiv.Perm Var) :
    (m.permute π).permute π' = m.permute (π.trans π')
```

`Cslib.LambdaCalculus.Named.Untyped.Term.sizeOf_permute` (lemma, [line 115](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L115))

> Permuting a term preserves its size.

```lean
lemma sizeOf_permute (m : Term Var) (π : Equiv.Perm Var) : sizeOf (m.permute π) = sizeOf m
```

`Cslib.LambdaCalculus.Named.Untyped.Term.fv_permute` (lemma, [line 119](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L119))

> Permuting a term transports its free variables pointwise.

```lean
lemma fv_permute (m : Term Var) (π : Equiv.Perm Var) :
    (m.permute π).fv = m.fv.image π
```

`Cslib.LambdaCalculus.Named.Untyped.Term.vars_permute` (lemma, [line 127](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L127))

> Permuting a term transports its variables pointwise.

```lean
lemma vars_permute (m : Term Var) (π : Equiv.Perm Var) :
    (m.permute π).vars = m.vars.image π
```

`Cslib.LambdaCalculus.Named.Untyped.Term.permute_rename` (lemma, [line 132](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L132))

> Permuting commutes with renaming, up to the action on the renamed variables.

```lean
lemma permute_rename (m : Term Var) (π : Equiv.Perm Var) (x y : Var) :
    (m.rename x y).permute π = (m.permute π).rename (π x) (π y)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.permute_eq_of_eqOn_vars` (lemma, [line 138](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L138))

> Lemma 6.2 part 1 [Crole2012]: permutations that agree on the variables of a term act on it
> in the same way. The paper's hypothesis `occ(E) ⊆ AS(π, π')` is `Set.EqOn π π' m.vars`.

```lean
lemma permute_eq_of_eqOn_vars (m : Term Var) (π π' : Equiv.Perm Var)
    (h : Set.EqOn π π' m.vars) : m.permute π = m.permute π'
```

`Cslib.LambdaCalculus.Named.Untyped.Term.permute_swap` (lemma, [line 153](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L153))

> A transposition acts on terms in the same way as `Term.swap`.

```lean
lemma permute_swap (m : Term Var) (x y : Var) : m.permute (Equiv.swap x y) = m.swap x y
```

`Cslib.LambdaCalculus.Named.Untyped.Term.swap_self` (lemma, [line 157](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L157))

> Swapping a variable with itself has no effect.

```lean
lemma swap_self {m : Term Var} {x : Var} : m.swap x x = m
```

`Cslib.LambdaCalculus.Named.Untyped.Term.swap_comm` (lemma, [line 161](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L161))

> Swapping `x` and `y` is the same as swapping `y` and `x`.

```lean
lemma swap_comm {m : Term Var} {x y : Var} : m.swap x y = m.swap y x
```

`Cslib.LambdaCalculus.Named.Untyped.Term.swap_swap` (lemma, [line 166](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L166))

> Swapping the same two variables twice has no effect.

```lean
lemma swap_swap {m : Term Var} {x y : Var} : (m.swap x y).swap x y = m
```

`Cslib.LambdaCalculus.Named.Untyped.Term.sizeOf_swap` (lemma, [line 171](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L171))

> Swapping preserves size.

```lean
lemma sizeOf_swap {m : Term Var} {x y : Var} : sizeOf (m.swap x y) = sizeOf m
```

`Cslib.LambdaCalculus.Named.Untyped.Term.swap_of_notMem_vars` (lemma, [line 176](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L176))

> Swapping two unused variables has no effect.

```lean
lemma swap_of_notMem_vars {m : Term Var} {x y : Var} (hx : x ∉ m.vars) (hy : y ∉ m.vars) :
    m.swap x y = m
```

`Cslib.LambdaCalculus.Named.Untyped.Term.swap_eq_rename_of_notMem_vars` (lemma, [line 185](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L185))

> When `y ∉ m.vars`, `swap x y` and `rename x y` coincide.
>
> This is because `rename x y` only changes `x` to `y` (not `y` to `x`), and when `y` does
> not occur in `m`, swapping and renaming produce the same result.

```lean
lemma swap_eq_rename_of_notMem_vars {m : Term Var} {x y : Var}
    (hy : y ∉ m.vars) : m.swap x y = m.rename x y
```

`Cslib.LambdaCalculus.Named.Untyped.Term.fv_swap` (lemma, [line 190](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L190))

> The set of free variables after a swap.

```lean
lemma fv_swap {m : Term Var} {x y : Var} : (m.swap x y).fv = m.fv.image (Equiv.swap x y)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.notMem_fv_swap` (lemma, [line 194](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L194))

> Swapping preserves non-membership in `fv`.

```lean
lemma notMem_fv_swap {m : Term Var} {x y z : Var} (hzx : z ≠ x) (hzy : z ≠ y) (hzm : z ∉ m.fv) :
    z ∉ (m.swap x y).fv
```

`Cslib.LambdaCalculus.Named.Untyped.Term.vars_swap` (lemma, [line 199](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L199))

> The set of vars after a swap.

```lean
lemma vars_swap {m : Term Var} {x y : Var} : (m.swap x y).vars = m.vars.image (Equiv.swap x y)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.notMem_vars_swap` (lemma, [line 203](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L203))

> Swapping preserves non-membership in `vars`.

```lean
lemma notMem_vars_swap {m : Term Var} {x y z : Var}
    (hzx : z ≠ x) (hzy : z ≠ y) (hzm : z ∉ m.vars) : z ∉ (m.swap x y).vars
```

`Cslib.LambdaCalculus.Named.Untyped.Term.swap_rename_comm` (lemma, [line 208](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L208))

> `swap` and `rename` commute (modulo the permutation action on the variable arguments).

```lean
lemma swap_rename_comm {m : Term Var} {u v x y : Var} :
    (m.swap u v).rename (Equiv.swap u v x) (Equiv.swap u v y) = (m.rename x y).swap u v
```

`Cslib.LambdaCalculus.Named.Untyped.Term.swap_comp_eq_of_notMem_vars` (lemma, [line 213](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L213))

> Lemma 6.2 part 1 [Crole2012] (specialized to transpositions).

```lean
lemma swap_comp_eq_of_notMem_vars {m : Term Var} {a u z : Var}
    (hu : u ∉ m.vars) (hz : z ∉ m.vars) :
    (m.swap u a).swap z u = m.swap z a
```

`Cslib.LambdaCalculus.Named.Untyped.Term.swap_comp_eq_of_ne` (lemma, [line 224](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean#L224))

> Term-level conjugation identity: `(m.swap u v).swap v a = (m.swap u a).swap u v`
> when `a ∉ {u, v}`.
>
> Unlike `swap_comp_eq_of_notMem_vars`, this holds unconditionally (no freshness needed).

```lean
lemma swap_comp_eq_of_ne {m : Term Var} {a u v : Var} (hau : a ≠ u) (hav : a ≠ v) :
    (m.swap u v).swap v a = (m.swap u a).swap u v
```

## Depends on

- [λ-calculus (Named/Untyped/Basic)](basic.md)

## Sources

- [Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean at 63e8565c](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Rename.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Languages.LambdaCalculus.Named.Untyped.Rename.json)
