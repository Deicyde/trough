---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Linearized.perturbationTrace, GeneralRelativity.Metrics.Linearized.perturbationTrace_def, GeneralRelativity.Metrics.Linearized.MetricPerturbation.traceReversed, GeneralRelativity.Metrics.Linearized.MetricPerturbation.hComp_traceReversed, GeneralRelativity.Metrics.Linearized.perturbationTrace_sub_const_mul_gComp, GeneralRelativity.Metrics.Linearized.MetricPerturbation.traceReversed_trace, GeneralRelativity.Metrics.Linearized.MetricPerturbation.traceReversed_involutive, GeneralRelativity.Metrics.Linearized.MetricPerturbation.traceReversed_symm
statement: formalized
proof: formalized
---

# Trace-reversed metric perturbations

The module `PhyslibAlpha.Relativity.General.Metrics.Linearized.TraceReversed`, [PhyslibAlpha/Relativity/General/Metrics/Linearized/TraceReversed.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/TraceReversed.lean): 11 declarations, 11 with a docstring.

> Minkowski trace `h = η^{ab} h_{ab}` and trace reversal `h̄_{ij} = h_{ij} - (2/(d+1)) η_{ij} h`
> for linearized gravity.

## i. Overview

> Around Minkowski spacetime, a weak-field metric perturbation `h` has Minkowski trace
> `perturbationTrace P x = η^{ab} h_{ab}(x)` and trace-reversed perturbation
> `P.traceReversed` with components `h̄_{ij} = h_{ij} - (2/(d+1)) η_{ij} h`. Trace reversal is an
> involution, flips the sign of the trace, preserves symmetry, and preserves `C²` regularity.

## ii. Key results

