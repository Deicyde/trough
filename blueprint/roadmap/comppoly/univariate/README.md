# Univariate

151 modules under `CompPoly/Univariate/`, with 2,111 public declarations.

These modules declare nothing public by name, so they have no article: [`CompPoly.Univariate.BatchEval`](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/BatchEval.lean), [`CompPoly.Univariate.ManyEval`](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/ManyEval.lean), [`CompPoly.Univariate.Raw`](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Raw.lean), [`CompPoly.Univariate.Roots`](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/Roots.lean) and [`CompPoly.Univariate.ToPoly`](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/ToPoly.lean).

Its [README](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/CompPoly/Univariate/README.md) opens:

> Formally verified computable univariate polynomials for [CompPoly](https://github.com/Verified-zkEVM/CompPoly/blob/7f9b947728fb98a8d8d582218588ac047e623bb4/README.md), built on array-backed coefficient representation.

The docstrings, Lean statements and README text are quoted from [Verified-zkEVM/CompPoly](https://github.com/Verified-zkEVM/CompPoly) at commit [7f9b9477](https://github.com/Verified-zkEVM/CompPoly/tree/7f9b947728fb98a8d8d582218588ac047e623bb4), under its Apache-2.0 license.

## [Barycentric Interpolation to NTTFast](part-01/README.md)

- [Barycentric Interpolation](part-01/barycentric.md)
- [Computable Univariate Polynomials](part-01/basic.md)
- [BatchEval](part-01/batcheval/README.md)
- [Serialization of univariate polynomials](part-01/bytes.md)
- [Equivalence between `CPolynomial` and `CMvPolynomial 1`](part-01/cmvequiv.md)
- [Coefficient-Form Interpolation from a Vanishing Polynomial](part-01/coefficientinterpolation.md)
- [Univariate Algorithm Contexts](part-01/context.md)
- [Polynomials of bounded degree](part-01/degreelt.md)
- [Formal Derivative and Taylor Shift of Computable Univariate Polynomials](part-01/deriv.md)
- [Univariate Division Correctness](part-01/divisioncorrectness.md)
- [Extended Euclidean Algorithm for `CPolynomial`](part-01/euclideanalgorithm.md)
- [Parallel evaluation at one point](part-01/evalfast.md)
- [Lazy arithmetic for parallel polynomial evaluation](part-01/evalfastfields.md)
- [Lagrange Interpolation](part-01/lagrange.md)
- [Array Wrappers for Computable Lagrange Interpolation](part-01/lagrangearray.md)
- [Linear Algebra API for Computable Univariate Polynomials](part-01/linear.md)
- [ManyEval](part-01/manyeval/README.md)
- [Modular Operations on Univariate Polynomials](part-01/modular.md)
- [NTT](part-01/ntt/README.md)
- [NTTFast](part-01/nttfast/README.md)

## [Quotient to Vanishing Polynomials for Array…](part-02/README.md)

- [Quotient](part-02/quotient/README.md)
- [Raw](part-02/raw/README.md)
- [Reed-Solomon Codes](part-02/reedsolomon.md)
- [ReedSolomon](part-02/reedsolomon-2/README.md)
- [Roots](part-02/roots/README.md)
- [Stored sizes of canonical polynomials](part-02/size.md)
- [ToPoly](part-02/topoly/README.md)
- [Vanishing Polynomials for Array Nodes](part-02/vanishing.md)
