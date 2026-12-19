---
catalog: module
lean: Cslib.WordRAM.Terminal, Cslib.WordRAM.Outcome, Cslib.WordRAM.step, Cslib.WordRAM.step_of_length_le, Cslib.WordRAM.step_alu_fault, Cslib.WordRAM.step_halt, Cslib.WordRAM.step_eq_halt_iff, Cslib.WordRAM.Next, Cslib.WordRAM.Next.deterministic, Cslib.WordRAM.Next.of_copy, Cslib.WordRAM.Next.of_alu, Cslib.WordRAM.Next.of_load, Cslib.WordRAM.Next.of_store, Cslib.WordRAM.Next.of_jump, Cslib.WordRAM.Next.of_branch, Cslib.WordRAM.Next.of_branch_pos, Cslib.WordRAM.Next.of_branch_neg, Cslib.WordRAM.RunPath, Cslib.WordRAM.RunPath.apply_eq_of_head_eq, Cslib.WordRAM.RunPath.eq_of_terminal, Cslib.WordRAM.Terminates, Cslib.WordRAM.Terminates.of_step, Cslib.WordRAM.Terminates.head, Cslib.WordRAM.Terminates.of_path, Cslib.WordRAM.Terminates.unique, Cslib.WordRAM.Next.of_refines, Cslib.WordRAM.Terminates.of_refines
statement: formalized
proof: formalized
---

# Operational semantics of word RAMs

`Cslib.Computability.Machines.WordRAM.Execution`, in [Cslib/Computability/Machines/WordRAM/Execution.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean), by Erik Demaine, Samuel Schlesinger.

> Unit-cost operational semantics following [Cormen, Leiserson, Rivest and Stein][CLRS2009],
> Section 2.2 and [MIT–ULB CompGeom Group][Tromino2025]. Every executed step costs `1`, including
> the final stopping step (halt, faulting instruction, or out-of-bounds fetch); preparing `Data.init`
> and inspecting final memory or output are uncharged calling conventions.
>
> * `step` continues to a successor state (`Outcome.next`) or stops with a `Terminal` outcome
>   (`Terminal.halt` retaining final data and scalar output, or `Terminal.fault`).
> * `RunPath` is a `RelSeries` of continuing steps (`Next`). Determinism gives uniqueness of
>   terminal outcomes and exact instruction counts (`Terminates.unique`).
> * `Terminates.of_refines` preserves halting executions under semantic refinement.
>
> ## References
>
> * [T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein, *Introduction to
>   Algorithms*][CLRS2009], Section 2.2
> * [MIT–ULB CompGeom Group, *Undecidability of tiling with a tromino*][Tromino2025]

> ## Single-step operational semantics

`Cslib.WordRAM.Terminal` (inductive type, [line 45](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L45))

> Terminal outcome of a word-RAM execution: either halting (retaining final registers and memory
> alongside the scalar output word) or faulting.

```lean
inductive Terminal (w r : ℕ) where
  /-- Execution halts with final data `data` and scalar output `val`. -/
  | halt (data : Data w r) (val : BitVec w)
  /-- Execution faults (out-of-bounds fetch, undefined operation, or overflow). -/
  | fault
```

`Cslib.WordRAM.Outcome` (inductive type, [line 53](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L53))

> Outcome of executing a single instruction at word width `w`: either continuing to a successor
> state or stopping with a `Terminal` outcome.

```lean
inductive Outcome (w r : ℕ) where
  /-- Execution continues in state `s`. -/
  | next (s : State w r)
  /-- Execution terminates with `out`. -/
  | stop (out : Terminal w r)
```

`Cslib.WordRAM.step` (definition, [line 61](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L61))

> Execute one instruction of program `p` under semantics `S` at word width `w`. Fetching past
> the end of `p` or applying an ALU operation that returns `none` faults.

```lean
def step (S : Semantics σ) (w : ℕ) (p : Program σ r) (s : State w r) : Outcome w r
```

`Cslib.WordRAM.step_of_length_le` (theorem, [line 86](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L86))

> Stepping past the end of `p` faults.

```lean
theorem step_of_length_le (h : p.length ≤ s.pc) : step S w p s = .stop .fault
```

`Cslib.WordRAM.step_alu_fault` (theorem, [line 90](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L90))

