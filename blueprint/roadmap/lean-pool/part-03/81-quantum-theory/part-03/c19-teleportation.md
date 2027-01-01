---
declaration: theorem
origin: cited
lean: C19Teleportation.orthonormal, C19Teleportation.decomposition, C19Teleportation.recoverable_iff, C19Teleportation.exact_recovery, C19Teleportation.line_capacity, C19Teleportation.decoupling, C19Teleportation.reference_channel, C19Teleportation.teleportation, C19Teleportation.native_channel, C19Teleportation.example_launch
statement: formalized
proof: formalized
---

# Teleportation algebra from cubical Bell readouts

> A nonzero alternating record from one freely evolving C19 history supplies a normalized pair. Four one-sided cubical rotations give a complete orthonormal basis. Contracting a spin input with this basis gives four equal weights. For these four branches, a two-bit label suffices for exact recovery, and a deterministic branch label allowing recovery of every nonzero input line requires at least four values. Without the label the receiver matrix is independent of a normalized input. Conditional rotations preserve arbitrary finite reference correlations. The results concern joint coefficients and specified protocol operations. They do not establish physical measurement outcomes or a communication mechanism.

*Quoted from the card [LeanPool/projects/c19-teleportation.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-teleportation.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 10 main results, each with its informal statement quoted from the card. The scan finds 10 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C19Teleportation.orthonormal`](https://leanpool.github.io/lean-pool/LeanPool/C19Teleportation/Resolution.html#C19Teleportation.orthonormal) (theorem; a main declaration), declared in [LeanPool/C19Teleportation/Resolution.lean, line 80](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Teleportation/Resolution.lean#L80): “The four one-sided rotations of a normalized alternating pair are orthonormal.”
- [`C19Teleportation.decomposition`](https://leanpool.github.io/lean-pool/LeanPool/C19Teleportation/Expansion.html#C19Teleportation.decomposition) (theorem; a main declaration), declared in [LeanPool/C19Teleportation/Expansion.lean, line 99](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Teleportation/Expansion.lean#L99): “The three-spin array expands in the four alternatives with the computed signs and relative phases.”
- [`C19Teleportation.recoverable_iff`](https://leanpool.github.io/lean-pool/LeanPool/C19Teleportation/Converse.html#C19Teleportation.recoverable_iff) (theorem; a main declaration), declared in [LeanPool/C19Teleportation/Converse.lean, line 127](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Teleportation/Converse.lean#L127): “For a nonzero analysis scale, the unturned contraction is injective exactly when the resource determinant is nonzero.”
- [`C19Teleportation.exact_recovery`](https://leanpool.github.io/lean-pool/LeanPool/C19Teleportation/Recovery.html#C19Teleportation.exact_recovery) (theorem; a main declaration), declared in [LeanPool/C19Teleportation/Recovery.lean, line 51](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Teleportation/Recovery.lean#L51): “Independent phases for the analyzer and the pair leave only a removable common phase.”
- [`C19Teleportation.line_capacity`](https://leanpool.github.io/lean-pool/LeanPool/C19Teleportation/Messages.html#C19Teleportation.line_capacity) (theorem; a main declaration), declared in [LeanPool/C19Teleportation/Messages.lean, line 94](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Teleportation/Messages.lean#L94): “For the matched Bell contraction, a deterministic encoding of the four branches requires at least four labels if the decoder can recover every nonzero input line from the label and receiver column.”
- [`C19Teleportation.decoupling`](https://leanpool.github.io/lean-pool/LeanPool/C19Teleportation/Reference.html#C19Teleportation.decoupling) (theorem; a main declaration), declared in [LeanPool/C19Teleportation/Reference.lean, line 60](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Teleportation/Reference.lean#L60): “Without the label the joint reference and receiver matrix factors as the reference marginal times a maximally mixed spin.”
- [`C19Teleportation.reference_channel`](https://leanpool.github.io/lean-pool/LeanPool/C19Teleportation/Reference.html#C19Teleportation.reference_channel) (theorem; a main declaration), declared in [LeanPool/C19Teleportation/Reference.lean, line 78](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Teleportation/Reference.lean#L78): “Label-controlled correction preserves every entry of the joint matrix with a finite reference.”
- [`C19Teleportation.teleportation`](https://leanpool.github.io/lean-pool/LeanPool/C19Teleportation/History.html#C19Teleportation.teleportation) (theorem; a main declaration), declared in [LeanPool/C19Teleportation/History.lean, line 48](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Teleportation/History.lean#L48): “One freely evolving unequal-energy launch gives the pair and the analyzer, quarter weights, exact recovery and an input-independent unread receiver for unit inputs.”
- [`C19Teleportation.native_channel`](https://leanpool.github.io/lean-pool/LeanPool/C19Teleportation/History.html#C19Teleportation.native_channel) (theorem; a main declaration), declared in [LeanPool/C19Teleportation/History.lean, line 102](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Teleportation/History.lean#L102): “The same history yields reference decoupling, recovery, entanglement swapping at the coefficient level and a strict one-bit obstruction.”
- [`C19Teleportation.example_launch`](https://leanpool.github.io/lean-pool/LeanPool/C19Teleportation/History.html#C19Teleportation.example_launch) (theorem; a main declaration), declared in [LeanPool/C19Teleportation/History.lean, line 88](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Teleportation/History.lean#L88): “Explicit momenta at any positive scale and positive time step realize exact reconstruction.”

## Project

- Authors: G. D. Partin.
- Source: *LeanTeleportationDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanTeleportationDerivation](https://github.com/gpartin/LeanTeleportationDerivation), at commit [2ce5cec9](https://github.com/gpartin/LeanTeleportationDerivation/tree/2ce5cec9443dea9d4963b02dd38afdae9751f388).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 81P45, 81P40.
- In Lean Pool: [LeanPool/C19Teleportation](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Teleportation), from the card [LeanPool/projects/c19-teleportation.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-teleportation.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/c19-teleportation.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-teleportation.yaml)
- [Lean Pool at e17b2049: LeanPool/C19Teleportation](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Teleportation)
