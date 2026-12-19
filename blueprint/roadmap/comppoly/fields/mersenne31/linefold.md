---
catalog: module
lean: Mersenne31.Circle.CanonicCoset.lineSize, Mersenne31.Circle.CanonicCoset.lineSize_eq, Mersenne31.Circle.CanonicCoset.smaller, Mersenne31.Circle.CanonicCoset.smaller_logSize, Mersenne31.Circle.CanonicCoset.lineSize_eq_two_mul_smaller, Mersenne31.Circle.CanonicCoset.leftIndex, Mersenne31.Circle.CanonicCoset.rightIndex, Mersenne31.Circle.CanonicCoset.linePointAt_opposite, Mersenne31.Circle.CanonicCoset.linePointAt_smaller, Mersenne31.Circle.CanonicCoset.linePointAt_double_eq_iff, Mersenne31.Circle.CanonicCoset.linePointAt_ne_zero, Mersenne31.Circle.CanonicCoset.foldLine, Mersenne31.Circle.CanonicCoset.getElem_foldLine, Mersenne31.Circle.CanonicCoset.foldLine_eval
statement: formalized
proof: formalized
---

# Folding a canonical M31 line domain

`CompPoly.Fields.Mersenne31.LineFold`, in [CompPoly/Fields/Mersenne31/LineFold.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean), by Adrien Lacombe.

> The two halves of the projected line domain pair $x$ with $-x$. Doubling the underlying
> circle point sends the pair to the coordinate $2x^2-1$ on the next smaller domain.

