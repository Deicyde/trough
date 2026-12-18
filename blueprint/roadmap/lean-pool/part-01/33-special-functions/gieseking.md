---
declaration: theorem
origin: cited
lean: BibliotecaDoG.G_e_Clausen, LiDoisFora.F_e_Li2_no_disco_fechado, IntegralDaCorda.Clausen_integral, MahlerNoToro.smyth_no_toro
statement: formalized
proof: formalized
---

# Clausen, dilogarithm and Mahler measure identities for Gieseking's constant

> Develops the Clausen sine series, the principal-branch dilogarithm, and the Lobachevsky log-sine integral. It identifies the Clausen value at pi/3 with the mod-three character series defining Gieseking's constant and proves Smyth's logarithmic Mahler measure formula for 1+x+y on the two-torus. The library includes boundary agreement between series and integral, dilogarithm differentiation, and a rapidly convergent series for G.

*Quoted from the card [LeanPool/projects/gieseking.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/gieseking.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`BibliotecaDoG.G_e_Clausen`](https://leanpool.github.io/lean-pool/LeanPool/Gieseking/Clausen.html#BibliotecaDoG.G_e_Clausen) (theorem; a main declaration), declared in [LeanPool/Gieseking/Clausen.lean, line 225](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/Gieseking/Clausen.lean#L225): “Clausen at pi/3 equals the Gieseking constant defined by the mod-three character series.” Its source, as the card gives it: “G_e_Clausen in upstream Clausen.lean, Calegari–Dimitrov–Tang (arXiv:2408.15403), Introduction, for the L-value identity, and DLMF 25.12.7 for the Clausen series.”
- [`LiDoisFora.F_e_Li2_no_disco_fechado`](https://leanpool.github.io/lean-pool/LeanPool/Gieseking/Dilogarithm.html#LiDoisFora.F_e_Li2_no_disco_fechado) (theorem; a main declaration), declared in [LeanPool/Gieseking/Dilogarithm.lean, line 98](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/Gieseking/Dilogarithm.lean#L98): “Tau Ceti’s principal polylogarithm of weight two equals the power series on the closed unit disk away from one.” Its source, as the card gives it: “F_e_Li2_no_disco_fechado in upstream LiDoisFora.lean. See Maximon (2003), equations (2.2) and (3.1) and the sentence introducing (3.1).”
- [`IntegralDaCorda.Clausen_integral`](https://leanpool.github.io/lean-pool/LeanPool/Gieseking/LogSineIntegral.html#IntegralDaCorda.Clausen_integral) (theorem; a main declaration), declared in [LeanPool/Gieseking/LogSineIntegral.lean, line 43](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/Gieseking/LogSineIntegral.lean#L43): “For angles in [0, 2pi], the Clausen sine series equals the log-sine integral.” Its source, as the card gives it: “Clausen_integral in upstream IntegralDaCorda.lean, and DLMF 25.12.9.”
- [`MahlerNoToro.smyth_no_toro`](https://leanpool.github.io/lean-pool/LeanPool/Gieseking/TorusMahlerMeasure.html#MahlerNoToro.smyth_no_toro) (theorem; a main declaration), declared in [LeanPool/Gieseking/TorusMahlerMeasure.lean, line 139](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/Gieseking/TorusMahlerMeasure.lean#L139): “The normalized logarithmic Mahler measure of 1+x+y on the two-torus equals G/pi.” Its source, as the card gives it: “smyth_no_toro in upstream MahlerNoToro.lean, and Smyth (1981), Example 5.”

## Project

- Authors: Guilherme Ferreira da Silva, Claude (AI).
- Source: *Gieseking's constant in Lean 4*, [doi:10.1017/S0004972700006894](https://doi.org/10.1017/S0004972700006894).
- Project repository: [Guilhermefds/gieseking-lean](https://github.com/Guilhermefds/gieseking-lean), at commit [8ff2144a](https://github.com/Guilhermefds/gieseking-lean/tree/8ff2144a595f66473f6fc57fd717cc89739a4016).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 33E20, 11R06.
- In Lean Pool: [LeanPool/Gieseking](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/Gieseking), from the card [LeanPool/projects/gieseking.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/gieseking.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/gieseking.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/gieseking.yaml)
- [Lean Pool at 8288221d: LeanPool/Gieseking](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/Gieseking)
