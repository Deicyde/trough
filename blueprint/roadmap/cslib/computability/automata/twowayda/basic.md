---
catalog: module
lean: Cslib.Automata.TwoWayDA.TapeSymbol, Cslib.Automata.TwoWayDA.Direction, Cslib.Automata.TwoWayDA, Cslib.Automata.TwoWayDACfg, Cslib.Automata.TwoWayDACfg.IsHalted, Cslib.Automata.TwoWayDACfg.IsAccepting, Cslib.Automata.TwoWayDA.tape, Cslib.Automata.TwoWayDA.step, Cslib.Automata.TwoWayDA.initCfg, Cslib.Automata.TwoWayDA.run, Cslib.Automata.TwoWayDA.tape_zero, Cslib.Automata.TwoWayDA.tape_succ_lt, Cslib.Automata.TwoWayDA.tape_last, Cslib.Automata.TwoWayDA.tape_append_of_le, Cslib.Automata.TwoWayDA.run_zero, Cslib.Automata.TwoWayDA.run_succ, Cslib.Automata.TwoWayDA.step_of_isHalted, Cslib.Automata.TwoWayDA.run_eq_of_isHalted_of_le, Cslib.Automata.TwoWayDA.accepts_iff_of_isHalted
statement: formalized
proof: formalized
---

# Deterministic Two-Way Automaton

`Cslib.Computability.Automata.TwoWayDA.Basic`, in [Cslib/Computability/Automata/TwoWayDA/Basic.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean), by Ehab Saade, Mohamd Assi.

> A Deterministic Two-Way Automaton (`TwoWayDA`) reads a finite input word delimited by left and
> right endmarkers (`⊢` and `⊣`), moving its input head one cell left or right at each step.
>
> Following [Kozen1997] (Lectures 17–18) and [Shepherdson1959], the automaton is required to move
> right whenever it reads the left endmarker (`tr_leftEnd`), so the head can never fall off the left
> end of the tape. The automaton halts as soon as it moves right off the right endmarker, and accepts
> if and only if it enters an accepting state upon halting.
>
> ## Main definitions
>
> * `TwoWayDA.TapeSymbol`, the tape alphabet consisting of `leftEnd`, input symbols, and `rightEnd`.
> * `TwoWayDA.Direction`, the head movement direction (`left` or `right`).
> * `TwoWayDA`, a deterministic two-way automaton.
> * `TwoWayDACfg`, a configuration (state and head position) on a fixed input word.
> * `TwoWayDA.step` and `TwoWayDA.run`, single-step and multi-step deterministic execution.
> * `Acceptor (TwoWayDA State Symbol) Symbol`, language acceptance via halting in an accepting state.
>
> ## Implementation notes
>
> Unlike `TwoWayNA` (which follows [Vardi1989] without endmarkers, stopping immediately upon leaving
> the right end of the input), `TwoWayDA` includes explicit left and right endmarkers (`leftEnd` and
> `rightEnd`) and a total deterministic transition function, following [Kozen1997] and
> [Shepherdson1959]. Explicit endmarkers allow deterministic two-way automata to detect the right
> boundary of the input and reverse direction, and are intended to support the direct
> `(n + 1) ^ (n + 1)` Shepherdson/Kozen determinization.
>
> Acceptance is specified via an accepting-state set `accept : Set State` checked upon stepping right
> off `⊣`. This matches `DA.FinAcc` and `TwoWayNA` rather than Kozen's convention of halting upon
> entering dedicated accept/reject states.
>
> ## References
>
> * [Dexter C. Kozen, *Automata and Computability*, Lectures 17–18][Kozen1997]
> * [John C. Shepherdson, *The Reduction of Two-Way Automata to One-Way Automata*,
>   1959][Shepherdson1959]
> * [Moshe Y. Vardi, *A Note on the Reduction of Two-Way Automata to One-Way Automata*][Vardi1989]

