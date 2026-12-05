---
catalog: module
lean: Cslib.Encoding.bitsSucc, Cslib.Encoding.length_bitsSucc_le, Cslib.Encoding.bitsSucc_encNat, Cslib.Encoding.bitsPred, Cslib.Encoding.length_bitsPred_le, Cslib.Encoding.bitsPred_encNat, Turing.MultiTapeTM.computableInTimeAndSpace_bitsSucc, Turing.MultiTapeTM.computableInTimeAndSpace_nat_succ, Turing.MultiTapeTM.computableInTimeAndSpace_bitsPred, Turing.MultiTapeTM.computableInTimeAndSpace_nat_pred, Turing.MultiTapeTM.computableInTimeAndSpace_nat_div_two, Turing.MultiTapeTM.computableInTimeAndSpace_nat_bodd, Turing.MultiTapeTM.computableInTimeAndSpace_nat_decide_eq_zero
statement: formalized
proof: formalized
---

# Complexity of basic operations on natural numbers

`Cslib.Computability.Machines.Turing.MultiTape.Encodings.Nat`, in [Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean), by Christian Reitwiessner.

> Relative to the binary encoding `Cslib.Encoding.encNat`, which has the least significant bit
> first, the successor, the predecessor, halving and the parity are computable in linear time and
> zero space. The successor and the predecessor are computed by subsequential transducers, since
> the carry and the borrow run in reading order.
>
> A borrow that reaches the most significant bit turns it into a leading zero, which has to be
> dropped. The transducer for the predecessor therefore delays the bit that ends the borrow by one
> symbol, and drops it at the end of the input.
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
> * `Turing.MultiTapeTM.computableInTimeAndSpace_nat_succ`: the successor.
> * `Turing.MultiTapeTM.computableInTimeAndSpace_nat_pred`: the predecessor.
> * `Turing.MultiTapeTM.computableInTimeAndSpace_nat_div_two`: halving.
> * `Turing.MultiTapeTM.computableInTimeAndSpace_nat_bodd`: the parity.
> * `Turing.MultiTapeTM.computableInTimeAndSpace_nat_decide_eq_zero`: the test for zero.

> ### The successor on codes

`Cslib.Encoding.bitsSucc` (definition, [line 50](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L50))

> The successor on binary words, least significant bit first.

```lean
def bitsSucc : List Bool → List Bool
```

`Cslib.Encoding.length_bitsSucc_le` (theorem, [line 55](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L55))

```lean
theorem length_bitsSucc_le (w : List Bool) : (bitsSucc w).length ≤ w.length + 1
```

`Cslib.Encoding.bitsSucc_encNat` (theorem, [line 59](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L59))

> `bitsSucc` is the successor on codes of natural numbers.

```lean
theorem bitsSucc_encNat (n : ℕ) : bitsSucc (encNat n) = encNat (n + 1)
```

> ### The predecessor on codes

`Cslib.Encoding.bitsPred` (definition, [line 77](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L77))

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

`Cslib.Encoding.length_bitsPred_le` (theorem, [line 83](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L83))

```lean
theorem length_bitsPred_le (w : List Bool) : (bitsPred w).length ≤ w.length
```

`Cslib.Encoding.bitsPred_encNat` (theorem, [line 87](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L87))

> `bitsPred` is the predecessor on codes of natural numbers.

```lean
theorem bitsPred_encNat (n : ℕ) : bitsPred (encNat n) = encNat (n - 1)
```

> ### Machines

`Turing.MultiTapeTM.computableInTimeAndSpace_bitsSucc` (theorem, [line 125](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L125))

> `bitsSucc` is computable in linear time and zero space.

```lean
theorem computableInTimeAndSpace_bitsSucc :
    ComputableInTimeAndSpaceOfLength bitsSucc encBits encBits (2 * · + 2) 0
```

`Turing.MultiTapeTM.computableInTimeAndSpace_nat_succ` (theorem, [line 131](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L131))

> The successor is computable in linear time and zero space.

```lean
theorem computableInTimeAndSpace_nat_succ :
    ComputableInTimeAndSpaceOfLength (· + 1) encNat encNat (2 * · + 2) 0
```

`Turing.MultiTapeTM.computableInTimeAndSpace_bitsPred` (theorem, [line 170](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L170))

> `bitsPred` is computable in linear time and zero space.

```lean
theorem computableInTimeAndSpace_bitsPred :
    ComputableInTimeAndSpaceOfLength bitsPred encBits encBits (2 * · + 1) 0
```

`Turing.MultiTapeTM.computableInTimeAndSpace_nat_pred` (theorem, [line 177](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L177))

> The predecessor is computable in linear time and zero space.

```lean
theorem computableInTimeAndSpace_nat_pred :
    ComputableInTimeAndSpaceOfLength (· - 1) encNat encNat (2 * · + 1) 0
```

`Turing.MultiTapeTM.computableInTimeAndSpace_nat_div_two` (theorem, [line 182](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L182))

> Halving is computable in linear time and zero space: it drops the least significant bit.

```lean
theorem computableInTimeAndSpace_nat_div_two :
    ComputableInTimeAndSpaceOfLength (· / 2) encNat encNat (2 * · + 1) 0
```

`Turing.MultiTapeTM.computableInTimeAndSpace_nat_bodd` (theorem, [line 189](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L189))

> The parity is computable in linear time and zero space: it is the least significant bit.

```lean
theorem computableInTimeAndSpace_nat_bodd :
    ComputableInTimeAndSpaceOfLength Nat.bodd encNat encBool (2 * · + 2) 0
```

`Turing.MultiTapeTM.computableInTimeAndSpace_nat_decide_eq_zero` (theorem, [line 198](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean#L198))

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
- [Machines on encoded values](basic.md)
- [Complexity of operations on the first bit of a Boolean word](headcases.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean at 63e8565c](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Nat.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Encodings.Nat.json)
