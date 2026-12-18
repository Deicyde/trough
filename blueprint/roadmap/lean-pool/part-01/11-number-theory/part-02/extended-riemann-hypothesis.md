---
declaration: theorem
origin: cited
lean: OAI.NumberTheory.ExtendedRiemannHypothesis.dedekindZeta_criticalLine, OAI.NumberTheory.ERH.extended_riemann_hypothesis, OAI.NumberTheory.ExtendedRiemannHypothesis.exists_heckeLFunction, OAI.NumberTheory.ExtendedRiemannHypothesis.exists_artinLFunction
statement: formalized
proof: formalized
---

# The extended Riemann hypothesis for Dedekind zeta functions

> Constructs an analytic continuation of the Dedekind zeta function of each number field, with its simple pole at one removed, and proves that every zero in the open critical strip has real part one half. The proof develops arithmetic comparison and tensor geometry. It also constructs finite-order Hecke and Artin L-functions and locates their zeros and poles in the strip.

*Quoted from the card [LeanPool/projects/extended-riemann-hypothesis.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/extended-riemann-hypothesis.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [8288221d](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`OAI.NumberTheory.ExtendedRiemannHypothesis.dedekindZeta_criticalLine`](https://leanpool.github.io/lean-pool/LeanPool/ExtendedRiemannHypothesis/Main.html#OAI.NumberTheory.ExtendedRiemannHypothesis.dedekindZeta_criticalLine) (theorem; a main declaration), declared in [LeanPool/ExtendedRiemannHypothesis/Main.lean, line 28](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ExtendedRiemannHypothesis/Main.lean#L28): “For each number field, an entire function agrees with its Dedekind zeta series times s minus one on the half-plane of convergence. The function is nonzero at one and its zeros in the open critical strip have real part one half.”
- [`OAI.NumberTheory.ERH.extended_riemann_hypothesis`](https://leanpool.github.io/lean-pool/LeanPool/ExtendedRiemannHypothesis/FormalConjectures.html#OAI.NumberTheory.ERH.extended_riemann_hypothesis) (theorem; a main declaration), declared in [LeanPool/ExtendedRiemannHypothesis/FormalConjectures.lean, line 65](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ExtendedRiemannHypothesis/FormalConjectures.lean#L65): “In every universe, any holomorphic continuation of a number field's Dedekind zeta series away from one has its open-strip zeros on the critical line.”
- [`OAI.NumberTheory.ExtendedRiemannHypothesis.exists_heckeLFunction`](https://leanpool.github.io/lean-pool/LeanPool/ExtendedRiemannHypothesis/Main.html#OAI.NumberTheory.ExtendedRiemannHypothesis.exists_heckeLFunction) (theorem; a main declaration), declared in [LeanPool/ExtendedRiemannHypothesis/Main.lean, line 44](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ExtendedRiemannHypothesis/Main.lean#L44): “A finite-order Hecke character gives a meromorphic L-function after omitting any finite set of Euler factors. The function is holomorphic throughout the open critical strip and has all its zeros there on the critical line.”
- [`OAI.NumberTheory.ExtendedRiemannHypothesis.exists_artinLFunction`](https://leanpool.github.io/lean-pool/LeanPool/ExtendedRiemannHypothesis/Main.html#OAI.NumberTheory.ExtendedRiemannHypothesis.exists_artinLFunction) (theorem; a main declaration), declared in [LeanPool/ExtendedRiemannHypothesis/Main.lean, line 53](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ExtendedRiemannHypothesis/Main.lean#L53): “The Artin L-function of a finite-dimensional complex representation of a number field's finite Galois extension has a meromorphic continuation with all open-strip zeros and poles on the critical line. Any finite set of Euler factors may be omitted.”

## Project

- Authors: OpenAI.
- Source: *The extended Riemann hypothesis for Dedekind zeta functions*, [https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean), [paper](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf).
- Project repository: [openai/math](https://github.com/openai/math), at commit [0a7d702b](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11M41, 11R42, 11R39.
- In Lean Pool: [LeanPool/ExtendedRiemannHypothesis](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ExtendedRiemannHypothesis), from the card [LeanPool/projects/extended-riemann-hypothesis.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/extended-riemann-hypothesis.yaml).

## Sources

- [Lean Pool at 8288221d: LeanPool/projects/extended-riemann-hypothesis.yaml](https://github.com/LeanPool/lean-pool/blob/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/projects/extended-riemann-hypothesis.yaml)
- [Lean Pool at 8288221d: LeanPool/ExtendedRiemannHypothesis](https://github.com/LeanPool/lean-pool/tree/8288221d850d9585167be84290e20aabb8447b7b/LeanPool/ExtendedRiemannHypothesis)
