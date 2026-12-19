---
catalog: module
lean: Cslib.WordRAM.Signature, Cslib.WordRAM.Semantics, Cslib.WordRAM.Semantics.Refines, Cslib.WordRAM.Semantics.Refines.refl, Cslib.WordRAM.Semantics.Refines.trans, Cslib.WordRAM.BinOp, Cslib.WordRAM.shiftLeftChecked, Cslib.WordRAM.shiftLeftChecked_eq_some_iff, Cslib.WordRAM.BinOp.evalExact, Cslib.WordRAM.BinOp.evalTotalNat, Cslib.WordRAM.BinOp.evalTotalNat_of_evalExact_eq_some, Cslib.WordRAM.StandardOp, Cslib.WordRAM.StandardOp.arity, Cslib.WordRAM.standardSignature, Cslib.WordRAM.Semantics.ofBinOp, Cslib.WordRAM.Semantics.ofBinOp_interp_bin, Cslib.WordRAM.Semantics.ofBinOp_interp_const, Cslib.WordRAM.Semantics.ofBinOp_interp_width, Cslib.WordRAM.Semantics.exact, Cslib.WordRAM.Semantics.totalNat, Cslib.WordRAM.Semantics.exact_refines_totalNat
statement: formalized
proof: formalized
---

# Operation signatures and semantics for word RAMs

`Cslib.Computability.Machines.WordRAM.Operations`, in [Cslib/Computability/Machines/WordRAM/Operations.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean), by Samuel Schlesinger.

> Separates word-RAM operation syntax (`Signature`, reusing `Cslib.Circuits.Signature`) from
> per-width partial evaluation on `BitVec w` (`Semantics`), so one fixed program runs under multiple
> interpretations (e.g. restricted RAM [Hagerup][Hagerup1998], AC⁰ RAM [Andersson, Miltersen and
> Thorup][AnderssonMiltersenThorup1999], or multiplication RAM
> [Fredman and Willard][FredmanWillard1993]).
>
> `standardSignature` provides ten binary operations (`BinOp`), nullary natural literals, and a
> word-width query, following the overflow-faulting model of [MIT–ULB CompGeom Group][Tromino2025]:
>
> * `Semantics.exact` faults on overflow (`const`, `add`, `mul`, `shiftLeft`), subtraction underflow,
>   and division or remainder by zero.
> * `Semantics.totalNat` clamps underflowing subtraction to `0#w` and follows Lean's `x / 0 = 0`,
>   `x % 0 = x` conventions while still faulting on overflow, and is refined by `Semantics.exact`.
>
> ## References
>
> * [A. Andersson, P. B. Miltersen and M. Thorup, *Fusion trees can be implemented with AC⁰
>   instructions only*][AnderssonMiltersenThorup1999]
> * [M. L. Fredman and D. E. Willard, *Surpassing the information theoretic bound with fusion
>   trees*][FredmanWillard1993]
> * [T. Hagerup, *Sorting and searching on the word RAM*][Hagerup1998]
> * [MIT–ULB CompGeom Group, *Undecidability of tiling with a tromino*][Tromino2025]

> ## Operation signatures and semantics

`Cslib.WordRAM.Signature` (abbreviation, [line 48](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L48))

> A signature of primitive word-RAM operation symbols with fixed finite arities, independent of
> their interpretation.

```lean
abbrev Signature
```

`Cslib.WordRAM.Semantics` (structure, [line 55](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L55))

> Per-width operational semantics for a `Signature`.
>
> `interp w f args` evaluates `f` on `w`-bit words and returns `none` when `f` is undefined or
> overflows at word width `w` (causing a fault).

```lean
structure Semantics (σ : Signature.{u}) where
  /-- Partial evaluation of an operation on `w`-bit words; `none` signals a fault. -/
  interp : (w : ℕ) → (f : σ.Op) → (Fin (σ.Arity f) → BitVec w) → Option (BitVec w)
```

`Cslib.WordRAM.Semantics.Refines` (definition, [line 61](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L61))

> `S₁.Refines S₂`: every value returned by `S₁` is returned identically by `S₂`, while `S₂` may
> additionally define values where `S₁` faults.

