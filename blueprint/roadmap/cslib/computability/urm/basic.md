---
catalog: module
lean: Cslib.URM.Regs.write_read_self, Cslib.URM.Regs.write_read_of_ne, Cslib.URM.State.isHalted_iff, Cslib.URM.State.ext, Cslib.URM.Instr.IsJump, Cslib.URM.Instr.Z_nonJump, Cslib.URM.Instr.S_nonJump, Cslib.URM.Instr.T_nonJump, Cslib.URM.Instr.J_IsJump, Cslib.URM.Instr.shiftJumps_of_nonJump, Cslib.URM.Instr.JumpsBoundedBy, Cslib.URM.Instr.jumpsBoundedBy_of_nonJump, Cslib.URM.Instr.JumpsBoundedBy.mono, Cslib.URM.Instr.JumpsBoundedBy.shiftJumps, Cslib.URM.Instr.capJump, Cslib.URM.Instr.capJump_Z, Cslib.URM.Instr.capJump_S, Cslib.URM.Instr.capJump_T, Cslib.URM.Instr.capJump_J, Cslib.URM.Instr.JumpsBoundedBy.capJump, Cslib.URM.Instr.capJump_idempotent, Cslib.URM.Program.mem_maxRegister
statement: formalized
proof: formalized
---

# URM Basic Lemmas

`Cslib.Computability.URM.Basic`, in [Cslib/Computability/URM/Basic.lean](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean), by Jesse Alama.

> This file contains basic lemmas and helper operations for URM types.
>
> ## Main definitions
>
> - `Instr.IsJump`: predicate for jump instructions
> - `Instr.JumpsBoundedBy`: checks if jump targets are bounded
> - `Instr.capJump`: caps jump targets to a given length
>
> ## Main results
>
> - `Regs.write_read_self`, `Regs.write_read_of_ne`: register read/write lemmas
> - `State.isHalted_iff`, `State.ext`: state lemmas
> - `JumpsBoundedBy.mono`: bounded jumps are monotonic in the bound
> - `JumpsBoundedBy.shiftJumps`: shifting preserves bounded jumps
> - `Program.mem_maxRegister`: instruction maxRegister bounded by program maxRegister

> ## Register Lemmas

`Cslib.URM.Regs.write_read_self` (theorem, [line 42](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L42))

```lean
theorem write_read_self (σ : Regs) (n v : ℕ) : (σ.write n v).read n = v
```

`Cslib.URM.Regs.write_read_of_ne` (theorem, [line 46](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L46))

```lean
theorem write_read_of_ne (σ : Regs) (m n v : ℕ) (h : m ≠ n) :
    (σ.write n v).read m = σ.read m
```

> ## State Lemmas

`Cslib.URM.State.isHalted_iff` (theorem, [line 57](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L57))

```lean
theorem isHalted_iff (s : State) (p : Program) : s.isHalted p ↔ p.length ≤ s.pc
```

`Cslib.URM.State.ext` (theorem, [line 61](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L61))

> Extensionality for State: two states are equal iff their components are equal.

```lean
theorem ext {s₁ s₂ : State} (hpc : s₁.pc = s₂.pc) (hregs : s₁.regs = s₂.regs) : s₁ = s₂
```

> ## Instruction Lemmas

> ## Jump Instructions

`Cslib.URM.Instr.IsJump` (definition, [line 73](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L73))

> An instruction is a jump instruction.

```lean
def IsJump : Instr → Prop
```

`Cslib.URM.Instr.Z_nonJump` (theorem, [line 82](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L82))

> Z instruction is not a jump.

```lean
theorem Z_nonJump (n : ℕ) : ¬(Z n).IsJump
```

`Cslib.URM.Instr.S_nonJump` (theorem, [line 86](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L86))

> S instruction is not a jump.

```lean
theorem S_nonJump (n : ℕ) : ¬(S n).IsJump
```

`Cslib.URM.Instr.T_nonJump` (theorem, [line 90](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L90))

> T instruction is not a jump.

```lean
theorem T_nonJump (m n : ℕ) : ¬(T m n).IsJump
```

`Cslib.URM.Instr.J_IsJump` (theorem, [line 94](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L94))

> J instruction is a jump.