> - `perturbationTrace` : Minkowski trace of a metric perturbation.
> - `perturbationTrace_def` : the trace as a double contraction with the flat inverse metric.
> - `perturbationTrace_sub_const_mul_gComp` : the cross contraction `η^{ij}η_{ij} = d + 1`.
> - `MetricPerturbation.traceReversed` : the trace-reversed perturbation.
> - `MetricPerturbation.hComp_traceReversed` : component formula for trace reversal.
> - `MetricPerturbation.traceReversed_trace` : trace reversal negates the trace.
> - `MetricPerturbation.traceReversed_involutive` : trace reversal is an involution.
> - `MetricPerturbation.traceReversed_symm` : trace reversal preserves symmetry.
> - `MetricPerturbation.IsC2At.traceReversed` : `C²` regularity preservation.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 4 (Sec. 4.4). [ref: wald\_1984\_general\_relativity]
> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 18.
>   [ref: mtw\_1973\_gravitation]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 6
>   (https://arxiv.org/pdf/gr-qc/9712019#page=144). [ref: Carroll1997]

## A. Trace reversal on metric perturbations

> Trace-reversing a metric perturbation diagonalizes the principal part of the linearized Einstein
> equations into the flat d'Alembertian.

**`GeneralRelativity.Metrics.Linearized.perturbationTrace`**, a def, [line 71](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/TraceReversed.lean#L71).

> Minkowski trace `h = η^{ab} h_{ab}` of a metric perturbation.

```lean
noncomputable def perturbationTrace (P : MetricPerturbation d) (x : SpaceTime d) : ℝ
```

**`GeneralRelativity.Metrics.Linearized.perturbationTrace_def`**, a lemma, [line 77](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/TraceReversed.lean#L77).

> The Minkowski trace at a point is the double contraction of the components with the flat inverse
> metric.

```lean
lemma perturbationTrace_def (P : MetricPerturbation d) (x : SpaceTime d) :
    perturbationTrace P x =
      ∑ i : Fin 1 ⊕ Fin d, ∑ j : Fin 1 ⊕ Fin d,
        (CoordinateMetric.minkowski d).ginvComp x i j * P.hComp x i j
```

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation.traceReversed`**, a def, [line 84](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/TraceReversed.lean#L84).

> The trace-reversed perturbation `h̄_{ij} = h_{ij} - (2/(d+1)) η_{ij} h`, where `h` is the
> Minkowski trace of `h`.

```lean
noncomputable def MetricPerturbation.traceReversed (P : MetricPerturbation d) :
    MetricPerturbation d
```

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation.hComp_traceReversed`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/TraceReversed.lean#L94).

> The components of a trace-reversed metric perturbation.

```lean
lemma MetricPerturbation.hComp_traceReversed (P : MetricPerturbation d) (x : SpaceTime d)
    (i j : Fin 1 ⊕ Fin d) :
    (P.traceReversed).hComp x i j =
      P.hComp x i j - (2 / ((d : ℝ) + 1)) *
        (CoordinateMetric.minkowski d).gComp x i j * perturbationTrace P x
```

**`GeneralRelativity.Metrics.Linearized.perturbationTrace_sub_const_mul_gComp`**, a lemma, [line 105](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/TraceReversed.lean#L105).

> The contraction of a modified perturbation `h_{ij} - c η_{ij} h` with the flat inverse metric is
> `(1 - c(d+1)) h`: the modification enters only through the cross contraction
> `η^{ij}η_{ij} = d + 1`.

```lean
lemma perturbationTrace_sub_const_mul_gComp (P : MetricPerturbation d) (x : SpaceTime d) (c : ℝ) :
    (∑ i : Fin 1 ⊕ Fin d, ∑ j : Fin 1 ⊕ Fin d,
        (CoordinateMetric.minkowski d).ginvComp x i j *
          (P.hComp x i j -
            c * (CoordinateMetric.minkowski d).gComp x i j * perturbationTrace P x)) =
      (1 - c * ((d : ℝ) + 1)) * perturbationTrace P x
```

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation.traceReversed_trace`**, a lemma, [line 137](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/TraceReversed.lean#L137).

> Trace of the trace-reversed perturbation is the negative of the original trace.

```lean
lemma MetricPerturbation.traceReversed_trace (P : MetricPerturbation d) (x : SpaceTime d) :
    perturbationTrace (P.traceReversed) x = -perturbationTrace P x
```

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation.traceReversed_involutive`**, a lemma, [line 147](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/TraceReversed.lean#L147).

> Trace reversal is an involution.

```lean
lemma MetricPerturbation.traceReversed_involutive (P : MetricPerturbation d) :
    (P.traceReversed).traceReversed = P
```

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation.traceReversed_symm`**, a lemma, [line 161](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/TraceReversed.lean#L161).

> Symmetry is preserved by trace reversal.

```lean
lemma MetricPerturbation.traceReversed_symm (P : MetricPerturbation d) (x : SpaceTime d)
    (i j : Fin 1 ⊕ Fin d) :
    (P.traceReversed).hComp x i j = (P.traceReversed).hComp x j i
```

**`GeneralRelativity.Metrics.Linearized.contDiffAt_perturbationTrace`**, a lemma, [line 168](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/TraceReversed.lean#L168).

> A `C²` metric perturbation has a `C²` Minkowski trace.

```lean
lemma contDiffAt_perturbationTrace (P : MetricPerturbation d) {x : SpaceTime d}
    (hP : P.IsC2At x) :
    ContDiffAt ℝ 2 (fun y => perturbationTrace P y) x
```

**`GeneralRelativity.Metrics.Linearized.contDiffAt_traceReversed`**, a lemma, [line 184](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/TraceReversed.lean#L184).

> A `C²` metric perturbation has a `C²` trace-reversed perturbation.

```lean
lemma contDiffAt_traceReversed (P : MetricPerturbation d) (i j : Fin 1 ⊕ Fin d) {x : SpaceTime d}
    (hP : P.IsC2At x) :
    ContDiffAt ℝ 2 (fun y => (P.traceReversed).hComp y i j) x
```

**`GeneralRelativity.Metrics.Linearized.MetricPerturbation.IsC2At.traceReversed`**, a lemma, [line 204](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/TraceReversed.lean#L204).

> Trace reversal preserves pointwise `C²` regularity.

```lean
lemma MetricPerturbation.IsC2At.traceReversed {P : MetricPerturbation d} {x : SpaceTime d}
    (hP : P.IsC2At x) : (P.traceReversed).IsC2At x
```

## Depends on

- [Linearized metric perturbations](metrics-linearized-basic.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Linearized/TraceReversed.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/TraceReversed.lean)
