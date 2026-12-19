---
catalog: module
lean: CompPoly.CPolynomial.DegreeLT, CompPoly.CPolynomial.neg_mem_degreeLT, CompPoly.CPolynomial.sub_mem_degreeLT, CompPoly.CPolynomial.mul_mem_degreeLT, CompPoly.CPolynomial.divByMonic_mem_degreeLT, CompPoly.CPolynomial.DegreeLT.castLE, CompPoly.CPolynomial.DegreeLT.val_castLE, CompPoly.CPolynomial.DegreeLT.toPoly, CompPoly.CPolynomial.DegreeLT.coe_toPoly, CompPoly.CPolynomial.DegreeLT.toPoly_injective, CompPoly.CPolynomial.DegreeLT.toPoly_surjective, CompPoly.CPolynomial.DegreeLT.eval_eq_eval_toPoly, CompPoly.CPolynomial.DegreeLT.interpolate, CompPoly.CPolynomial.DegreeLT.val_interpolate, CompPoly.CPolynomial.DegreeLT.divByMonic, CompPoly.CPolynomial.DegreeLT.val_divByMonic
statement: formalized
proof: formalized
---

# Polynomials of bounded degree

`CompPoly.Univariate.DegreeLT`, in [CompPoly/Univariate/DegreeLT.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean), by Quang Dao.

> This file gives the polynomials of degree less than `n` a short name and an API: the Mathlib view,
> evaluation, closure under ring operations, Lagrange interpolation and division by a monic
> polynomial.
>
> The carrier is the subtype `↥(degreeLT n)` of `CompPoly.Univariate.Linear`, which already has the
> membership lemmas, the module structure, the finite enumeration and the coefficient equivalence.
> `DegreeLT R n` is a reducible name for that subtype, and every existing instance on it applies.
>
> Interpolation and division into the carrier are computable. The Mathlib view `DegreeLT.toPoly` is
> noncomputable and serves only in proofs.
>
> The cutoffs of `DegreeLT.divByMonic` and `DegreeLT.interpolate` are `n - q.natDegree` and `s.card`.
> Lean does not reduce them to numerals outside this file, even for a concrete divisor or index set.
> `DegreeLT.castLE` moves such a value to a named cutoff: a caller proves the inequality, for example
> from a `natDegree` lemma with `omega`, or from `Finset.card_univ` with `simp`.
>
> ## Main definitions
>
> * `CPolynomial.DegreeLT R n`: the computable polynomials of degree less than `n`.
> * `CPolynomial.DegreeLT.toPoly`: the Mathlib view, into `Polynomial.degreeLT R n`.
> * `CPolynomial.DegreeLT.interpolate`: the Lagrange interpolant on `s`, of degree less than `#s`.
> * `CPolynomial.DegreeLT.divByMonic`: the quotient by a monic `q`, of degree less than
>   `n - q.natDegree`.
> * `CPolynomial.DegreeLT.castLE`: the same polynomial at a larger or equal cutoff.
>
> ## Main statements
>
> * `CPolynomial.DegreeLT.toPoly_injective`, `CPolynomial.DegreeLT.toPoly_surjective`: the Mathlib
>   view is a bijection.
> * `CPolynomial.DegreeLT.eval_eq_eval_toPoly`: evaluation agrees with the Mathlib view.
> * `CPolynomial.neg_mem_degreeLT`, `CPolynomial.sub_mem_degreeLT`: `degreeLT n` is closed under
>   negation and subtraction.
> * `CPolynomial.mul_mem_degreeLT`: the product of polynomials of degree less than `m` and `n` has
>   degree less than `m + n - 1`.
> * `CPolynomial.divByMonic_mem_degreeLT`: the quotient of a polynomial of degree less than `n` by a
>   monic `q` has degree less than `n - q.natDegree`.
>
> The membership and evaluation lemmas of the interpolant, `CLagrange.interpolate_mem_degreeLT` and
> `CLagrange.eval_interpolate_at_node`, are in `CompPoly.Univariate.Lagrange`.