```lean
theorem J_IsJump (m n q : ℕ) : (J m n q).IsJump
```

`Cslib.URM.Instr.shiftJumps_of_nonJump` (theorem, [line 97](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L97))

> shiftJumps is identity for non-jumping instructions.

```lean
theorem shiftJumps_of_nonJump {instr : Instr}
    (h : ¬instr.IsJump) (offset : ℕ) : instr.shiftJumps offset = instr
```

> ## Bounded Jump Targets

`Cslib.URM.Instr.JumpsBoundedBy` (definition, [line 107](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L107))

> An instruction's jump target is bounded by a given length.
> Non-jump instructions trivially satisfy this.

```lean
def JumpsBoundedBy (len : ℕ) : Instr → Prop
```

`Cslib.URM.Instr.jumpsBoundedBy_of_nonJump` (theorem, [line 115](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L115))

> Non-jumping instructions have bounded jumps for any length.

```lean
theorem jumpsBoundedBy_of_nonJump {instr : Instr} (h : ¬instr.IsJump)
    (len : ℕ) : instr.JumpsBoundedBy len
```

`Cslib.URM.Instr.JumpsBoundedBy.mono` (theorem, [line 122](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L122))

> JumpsBoundedBy is monotonic: if bounded for len1, then bounded for any len2 ≥ len1.

```lean
theorem JumpsBoundedBy.mono {instr : Instr} {len1 len2 : ℕ}
    (h : instr.JumpsBoundedBy len1) (hle : len1 ≤ len2) :
    instr.JumpsBoundedBy len2
```

`Cslib.URM.Instr.JumpsBoundedBy.shiftJumps` (theorem, [line 128](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L128))

> shiftJumps preserves bounded jumps with adjusted bound.

```lean
theorem JumpsBoundedBy.shiftJumps {instr : Instr} {len offset : ℕ}
    (h : instr.JumpsBoundedBy len) :
    (instr.shiftJumps offset).JumpsBoundedBy (offset + len)
```

> ## Jump Target Capping

`Cslib.URM.Instr.capJump` (definition, [line 139](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L139))

> Cap a jump target to be at most `len`. Non-jump instructions are unchanged.

```lean
def capJump (len : ℕ) : Instr → Instr
```

`Cslib.URM.Instr.capJump_Z` (theorem, [line 146](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L146))

```lean
theorem capJump_Z (len n : ℕ) : (Z n).capJump len = Z n
```

`Cslib.URM.Instr.capJump_S` (theorem, [line 149](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L149))

```lean
theorem capJump_S (len n : ℕ) : (S n).capJump len = S n
```

`Cslib.URM.Instr.capJump_T` (theorem, [line 152](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L152))

```lean
theorem capJump_T (len m n : ℕ) : (T m n).capJump len = T m n
```

`Cslib.URM.Instr.capJump_J` (theorem, [line 155](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L155))

```lean
theorem capJump_J (len m n q : ℕ) :
    (J m n q).capJump len = J m n (min q len)
```

`Cslib.URM.Instr.JumpsBoundedBy.capJump` (theorem, [line 159](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L159))

> capJump always produces an instruction with bounded jump.

```lean
theorem JumpsBoundedBy.capJump (len : ℕ) (instr : Instr) :
    (instr.capJump len).JumpsBoundedBy len
```

`Cslib.URM.Instr.capJump_idempotent` (theorem, [line 167](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L167))

> capJump is idempotent: capping twice is the same as capping once.

```lean
theorem capJump_idempotent (len : ℕ) (instr : Instr) :
    (instr.capJump len).capJump len = instr.capJump len
```

`Cslib.URM.Program.mem_maxRegister` (theorem, [line 178](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean#L178))

> Any instruction in a program has maxRegister at most the program's maxRegister.

```lean
theorem mem_maxRegister {p : Program} {instr : Instr} (h : instr ∈ p) :
    instr.maxRegister ≤ p.maxRegister
```

## Depends on

- [URM Core Definitions](defs.md)

## Sources

- [Cslib/Computability/URM/Basic.lean at 131fe0f9](https://github.com/leanprover/cslib/blob/131fe0f921d4eefd1ba65be460cd4036ded60763/Cslib/Computability/URM/Basic.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Computability.URM.Basic.json)