> Stepping on `alu f dst args` faults if `f` returns `none`.

```lean
theorem step_alu_fault {f : σ.Op} {dst : Fin r} {args : Fin (σ.Arity f) → Fin r}
    (hp : p[s.pc]? = some (.alu f dst args))
    (hf : S.interp w f (s.data.regs ∘ args) = none) :
    step S w p s = .stop .fault
```

`Cslib.WordRAM.step_halt` (theorem, [line 97](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L97))

> Stepping on `halt i` halts with `s.data` and output `s.data.regs i`.

```lean
theorem step_halt {i : Fin r} (hp : p[s.pc]? = some (.halt i)) :
    step S w p s = .stop (.halt s.data (s.data.regs i))
```

`Cslib.WordRAM.step_eq_halt_iff` (theorem, [line 102](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L102))

> Characterization of halting steps.

```lean
theorem step_eq_halt_iff {d : Data w r} {val : BitVec w} :
    step S w p s = .stop (.halt d val) ↔
      d = s.data ∧ ∃ i, p[s.pc]? = some (.halt i) ∧ s.data.regs i = val
```

> ## Continuing transitions, computation paths, and termination

`Cslib.WordRAM.Next` (definition, [line 120](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L120))

> Single-step continuing transition relation: one step of `p` under `S` at word width `w` leads
> from `s` to `t`.

```lean
def Next (S : Semantics σ) (w : ℕ) (p : Program σ r) (s t : State w r) : Prop
```

`Cslib.WordRAM.Next.deterministic` (theorem, [line 128](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L128))

> `Next S w p` is deterministic: each state has at most one successor.

```lean
theorem deterministic : Relator.RightUnique (Next S w p)
```

`Cslib.WordRAM.Next.of_copy` (theorem, [line 132](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L132))

> `Next` introduction for `copy`.

```lean
theorem of_copy {dst src : Fin r} (hp : p[s.pc]? = some (.copy dst src)) :
    Next S w p s ⟨s.pc + 1, s.data.setReg dst (s.data.regs src)⟩
```

`Cslib.WordRAM.Next.of_alu` (theorem, [line 137](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L137))

> `Next` introduction for `alu`.

```lean
theorem of_alu {f : σ.Op} {dst : Fin r} {args : Fin (σ.Arity f) → Fin r} {val : BitVec w}
    (hp : p[s.pc]? = some (.alu f dst args))
    (hf : S.interp w f (s.data.regs ∘ args) = some val) :
    Next S w p s ⟨s.pc + 1, s.data.setReg dst val⟩
```

`Cslib.WordRAM.Next.of_load` (theorem, [line 144](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L144))

> `Next` introduction for `load`.

```lean
theorem of_load {dst addr : Fin r} (hp : p[s.pc]? = some (.load dst addr)) :
    Next S w p s ⟨s.pc + 1, s.data.setReg dst (s.data.mem (s.data.regs addr))⟩
```

`Cslib.WordRAM.Next.of_store` (theorem, [line 149](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L149))

> `Next` introduction for `store`.

```lean
theorem of_store {addr src : Fin r} (hp : p[s.pc]? = some (.store addr src)) :
    Next S w p s ⟨s.pc + 1, s.data.setMem (s.data.regs addr) (s.data.regs src)⟩
```

`Cslib.WordRAM.Next.of_jump` (theorem, [line 154](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L154))

> `Next` introduction for `jump`.

```lean
theorem of_jump {target : ℕ} (hp : p[s.pc]? = some (.jump target)) :
    Next S w p s ⟨target, s.data⟩
```

`Cslib.WordRAM.Next.of_branch` (theorem, [line 159](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L159))

> `Next` introduction for `branch`.

```lean
theorem of_branch {c : Cond r} {target : ℕ} (hp : p[s.pc]? = some (.branch c target)) :
    Next S w p s ⟨if c.Holds s.data then target else s.pc + 1, s.data⟩
```

`Cslib.WordRAM.Next.of_branch_pos` (theorem, [line 164](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L164))

> `Next` introduction for a taken `branch`.

```lean
theorem of_branch_pos {c : Cond r} {target : ℕ} (hp : p[s.pc]? = some (.branch c target))
    (hc : c.Holds s.data) : Next S w p s ⟨target, s.data⟩
```