`CompPoly.CPolynomial.DegreeLT` (abbreviation, [line 67](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L67))

> `DegreeLT R n` is the type of computable polynomials of degree less than `n`. It is a
> reducible name for the subtype `↥(degreeLT n)`, so the instances on that subtype apply to it.
> At `n = 0` it contains only the zero polynomial.

```lean
abbrev DegreeLT (R : Type*) [Zero R] (n : ℕ) : Type _
```

> ### Closure under ring operations

`CompPoly.CPolynomial.neg_mem_degreeLT` (theorem, [line 73](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L73))

> `degreeLT n` is closed under negation.

```lean
theorem neg_mem_degreeLT {R : Type*} [Ring R] [BEq R] [LawfulBEq R] {n : ℕ} {p : CPolynomial R}
    (hp : p ∈ degreeLT (R := R) n) : -p ∈ degreeLT (R := R) n
```

`CompPoly.CPolynomial.sub_mem_degreeLT` (theorem, [line 80](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L80))

> `degreeLT n` is closed under subtraction.

```lean
theorem sub_mem_degreeLT {R : Type*} [Ring R] [BEq R] [LawfulBEq R] {n : ℕ}
    {p q : CPolynomial R} (hp : p ∈ degreeLT (R := R) n) (hq : q ∈ degreeLT (R := R) n) :
    p - q ∈ degreeLT (R := R) n
```

`CompPoly.CPolynomial.mul_mem_degreeLT` (theorem, [line 90](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L90))

> The product of a polynomial of degree less than `m` and a polynomial of degree less than `n`
> has degree less than `m + n - 1`. The bound also holds when `m` or `n` is zero, because a factor
> is then zero.

```lean
theorem mul_mem_degreeLT {R : Type*} [Semiring R] [BEq R] [LawfulBEq R] {m n : ℕ}
    {p q : CPolynomial R} (hp : p ∈ degreeLT (R := R) m) (hq : q ∈ degreeLT (R := R) n) :
    p * q ∈ degreeLT (R := R) (m + n - 1)
```

> ### Division by a monic polynomial

`CompPoly.CPolynomial.divByMonic_mem_degreeLT` (theorem, [line 111](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L111))

> The quotient of a polynomial of degree less than `n` by a monic polynomial `q` has degree
> less than `n - q.natDegree`. If `q.natDegree ≥ n`, the quotient is zero.

```lean
theorem divByMonic_mem_degreeLT {R : Type*} [CommRing R] [BEq R] [LawfulBEq R] [Nontrivial R]
    {n : ℕ} {p q : CPolynomial R} (hq : q.monic) (hp : p ∈ degreeLT (R := R) n) :
    p.divByMonic q ∈ degreeLT (R := R) (n - q.natDegree)
```

> ### Changing the cutoff

`CompPoly.CPolynomial.DegreeLT.castLE` (definition, [line 135](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L135))

> `castLE h p` is the polynomial of `p`, viewed at the cutoff `m ≥ n`. It is computable and
> keeps the underlying polynomial. Use it to move a quotient at cutoff `n - q.natDegree` or an
> interpolant at cutoff `s.card` to a named cutoff.

```lean
def castLE {R : Type*} [Zero R] {n m : ℕ} (h : n ≤ m) (p : DegreeLT R n) : DegreeLT R m
```

`CompPoly.CPolynomial.DegreeLT.val_castLE` (theorem, [line 140](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L140))

> The polynomial of `castLE h p` is the polynomial of `p`.

```lean
theorem val_castLE {R : Type*} [Zero R] {n m : ℕ} (h : n ≤ m) (p : DegreeLT R n) :
    (castLE h p).1 = p.1
```

> ### The Mathlib view

`CompPoly.CPolynomial.DegreeLT.toPoly` (definition, [line 152](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L152))

