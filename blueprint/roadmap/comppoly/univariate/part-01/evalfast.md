---
catalog: module
lean: CompPoly.CPolynomial.evalRange, CompPoly.CPolynomial.EvalKernel, CompPoly.CPolynomial.evalPower, CompPoly.CPolynomial.evalPower_eq_pow, CompPoly.CPolynomial.evalParallelTask, CompPoly.CPolynomial.evalJoin, CompPoly.CPolynomial.evalParallel, CompPoly.CPolynomial.evalFast, CompPoly.CPolynomial.evalParallelTask_get_eq_evalRange, CompPoly.CPolynomial.evalParallel_eq_evalRange, CompPoly.CPolynomial.evalFast_eq_evalHorner, CompPoly.CPolynomial.evalFast_eq_eval
statement: formalized
proof: formalized
---

# Parallel evaluation at one point

`CompPoly.Univariate.EvalFast`, in [CompPoly/Univariate/EvalFast.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/EvalFast.lean), by Gregor Mitscha-Baude.

> Split a coefficient array into contiguous blocks without copying it. Leaves run Horner;
> internal nodes evaluate the halves concurrently and combine their values. `logWorkers`
> bounds the number of simultaneously active leaves by `2 ^ logWorkers`; the calling thread
> evaluates one of them.
>
> Leaves evaluate through an `EvalKernel` instance. This module defines only the generic kernel,
> which runs `evalRange` with the semiring's own arithmetic and sets `minLeaf` to 8192
> coefficients. The field-specific kernels for Goldilocks, KoalaBear and the BN254 scalar field
> are in `CompPoly.Univariate.EvalFastFields`. A caller that imports only this module gets the
> generic kernel for those fields too: the result is the same, but the leaves are slower.

`CompPoly.CPolynomial.evalRange` (definition, [line 33](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/EvalFast.lean#L33))

> Horner evaluation of the coefficient range `[lo, hi)`, without allocating a slice.

```lean
def evalRange [Semiring R] (p : Array R) (x : R) (lo hi : Nat) : R
```

`CompPoly.CPolynomial.EvalKernel` (class, [line 37](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/EvalFast.lean#L37))

> A field-specific leaf evaluator, with its agreement with Horner evaluation.

```lean
class EvalKernel (R : Type*) [Semiring R] where
  range : Array R → R → Nat → Nat → R
  range_eq : ∀ p x lo hi, range p x lo hi = evalRange p x lo hi
  /-- The smallest leaf, in coefficients, worth a task of its own; `evalFast` evaluates smaller
  ranges on the calling thread. -/
  minLeaf : Nat := 8192
```

`CompPoly.CPolynomial.evalPower` (definition, [line 51](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/EvalFast.lean#L51))

> Explicit square-and-multiply for the powers of `x` that join two coefficient ranges.

```lean
def evalPower [Monoid R] (x : R) (n : Nat) : R
```

`CompPoly.CPolynomial.evalPower_eq_pow` (theorem, [line 59](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/EvalFast.lean#L59))

> `evalPower` computes the usual natural power.

```lean
theorem evalPower_eq_pow [Monoid R] (x : R) (n : Nat) : evalPower x n = x ^ n
```

`CompPoly.CPolynomial.evalParallelTask` (definition, [line 76](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/EvalFast.lean#L76))

> Build a dependency tree: worker threads never block waiting for child tasks.

```lean
def evalParallelTask [Semiring R] [EvalKernel R] (p : Array R) (x : R) (lo hi : Nat) : Nat → Task R
```

`CompPoly.CPolynomial.evalJoin` (definition, [line 89](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/EvalFast.lean#L89))

> Join a spawned upper subtree with the lower range, which the calling thread evaluates
> itself. Taking the task as an argument spawns it before the inline work starts.

```lean
def evalJoin [Semiring R] (upper : Task R) (low : Unit → R) (x : R) (n : Nat) : R
```

`CompPoly.CPolynomial.evalParallel` (definition, [line 98](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/EvalFast.lean#L98))

> Parallel range evaluation. The calling thread spawns the upper subtrees along the tree's
> lower edge and evaluates the lowest leaf itself, so `2 ^ depth` leaves occupy `2 ^ depth - 1`
> tasks plus the caller; a caller that only waited would leave one worker's core idle when the
> tasks are woken.

```lean
def evalParallel [Semiring R] [EvalKernel R] (p : Array R) (x : R) (lo hi : Nat) : Nat → R
```

`CompPoly.CPolynomial.evalFast` (definition, [line 109](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/EvalFast.lean#L109))

> Evaluate one polynomial at one point using up to `2 ^ logWorkers` concurrent blocks, none
> smaller than the kernel's `minLeaf` coefficients.

```lean
def evalFast [Semiring R] [EvalKernel R] (x : R) (p : CPolynomial R) (logWorkers : Nat := 4) : R
```

`CompPoly.CPolynomial.evalParallelTask_get_eq_evalRange` (theorem, [line 137](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/EvalFast.lean#L137))

> Every task subtree agrees with sequential evaluation of its coefficient range.

```lean
theorem evalParallelTask_get_eq_evalRange [Semiring R] [EvalKernel R] (p : Array R) (x : R)
    (depth lo hi : Nat) (hlo : lo ≤ hi) (hhi : hi ≤ p.size) :
    (evalParallelTask p x lo hi depth).get = evalRange p x lo hi
```

`CompPoly.CPolynomial.evalParallel_eq_evalRange` (theorem, [line 152](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/EvalFast.lean#L152))

> Parallel range evaluation agrees with sequential evaluation of its range.

```lean
theorem evalParallel_eq_evalRange [Semiring R] [EvalKernel R] (p : Array R) (x : R)
    (depth lo hi : Nat) (hlo : lo ≤ hi) (hhi : hi ≤ p.size) :
    evalParallel p x lo hi depth = evalRange p x lo hi
```

`CompPoly.CPolynomial.evalFast_eq_evalHorner` (theorem, [line 167](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/EvalFast.lean#L167))

> Parallel evaluation computes exactly the existing Horner evaluator.

```lean
theorem evalFast_eq_evalHorner [Semiring R] [EvalKernel R] (x : R) (p : CPolynomial R)
    (logWorkers : Nat) : evalFast x p logWorkers = p.evalHorner x
```

`CompPoly.CPolynomial.evalFast_eq_eval` (theorem, [line 173](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/EvalFast.lean#L173))

> Parallel evaluation agrees with the mathematical polynomial evaluation API.

```lean
theorem evalFast_eq_eval [Semiring R] [EvalKernel R] (x : R) (p : CPolynomial R)
    (logWorkers : Nat) :
    evalFast x p logWorkers = p.eval x
```

## Depends on

- [Computable Univariate Polynomials](basic.md)

## Sources

- [CompPoly/Univariate/EvalFast.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Univariate/EvalFast.lean)
- [Declaration ledger](../../../../sources/comppoly/CompPoly.Univariate.EvalFast.json)
