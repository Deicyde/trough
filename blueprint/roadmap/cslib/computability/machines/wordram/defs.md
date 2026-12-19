---
catalog: module
lean: Cslib.WordRAM.Cond, Cslib.WordRAM.Instr, Cslib.WordRAM.Instr.const, Cslib.WordRAM.Instr.bin, Cslib.WordRAM.Instr.width, Cslib.WordRAM.Program, Cslib.WordRAM.Data, Cslib.WordRAM.Data.setReg, Cslib.WordRAM.Data.setMem, Cslib.WordRAM.State, Cslib.WordRAM.Cond.Holds, Cslib.WordRAM.Data.init, Cslib.WordRAM.State.init, Cslib.WordRAM.Data.init_mem_zero, Cslib.WordRAM.Data.init_mem_of_ne_zero, Cslib.WordRAM.Data.init_mem_ofNat_succ, Cslib.WordRAM.Data.init_mem_ofNat_succ_of_lt
statement: formalized
proof: formalized
---

# Word-RAM programs, states, and input conventions

`Cslib.Computability.Machines.WordRAM.Defs`, in [Cslib/Computability/Machines/WordRAM/Defs.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean), by Erik Demaine, Samuel Schlesinger.

> Defines width-independent instructions (`Instr`, `Program`) and `w`-bit machine states (`Data`,
> `State`) for the bounded-word RAM, adapted from [MIT–ULB CompGeom Group][Tromino2025].
> The operational semantics lives in `WordRAM.Execution`.
>
> `Program σ r` does not index over the word width `w`, so one fixed program runs at every word
> width while `Data w r` and `State w r` store `BitVec w` registers, memory cells, and addresses
> directly. `Data.init` places `input.length` at address `0#w` and input words at
> `1#w, …, (input.length)#w` (requiring `input.length < 2 ^ w`).
>
> ## References
>
> * [MIT–ULB CompGeom Group, *Undecidability of tiling with a tromino*][Tromino2025]

> ## Branch conditions, instructions, and programs

`Cslib.WordRAM.Cond` (inductive type, [line 40](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L40))

> Branch conditions comparing two registers.

```lean
inductive Cond (r : ℕ) where
  /-- Registers `i` and `j` hold equal words. -/
  | eq (i j : Fin r)
  /-- Register `i` holds a strictly smaller unsigned word than register `j`. -/
  | lt (i j : Fin r)
  deriving DecidableEq, Repr
```

`Cslib.WordRAM.Instr` (inductive type, [line 49](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L49))

> Flat word-RAM instructions over operation signature `σ` and `r` registers. Jump and branch
> targets are zero-based instruction indices.

```lean
inductive Instr (σ : Signature.{u}) (r : ℕ) where
  /-- `copy dst src` copies register `src` into register `dst`. -/
  | copy (dst src : Fin r)
  /-- `alu op dst args` applies operation `op` to registers `args` and writes the result to `dst`,
  faulting if `op` returns `none`. -/
  | alu (op : σ.Op) (dst : Fin r) (args : Fin (σ.Arity op) → Fin r)
  /-- `load dst addr` loads the memory cell addressed by register `addr` into register `dst`. -/
  | load (dst addr : Fin r)
  /-- `store addr src` stores register `src` into the memory cell addressed by register `addr`. -/
  | store (addr src : Fin r)
  /-- Unconditionally jump to instruction index `target`. -/
  | jump (target : ℕ)
  /-- Jump to instruction index `target` if `cond` holds, and advance `pc` by `1` otherwise. -/
  | branch (cond : Cond r) (target : ℕ)
  /-- Halt with the contents of register `reg` as scalar output (preserving final data). -/
  | halt (reg : Fin r)
```

`Cslib.WordRAM.Instr.const` (abbreviation, [line 84](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L84))

> Load a literal via a nullary ALU instruction. Both standard semantics fault if it overflows.

```lean
abbrev Instr.const (dst : Fin r) (val : ℕ) : Instr standardSignature r
```

`Cslib.WordRAM.Instr.bin` (abbreviation, [line 88](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L88))

> Apply binary operation `f` of `standardSignature` to registers `i` and `j`, writing to `dst`.

```lean
abbrev Instr.bin (f : BinOp) (dst i j : Fin r) : Instr standardSignature r
```

`Cslib.WordRAM.Instr.width` (abbreviation, [line 92](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L92))

> Write the word width `w` into register `dst` under `standardSignature`.

```lean
abbrev Instr.width (dst : Fin r) : Instr standardSignature r
```

`Cslib.WordRAM.Program` (abbreviation, [line 97](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L97))