`Cslib.Automata.TwoWayDA.TapeSymbol` (inductive type, [line 60](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L60))

> Tape symbols of a two-way deterministic automaton: left endmarker `⊢`, an input symbol, or
> right endmarker `⊣`.

```lean
inductive TapeSymbol (Symbol : Type*) where
  /-- The left endmarker `⊢`. -/
  | leftEnd
  /-- An input symbol. -/
  | sym (a : Symbol)
  /-- The right endmarker `⊣`. -/
  | rightEnd
deriving DecidableEq
```

`Cslib.Automata.TwoWayDA.Direction` (inductive type, [line 70](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L70))

> Direction of head movement of a two-way deterministic automaton.

```lean
inductive Direction where
  /-- Move one cell to the left. -/
  | left
  /-- Move one cell to the right. -/
  | right
deriving DecidableEq
```

`Cslib.Automata.TwoWayDA` (structure, [line 85](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L85))

> A deterministic two-way automaton (`TwoWayDA`) with left and right endmarkers.
>
> On every step, the automaton reads the tape symbol under the head, transitions to a new state, and
> moves the head one cell left or right. The axiom `tr_leftEnd` guarantees that the head never leaves
> the tape to the left. Moving right off the right endmarker halts the computation, accepting iff the
> resulting state belongs to `accept`.

```lean
structure TwoWayDA (State Symbol : Type*) where
  /-- The transition function mapping a state and tape symbol to the next state and direction. -/
  tr : State → TwoWayDA.TapeSymbol Symbol → State × TwoWayDA.Direction
  /-- The initial state of the automaton. -/
  start : State
  /-- The set of accepting states. -/
  accept : Set State
  /-- On the left endmarker, the automaton must move right so the head cannot leave the tape to
  the left. -/
  tr_leftEnd : ∀ q, (tr q .leftEnd).2 = .right
```

`Cslib.Automata.TwoWayDACfg` (structure, [line 103](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L103))

> A configuration of a `TwoWayDA` running on a fixed input word `input`: the current state and
> head position.
>
> Position `0` is the left endmarker `⊢`, positions `1, ..., input.length` are the input symbols,
> position `input.length + 1` is the right endmarker `⊣`, and `Fin.last _` (`input.length + 2`) is
> the halted position just past the right endmarker.

```lean
structure TwoWayDACfg (State : Type*) {Symbol : Type*} (input : List Symbol) where
  /-- The current state of the automaton. -/
  state : State
  /-- The current head position (`Fin.last _` indicates that the automaton has halted). -/
  pos : Fin (input.length + 3)
```

`Cslib.Automata.TwoWayDACfg.IsHalted` (definition, [line 114](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L114))

> A configuration is halted when the head has moved right off the right endmarker.

```lean
def IsHalted (c : TwoWayDACfg State input) : Prop
```

`Cslib.Automata.TwoWayDACfg.IsAccepting` (definition, [line 118](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L118))

> A configuration is accepting when it is halted in an accepting state of `a`.

```lean
def IsAccepting (a : TwoWayDA State Symbol) (c : TwoWayDACfg State input) : Prop
```

`Cslib.Automata.TwoWayDA.tape` (definition, [line 130](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L130))

> Reads the tape symbol of `⊢ input ⊣` at position `i : ℕ` (`0` is `leftEnd`,
> `1, ..., input.length` are the input symbols, and positions `≥ input.length + 1` yield
> `rightEnd`).

```lean
def tape (input : List Symbol) : ℕ → TapeSymbol Symbol
```

`Cslib.Automata.TwoWayDA.step` (definition, [line 136](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L136))

> Performs one step of `a` on `input`. Halted configurations (`c.pos = Fin.last _`) are fixed
> points.

```lean
def step (a : TwoWayDA State Symbol) (input : List Symbol) (c : TwoWayDACfg State input) :
    TwoWayDACfg State input
```

`Cslib.Automata.TwoWayDA.initCfg` (definition, [line 146](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L146))

