---
declaration: theorem
origin: cited
lean: CollatzBig.Ext.reachesOne_below, CollatzBig.Ext.cycle_length_ge, CollatzBig.Ext.stopsBy_iff_goodSet, CollatzBig.Circuit.no_circuit, CollatzBig.MCycle.reachesOne_of_blocks_le_68, Collatz.TwoAdic.Qequiv_conj, Collatz.korec
statement: formalized
proof: formalized
---

# Collatz dynamics, stopping times, and cycle bounds

> Formalizes the Collatz map on the positive integers and the accelerated map on the 2-adic integers. A kernel-checked residue sieve proves descent below the starting value for every integer from 2 through 7,281,311,743. The library also proves explicit bounds on nontrivial cycles, Terras's stopping-time criterion through level 301,993, the 2-adic shift conjugacy, and results on the density and growth of orbits.

*Quoted from the card [LeanPool/projects/collatz-dynamics.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/collatz-dynamics.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`CollatzBig.Ext.reachesOne_below`](https://leanpool.github.io/lean-pool/LeanPool/Collatz/Certificate/VerifiedRange.html#CollatzBig.Ext.reachesOne_below) (theorem; a main declaration), declared in [LeanPool/Collatz/Certificate/VerifiedRange.lean, line 44](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Collatz/Certificate/VerifiedRange.lean#L44): “Every positive integer below 7,281,311,744 eventually reaches 1.”
- [`CollatzBig.Ext.cycle_length_ge`](https://leanpool.github.io/lean-pool/LeanPool/Collatz/Certificate/VerifiedRange.html#CollatzBig.Ext.cycle_length_ge) (theorem; a main declaration), declared in [LeanPool/Collatz/Certificate/VerifiedRange.lean, line 66](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Collatz/Certificate/VerifiedRange.lean#L66): “A positive cycle of the ordinary Collatz map whose starting value does not reach 1 has length at least 492,531.”
- [`CollatzBig.Ext.stopsBy_iff_goodSet`](https://leanpool.github.io/lean-pool/LeanPool/Collatz/Certificate/VerifiedRange.html#CollatzBig.Ext.stopsBy_iff_goodSet) (theorem; a main declaration), declared in [LeanPool/Collatz/Certificate/VerifiedRange.lean, line 107](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Collatz/Certificate/VerifiedRange.lean#L107): “For every k at most 301,993 and n at least 2, the accelerated orbit of n drops below n by step k exactly when its residue modulo 2^k lies in Terras's good set.”
- [`CollatzBig.Circuit.no_circuit`](https://leanpool.github.io/lean-pool/LeanPool/Collatz/Certificate/Circuit.html#CollatzBig.Circuit.no_circuit) (theorem; a main declaration), declared in [LeanPool/Collatz/Certificate/Circuit.lean, line 68](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Collatz/Certificate/Circuit.lean#L68): “A circuit consisting of one odd run followed by one even run, with fewer than 6,586,818,670 odd steps, is the trivial circuit starting at 1.”
- [`CollatzBig.MCycle.reachesOne_of_blocks_le_68`](https://leanpool.github.io/lean-pool/LeanPool/Collatz/Certificate/MCycle.html#CollatzBig.MCycle.reachesOne_of_blocks_le_68) (theorem; a main declaration), declared in [LeanPool/Collatz/Certificate/MCycle.lean, line 101](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Collatz/Certificate/MCycle.lean#L101): “A positive periodic point of the accelerated map reaches 1 if the supplied positive period has at most 68 odd blocks and fewer than 64,497,107 odd steps.”
- [`Collatz.TwoAdic.Qequiv_conj`](https://leanpool.github.io/lean-pool/LeanPool/Collatz/TwoAdic.html#Collatz.TwoAdic.Qequiv_conj) (theorem; a main declaration), declared in [LeanPool/Collatz/TwoAdic.lean, line 292](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Collatz/TwoAdic.lean#L292): “The parity-sequence isometry conjugates the accelerated Collatz map on the 2-adic integers to the shift.”
- [`Collatz.korec`](https://leanpool.github.io/lean-pool/LeanPool/Collatz/Korec.html#Collatz.korec) (theorem; a main declaration), declared in [LeanPool/Collatz/Korec.lean, line 218](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Collatz/Korec.lean#L218): “For each real c greater than log(3) divided by log(4), the set of starting values whose orbit attains a value below n^c has natural density one. In the formal bound, for every positive integer q the exceptional count below N is eventually at most N divided by q.”

## Project

- Authors: Vis Virial.
- Source: *Collatz conjecture in Lean*.
- Project repository: [visvirial/collatz-conjecture-lean](https://github.com/visvirial/collatz-conjecture-lean), at commit [3c1111c4](https://github.com/visvirial/collatz-conjecture-lean/tree/3c1111c48a069f8b1278d4834d6a1bde261660b1).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 11B37, 37P20, 68V20.
- In Lean Pool: [LeanPool/Collatz](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Collatz), from the card [LeanPool/projects/collatz-dynamics.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/collatz-dynamics.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/collatz-dynamics.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/collatz-dynamics.yaml)
- [Lean Pool at babbe95b: LeanPool/Collatz](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/Collatz)
