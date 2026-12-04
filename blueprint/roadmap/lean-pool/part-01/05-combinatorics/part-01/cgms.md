---
declaration: theorem
origin: cited
lean: SimpleGraph.ramseyNumber_le_four_sub_pow, SimpleGraph.ramseyNumber_le_four_sub_pow_paulson, SimpleGraph.ramseyNumber_le_four_sub_pow_sharp, SimpleGraph.ramseyNumber_le_exp_mul_choose_of_le_tenth, SimpleGraph.ramseyNumber_le_exp_mul_choose_of_le_fifth
statement: formalized
proof: formalized
---

# An exponential improvement for diagonal Ramsey

> Formalizes the exponential improvement for diagonal Ramsey numbers by Campos, Griffiths, Morris and Sahasrabudhe, following Lawrence C. Paulson's Isabelle development in the Archive of Formal Proofs. Includes two ranges of off-diagonal estimates and the steps of the book algorithm. Uses the pool's existing multicolour Ramsey number.

*Quoted from the card [LeanPool/projects/cgms.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/cgms.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`SimpleGraph.ramseyNumber_le_four_sub_pow`](https://leanpool.github.io/lean-pool/LeanPool/CGMS/Main.html#SimpleGraph.ramseyNumber_le_four_sub_pow) (theorem; a main declaration), declared in [LeanPool/CGMS/Main.lean, line 102](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CGMS/Main.lean#L102): “For all sufficiently large k, the diagonal Ramsey number R(k,k) is at most (4 - 1/2000)^k.” Its source, as the card gives it: “Campos, Griffiths, Morris and Sahasrabudhe, Theorem 1.1, instantiated using the proof in the Archive of Formal Proofs.”
- [`SimpleGraph.ramseyNumber_le_four_sub_pow_paulson`](https://leanpool.github.io/lean-pool/LeanPool/CGMS/Main.html#SimpleGraph.ramseyNumber_le_four_sub_pow_paulson) (theorem; a main declaration), declared in [LeanPool/CGMS/Main.lean, line 158](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CGMS/Main.lean#L158): “The same eventual bound holds with base 4 - 0.00134.” Its source, as the card gives it: “Lawrence C. Paulson, The_Proof.Main_1_1, Archive of Formal Proofs, Diagonal_Ramsey.”
- [`SimpleGraph.ramseyNumber_le_four_sub_pow_sharp`](https://leanpool.github.io/lean-pool/LeanPool/CGMS/Main.html#SimpleGraph.ramseyNumber_le_four_sub_pow_sharp) (theorem; a main declaration), declared in [LeanPool/CGMS/Main.lean, line 166](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CGMS/Main.lean#L166): “A tighter numerical evaluation in the Lean upstream gives the eventual base 4 - 1/519.” Its source, as the card gives it: “CGMS/Sharp.lean in the pinned Lean upstream.”
- [`SimpleGraph.ramseyNumber_le_exp_mul_choose_of_le_tenth`](https://leanpool.github.io/lean-pool/LeanPool/CGMS/Main.html#SimpleGraph.ramseyNumber_le_exp_mul_choose_of_le_tenth) (theorem; a main declaration), declared in [LeanPool/CGMS/Main.lean, line 126](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CGMS/Main.lean#L126): “For any fixed positive lower bound on l/(k+l), bounds R(k,l) by exp(-lk/(20(k+l)) + 1) times C(k+l, l) when l/(k+l) is at most 1/10 and l is large enough.” Its source, as the card gives it: “Paulson, Far_From_Diagonal.Far_9_1, a variant of Campos–Griffiths–Morris–Sahasrabudhe Theorem 9.1.”
- [`SimpleGraph.ramseyNumber_le_exp_mul_choose_of_le_fifth`](https://leanpool.github.io/lean-pool/LeanPool/CGMS/Main.html#SimpleGraph.ramseyNumber_le_exp_mul_choose_of_le_fifth) (theorem; a main declaration), declared in [LeanPool/CGMS/Main.lean, line 137](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CGMS/Main.lean#L137): “For any fixed positive lower bound on l/(k+l), bounds R(k,l) by exp(-lk/(40(k+l)) + 3) times C(k+l, l) when l/(k+l) is at most 1/5 and l is large enough.” Its source, as the card gives it: “Paulson, Closer_To_Diagonal.Closer_10_1, a variant of Campos–Griffiths–Morris–Sahasrabudhe Theorem 10.1.”

## Project

- Authors: Brian Sanders.
- Source: [arXiv:2303.09521](https://arxiv.org/abs/2303.09521).
- Project repository: [Egly443/CGMS](https://github.com/Egly443/CGMS), at commit [574314fa](https://github.com/Egly443/CGMS/tree/574314fa5fe53407e75c476139f376aa11d66716).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C55, 05D10.
- In Lean Pool: [LeanPool/CGMS](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CGMS), from the card [LeanPool/projects/cgms.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/cgms.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/cgms.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/cgms.yaml)
- [Lean Pool at babbe95b: LeanPool/CGMS](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CGMS)
