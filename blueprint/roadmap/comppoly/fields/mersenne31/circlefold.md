---
catalog: module
lean: Mersenne31.Circle.foldPair, Mersenne31.Circle.foldPair_def, Mersenne31.Circle.foldPair_eval, Mersenne31.Circle.CircleDomain.linePointAt, Mersenne31.Circle.CircleDomain.linePointAt_def, Mersenne31.Circle.CircleDomain.halfPoint_y_ne_zero, Mersenne31.Circle.CircleDomain.linePointAt_injective, Mersenne31.Circle.CircleDomain.card_range_linePointAt, Mersenne31.Circle.CircleDomain.foldCircleToLine, Mersenne31.Circle.CircleDomain.getElem_foldCircleToLine, Mersenne31.Circle.CircleDomain.foldCircleToLine_eval
statement: formalized
proof: formalized
---

# M31 circle-to-line fold

`CompPoly.Fields.Mersenne31.CircleFold`, in [CompPoly/Fields/Mersenne31/CircleFold.lean](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Mersenne31/CircleFold.lean), by Adrien Lacombe.

> A valid domain pairs each first-half point with its conjugate. Projecting one point per
> pair to its x-coordinate gives the line domain. The fold uses the unnormalized inverse
> butterfly from STWO, with inputs in CompPoly's half-then-conjugate order.

`Mersenne31.Circle.foldPair` (definition, [line 24](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Mersenne31/CircleFold.lean#L24))

> Unnormalized inverse butterfly at a base-field coordinate, with the challenge on the left.

```lean
def foldPair {R : Type*} [Ring R] [Algebra Field R] (α : R) (t : Field) (u v : R) : R
```

`Mersenne31.Circle.foldPair_def` (theorem, [line 28](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Mersenne31/CircleFold.lean#L28))

> The entrywise formula for arbitrary evaluations at opposite coordinates.

```lean
theorem foldPair_def {R : Type*} [Ring R] [Algebra Field R] (α : R) (t : Field) (u v : R) :
    foldPair α t u v = (u + v) + α * ((u - v) * algebraMap Field R t⁻¹)
```

`Mersenne31.Circle.foldPair_eval` (theorem, [line 32](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Mersenne31/CircleFold.lean#L32))

> The butterfly recovers the even and odd components, both scaled by two.

```lean
theorem foldPair_eval {R : Type*} [Ring R] [Algebra Field R] (α a b : R) (t : Field)
    (ht : t ≠ 0) : foldPair α t (a + algebraMap Field R t * b) (a + algebraMap Field R (-t) * b) =
      2 * (a + α * b)
```

`Mersenne31.Circle.CircleDomain.linePointAt` (definition, [line 47](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Mersenne31/CircleFold.lean#L47))

> The projected line domain, in first-half traversal order.

```lean
def linePointAt (D : CircleDomain) (i : Fin D.halfCoset.size) : Field
```

`Mersenne31.Circle.CircleDomain.linePointAt_def` (theorem, [line 51](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Mersenne31/CircleFold.lean#L51))

> A projected line point is the x-coordinate of the first-half point at the same position.

```lean
theorem linePointAt_def (D : CircleDomain) (i : Fin D.halfCoset.size) :
    D.linePointAt i = (D.halfCoset.pointAt i.val).x
```

`Mersenne31.Circle.CircleDomain.halfPoint_y_ne_zero` (theorem, [line 63](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Mersenne31/CircleFold.lean#L63))

> Each first-half ordinate is invertible in M31.

```lean
theorem halfPoint_y_ne_zero (D : CircleDomain) (hD : D.Valid) (i : Fin D.halfCoset.size) :
    (D.halfCoset.pointAt i.val).y ≠ 0
```

`Mersenne31.Circle.CircleDomain.linePointAt_injective` (theorem, [line 72](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Mersenne31/CircleFold.lean#L72))

> Distinct first-half positions give distinct projected line points.

```lean
theorem linePointAt_injective (D : CircleDomain) (hD : D.Valid) :
    Function.Injective D.linePointAt
```

`Mersenne31.Circle.CircleDomain.card_range_linePointAt` (theorem, [line 80](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Mersenne31/CircleFold.lean#L80))

> The projected line domain has one point per conjugate pair.

```lean
theorem card_range_linePointAt (D : CircleDomain) (hD : D.Valid) :
    Nat.card (Set.range D.linePointAt) = D.halfCoset.size
```

`Mersenne31.Circle.CircleDomain.foldCircleToLine` (definition, [line 89](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Mersenne31/CircleFold.lean#L89))

> Fold the two evaluations at each conjugate pair with challenge `α`.
> Output `i` is `(u + v) + α * ((u - v) * y⁻¹)`. Here `u` is the first-half value at position `i`
> and `y` is the ordinate of its point. The value `v` sits at the conjugate position
> `D.halfCoset.size + i`. The ordinate is inverted in M31 before it is embedded into the value
> algebra.

```lean
def foldCircleToLine {R : Type*} [Ring R] [Algebra Field R] (D : CircleDomain)
    (α : R) (values : Vector R D.size) : Vector R D.halfCoset.size
```

`Mersenne31.Circle.CircleDomain.getElem_foldCircleToLine` (theorem, [line 102](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Mersenne31/CircleFold.lean#L102))

> Each folded value combines the first-half value at position `i` with its conjugate value
> at position `D.halfCoset.size + i`, dividing their difference by the first-half ordinate.

```lean
theorem getElem_foldCircleToLine {R : Type*} [Ring R] [Algebra Field R] (D : CircleDomain)
    (α : R) (values : Vector R D.size) (i : Nat) (hi : i < D.halfCoset.size) :
    (D.foldCircleToLine α values)[i] =
      (values[i]'(by have := D.size_eq_two_mul_halfSize; omega) +
          values[D.halfCoset.size + i]'(by have := D.size_eq_two_mul_halfSize; omega)) +
        α * ((values[i]'(by have := D.size_eq_two_mul_halfSize; omega) -
            values[D.halfCoset.size + i]'(by have := D.size_eq_two_mul_halfSize; omega)) *
          algebraMap Field R (D.halfCoset.pointAt i).y⁻¹)
```

`Mersenne31.Circle.CircleDomain.foldCircleToLine_eval` (theorem, [line 114](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Mersenne31/CircleFold.lean#L114))

> Folding evaluations of $A(x) + y B(x)$ gives evaluations of $2 (A(x) + \alpha B(x))$.
> Taking `A` and `B` to be polynomial evaluations gives the polynomial fold identity.

```lean
theorem foldCircleToLine_eval {R : Type*} [Ring R] [Algebra Field R] (D : CircleDomain)
    (hD : D.Valid) (α : R) (A B : Field → R) :
    D.foldCircleToLine α (Vector.ofFn fun j =>
      let p := D.pointAt j.val
      A p.x + algebraMap Field R p.y * B p.x) =
      Vector.ofFn fun i => 2 * (A (D.linePointAt i) + α * B (D.linePointAt i))
```

## Depends on

- [Mersenne31 Circle Domains](circle.md)

## Sources

- [CompPoly/Fields/Mersenne31/CircleFold.lean at ab99722d](https://github.com/Verified-zkEVM/CompPoly/blob/ab99722d732540d50314d07589c202266ed0b845/CompPoly/Fields/Mersenne31/CircleFold.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Fields.Mersenne31.CircleFold.json)