> The Mathlib view of a polynomial of degree less than `n`, as an element of
> `Polynomial.degreeLT R n`. It is noncomputable and serves only in proofs.

```lean
noncomputable def toPoly (p : DegreeLT R n) : Polynomial.degreeLT R n
```

`CompPoly.CPolynomial.DegreeLT.coe_toPoly` (theorem, [line 157](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L157))

> Coercing `p.toPoly` to `Polynomial R` gives `p.1.toPoly`.

```lean
theorem coe_toPoly (p : DegreeLT R n) : (p.toPoly : R[X]) = p.1.toPoly
```

`CompPoly.CPolynomial.DegreeLT.toPoly_injective` (theorem, [line 161](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L161))

> The Mathlib view is injective.

```lean
theorem toPoly_injective : Function.Injective (toPoly (R := R) (n := n))
```

`CompPoly.CPolynomial.DegreeLT.toPoly_surjective` (theorem, [line 166](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L166))

> Every Mathlib polynomial of degree less than `n` is the view of a computable one.

```lean
theorem toPoly_surjective : Function.Surjective (toPoly (R := R) (n := n))
```

`CompPoly.CPolynomial.DegreeLT.eval_eq_eval_toPoly` (theorem, [line 173](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L173))

> Evaluating a polynomial of degree less than `n` agrees with evaluating its Mathlib view.

```lean
theorem eval_eq_eval_toPoly (p : DegreeLT R n) (z : R) :
    p.1.eval z = (p.toPoly : R[X]).eval z
```

> ### Interpolation and division into the carrier

`CompPoly.CPolynomial.DegreeLT.interpolate` (definition, [line 184](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L184))

> The Lagrange interpolant of the values `y` at the nodes `x` on `s`, as a polynomial of degree
> less than `#s`. The nodes must be injective on `s`. The interpolant is computable.

```lean
def interpolate {R : Type*} [Field R] [BEq R] [LawfulBEq R] {ι : Type*} [DecidableEq ι]
    (s : Finset ι) (x : ι → R) (hx : Set.InjOn x s) (y : ι → R) : DegreeLT R s.card
```

`CompPoly.CPolynomial.DegreeLT.val_interpolate` (theorem, [line 190](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L190))

> The polynomial of `DegreeLT.interpolate s x hx y` is `CLagrange.interpolate s x y`.

```lean
theorem val_interpolate {R : Type*} [Field R] [BEq R] [LawfulBEq R] {ι : Type*} [DecidableEq ι]
    (s : Finset ι) (x : ι → R) (hx : Set.InjOn x s) (y : ι → R) :
    (interpolate s x hx y).1 = CLagrange.interpolate s x y
```

`CompPoly.CPolynomial.DegreeLT.divByMonic` (definition, [line 197](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L197))

> The quotient of `p` by a monic polynomial `q`, as a polynomial of degree less than
> `n - q.natDegree`. The quotient is computable.

```lean
def divByMonic {R : Type*} [CommRing R] [BEq R] [LawfulBEq R] [Nontrivial R] {n : ℕ}
    (p : DegreeLT R n) (q : CPolynomial R) (hq : q.monic) : DegreeLT R (n - q.natDegree)
```

`CompPoly.CPolynomial.DegreeLT.val_divByMonic` (theorem, [line 203](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean#L203))

> The polynomial of `p.divByMonic q hq` is `p.1.divByMonic q`.

```lean
theorem val_divByMonic {R : Type*} [CommRing R] [BEq R] [LawfulBEq R] [Nontrivial R] {n : ℕ}
    (p : DegreeLT R n) (q : CPolynomial R) (hq : q.monic) :
    (p.divByMonic q hq).1 = p.1.divByMonic q
```

## Depends on

- [Lagrange Interpolation](lagrange.md)

## Proof depends on

- [Univariate Division Correctness](divisioncorrectness.md)

## Sources

- [CompPoly/Univariate/DegreeLT.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/DegreeLT.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Univariate.DegreeLT.json)
