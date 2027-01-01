---
declaration: theorem
origin: cited
lean: C19Born.Angles.unique_split, C19Born.Angles.weights_from_action, C19Born.Live.all_steps, C19Born.Optics.combined, C19Born.Memory.symmetry_iff, C19Born.Memory.two_contacts, C19Born.Memory.equal_weights_no_wins
statement: formalized
proof: formalized
---

# Exact spin fractions from discrete charge and face intensities

> For a positive time step, free C19 evolution preserves both spin fractions and positive phase charge when the two initial transverse layers are spatially uniform and proportional to one nonzero polarization with positive signed turn, and both initial χ fields are spatially uniform. The fractions agree with periodic positive-frequency rest charges and a separate face experiment using a prescribed single-site pulse and fixed phase references. In a separate exchange-symmetric detector with positive equal central input weights, omitting either input changes a receiver field coordinate at a different layer. Readouts that respect arm exchange give no exclusive records. As a corollary of the infinite pigeonhole principle, when the same deterministic binary readout sees only the current history of each reset, an adversarial sequence of distinct unit phases can defeat convergence to equal record frequencies.

*Quoted from the card [LeanPool/projects/c19-born.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-born.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C19Born.Angles.unique_split`](https://leanpool.github.io/lean-pool/LeanPool/C19Born/Spin.html#C19Born.Angles.unique_split) (theorem; a main declaration), declared in [LeanPool/C19Born/Spin.lean, line 283](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Born/Spin.lean#L283): “Reconstruction and the two opposite eigenvalues uniquely determine the components.”
- [`C19Born.Angles.weights_from_action`](https://leanpool.github.io/lean-pool/LeanPool/C19Born/Spin.html#C19Born.Angles.weights_from_action) (theorem; a main declaration), declared in [LeanPool/C19Born/Spin.lean, line 423](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Born/Spin.lean#L423): “The two rest component charges add to the input charge and obey the half-angle formulas.”
- [`C19Born.Live.all_steps`](https://leanpool.github.io/lean-pool/LeanPool/C19Born/Readout.html#C19Born.Live.all_steps) (theorem; a main declaration), declared in [LeanPool/C19Born/Readout.lean, line 113](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Born/Readout.lean#L113): “For a positive timestep, two uniform transverse layers proportional to one nonzero polarization with positive signed turn and spatially uniform χ fields on both initial layers conserve the per-site charge and both fractions at every step.”
- [`C19Born.Optics.combined`](https://leanpool.github.io/lean-pool/LeanPool/C19Born/Readout.html#C19Born.Optics.combined) (theorem; a main declaration), declared in [LeanPool/C19Born/Readout.lean, line 347](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Born/Readout.lean#L347): “A prescribed single-site pulse of any nonzero polarization and fixed phase references yield both fractions from face intensities after one free update at any positive timestep.”
- [`C19Born.Memory.symmetry_iff`](https://leanpool.github.io/lean-pool/LeanPool/C19Born/Memory.html#C19Born.Memory.symmetry_iff) (theorem; a main declaration), declared in [LeanPool/C19Born/Memory.lean, line 140](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Born/Memory.lean#L140): “A free history is exchange-symmetric on a pair of consecutive layers exactly when it is symmetric on both starting layers.”
- [`C19Born.Memory.two_contacts`](https://leanpool.github.io/lean-pool/LeanPool/C19Born/Memory.html#C19Born.Memory.two_contacts) (theorem; a main declaration), declared in [LeanPool/C19Born/Memory.lean, line 308](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Born/Memory.lean#L308): “In the matched detector, omitting either nonzero input changes a receiver field coordinate at a different layer for sufficiently small nonzero steps. A deterministic readout that reverses labels on arm exchange gives no exclusive records.”
- [`C19Born.Memory.equal_weights_no_wins`](https://leanpool.github.io/lean-pool/LeanPool/C19Born/Memory.html#C19Born.Memory.equal_weights_no_wins) (theorem; a main declaration), declared in [LeanPool/C19Born/Memory.lean, line 353](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Born/Memory.lean#L353): “Positive equal input weights coexist with two responses and zero strict wins at all sampled times for the symmetric preparation and sufficiently small nonzero steps.”

## Project

- Authors: G. D. Partin.
- Source: *LeanBornRuleDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanBornRuleDerivation](https://github.com/gpartin/LeanBornRuleDerivation), at commit [138a6839](https://github.com/gpartin/LeanBornRuleDerivation/tree/138a68399669ef53b4cddafb681d03114f873922).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 81P15, 81R05.
- In Lean Pool: [LeanPool/C19Born](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Born), from the card [LeanPool/projects/c19-born.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-born.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/c19-born.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/c19-born.yaml)
- [Lean Pool at e17b2049: LeanPool/C19Born](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/C19Born)
