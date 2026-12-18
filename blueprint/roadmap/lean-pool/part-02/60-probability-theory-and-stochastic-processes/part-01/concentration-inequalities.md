---
declaration: theorem
origin: cited
lean: Contrib.Freedman.subgamma_bernstein_tail, Contrib.Freedman.subgamma_bernstein_maximal, Contrib.Freedman.subgamma_bernstein_anytime
statement: formalized
proof: formalized
---

# Bennett--Bernstein, Freedman, and Hoeffding concentration inequalities

> Develops variance-sensitive sub-gamma moment-generating-function estimates, Bennett and Bernstein bounds, and conditional and independent-variable Hoeffding inequalities. The original fixed-time Freedman--Bernstein bound for adapted sums has maximal and anytime extensions developed in Lean Pool.

*Quoted from the card [LeanPool/projects/concentration-inequalities.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/concentration-inequalities.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Contrib.Bennett.hasSubgammaMGF_of_bounded_above`](https://leanpool.github.io/lean-pool/LeanPool/ConcentrationInequalities/BennettBernstein.html#Contrib.Bennett.hasSubgammaMGF_of_bounded_above) (theorem), declared in [LeanPool/ConcentrationInequalities/BennettBernstein.lean, line 485](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ConcentrationInequalities/BennettBernstein.lean#L485): “A centered real random variable bounded above by a positive constant, with bounded second moment, satisfies a Bennett--Bernstein sub-gamma moment-generating-function estimate.”
- [`Contrib.Freedman.subgamma_bernstein_tail`](https://leanpool.github.io/lean-pool/LeanPool/ConcentrationInequalities/FreedmanBernstein.html#Contrib.Freedman.subgamma_bernstein_tail) (theorem; a main declaration), declared in [LeanPool/ConcentrationInequalities/FreedmanBernstein.lean, line 353](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ConcentrationInequalities/FreedmanBernstein.lean#L353): “A finite adapted sum of conditionally sub-gamma increments satisfies the corresponding variance-sensitive Freedman--Bernstein upper-tail bound.” Its source, as the card gives it: “The fixed-time theorem in the pinned upstream FreedmanBernstein.lean.”
- [`Contrib.Freedman.subgamma_bernstein_maximal`](https://leanpool.github.io/lean-pool/LeanPool/ConcentrationInequalities/FreedmanBernstein.html#Contrib.Freedman.subgamma_bernstein_maximal) (theorem; a main declaration), declared in [LeanPool/ConcentrationInequalities/FreedmanBernstein.lean, line 465](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ConcentrationInequalities/FreedmanBernstein.lean#L465): “For a strongly adapted sequence with a sub-gamma initial increment and conditionally sub-gamma later increments, the probability that any nonempty prefix of the first n increments reaches a nonnegative threshold obeys the Bernstein bound with a positive scale and a positive deterministic budget for the sum of the first n variance factors.” Its source, as the card gives it: “Lean Pool extension of the pinned fixed-time Freedman--Bernstein theorem.”
- [`Contrib.Freedman.subgamma_bernstein_anytime`](https://leanpool.github.io/lean-pool/LeanPool/ConcentrationInequalities/FreedmanBernstein.html#Contrib.Freedman.subgamma_bernstein_anytime) (theorem; a main declaration), declared in [LeanPool/ConcentrationInequalities/FreedmanBernstein.lean, line 496](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ConcentrationInequalities/FreedmanBernstein.lean#L496): “Under the same adapted sub-gamma assumptions and with a positive scale, one positive deterministic budget for every finite prefix controls the probability of ever reaching a nonnegative threshold over the entire sequence.” Its source, as the card gives it: “Lean Pool extension of the pinned fixed-time Freedman--Bernstein theorem.”
- [`Contrib.ConditionalHoeffding.hasCondSubgaussianMGF_of_mem_Icc`](https://leanpool.github.io/lean-pool/LeanPool/ConcentrationInequalities/ConditionalHoeffding.html#Contrib.ConditionalHoeffding.hasCondSubgaussianMGF_of_mem_Icc) (theorem), declared in [LeanPool/ConcentrationInequalities/ConditionalHoeffding.lean, line 41](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ConcentrationInequalities/ConditionalHoeffding.lean#L41): “A bounded random variable with zero conditional expectation satisfies a conditional Hoeffding sub-Gaussian moment-generating-function estimate.”
- [`Contrib.Hoeffding.hoeffding_upper`](https://leanpool.github.io/lean-pool/LeanPool/ConcentrationInequalities/HoeffdingUpper.html#Contrib.Hoeffding.hoeffding_upper) (theorem), declared in [LeanPool/ConcentrationInequalities/HoeffdingUpper.lean, line 63](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ConcentrationInequalities/HoeffdingUpper.lean#L63): “A sum of finitely many independent random variables valued in the unit interval exceeds its mean by t with probability at most exp(-2 t squared divided by the number of terms).”

## Project

- Authors: Juan Pablo Traverso Gianini, Aristotle.
- Source: *Reusable concentration-inequality components accompanying Linear-Error Clique Partitions of Split Graphs via Structured Triangle Packing* by Juan Pablo Traverso Gianini, [https://github.com/jtraverso/erdos-81-chordal-clique-partitions/blob/b3423f3e8c8db7c2d1b279673293ef3079faf903/preprints/PAPER_III/05_formalization/lean_v1.4_freeze/Contrib/FreedmanBernstein.lean](https://github.com/jtraverso/erdos-81-chordal-clique-partitions/blob/b3423f3e8c8db7c2d1b279673293ef3079faf903/preprints/PAPER_III/05_formalization/lean_v1.4_freeze/Contrib/FreedmanBernstein.lean).
- Project repository: [jtraverso/erdos-81-chordal-clique-partitions](https://github.com/jtraverso/erdos-81-chordal-clique-partitions).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 60E15, 60G42.
- In Lean Pool: [LeanPool/ConcentrationInequalities](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ConcentrationInequalities), from the card [LeanPool/projects/concentration-inequalities.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/concentration-inequalities.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/concentration-inequalities.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/concentration-inequalities.yaml)
- [Lean Pool at 8288221d: LeanPool/ConcentrationInequalities](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ConcentrationInequalities)
