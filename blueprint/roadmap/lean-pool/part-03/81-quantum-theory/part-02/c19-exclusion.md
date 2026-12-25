---
declaration: theorem
origin: cited
lean: C19Bell.CornerPair.exchange, C19Bell.CornerPair.bonds, C19Bell.CornerPair.full_sector, C19Bell.CornerPair.live_record, C19Bell.DirectExclusion.classification, C19Bell.DirectExclusion.comparison, C19Bell.Creation.no_exclusion, C19Bell.CornerPair.no_sum_decision
statement: formalized
proof: formalized
---

# Pauli exclusion algebra from cubical Dirac modes

> At fixed momentum in either positive-energy Dirac copy, two weighted cubical raises compose to zero as an operator exactly when the second state lies in the complex span of the nonzero first state. The opposite spin gives a nonzero operator. An ordered pair of launches realizes one component as a two-layer field diagnostic. At a positive time step, repeating a nonzero spin input gives a zero record and a nonzero matter difference from the one-launch control. No decision using only the history prepared from the summed word can reproduce the test for all equal-strength inputs. This is an algebraic exclusion criterion with explicit limits on occupation interpretations.

*Quoted from the card [LeanPool/projects/c19-exclusion.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/c19-exclusion.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 8 main results, each with its informal statement quoted from the card. The scan finds 8 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`C19Bell.CornerPair.exchange`](https://leanpool.github.io/lean-pool/LeanPool/C19Exclusion/Pairs.html#C19Bell.CornerPair.exchange) (theorem; a main declaration), declared in [LeanPool/C19Exclusion/Pairs.lean, line 28](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Exclusion/Pairs.lean#L28): “The two weighted cubical raises satisfy the standard exterior-creation anticommutation relation in three axes.”
- [`C19Bell.CornerPair.bonds`](https://leanpool.github.io/lean-pool/LeanPool/C19Exclusion/Pairs.html#C19Bell.CornerPair.bonds) (theorem; a main declaration), declared in [LeanPool/C19Exclusion/Pairs.lean, line 71](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Exclusion/Pairs.lean#L71): “With reference entry 000 equal to one, the two-bit output reproduces the native C19 area Laplacian.”
- [`C19Bell.CornerPair.full_sector`](https://leanpool.github.io/lean-pool/LeanPool/C19Exclusion/Pairs.html#C19Bell.CornerPair.full_sector) (theorem; a main declaration), declared in [LeanPool/C19Exclusion/Pairs.lean, line 202](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Exclusion/Pairs.lean#L202): “All positive shell words of one momentum and one copy have unique spin coordinates. With a nonzero first word, the pair operator vanishes exactly on its span and the opposite spin is independent.”
- [`C19Bell.CornerPair.live_record`](https://leanpool.github.io/lean-pool/LeanPool/C19Exclusion/Pairs.html#C19Bell.CornerPair.live_record) (theorem; a main declaration), declared in [LeanPool/C19Exclusion/Pairs.lean, line 164](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Exclusion/Pairs.lean#L164): “A free two-path launch gives the ordered component at layers two and three with coefficient 128 times the sixth power of the time step.”
- [`C19Bell.DirectExclusion.classification`](https://leanpool.github.io/lean-pool/LeanPool/C19Exclusion/Comparison.html#C19Bell.DirectExclusion.classification) (theorem; a main declaration), declared in [LeanPool/C19Exclusion/Comparison.lean, line 102](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Exclusion/Comparison.lean#L102): “All complex bilinear scalar tests on the fixed sector that vanish on equal inputs are unique multiples of the ordered record at each positive step.”
- [`C19Bell.DirectExclusion.comparison`](https://leanpool.github.io/lean-pool/LeanPool/C19Exclusion/Comparison.html#C19Bell.DirectExclusion.comparison) (theorem; a main declaration), declared in [LeanPool/C19Exclusion/Comparison.lean, line 194](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Exclusion/Comparison.lean#L194): “At a positive time step, repeating a nonzero spin input gives a zero record and a nonzero matter difference from the one-launch control. For that input and its opposite-spin partner, a common additive loader and a fixed history reader fail to reproduce the signed record in at least one order. At step zero the matter difference and both records vanish, and a constant zero reader agrees in both orders.”
- [`C19Bell.Creation.no_exclusion`](https://leanpool.github.io/lean-pool/LeanPool/C19Exclusion/Directions.html#C19Bell.Creation.no_exclusion) (theorem; a main declaration), declared in [LeanPool/C19Exclusion/Directions.lean, line 291](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Exclusion/Directions.lean#L291): “For each copy and momentum, no rule for choosing single-raise weights rejects the occupied full Dirac word and detects its opposite-spin partner for every nonzero spin input.”
- [`C19Bell.CornerPair.no_sum_decision`](https://leanpool.github.io/lean-pool/LeanPool/C19Exclusion/Pairs.html#C19Bell.CornerPair.no_sum_decision) (theorem; a main declaration), declared in [LeanPool/C19Exclusion/Pairs.lean, line 220](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Exclusion/Pairs.lean#L220): “No predicate on a full free history prepared from the total word alone can recognize exactly the nonzero pair operators, even at fixed positive input size.”

## Project

- Authors: G. D. Partin.
- Source: *LeanBellDerivation* by G. D. Partin.
- Project repository: [gpartin/LeanBellDerivation](https://github.com/gpartin/LeanBellDerivation), at commit [4a50eb21](https://github.com/gpartin/LeanBellDerivation/tree/4a50eb21eecf9b338ebbf20a9a1ce8cc22914aed).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 81R05, 81Q05.
- In Lean Pool: [LeanPool/C19Exclusion](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Exclusion), from the card [LeanPool/projects/c19-exclusion.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/c19-exclusion.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/c19-exclusion.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/c19-exclusion.yaml)
- [Lean Pool at 51313807: LeanPool/C19Exclusion](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/C19Exclusion)