`Cslib.WordRAM.Next.of_branch_neg` (theorem, [line 169](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L169))

> `Next` introduction for a fall-through `branch`.

```lean
theorem of_branch_neg {c : Cond r} {target : ℕ} (hp : p[s.pc]? = some (.branch c target))
    (hc : ¬c.Holds s.data) : Next S w p s ⟨s.pc + 1, s.data⟩
```

`Cslib.WordRAM.RunPath` (abbreviation, [line 176](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L176))

> A nonempty sequence of states connected by continuing machine steps.

```lean
abbrev RunPath (S : Semantics σ) (w : ℕ) (p : Program σ r)
```

`Cslib.WordRAM.RunPath.apply_eq_of_head_eq` (theorem, [line 184](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L184))

> Two continuing paths from the same starting state agree at every shared step index.

```lean
theorem apply_eq_of_head_eq {q₁ q₂ : RunPath S w p} (hhead : q₁.head = q₂.head)
    (i : ℕ) (h₁ : i ≤ q₁.length) (h₂ : i ≤ q₂.length) :
    q₁ ⟨i, Nat.lt_succ_of_le h₁⟩ = q₂ ⟨i, Nat.lt_succ_of_le h₂⟩
```

`Cslib.WordRAM.RunPath.eq_of_terminal` (theorem, [line 195](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L195))

> Two continuing paths from the same starting state that end at states with no outgoing
> transition are equal.

```lean
theorem eq_of_terminal {q₁ q₂ : RunPath S w p} (hhead : q₁.head = q₂.head)
    (h₁ : ∀ v, ¬Next S w p q₁.last v) (h₂ : ∀ v, ¬Next S w p q₂.last v) :
    q₁ = q₂
```

`Cslib.WordRAM.Terminates` (definition, [line 211](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L211))

> `Terminates S w p s out n`: running `p` under `S` at word width `w` from `s` terminates with
> `out` (either `.halt d val` or `.fault`) after `n` steps, including the final stopping step (halt,
> faulting instruction, or out-of-bounds fetch).

```lean
def Terminates (S : Semantics σ) (w : ℕ) (p : Program σ r) (s : State w r) (out : Terminal w r)
    (n : ℕ) : Prop
```

`Cslib.WordRAM.Terminates.of_step` (theorem, [line 221](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L221))

> A state that immediately stops does so in `1` step.

```lean
theorem of_step (h : step S w p s = .stop out) : Terminates S w p s out 1
```

`Cslib.WordRAM.Terminates.head` (theorem, [line 225](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L225))

> Prepending a continuing transition increments the termination step count by `1`.

```lean
theorem head (h : Next S w p s t) (ht : Terminates S w p t out n) :
    Terminates S w p s out (n + 1)
```

`Cslib.WordRAM.Terminates.of_path` (theorem, [line 231](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L231))

> Prepending a continuing path adds its length to the termination step count.

```lean
theorem of_path (q : RunPath S w p) (ht : Terminates S w p q.last out n) :
    Terminates S w p q.head out (q.length + n)
```

`Cslib.WordRAM.Terminates.unique` (theorem, [line 239](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L239))

> Determinism of termination: the terminal outcome (halting data and output, or fault) and exact
> step count are unique.

```lean
theorem unique (h : Terminates S w p s out n) (h' : Terminates S w p s out' n') :
    out = out' ∧ n = n'
```

> ## Semantic refinement

`Cslib.WordRAM.Next.of_refines` (theorem, [line 257](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L257))

> A continuing transition is preserved under semantic refinement.

```lean
theorem Next.of_refines (h : Next S₁ w p s t) (href : S₁.Refines S₂) : Next S₂ w p s t
```

`Cslib.WordRAM.Terminates.of_refines` (theorem, [line 275](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean#L275))

> Halting executions (with final data, output, and exact step count) are preserved under
> semantic refinement.

```lean
theorem Terminates.of_refines (h : Terminates S₁ w p s (.halt d val) n) (href : S₁.Refines S₂) :
    Terminates S₂ w p s (.halt d val) n
```

## Depends on

- [Word-RAM programs, states, and input conventions](defs.md)

## Sources

- [Cslib/Computability/Machines/WordRAM/Execution.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Execution.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Machines.WordRAM.Execution.json)
