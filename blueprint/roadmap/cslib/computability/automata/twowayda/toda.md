---
catalog: module
lean: Cslib.Automata.TwoWayDA.Crosses, Cslib.Automata.TwoWayDA.Reaches, Cslib.Automata.TwoWayDA.reaches_succ_iff, Cslib.Automata.TwoWayDA.reaches_zero_iff, Cslib.Automata.TwoWayDA.crosses_tape_zero_iff, Cslib.Automata.TwoWayDA.Crosses.congr, Cslib.Automata.TwoWayDA.Crosses.congr_iff, Cslib.Automata.TwoWayDA.Reaches.congr, Cslib.Automata.TwoWayDA.Reaches.congr_iff, Cslib.Automata.TwoWayDA.exists_iterate_of_crosses, Cslib.Automata.TwoWayDA.exists_run_of_reaches, Cslib.Automata.TwoWayDA.crosses_of_iterate_ge, Cslib.Automata.TwoWayDA.reaches_of_run_ge, Cslib.Automata.TwoWayDA.exists_run_iff_reaches, Cslib.Automata.TwoWayDA.CellExits, Cslib.Automata.TwoWayDA.CellExits.unique, Cslib.Automata.TwoWayDA.cross, Cslib.Automata.TwoWayDA.cross_eq_some_iff, Cslib.Automata.TwoWayDA.crosses_succ_iff, Cslib.Automata.TwoWayDA.cross_eq_some_iff_crosses, Cslib.Automata.TwoWayDA.ResponseTable, Cslib.Automata.TwoWayDA.toDAFinAcc, Cslib.Automata.TwoWayDA.mtr_toDAFinAcc_reentry, Cslib.Automata.TwoWayDA.mtr_toDAFinAcc_firstExit, Cslib.Automata.TwoWayDA.language_toDAFinAcc, Cslib.Automata.TwoWayDA.card_toDAFinAcc_state
statement: formalized
proof: formalized
---

# Shepherdson's Construction: Two-Way to One-Way Deterministic Automata

`Cslib.Computability.Automata.TwoWayDA.ToDA`, in [Cslib/Computability/Automata/TwoWayDA/ToDA.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean), by Ehab Saade, Mohamd Assi.

> After reading a prefix `w`, the one-way automaton remembers a `TwoWayDA.ResponseTable`:
> - `firstExit : Option State` is the state in which the head first leaves `⊢w` to the right;
> - `reentry : State → Option State` maps a state `q`, in which the head re-enters `⊢w` at its last
>   cell, to the state in which the head next leaves `⊢w` to the right.
>
> In both cases `none` means that the head never leaves. If the two-way automaton has `n` states,
> this gives `(n + 1) ^ (n + 1)` states.
>
> ## Main definitions
>
> * `TwoWayDA.Crosses` and `TwoWayDA.Reaches`, step-free crossing and reachability relations.
> * `TwoWayDA.CellExits` and `TwoWayDA.cross`, one-cell response tables.
> * `TwoWayDA.ResponseTable`, the state type of Shepherdson's one-way automaton.
> * `TwoWayDA.toDAFinAcc`, the equivalent `DA.FinAcc` over `TwoWayDA.ResponseTable State`.
>
> ## Main statements
>
> * `TwoWayDA.language_toDAFinAcc`, `a.toDAFinAcc` recognises the same language as `a`.
> * `TwoWayDA.card_toDAFinAcc_state`, the state space has cardinality `(n + 1) ^ (n + 1)`.
>
> ## References
>
> * [Dexter C. Kozen, *Automata and Computability*, Lectures 17–18][Kozen1997]
> * [John C. Shepherdson, *The Reduction of Two-Way Automata to One-Way Automata*,
>   1959][Shepherdson1959]

> ### Semantics without step counting

`Cslib.Automata.TwoWayDA.Crosses` (inductive type, [line 56](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L56))

> `a.Crosses t i q s`: started in state `q` at cell `i` of the tape `t`, the head first reaches
> cell `i + 1` in state `s`.

