---
declaration: module
origin: cited
lean: QuantumMechanics.DensityOperator
statement: formalized
proof: formalized
---

# Density operators (Physlib)

The module `Physlib.QuantumMechanics.HilbertSpaces.DensityOperator`, [Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean): 1 declaration, 1 with a docstring.

> The positive trace-class operators of trace one on the Hilbert space of a quantum system.

## i. Overview

> A density operator of a quantum system is a positive trace-class operator of trace one on its
> Hilbert space. The Hilbert space can have any dimension.

## ii. Key results

> - `QuantumMechanics.DensityOperator` : the density operators.

## iv. References

> * Reed and Simon, Methods of Modern Mathematical Physics, Vol. I: Functional Analysis, Section
>   VI.6. [ref: Reed1972]

## A. Density operators

**`QuantumMechanics.DensityOperator`**, an abbrev, [line 49](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean#L49).

> A density operator is a positive trace-class operator of trace one.

```lean
abbrev DensityOperator
```

## Depends on

- [The trace of a trace-class operator](../../mathematics/formathlib/part-02/hilbertspace-traceclass-trace.md)

## Sources

- [Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/QuantumMechanics/HilbertSpaces/DensityOperator.lean)