> The initial configuration of `a` on `input`: state `a.start` at the left endmarker `0`.

```lean
def initCfg (a : TwoWayDA State Symbol) (input : List Symbol) : TwoWayDACfg State input
```

`Cslib.Automata.TwoWayDA.run` (definition, [line 150](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L150))

> The configuration of `a` on `input` after `n` steps.

```lean
def run (a : TwoWayDA State Symbol) (input : List Symbol) (n : ℕ) : TwoWayDACfg State input
```

`Cslib.Automata.TwoWayDA.tape_zero` (theorem, [line 161](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L161))

> Position `0` on the tape holds the left endmarker `⊢`.

```lean
theorem tape_zero (input : List Symbol) : tape input 0 = .leftEnd
```

`Cslib.Automata.TwoWayDA.tape_succ_lt` (theorem, [line 166](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L166))

> Position `i + 1` (for `i < input.length`) holds the `i`-th input symbol.

```lean
theorem tape_succ_lt (input : List Symbol) {i : ℕ} (h : i < input.length) :
    tape input (i + 1) = .sym input[i]
```

`Cslib.Automata.TwoWayDA.tape_last` (theorem, [line 172](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L172))

> Position `input.length + 1` on the tape holds the right endmarker `⊣`.

```lean
theorem tape_last (input : List Symbol) :
    tape input (input.length + 1) = .rightEnd
```

`Cslib.Automata.TwoWayDA.tape_append_of_le` (theorem, [line 177](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L177))

> Appending to the input does not change the cells up to the end of the old input.

```lean
theorem tape_append_of_le {w v : List Symbol} {j : ℕ} (hj : j ≤ w.length) :
    tape w j = tape (w ++ v) j
```

`Cslib.Automata.TwoWayDA.run_zero` (theorem, [line 183](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L183))

> After zero steps, `run` is at `initCfg`.

```lean
theorem run_zero (a : TwoWayDA State Symbol) (input : List Symbol) :
    a.run input 0 = a.initCfg input
```

`Cslib.Automata.TwoWayDA.run_succ` (theorem, [line 189](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L189))

> Stepping a run once applies `step` to the current configuration.

```lean
theorem run_succ (a : TwoWayDA State Symbol) (input : List Symbol) (n : ℕ) :
    a.run input (n + 1) = a.step input (a.run input n)
```

`Cslib.Automata.TwoWayDA.step_of_isHalted` (theorem, [line 195](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L195))

> A halted configuration is a fixed point of `step`.

```lean
theorem step_of_isHalted (a : TwoWayDA State Symbol) {input : List Symbol}
    {c : TwoWayDACfg State input} (h : c.IsHalted) :
    a.step input c = c
```

`Cslib.Automata.TwoWayDA.run_eq_of_isHalted_of_le` (theorem, [line 202](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L202))

> Once a run halts at step `m`, it stays in the same configuration for all `n ≥ m`.

```lean
theorem run_eq_of_isHalted_of_le (a : TwoWayDA State Symbol) {input : List Symbol} {m n : ℕ}
    (h : (a.run input m).IsHalted) (hmn : m ≤ n) :
    a.run input n = a.run input m
```

`Cslib.Automata.TwoWayDA.accepts_iff_of_isHalted` (theorem, [line 212](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean#L212))

> If a `TwoWayDA` halts on `input` at step `n`, it accepts `input` iff the halted state is in
> `a.accept`.

```lean
theorem accepts_iff_of_isHalted (a : TwoWayDA State Symbol) {input : List Symbol} {n : ℕ}
    (h : (a.run input n).IsHalted) :
    Accepts a input ↔ (a.run input n).state ∈ a.accept
```

## Depends on

- [Acceptor](../acceptors/acceptor.md)

## Sources

- [Cslib/Computability/Automata/TwoWayDA/Basic.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Automata/TwoWayDA/Basic.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Automata.TwoWayDA.Basic.json)