> A flat word-RAM program over operation signature `σ` and `r` registers is a list of instructions
> indexed by the program counter.

```lean
abbrev Program (σ : Signature.{u}) (r : ℕ)
```

> ## Data, states, and input convention

`Cslib.WordRAM.Data` (structure, [line 103](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L103))

> Register file and indirectly addressed memory of a `w`-bit machine with `r` registers.

```lean
structure Data (w r : ℕ) where
  /-- Contents of the `r` registers (`w`-bit words). -/
  regs : Fin r → BitVec w
  /-- Contents of memory, indexed by `w`-bit addresses. -/
  mem : BitVec w → BitVec w
```

`Cslib.WordRAM.Data.setReg` (definition, [line 111](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L111))

> Update register `i` to `val`.

```lean
def Data.setReg (x : Data w r) (i : Fin r) (val : BitVec w) : Data w r
```

`Cslib.WordRAM.Data.setMem` (definition, [line 116](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L116))

> Update memory address `addr` to `val`.

```lean
def Data.setMem (x : Data w r) (addr val : BitVec w) : Data w r
```

`Cslib.WordRAM.State` (structure, [line 121](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L121))

> A `w`-bit machine state: the program counter and the register/memory data.

```lean
structure State (w r : ℕ) where
  /-- Zero-based index of the next instruction to execute. -/
  pc : ℕ
  /-- Current `w`-bit register and memory contents. -/
  data : Data w r
```

`Cslib.WordRAM.Cond.Holds` (definition, [line 129](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L129))

> Whether a branch condition holds of the register file.

```lean
def Cond.Holds : Cond r → Data w r → Prop
```

`Cslib.WordRAM.Data.init` (definition, [line 143](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L143))

> Initial machine data for an input word list `input : List (BitVec w)` with
> `input.length < 2 ^ w`: all registers `0#w`, `BitVec.ofNat w input.length` at memory address `0#w`,
> the input words at addresses `1#w, …, (input.length)#w`, and `0#w` elsewhere.

```lean
def Data.init (input : List (BitVec w)) (hlen : input.length < 2 ^ w) : Data w r
```

`Cslib.WordRAM.State.init` (definition, [line 149](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L149))

> Initial machine state for an input word list: program counter `0` and `Data.init input hlen`.

```lean
def State.init (input : List (BitVec w)) (hlen : input.length < 2 ^ w) : State w r
```

`Cslib.WordRAM.Data.init_mem_zero` (theorem, [line 160](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L160))

> Memory address `0#w` holds `BitVec.ofNat w input.length` in `Data.init`.

```lean
theorem Data.init_mem_zero {input : List (BitVec w)} (hlen : input.length < 2 ^ w) :
    (Data.init input hlen : Data w r).mem 0#w = BitVec.ofNat w input.length
```

`Cslib.WordRAM.Data.init_mem_of_ne_zero` (theorem, [line 165](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L165))

> Any nonzero address `a` holds `input[a.toNat - 1]?.getD 0#w` in `Data.init`.

```lean
theorem Data.init_mem_of_ne_zero {input : List (BitVec w)} (hlen : input.length < 2 ^ w)
    {a : BitVec w} (ha : a ≠ 0#w) :
    (Data.init input hlen : Data w r).mem a = input[a.toNat - 1]?.getD 0#w
```

`Cslib.WordRAM.Data.init_mem_ofNat_succ` (theorem, [line 172](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L172))

> For `a + 1 < 2 ^ w`, memory address `BitVec.ofNat w (a + 1)` holds `input[a]?.getD 0#w` in
> `Data.init`.

```lean
theorem Data.init_mem_ofNat_succ {input : List (BitVec w)} (hlen : input.length < 2 ^ w)
    {a : ℕ} (ha : a + 1 < 2 ^ w) :
    (Data.init input hlen : Data w r).mem (BitVec.ofNat w (a + 1)) = input[a]?.getD 0#w
```

`Cslib.WordRAM.Data.init_mem_ofNat_succ_of_lt` (theorem, [line 182](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean#L182))

> For `a < input.length`, memory address `BitVec.ofNat w (a + 1)` holds `input[a]` in
> `Data.init`.

```lean
theorem Data.init_mem_ofNat_succ_of_lt {input : List (BitVec w)} (hlen : input.length < 2 ^ w)
    {a : ℕ} (ha : a < input.length) :
    (Data.init input hlen : Data w r).mem (BitVec.ofNat w (a + 1)) = input[a]
```

## Depends on

- [Operation signatures and semantics for word RAMs](operations.md)

## Sources

- [Cslib/Computability/Machines/WordRAM/Defs.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Defs.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Machines.WordRAM.Defs.json)