```lean
def Semantics.Refines {σ : Signature.{u}} (S₁ S₂ : Semantics σ) : Prop
```

`Cslib.WordRAM.Semantics.Refines.refl` (theorem, [line 67](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L67))

> Refinement of semantics is reflexive.

```lean
theorem Semantics.Refines.refl {σ : Signature.{u}} (S : Semantics σ) : S.Refines S
```

`Cslib.WordRAM.Semantics.Refines.trans` (theorem, [line 72](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L72))

> Refinement of semantics is transitive.

```lean
theorem Semantics.Refines.trans {σ : Signature.{u}} {S₁ S₂ S₃ : Semantics σ}
    (h₁ : S₁.Refines S₂) (h₂ : S₂.Refines S₃) : S₁.Refines S₃
```

> ## Binary and standard operations

`Cslib.WordRAM.BinOp` (inductive type, [line 79](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L79))

> Binary arithmetic, bitwise, and shift operations of `standardSignature`.

```lean
inductive BinOp where
  /-- Addition (`x + y`). -/
  | add
  /-- Subtraction (`x - y`). -/
  | sub
  /-- Multiplication (`x * y`). -/
  | mul
  /-- Euclidean division, rounding down (`x / y`). -/
  | div
  /-- Euclidean remainder (`x % y`). -/
  | mod
  /-- Bitwise AND (`x &&& y`). -/
  | and
  /-- Bitwise OR (`x ||| y`). -/
  | or
  /-- Bitwise XOR (`x ^^^ y`). -/
  | xor
  /-- Left shift (`x <<< y`). -/
  | shiftLeft
  /-- Logical right shift (`x >>> y`). -/
  | shiftRight
  deriving DecidableEq, Repr
```

`Cslib.WordRAM.shiftLeftChecked` (definition, [line 106](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L106))

> Width-guarded exact left shift on `BitVec w`: returns `some 0#w` when `x = 0#w`, returns
> `some (x <<< y)` when `y.toNat < w` and `x.toNat <<< y.toNat < 2 ^ w`, and faults (`none`)
> otherwise. Checking `y.toNat < w` avoids allocating large naturals during evaluation while
> preserving exact overflow semantics (`shiftLeftChecked_eq_some_iff`).

```lean
def shiftLeftChecked {w : ℕ} (x y : BitVec w) : Option (BitVec w)
```

`Cslib.WordRAM.shiftLeftChecked_eq_some_iff` (theorem, [line 113](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L113))

> `shiftLeftChecked x y = some val` iff `x.toNat <<< y.toNat < 2 ^ w` and `x <<< y = val`.

```lean
theorem shiftLeftChecked_eq_some_iff {w : ℕ} {x y val : BitVec w} :
    shiftLeftChecked x y = some val ↔ x.toNat <<< y.toNat < 2 ^ w ∧ x <<< y = val
```

`Cslib.WordRAM.BinOp.evalExact` (definition, [line 131](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L131))

> Exact partial evaluation of a binary operation on `BitVec w`: overflow on `add`, `mul`, or
> `shiftLeft`, subtraction below zero, and division or remainder by zero return `none`.

```lean
def BinOp.evalExact : BinOp → {w : ℕ} → BitVec w → BitVec w → Option (BitVec w)
```

`Cslib.WordRAM.BinOp.evalTotalNat` (definition, [line 147](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L147))

> Lean-`Nat` evaluation of a binary operation on `BitVec w`: matches `BinOp.evalExact` except
> that subtraction saturates at `0#w` and division/remainder by `0#w` follow Lean's `x / 0#w = 0#w`,
> `x % 0#w = x` conventions. Overflow on `add`, `mul`, and `shiftLeft` still returns `none`.

```lean
def BinOp.evalTotalNat : BinOp → {w : ℕ} → BitVec w → BitVec w → Option (BitVec w)
```

`Cslib.WordRAM.BinOp.evalTotalNat_of_evalExact_eq_some` (theorem, [line 160](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L160))

> Whenever `BinOp.evalExact` succeeds, `BinOp.evalTotalNat` returns the same word.