`Mersenne31.Circle.CanonicCoset.lineSize` (abbreviation, [line 23](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean#L23))

> The number of projected line points.

```lean
abbrev lineSize (c : CanonicCoset)
```

`Mersenne31.Circle.CanonicCoset.lineSize_eq` (theorem, [line 26](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean#L26))

> Projecting one representative of each conjugate pair removes one power of two.

```lean
theorem lineSize_eq (c : CanonicCoset) : c.lineSize = 2 ^ (c.logSize - 1)
```

`Mersenne31.Circle.CanonicCoset.smaller` (definition, [line 31](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean#L31))

> The canonical coset one level below a foldable line domain.

```lean
def smaller (c : CanonicCoset) (h : 2 ≤ c.logSize) : CanonicCoset
```

`Mersenne31.Circle.CanonicCoset.smaller_logSize` (theorem, [line 35](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean#L35))

> Each fold removes one bit from the canonical circle log size.

```lean
theorem smaller_logSize (c : CanonicCoset) (h : 2 ≤ c.logSize) :
    (c.smaller h).logSize = c.logSize - 1
```

`Mersenne31.Circle.CanonicCoset.lineSize_eq_two_mul_smaller` (theorem, [line 39](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean#L39))

> A line fold produces half as many evaluations.

```lean
theorem lineSize_eq_two_mul_smaller (c : CanonicCoset) (h : 2 ≤ c.logSize) :
    c.lineSize = 2 * (c.smaller h).lineSize
```

`Mersenne31.Circle.CanonicCoset.leftIndex` (definition, [line 46](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean#L46))

> The position of the first evaluation in a line-fold pair.

```lean
def leftIndex (c : CanonicCoset) (h : 2 ≤ c.logSize) (i : Fin (c.smaller h).lineSize) :
    Fin c.lineSize
```

`Mersenne31.Circle.CanonicCoset.rightIndex` (definition, [line 54](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean#L54))

> The position of the evaluation at the opposite coordinate.

```lean
def rightIndex (c : CanonicCoset) (h : 2 ≤ c.logSize) (i : Fin (c.smaller h).lineSize) :
    Fin c.lineSize
```

`Mersenne31.Circle.CanonicCoset.linePointAt_opposite` (theorem, [line 88](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean#L88))

> The second half of a foldable canonical line lists the negatives of the first half.

```lean
theorem linePointAt_opposite (c : CanonicCoset) (h : 2 ≤ c.logSize)
    (i : Fin (c.smaller h).lineSize) :
    c.circleDomain.linePointAt (c.rightIndex h i) =
      -c.circleDomain.linePointAt (c.leftIndex h i)
```

`Mersenne31.Circle.CanonicCoset.linePointAt_smaller` (theorem, [line 103](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean#L103))

> The target coordinate at each output position is $2x^2-1$.

```lean
theorem linePointAt_smaller (c : CanonicCoset) (h : 2 ≤ c.logSize)
    (i : Fin (c.smaller h).lineSize) :
    (c.smaller h).circleDomain.linePointAt i =
      2 * (c.circleDomain.linePointAt (c.leftIndex h i)) ^ 2 - 1
```

`Mersenne31.Circle.CanonicCoset.linePointAt_double_eq_iff` (theorem, [line 118](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean#L118))

> The two fold positions are exactly the preimages of the smaller line coordinate under
> $x \mapsto 2x^2-1$.

```lean
theorem linePointAt_double_eq_iff (c : CanonicCoset) (h : 2 ≤ c.logSize) (j : Fin c.lineSize)
    (i : Fin (c.smaller h).lineSize) :
    2 * (c.circleDomain.linePointAt j) ^ 2 - 1 = (c.smaller h).circleDomain.linePointAt i ↔
      j = c.leftIndex h i ∨ j = c.rightIndex h i
```

`Mersenne31.Circle.CanonicCoset.linePointAt_ne_zero` (theorem, [line 127](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean#L127))

> The first coordinate of each pair is nonzero, including in the last two-point fold.

```lean
theorem linePointAt_ne_zero (c : CanonicCoset) (h : 2 ≤ c.logSize)
    (i : Fin (c.smaller h).lineSize) :
    c.circleDomain.linePointAt (c.leftIndex h i) ≠ 0
```

`Mersenne31.Circle.CanonicCoset.foldLine` (definition, [line 139](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean#L139))

> Fold evaluations on a canonical line to evaluations on the next smaller line.

```lean
def foldLine {R : Type*} [Ring R] [Algebra Field R] (c : CanonicCoset) (h : 2 ≤ c.logSize)
    (α : R) (values : Vector R c.lineSize) : Vector R (c.smaller h).lineSize
```

`Mersenne31.Circle.CanonicCoset.getElem_foldLine` (theorem, [line 146](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean#L146))

> A folded entry uses the first-half x-coordinate and the two corresponding input values.

```lean
theorem getElem_foldLine {R : Type*} [Ring R] [Algebra Field R] (c : CanonicCoset)
    (h : 2 ≤ c.logSize) (α : R) (values : Vector R c.lineSize) (k : Nat)
    (hk : k < (c.smaller h).lineSize) :
    (c.foldLine h α values)[k] = foldPair α (c.circleDomain.linePointAt (c.leftIndex h ⟨k, hk⟩))
      values[(c.leftIndex h ⟨k, hk⟩).val] values[(c.rightIndex h ⟨k, hk⟩).val]
```

`Mersenne31.Circle.CanonicCoset.foldLine_eval` (theorem, [line 155](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean#L155))

> For $z=2x^2-1$, samples of $A(z)+xB(z)$ fold to samples of $2(A(z)+\alpha B(z))$
> on the smaller canonical line in traversal order.

```lean
theorem foldLine_eval {R : Type*} [Ring R] [Algebra Field R] (c : CanonicCoset)
    (h : 2 ≤ c.logSize) (α : R) (A B : Field → R) :
    c.foldLine h α (Vector.ofFn fun i =>
      let x := c.circleDomain.linePointAt i
      let z := 2 * x ^ 2 - 1
      A z + algebraMap Field R x * B z) =
      Vector.ofFn fun i =>
        let z := (c.smaller h).circleDomain.linePointAt i
        2 * (A z + α * B z)
```

## Depends on

- [M31 circle-to-line fold](circlefold.md)

## Sources

- [CompPoly/Fields/Mersenne31/LineFold.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Fields/Mersenne31/LineFold.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Fields.Mersenne31.LineFold.json)
