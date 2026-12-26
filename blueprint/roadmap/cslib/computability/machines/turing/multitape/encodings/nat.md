---
catalog: module
lean: Cslib.Encoding.bitsSucc, Cslib.Encoding.length_bitsSucc_le, Cslib.Encoding.bitsSucc_encNat, Cslib.Encoding.bitsPred, Cslib.Encoding.length_bitsPred_le, Cslib.Encoding.bitsPred_encNat, Turing.MultiTapeTM.ComputableInTimeAndSpace.nat_succ, Turing.MultiTapeTM.ComputableInTimeAndSpace.nat_pred, Turing.MultiTapeTM.ComputableInTimeAndSpace.nat_div_two, Turing.MultiTapeTM.ComputableInTimeAndSpace.nat_bodd, Turing.MultiTapeTM.ComputableInTimeAndSpace.nat_decide_eq_zero, Turing.MultiTapeTM.computableInTimeAndSpace_nat_decide_eq_zero
statement: formalized
proof: formalized
---

# Complexity of basic operations on natural numbers

`Cslib.Computability.Machines.Turing.MultiTape.Encodings.Nat`, in [Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean), by Christian Reitwiessner.

> Relative to the binary encoding `Cslib.Encoding.encNat`, which has the least significant bit
> first, the successor, the predecessor, halving, the parity and the test for zero are computable in
> linear time and zero space. The successor and the predecessor are computed by subsequential
> transducers, since the carry and the borrow run in reading order.
>
> A borrow that reaches the most significant bit turns it into a leading zero, which has to be
> dropped. The transducer for the predecessor therefore buffers the bit that ends the borrow,
> emits it only if another bit follows, and buffers each subsequent bit until the next transition
> or the end of the input.
>
> ## Main definitions
>
> * `Cslib.Encoding.bitsSucc`: the successor on binary words.
> * `Cslib.Encoding.bitsPred`: the predecessor on binary words.
>
> ## Main results
>
> * `Cslib.Encoding.bitsSucc_encNat`, `Cslib.Encoding.bitsPred_encNat`: these are the successor and
>   the predecessor on codes of natural numbers.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.nat_succ`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.nat_pred`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.nat_div_two`,
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.nat_bodd`: operations on a computable output.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.nat_decide_eq_zero`: the test for zero.
> * `Turing.MultiTapeTM.computableInTimeAndSpace_nat_decide_eq_zero`: the test of the input for zero,
>   in constant time.

> ### The successor on codes

`Cslib.Encoding.bitsSucc` (definition, [line 53](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L53))

> The successor on binary words, least significant bit first.

```lean
def bitsSucc : List Bool → List Bool
```

`Cslib.Encoding.length_bitsSucc_le` (theorem, [line 58](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L58))

```lean
theorem length_bitsSucc_le (w : List Bool) : (bitsSucc w).length ≤ w.length + 1
```

`Cslib.Encoding.bitsSucc_encNat` (theorem, [line 62](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L62))

> `bitsSucc` is the successor on codes of natural numbers.

```lean
theorem bitsSucc_encNat (n : ℕ) : bitsSucc (encNat n) = encNat (n + 1)
```

> ### The predecessor on codes

`Cslib.Encoding.bitsPred` (definition, [line 80](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L80))

> The predecessor on binary words, least significant bit first, with the empty word and hence
> zero mapped to itself. A borrow that reaches the last bit removes it, so that codes without leading
> zeros are mapped to such codes.
>
> This is the predecessor of the value only on the empty word and on words that contain `true`: on a
> non-empty word of `false` bits, which is zero written with leading zeros, the borrow never ends and
> every bit becomes `true`.

```lean
def bitsPred : List Bool → List Bool
```

`Cslib.Encoding.length_bitsPred_le` (theorem, [line 86](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L86))

```lean
theorem length_bitsPred_le (w : List Bool) : (bitsPred w).length ≤ w.length
```

`Cslib.Encoding.bitsPred_encNat` (theorem, [line 90](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L90))

> `bitsPred` is the predecessor on codes of natural numbers.

```lean
theorem bitsPred_encNat (n : ℕ) : bitsPred (encNat n) = encNat (n - 1)
```

> ### Machines

`Turing.MultiTapeTM.ComputableInTimeAndSpace.nat_succ` (theorem, [line 125](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L125))

> Taking the successor of a computable number adds at most one step and uses the same space.

```lean
theorem ComputableInTimeAndSpace.nat_succ
    (h : ComputableInTimeAndSpace f encIn encNat t s := by exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => f x + 1) encIn encNat (fun x => t x + 1) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.nat_pred` (theorem, [line 169](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L169))

> Taking the predecessor of a computable number adds at most one step and uses the same space.

```lean
theorem ComputableInTimeAndSpace.nat_pred
    (h : ComputableInTimeAndSpace f encIn encNat t s := by exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => f x - 1) encIn encNat (fun x => t x + 1) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.nat_div_two` (theorem, [line 178](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L178))

> Halving a computable number preserves both bounds: it drops the least significant bit.

```lean
theorem ComputableInTimeAndSpace.nat_div_two
    (h : ComputableInTimeAndSpace f encIn encNat t s := by exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => f x / 2) encIn encNat t s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.nat_bodd` (theorem, [line 187](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L187))

> Taking the parity of a computable number adds at most one step and uses the same space.

```lean
theorem ComputableInTimeAndSpace.nat_bodd
    (h : ComputableInTimeAndSpace f encIn encNat t s := by exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => (f x).bodd) encIn encBool (fun x => t x + 1) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.nat_decide_eq_zero` (theorem, [line 197](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L197))

> Testing a computable number for zero adds at most one step and uses the same space: only the
> first bit of its code is inspected.

```lean
theorem ComputableInTimeAndSpace.nat_decide_eq_zero
    (h : ComputableInTimeAndSpace f encIn encNat t s := by exact computableInTimeAndSpace_id) :
    ComputableInTimeAndSpace (fun x => decide (f x = 0)) encIn encBool (fun x => t x + 1) s
```

`Turing.MultiTapeTM.computableInTimeAndSpace_nat_decide_eq_zero` (theorem, [line 210](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L210))

> The test for zero is computable in constant time and zero space, since it is constant except
> on zero.

```lean
theorem computableInTimeAndSpace_nat_decide_eq_zero :
    ComputableInTimeAndSpaceOfLength (fun n : ℕ => decide (n = 0)) encNat encBool
      (fun _ => 4) 0
```

## Depends on

- [Default encodings](../../../../encoding/basic.md)
- [Deterministic Multi-Tape Turing Machines](../deterministic.md)

## Proof depends on

- [Complexity of Almost Constant Functions](../combinators/almostconstant.md)
- [Complexity of operations on the first bit of a Boolean word](headcases.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean at 2fd7d778](https://github.com/leanprover/cslib/blob/2fd7d7788ee10402f3598be5e1a4254e8b5dbee2/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Encodings.Nat.json)
