# Montgomery

17 modules under `CompPoly/Fields/Montgomery/`, with 506 public declarations.

## [Montgomery Reduction to Fast four-limb Montgomery fields](part-01/README.md)

- [Montgomery Reduction](part-01/basic.md)
- [Word-sized divsteps: coefficient bounds](part-01/divstep.md)
- [Word-sized divsteps: runtime definitions (zero-import)](part-01/divstepdefs.md)
- [Evaluating polynomials from coset values at an extension point](part-01/interpolatecoset.md)
- [Coset interpolation over packed words](part-01/interpolatecosetpacked.md)
- [Correctness of coset interpolation over packed words](part-01/interpolatecosetpackedcorrectness.md)
- [Native 32-bit Montgomery Reduction](part-01/native32.md)
- [Serialization of the 32-bit Montgomery carrier](part-01/native32bytes.md)
- [Fast quartic binomial extensions of 32-bit Montgomery fields](part-01/native32ext4.md)
- [Fast 32-bit Montgomery Fields](part-01/native32field.md)
- [Native Montgomery arithmetic over four 64-bit limbs](part-01/native64x4.md)
- [Serialization of the four-limb Montgomery carrier](part-01/native64x4bytes.md)
- [Four-limb Montgomery arithmetic: runtime definitions (zero-import)](part-01/native64x4defs.md)
- [Fast four-limb Montgomery fields](part-01/native64x4field.md)

## [Fast inversion for four-limb… to Correctness of four-limb CIOS…](part-02/README.md)

- [Fast inversion for four-limb Montgomery fields](part-02/native64x4inv.md)
- [Four-limb inversion: runtime definitions (Mathlib-free)](part-02/native64x4invdefs.md)
- [Correctness of four-limb CIOS Montgomery multiplication](part-02/native64x4mul.md)
