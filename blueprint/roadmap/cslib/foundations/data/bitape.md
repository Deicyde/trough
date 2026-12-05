---
catalog: module
lean: Cslib.Turing.BiTape, Cslib.Turing.BiTape.nil, Cslib.Turing.BiTape.empty_eq_nil, Cslib.Turing.BiTape.mk₁, Cslib.Turing.BiTape.moveLeft, Cslib.Turing.BiTape.moveRight, Cslib.Turing.BiTape.move, Cslib.Turing.BiTape.optionMove, Cslib.Turing.BiTape.moveLeft_moveRight, Cslib.Turing.BiTape.moveRight_moveLeft, Cslib.Turing.BiTape.write, Cslib.Turing.BiTape.spaceUsed, Cslib.Turing.BiTape.spaceUsed_write, Cslib.Turing.BiTape.spaceUsed_mk₁, Cslib.Turing.BiTape.spaceUsed_move
statement: formalized
proof: formalized
---

# BiTape: Bidirectionally infinite TM tape representation using StackTape

`Cslib.Foundations.Data.BiTape`, in [Cslib/Foundations/Data/BiTape.lean](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean), by Bolton Bailey.

> This file defines `BiTape`, a tape representation for Turing machines
> in the form of an `List` of `Option` values,
> with the additional property that the list cannot end with `none`.
>
> ## Design
>
> Note that Mathlib has a `Tape` type, but it requires the alphabet type to be inhabited,
> and considers the ends of the tape to be filled with default values.
>
> This design requires the tape elements to be `Option` values, and ensures that
> `List`s of the base alphabet, rendered directly onto the tape by mapping over `some`,
> will not collide.
>
> ## Main definitions
>
> * `BiTape`: A tape with a head symbol and left/right contents stored as `StackTape`
> * `BiTape.move`: Move the tape head left or right
> * `BiTape.write`: Write a symbol at the current head position
> * `BiTape.spaceUsed`: The space used by the tape

`Cslib.Turing.BiTape` (structure, [line 46](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean#L46))

> A structure for bidirectionally-infinite Turing machine tapes
> that eventually take on blank `none` values

```lean
structure BiTape (Symbol : Type*) where
  /-- The symbol currently under the tape head -/
  head : Option Symbol
  /-- The contents to the left of the head -/
  left : StackTape Symbol
  /-- The contents to the right of the head -/
  right : StackTape Symbol
```

`Cslib.Turing.BiTape.nil` (definition, [line 59](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean#L59))

> The empty `BiTape`

```lean
def nil : BiTape Symbol
```

`Cslib.Turing.BiTape.empty_eq_nil` (lemma, [line 68](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean#L68))

```lean
lemma empty_eq_nil : (∅ : BiTape Symbol) = nil
```

`Cslib.Turing.BiTape.mk₁` (definition, [line 75](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean#L75))

> Given a `List` of `Symbol`s, construct a `BiTape` by mapping the list to `some` elements
> and laying them out to the right side,
> with the head under the first element of the list if it exists.

```lean
def mk₁ (l : List Symbol) : BiTape Symbol
```

`Cslib.Turing.BiTape.moveLeft` (definition, [line 85](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean#L85))

> Move the head left by shifting the left StackTape under the head.

```lean
def moveLeft (t : BiTape Symbol) : BiTape Symbol
```

`Cslib.Turing.BiTape.moveRight` (definition, [line 91](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean#L91))

> Move the head right by shifting the right StackTape under the head.

```lean
def moveRight (t : BiTape Symbol) : BiTape Symbol
```

`Cslib.Turing.BiTape.move` (definition, [line 99](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean#L99))

> Move the head to the left or right, shifting the tape underneath it.

```lean
def move (t : BiTape Symbol) : Dir → BiTape Symbol
```

`Cslib.Turing.BiTape.optionMove` (definition, [line 106](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean#L106))

> Optionally perform a `move`, or do nothing if `none`.

```lean
def optionMove : BiTape Symbol → Option Turing.Dir → BiTape Symbol
```

`Cslib.Turing.BiTape.moveLeft_moveRight` (lemma, [line 111](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean#L111))

```lean
lemma moveLeft_moveRight (t : BiTape Symbol) : t.moveLeft.moveRight = t
```

`Cslib.Turing.BiTape.moveRight_moveLeft` (lemma, [line 115](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean#L115))

```lean
lemma moveRight_moveLeft (t : BiTape Symbol) : t.moveRight.moveLeft = t
```

`Cslib.Turing.BiTape.write` (definition, [line 123](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean#L123))

> Write a value under the head of the `BiTape`.

```lean
def write (t : BiTape Symbol) (a : Option Symbol) : BiTape Symbol
```

`Cslib.Turing.BiTape.spaceUsed` (definition, [line 129](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean#L129))

> The space used by a `BiTape` is the number of symbols
> between and including the head, and leftmost and rightmost non-blank symbols on the `BiTape`.

```lean
def spaceUsed (t : BiTape Symbol) : ℕ
```

`Cslib.Turing.BiTape.spaceUsed_write` (lemma, [line 132](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean#L132))

```lean
lemma spaceUsed_write (t : BiTape Symbol) (a : Option Symbol) :
    (t.write a).spaceUsed = t.spaceUsed
```

`Cslib.Turing.BiTape.spaceUsed_mk₁` (lemma, [line 135](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean#L135))

```lean
lemma spaceUsed_mk₁ (l : List Symbol) :
    (mk₁ l).spaceUsed = max 1 l.length
```

`Cslib.Turing.BiTape.spaceUsed_move` (lemma, [line 141](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean#L141))

```lean
lemma spaceUsed_move (t : BiTape Symbol) (d : Turing.Dir) :
    (t.move d).spaceUsed ≤ t.spaceUsed + 1
```

## Depends on

- [StackTape: Infinite, eventually-`none` lists of `Option`s](stacktape.md)

## Sources

- [Cslib/Foundations/Data/BiTape.lean at 63e8565c](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Foundations/Data/BiTape.lean)
- [Declaration ledger](../../../../sources/cslib/Cslib.Foundations.Data.BiTape.json)