```lean
theorem BinOp.evalTotalNat_of_evalExact_eq_some {w : ℕ} {f : BinOp} {x y val : BitVec w}
    (h : f.evalExact x y = some val) : f.evalTotalNat x y = some val
```

`Cslib.WordRAM.StandardOp` (inductive type, [line 177](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L177))

> Standard operations, including nullary natural literals and a word-width query.

```lean
inductive StandardOp where
  /-- A binary operation. -/
  | bin (f : BinOp)
  /-- A natural literal, checked against the word width at execution time. -/
  | const (val : ℕ)
  /-- The word width `w`, taking no register arguments. -/
  | width
  deriving DecidableEq, Repr
```

`Cslib.WordRAM.StandardOp.arity` (abbreviation, [line 187](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L187))

> The arity of a standard operation.

```lean
abbrev StandardOp.arity : StandardOp → ℕ
```

`Cslib.WordRAM.standardSignature` (abbreviation, [line 192](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L192))

> The signature of `StandardOp` symbols and their arities.

```lean
abbrev standardSignature : Signature.{0}
```

> ## Named semantics for `standardSignature`

`Cslib.WordRAM.Semantics.ofBinOp` (definition, [line 200](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L200))

> Extend a choice of binary operations to the standard signature. Literals must fit in one
> word, and the width query returns the word width itself.

```lean
def Semantics.ofBinOp (eval : BinOp → {w : ℕ} → BitVec w → BitVec w → Option (BitVec w)) :
    Semantics standardSignature
```

`Cslib.WordRAM.Semantics.ofBinOp_interp_bin` (theorem, [line 209](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L209))

> Interpreting `.bin f` under `Semantics.ofBinOp eval` evaluates `eval f`.

```lean
theorem Semantics.ofBinOp_interp_bin
    (eval : BinOp → {w : ℕ} → BitVec w → BitVec w → Option (BitVec w))
    (w : ℕ) (f : BinOp) (args : Fin 2 → BitVec w) :
    (Semantics.ofBinOp eval).interp w (.bin f) args = eval f (args 0) (args 1)
```

`Cslib.WordRAM.Semantics.ofBinOp_interp_const` (theorem, [line 216](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L216))

> A literal under `Semantics.ofBinOp` faults precisely when it does not fit in one word.

```lean
theorem Semantics.ofBinOp_interp_const
    (eval : BinOp → {w : ℕ} → BitVec w → BitVec w → Option (BitVec w))
    (w n : ℕ) (args : Fin 0 → BitVec w) :
    (Semantics.ofBinOp eval).interp w (.const n) args =
      if n < 2 ^ w then some (BitVec.ofNat w n) else none
```

`Cslib.WordRAM.Semantics.ofBinOp_interp_width` (theorem, [line 224](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L224))

> Interpreting `.width` under `Semantics.ofBinOp` returns `some (BitVec.ofNat w w)`.

```lean
theorem Semantics.ofBinOp_interp_width
    (eval : BinOp → {w : ℕ} → BitVec w → BitVec w → Option (BitVec w))
    (w : ℕ) (args : Fin 0 → BitVec w) :
    (Semantics.ofBinOp eval).interp w .width args = some (BitVec.ofNat w w)
```

`Cslib.WordRAM.Semantics.exact` (abbreviation, [line 230](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L230))

> Exact word-RAM semantics for `standardSignature`.

```lean
abbrev Semantics.exact : Semantics standardSignature
```

`Cslib.WordRAM.Semantics.totalNat` (abbreviation, [line 234](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L234))

> Lean-`Nat` word-RAM semantics for `standardSignature`.

```lean
abbrev Semantics.totalNat : Semantics standardSignature
```

`Cslib.WordRAM.Semantics.exact_refines_totalNat` (theorem, [line 239](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean#L239))

> Every defined operation under `Semantics.exact` evaluates identically under
> `Semantics.totalNat`.

```lean
theorem Semantics.exact_refines_totalNat : Semantics.exact.Refines Semantics.totalNat
```

## Depends on

- [Signatures and interpretations](../../circuit/signature.md)

## Sources

- [Cslib/Computability/Machines/WordRAM/Operations.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/WordRAM/Operations.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Machines.WordRAM.Operations.json)