```lean
inductive Crosses (a : TwoWayDA State Symbol) (t : ℕ → TapeSymbol Symbol) :
    ℕ → State → State → Prop
  /-- The head moves right immediately. -/
  | right {i q s} : a.tr q (t i) = (s, .right) → Crosses a t i q s
  /-- The head moves left, comes back to cell `i + 1` in state `q'`, and later crosses it. -/
  | left {i q p q' s} : a.tr q (t (i + 1)) = (p, .left) → Crosses a t i p q' →
      Crosses a t (i + 1) q' s → Crosses a t (i + 1) q s
```

`Cslib.Automata.TwoWayDA.Reaches` (inductive type, [line 66](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L66))

> `a.Reaches t i s`: started in the initial configuration on the tape `t`, the head first reaches
> cell `i` in state `s`.

```lean
inductive Reaches (a : TwoWayDA State Symbol) (t : ℕ → TapeSymbol Symbol) : ℕ → State → Prop
  /-- The head starts at cell `0` in the initial state. -/
  | zero : Reaches a t 0 a.start
  /-- The head reaches cell `i + 1` by crossing cell `i`. -/
  | succ {i q s} : Reaches a t i q → a.Crosses t i q s → Reaches a t (i + 1) s
```

`Cslib.Automata.TwoWayDA.reaches_succ_iff` (theorem, [line 73](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L73))

> The head reaches cell `i + 1` iff it reaches cell `i` and then crosses it.

```lean
theorem reaches_succ_iff {a : TwoWayDA State Symbol} {t : ℕ → TapeSymbol Symbol} {i : ℕ}
    {s : State} : a.Reaches t (i + 1) s ↔ ∃ q, a.Reaches t i q ∧ a.Crosses t i q s
```

`Cslib.Automata.TwoWayDA.reaches_zero_iff` (theorem, [line 78](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L78))

> The head reaches cell `0` only in the initial state.

```lean
theorem reaches_zero_iff {a : TwoWayDA State Symbol} {t : ℕ → TapeSymbol Symbol} {s : State} :
    a.Reaches t 0 s ↔ a.start = s
```

`Cslib.Automata.TwoWayDA.crosses_tape_zero_iff` (theorem, [line 83](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L83))

> The head crosses the left endmarker in a single step.

```lean
theorem crosses_tape_zero_iff {a : TwoWayDA State Symbol} {w : List Symbol} {q s : State} :
    a.Crosses (tape w) 0 q s ↔ (a.tr q .leftEnd).1 = s
```

`Cslib.Automata.TwoWayDA.Crosses.congr` (theorem, [line 92](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L92))

> `a.Crosses t i` only depends on the cells up to `i`.

```lean
theorem Crosses.congr {a : TwoWayDA State Symbol} {t t' : ℕ → TapeSymbol Symbol} {i : ℕ}
    {q s : State} (h : a.Crosses t i q s) (ht : EqOn t t' (Iic i)) : a.Crosses t' i q s
```

`Cslib.Automata.TwoWayDA.Crosses.congr_iff` (theorem, [line 101](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L101))

> Two tapes that agree on the cells up to `i` have the same crossings of cell `i`.

```lean
theorem Crosses.congr_iff {a : TwoWayDA State Symbol} {t t' : ℕ → TapeSymbol Symbol} {i : ℕ}
    {q s : State} (ht : EqOn t t' (Iic i)) : a.Crosses t i q s ↔ a.Crosses t' i q s
```

`Cslib.Automata.TwoWayDA.Reaches.congr` (theorem, [line 106](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L106))

> `a.Reaches t i` only depends on the cells before `i`.

```lean
theorem Reaches.congr {a : TwoWayDA State Symbol} {t t' : ℕ → TapeSymbol Symbol} {i : ℕ}
    {s : State} (h : a.Reaches t i s) (ht : EqOn t t' (Iio i)) : a.Reaches t' i s
```

`Cslib.Automata.TwoWayDA.Reaches.congr_iff` (theorem, [line 115](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L115))

> Two tapes that agree on the cells before `i` reach cell `i` in the same states.

```lean
theorem Reaches.congr_iff {a : TwoWayDA State Symbol} {t t' : ℕ → TapeSymbol Symbol} {i : ℕ}
    {s : State} (ht : EqOn t t' (Iio i)) : a.Reaches t i s ↔ a.Reaches t' i s
```

`Cslib.Automata.TwoWayDA.exists_iterate_of_crosses` (theorem, [line 120](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L120))

> A crossing of cell `i` is realised by finitely many steps of the run.

```lean
theorem exists_iterate_of_crosses {a : TwoWayDA State Symbol} {w : List Symbol}
    {i : ℕ} {q s : State} (hi : i < w.length + 2) (h : a.Crosses (tape w) i q s) :
    ∃ n, (a.step w)^[n] ⟨q, ⟨i, by lia⟩⟩ = ⟨s, ⟨i + 1, by lia⟩⟩
```

`Cslib.Automata.TwoWayDA.exists_run_of_reaches` (theorem, [line 134](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L134))

> If the head reaches cell `i` in state `s`, then the run gets there after finitely many
> steps.

```lean
theorem exists_run_of_reaches {a : TwoWayDA State Symbol} {w : List Symbol}
    {i : ℕ} {s : State} (hi : i ≤ w.length + 2) (h : a.Reaches (tape w) i s) :
    ∃ n, a.run w n = ⟨s, ⟨i, by lia⟩⟩
```

`Cslib.Automata.TwoWayDA.crosses_of_iterate_ge` (theorem, [line 147](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L147))

> If `n` steps started at cell `i` end to the right of cell `i`, then the head crosses cell `i`
> within those `n` steps.

```lean
theorem crosses_of_iterate_ge {a : TwoWayDA State Symbol} {w : List Symbol} {n i : ℕ} {q : State}
    (hi : i < w.length + 2) (hpos : i + 1 ≤ ((a.step w)^[n] ⟨q, ⟨i, by lia⟩⟩).pos.val) :
    ∃ m ≤ n, ∃ s', (a.step w)^[m] ⟨q, ⟨i, by lia⟩⟩ = ⟨s', ⟨i + 1, by lia⟩⟩ ∧
      a.Crosses (tape w) i q s'
```

`Cslib.Automata.TwoWayDA.reaches_of_run_ge` (theorem, [line 174](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L174))

> If the run is at cell `j` or further after `n` steps, then it reached cell `j` within those
> `n` steps.

```lean
theorem reaches_of_run_ge {a : TwoWayDA State Symbol} {w : List Symbol} {n j : ℕ}
    (hj : j ≤ w.length + 2) (hpos : j ≤ (a.run w n).pos.val) :
    ∃ m ≤ n, ∃ s', a.run w m = ⟨s', ⟨j, by lia⟩⟩ ∧ a.Reaches (tape w) j s'
```

`Cslib.Automata.TwoWayDA.exists_run_iff_reaches` (theorem, [line 189](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L189))

> The run of `a` halts in state `s` iff the head reaches the cell after `⊣` in state `s`.

```lean
theorem exists_run_iff_reaches (a : TwoWayDA State Symbol) (w : List Symbol) (s : State) :
    (∃ n, a.run w n = ⟨s, Fin.last _⟩) ↔ a.Reaches (tape w) (w.length + 2) s
```

> ### The construction

`Cslib.Automata.TwoWayDA.CellExits` (inductive type, [line 205](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L205))

> `a.CellExits τ x q s`: started in state `q` on a cell containing `x`, the head leaves the cell
> to the right in state `s`, where `τ` describes the behaviour of the part of the tape to its left.

```lean
inductive CellExits (a : TwoWayDA State Symbol) (τ : State → Option State)
    (x : TapeSymbol Symbol) : State → State → Prop
  /-- The head moves right immediately. -/
  | right {q s} : a.tr q x = (s, .right) → CellExits a τ x q s
  /-- The head moves left and comes back in the state given by `τ`. -/
  | left {q p q' s} : a.tr q x = (p, .left) → τ p = some q' → CellExits a τ x q' s →
      CellExits a τ x q s
```

`Cslib.Automata.TwoWayDA.CellExits.unique` (theorem, [line 214](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L214))

> The state in which the head leaves a cell to the right is unique.

```lean
theorem CellExits.unique {a : TwoWayDA State Symbol} {τ : State → Option State}
    {x : TapeSymbol Symbol} {q s s' : State} (h : a.CellExits τ x q s)
    (h' : a.CellExits τ x q s') : s = s'
```

`Cslib.Automata.TwoWayDA.cross` (definition, [line 221](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L221))

> The state `s` such that `a.CellExits τ x q s`, or `none` if there is no such state.

```lean
noncomputable def cross (a : TwoWayDA State Symbol) (τ : State → Option State)
    (x : TapeSymbol Symbol) (q : State) : Option State
```

`Cslib.Automata.TwoWayDA.cross_eq_some_iff` (theorem, [line 226](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L226))

> `cross` computes `CellExits`.

```lean
theorem cross_eq_some_iff (a : TwoWayDA State Symbol) {τ : State → Option State}
    {x : TapeSymbol Symbol} {q s : State} :
    a.cross τ x q = some s ↔ a.CellExits τ x q s
```

`Cslib.Automata.TwoWayDA.crosses_succ_iff` (theorem, [line 237](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L237))

> If `τ` describes the crossings of cell `i`, then `a.CellExits τ` describes those of cell
> `i + 1`.

```lean
theorem crosses_succ_iff (a : TwoWayDA State Symbol) {t : ℕ → TapeSymbol Symbol} {i : ℕ}
    {τ : State → Option State} {q s : State}
    (hτ : ∀ p q', τ p = some q' ↔ a.Crosses t i p q') :
    a.Crosses t (i + 1) q s ↔ a.CellExits τ (t (i + 1)) q s
```

`Cslib.Automata.TwoWayDA.cross_eq_some_iff_crosses` (theorem, [line 255](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L255))

> If `τ` describes the crossings of cell `i`, then `a.cross τ` computes those of cell `i + 1`.

```lean
theorem cross_eq_some_iff_crosses (a : TwoWayDA State Symbol) {t : ℕ → TapeSymbol Symbol}
    {i : ℕ} {τ : State → Option State} {q s : State}
    (hτ : ∀ p q', τ p = some q' ↔ a.Crosses t i p q') :
    a.cross τ (t (i + 1)) q = some s ↔ a.Crosses t (i + 1) q s
```

`Cslib.Automata.TwoWayDA.ResponseTable` (structure, [line 263](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L263))

> The state of Shepherdson's one-way automaton after reading a prefix `w`, recording how runs
> leave `⊢w` to the right.

```lean
structure ResponseTable (State : Type*) where
  /-- The state in which the head first leaves `⊢w` to the right, or `none` if it never leaves. -/
  firstExit : Option State
  /-- For a state `q` re-entering `⊢w` at its last cell, the state in which the head next leaves
  `⊢w` to the right, or `none` if it never leaves. -/
  reentry : State → Option State
```

`Cslib.Automata.TwoWayDA.toDAFinAcc` (definition, [line 279](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L279))

> Shepherdson's one-way deterministic automaton for a two-way deterministic automaton.

```lean
noncomputable def toDAFinAcc (a : TwoWayDA State Symbol) :
    DA.FinAcc (ResponseTable State) Symbol
```

> ### Correctness

`Cslib.Automata.TwoWayDA.mtr_toDAFinAcc_reentry` (theorem, [line 289](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L289))

> The `reentry` component of the state reached after reading `w` describes the crossings of the
> last cell of `⊢w`.

```lean
theorem mtr_toDAFinAcc_reentry (a : TwoWayDA State Symbol) (w : List Symbol) (q s : State) :
    (a.toDAFinAcc.mtr a.toDAFinAcc.start w).reentry q = some s ↔
      a.Crosses (tape w) w.length q s
```

`Cslib.Automata.TwoWayDA.mtr_toDAFinAcc_firstExit` (theorem, [line 302](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L302))

> The `firstExit` component of the state reached after reading `w` is the state in which the head
> first leaves `⊢w` to the right.

```lean
theorem mtr_toDAFinAcc_firstExit (a : TwoWayDA State Symbol) (w : List Symbol) (s : State) :
    (a.toDAFinAcc.mtr a.toDAFinAcc.start w).firstExit = some s ↔
      a.Reaches (tape w) (w.length + 1) s
```

`Cslib.Automata.TwoWayDA.language_toDAFinAcc` (theorem, [line 316](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L316))

> Shepherdson's construction preserves the language.

```lean
theorem language_toDAFinAcc (a : TwoWayDA State Symbol) :
    language a.toDAFinAcc = language a
```

`Cslib.Automata.TwoWayDA.card_toDAFinAcc_state` (theorem, [line 333](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean#L333))

> Shepherdson's construction has `(n + 1) ^ (n + 1)` states.

```lean
theorem card_toDAFinAcc_state [Finite State] :
    Nat.card (ResponseTable State) = (Nat.card State + 1) ^ (Nat.card State + 1)
```

## Depends on

- [Deterministic Automata](../da/basic.md)
- [Deterministic Two-Way Automaton](basic.md)

## Sources

- [Cslib/Computability/Automata/TwoWayDA/ToDA.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/ToDA.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Automata.TwoWayDA.ToDA.json)
