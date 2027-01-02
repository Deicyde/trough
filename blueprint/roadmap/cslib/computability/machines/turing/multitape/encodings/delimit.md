---
catalog: module
lean: Cslib.Encoding.undelimitOr, Cslib.Encoding.undelimitOr_nil_left, Cslib.Encoding.undelimitOr_delimit_append, Cslib.Encoding.undelimitAll, Cslib.Encoding.undelimitAll_delimit_append, Cslib.Encoding.length_undelimitOr_le, Cslib.Encoding.length_undelimitAll_le, Turing.MultiTapeTM.ComputableInTimeAndSpace.delimit, Turing.MultiTapeTM.ComputableInTimeAndSpace.undelimitOr, Turing.MultiTapeTM.ComputableInTimeAndSpace.undelimit, Turing.MultiTapeTM.ComputableInTimeAndSpace.dropDelimited, Turing.MultiTapeTM.ComputableInTimeAndSpace.undelimitAll
statement: formalized
proof: formalized
---

# Complexity of operations on delimited Boolean words

`Cslib.Computability.Machines.Turing.MultiTape.Encodings.Delimit`, in [Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean), by Christian Reitwiessner.

> The functions `delimit`, `undelimit`, `undelimitOr`, `dropDelimited` and `undelimitAll` are
> computable by multitape Turing machines in linear time and zero work space.
> The constructions use subsequential transducers for `delimit` and `undelimitOr`.
> Taking the empty default gives `undelimit`. Sequential transducers suffice for `dropDelimited`
> and `undelimitAll`.
>
> ## Main definitions
>
> * `Cslib.Encoding.undelimitOr` decodes the first word like `Cslib.Encoding.undelimit` and
>   supplies a default on empty input.
> * `Cslib.Encoding.undelimitAll` concatenates all decoded words.
>
> ## Main results
>
> * `Cslib.Encoding.undelimitAll_delimit_append` decodes a leading codeword and continues
>   decoding the suffix.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.delimit`: encode the output as a delimited word.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.undelimitOr` and
>   `Turing.MultiTapeTM.ComputableInTimeAndSpace.undelimit`: decode the first word, with an
>   optional default on empty input.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.dropDelimited`: copy the suffix after the first
>   codeword.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.undelimitAll`: decode and concatenate all
>   codewords.

`Cslib.Encoding.undelimitOr` (definition, [line 47](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean#L47))

> Decode the first word with `undelimit`, and use `e` when the input is empty.

```lean
def undelimitOr (e : List Bool) : List Bool → List Bool
```

`Cslib.Encoding.undelimitOr_nil_left` (theorem, [line 54](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean#L54))

```lean
theorem undelimitOr_nil_left : undelimitOr [] = undelimit
```

`Cslib.Encoding.undelimitOr_delimit_append` (theorem, [line 59](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean#L59))

```lean
theorem undelimitOr_delimit_append (e w u : List Bool) :
    undelimitOr e (delimit w ++ u) = w
```

`Cslib.Encoding.undelimitAll` (definition, [line 66](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean#L66))

> The concatenation of the words whose delimited codes make up `w`: removes all tags and
> delimiters. A trailing tag `true` without a data bit is ignored.

```lean
def undelimitAll : List Bool → List Bool
```

`Cslib.Encoding.undelimitAll_delimit_append` (theorem, [line 72](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean#L72))

```lean
theorem undelimitAll_delimit_append (w u : List Bool) :
    undelimitAll (delimit w ++ u) = w ++ undelimitAll u
```

`Cslib.Encoding.length_undelimitOr_le` (theorem, [line 77](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean#L77))

> Decoding with a default adds at most the length of the default.

```lean
theorem length_undelimitOr_le (e w : List Bool) :
    (undelimitOr e w).length ≤ w.length + e.length
```

`Cslib.Encoding.length_undelimitAll_le` (theorem, [line 82](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean#L82))

> Decoding all codewords does not make a word longer.

```lean
theorem length_undelimitAll_le (w : List Bool) : (undelimitAll w).length ≤ w.length
```

> ### Writing a delimited word

`Turing.MultiTapeTM.ComputableInTimeAndSpace.delimit` (theorem, [line 104](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean#L104))

> A function computable with some output encoding is computable with the delimited output
> encoding, in at most twice the time plus one step, and in the same space.

```lean
theorem ComputableInTimeAndSpace.delimit {α β : Type*} {f : α → β} {encIn : α ↪ List Bool}
    {encOut : β ↪ List Bool} {t s : α → ℕ} (h : ComputableInTimeAndSpace f encIn encOut t s) :
    ComputableInTimeAndSpace f encIn (encDelimited encOut) (fun a => 2 * t a + 1) s
```

> ### The word whose delimited code starts the input

`Turing.MultiTapeTM.ComputableInTimeAndSpace.undelimitOr` (theorem, [line 157](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean#L157))

> Decoding the first delimited word of a computable output adds at most the length of the
> default `e` to the time bound, and uses the same space.

```lean
theorem ComputableInTimeAndSpace.undelimitOr (h : ComputableInTimeAndSpace f encIn encOut t s)
    (e : List Bool) (henc : ∀ a, undelimitOr e (encOut (f a)) = encOut' (f' a)) :
    ComputableInTimeAndSpace f' encIn encOut' (fun a => t a + e.length) s
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.undelimit` (theorem, [line 166](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean#L166))

> Decoding the first delimited word of a computable output preserves both bounds.

```lean
theorem ComputableInTimeAndSpace.undelimit (h : ComputableInTimeAndSpace f encIn encOut t s)
    (henc : ∀ a, undelimit (encOut (f a)) = encOut' (f' a)) :
    ComputableInTimeAndSpace f' encIn encOut' t s
```

> ### What follows the first delimited code

`Turing.MultiTapeTM.ComputableInTimeAndSpace.dropDelimited` (theorem, [line 206](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean#L206))

> Dropping the first delimited word of a computable output preserves both bounds.

```lean
theorem ComputableInTimeAndSpace.dropDelimited (h : ComputableInTimeAndSpace f encIn encOut t s)
    (henc : ∀ a, dropDelimited (encOut (f a)) = encOut' (f' a)) :
    ComputableInTimeAndSpace f' encIn encOut' t s
```

> ### All delimited codes

`Turing.MultiTapeTM.ComputableInTimeAndSpace.undelimitAll` (theorem, [line 236](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean#L236))

> Decoding and concatenating all delimited words of a computable output preserves both bounds.

```lean
theorem ComputableInTimeAndSpace.undelimitAll (h : ComputableInTimeAndSpace f encIn encOut t s)
    (henc : ∀ a, undelimitAll (encOut (f a)) = encOut' (f' a)) :
    ComputableInTimeAndSpace f' encIn encOut' t s
```

## Depends on

- [Default encodings](../../../../encoding/basic.md)
- [Deterministic Multi-Tape Turing Machines](../deterministic.md)

## Proof depends on

- [Transducing the output of a machine](../combinators/transduceoutput.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Delimit.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Encodings.Delimit.json)
