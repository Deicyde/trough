---
declaration: theorem
origin: cited
lean: Dugue.dugue, Dugue.joint_law_iff, Dugue.signed_law_iff, Dugue.Free.classification, Dugue.Free.joint, Dugue.Free.scalar, Dugue.two_generator_law, Dugue.two_interval_law, Dugue.fractional_part_laws
statement: formalized
proof: formalized
---

# Which powers are characteristic functions?

> Characterizes exact sets of positive powers of nowhere-zero characteristic functions on the real line as relatively closed additive subsets containing one, with joint and signed variants.

*Quoted from the card [LeanPool/projects/dugue-power-domains.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/dugue-power-domains.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 9 main results, each with its informal statement quoted from the card. The scan finds 9 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Dugue.dugue`](https://leanpool.github.io/lean-pool/LeanPool/DuguePowerDomains/Dugue/Classification.html#Dugue.dugue) (theorem; a main declaration), declared in [LeanPool/DuguePowerDomains/Dugue/Classification.lean, line 119](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DuguePowerDomains/Dugue/Classification.lean#L119): “A subset of the positive half-line is the exact power domain of a probability law if and only if it is relatively closed, additive and contains one.”
- [`Dugue.joint_law_iff`](https://leanpool.github.io/lean-pool/LeanPool/DuguePowerDomains/Dugue/Laws.html#Dugue.joint_law_iff) (theorem; a main declaration), declared in [LeanPool/DuguePowerDomains/Dugue/Laws.lean, line 41](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DuguePowerDomains/Dugue/Laws.lean#L41): “Joint power domains are characterized by closed additive subsets of the nonnegative orthant containing zero and the coordinate unit vectors.”
- [`Dugue.signed_law_iff`](https://leanpool.github.io/lean-pool/LeanPool/DuguePowerDomains/Dugue/Laws.html#Dugue.signed_law_iff) (theorem; a main declaration), declared in [LeanPool/DuguePowerDomains/Dugue/Laws.lean, line 53](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DuguePowerDomains/Dugue/Laws.lean#L53): “Signed power domains of positive real characteristic functions are characterized with the lineality condition for the closed conic hull.”
- [`Dugue.Free.classification`](https://leanpool.github.io/lean-pool/LeanPool/DuguePowerDomains/Dugue/Free.html#Dugue.Free.classification) (theorem; a main declaration), declared in [LeanPool/DuguePowerDomains/Dugue/Free.lean, line 103](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DuguePowerDomains/Dugue/Free.lean#L103): “Free-base signed domains satisfy the corresponding closed-cone characterization without the coordinate-unit hypotheses.”
- [`Dugue.Free.joint`](https://leanpool.github.io/lean-pool/LeanPool/DuguePowerDomains/Dugue/Paper.html#Dugue.Free.joint) (theorem; a main declaration), declared in [LeanPool/DuguePowerDomains/Dugue/Paper.lean, line 41](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DuguePowerDomains/Dugue/Paper.lean#L41): “Joint free-base domains are characterized by the free orthant conditions.”
- [`Dugue.Free.scalar`](https://leanpool.github.io/lean-pool/LeanPool/DuguePowerDomains/Dugue/Paper.html#Dugue.Free.scalar) (theorem; a main declaration), declared in [LeanPool/DuguePowerDomains/Dugue/Paper.lean, line 63](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DuguePowerDomains/Dugue/Paper.lean#L63): “Scalar free-base domains are characterized by the scalar closed-additive condition.”
- [`Dugue.two_generator_law`](https://leanpool.github.io/lean-pool/LeanPool/DuguePowerDomains/Dugue/Examples.html#Dugue.two_generator_law) (theorem; a main declaration), declared in [LeanPool/DuguePowerDomains/Dugue/Examples.lean, line 39](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DuguePowerDomains/Dugue/Examples.lean#L39): “Two prescribed generators can be realized by one probability law under the stated domain conditions.”
- [`Dugue.two_interval_law`](https://leanpool.github.io/lean-pool/LeanPool/DuguePowerDomains/Dugue/Examples.html#Dugue.two_interval_law) (theorem; a main declaration), declared in [LeanPool/DuguePowerDomains/Dugue/Examples.lean, line 61](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DuguePowerDomains/Dugue/Examples.lean#L61): “Two interval components can be realized in the scalar power-domain setting.”
- [`Dugue.fractional_part_laws`](https://leanpool.github.io/lean-pool/LeanPool/DuguePowerDomains/Dugue/Examples.html#Dugue.fractional_part_laws) (theorem; a main declaration), declared in [LeanPool/DuguePowerDomains/Dugue/Examples.lean, line 76](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DuguePowerDomains/Dugue/Examples.lean#L76): “The development supplies a realization example with a prescribed fractional-part domain.”

## Project

- Authors: John Tripodo.
- Source: *Which powers are characteristic functions? Dugué's question and the geometry of signed exponents* by John Tripodo, [paper](https://hexagonmath.org/pdf/2612.09880v1).
- Project repository: [jjtripodo-lgtm/dugue-power-domains-lean](https://github.com/jjtripodo-lgtm/dugue-power-domains-lean), at commit [9ce9dbbf](https://github.com/jjtripodo-lgtm/dugue-power-domains-lean/tree/9ce9dbbf29047f54f4b0a20f5bcaa1ac9ac9b00d).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 60E10, 60E07.
- In Lean Pool: [LeanPool/DuguePowerDomains](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DuguePowerDomains), from the card [LeanPool/projects/dugue-power-domains.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/dugue-power-domains.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/dugue-power-domains.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/dugue-power-domains.yaml)
- [Lean Pool at e17b2049: LeanPool/DuguePowerDomains](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DuguePowerDomains)
