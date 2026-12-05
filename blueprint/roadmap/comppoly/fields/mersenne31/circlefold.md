---
catalog: module
lean: Mersenne31.Circle.CircleDomain.linePointAt, Mersenne31.Circle.CircleDomain.linePointAt_def, Mersenne31.Circle.CircleDomain.halfPoint_y_ne_zero, Mersenne31.Circle.CircleDomain.linePointAt_injective, Mersenne31.Circle.CircleDomain.card_range_linePointAt, Mersenne31.Circle.CircleDomain.foldCircleToLine, Mersenne31.Circle.CircleDomain.getElem_foldCircleToLine, Mersenne31.Circle.CircleDomain.foldCircleToLine_eval
statement: formalized
proof: formalized
---

# M31 circle-to-line fold

`CompPoly.Fields.Mersenne31.CircleFold`, in [CompPoly/Fields/Mersenne31/CircleFold.lean](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Mersenne31/CircleFold.lean), by Adrien Lacombe.

> A valid domain pairs each first-half point with its conjugate. Projecting one point per
> pair to its x-coordinate gives the line domain. The fold uses the unnormalized inverse
> butterfly from STWO, with inputs in CompPoly's half-then-conjugate order.

`Mersenne31.Circle.CircleDomain.linePointAt` (definition, [line 26](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Mersenne31/CircleFold.lean#L26))

> The projected line domain, in first-half traversal order.

```lean
def linePointAt (D : CircleDomain) (i : Fin D.halfCoset.size) : Field
```

`Mersenne31.Circle.CircleDomain.linePointAt_def` (theorem, [line 30](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Mersenne31/CircleFold.lean#L30))

> A projected line point is the x-coordinate of the first-half point at the same position.

```lean
theorem linePointAt_def (D : CircleDomain) (i : Fin D.halfCoset.size) :
    D.linePointAt i = (D.halfCoset.pointAt i.val).x
```

`Mersenne31.Circle.CircleDomain.halfPoint_y_ne_zero` (theorem, [line 42](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Mersenne31/CircleFold.lean#L42))

> Each first-half ordinate is invertible in M31.

```lean
theorem halfPoint_y_ne_zero (D : CircleDomain) (hD : D.Valid) (i : Fin D.halfCoset.size) :
    (D.halfCoset.pointAt i.val).y ≠ 0
```

`Mersenne31.Circle.CircleDomain.linePointAt_injective` (theorem, [line 51](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Mersenne31/CircleFold.lean#L51))

> Distinct first-half positions give distinct projected line points.

```lean
theorem linePointAt_injective (D : CircleDomain) (hD : D.Valid) :
    Function.Injective D.linePointAt
```

`Mersenne31.Circle.CircleDomain.card_range_linePointAt` (theorem, [line 59](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Mersenne31/CircleFold.lean#L59))

> The projected line domain has one point per conjugate pair.

```lean
theorem card_range_linePointAt (D : CircleDomain) (hD : D.Valid) :
    Nat.card (Set.range D.linePointAt) = D.halfCoset.size
```

`Mersenne31.Circle.CircleDomain.foldCircleToLine` (definition, [line 68](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Mersenne31/CircleFold.lean#L68))

> Fold the two evaluations at each conjugate pair with challenge `α`.
> Output `i` is `(u + v) + α * ((u - v) * y⁻¹)`. Here `u` is the first-half value at position `i`
> and `y` is the ordinate of its point. The value `v` sits at the conjugate position
> `D.halfCoset.size + i`. The ordinate is inverted in M31 before it is embedded into the value
> algebra.

```lean
def foldCircleToLine {R : Type*} [Ring R] [Algebra Field R] (D : CircleDomain)
    (α : R) (values : Vector R D.size) : Vector R D.halfCoset.size
```

`Mersenne31.Circle.CircleDomain.getElem_foldCircleToLine` (theorem, [line 81](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Mersenne31/CircleFold.lean#L81))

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

`Mersenne31.Circle.CircleDomain.foldCircleToLine_eval` (theorem, [line 93](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Mersenne31/CircleFold.lean#L93))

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

- [CompPoly/Fields/Mersenne31/CircleFold.lean at 46a6c395](https://github.com/Verified-zkEVM/CompPoly/blob/46a6c395945ff6db6b6cb4879d501cc3b7f7f5b3/CompPoly/Fields/Mersenne31/CircleFold.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Fields.Mersenne31.CircleFold.json)
