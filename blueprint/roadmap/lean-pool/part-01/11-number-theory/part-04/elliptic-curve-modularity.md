---
declaration: theorem
origin: cited
lean: OAI.NumberTheory.RankCircuits.LT.modularity, OAI.NumberTheory.RankCircuits.completion_exists
statement: formalized
proof: formalized
---

# Modularity of elliptic curves over the rational numbers

> Proves that every elliptic curve over the rational numbers has a weight-two cusp form for some congruence subgroup of level N whose coefficients come from the local polynomials of the curve at every prime, including the primes of bad reduction. The form is an eigenvector of the Fricke involution. The project deduces the entire continuation of the Hasse-Weil L-function and the functional equation of its completion.

*Quoted from the card [LeanPool/projects/elliptic-curve-modularity.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/elliptic-curve-modularity.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`OAI.NumberTheory.RankCircuits.LT.modularity`](https://leanpool.github.io/lean-pool/LeanPool/EllipticCurveModularity/RankCircuits/LT/Coda.html#OAI.NumberTheory.RankCircuits.LT.modularity) (theorem; a main declaration), declared in [LeanPool/EllipticCurveModularity/RankCircuits/LT/Coda.lean, line 21](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/EllipticCurveModularity/RankCircuits/LT/Coda.lean#L21): “Every elliptic curve over the rational numbers has a weight-two cusp form of some level N. At every prime the Euler factor built from the coefficients of the form equals the local polynomial of the curve. The level is prime to the good primes, and it is divisible exactly once by the primes of multiplicative reduction. The Fricke involution sends the form to itself or its negative.”
- [`OAI.NumberTheory.RankCircuits.completion_exists`](https://leanpool.github.io/lean-pool/LeanPool/EllipticCurveModularity/Main.html#OAI.NumberTheory.RankCircuits.completion_exists) (theorem; a main declaration), declared in [LeanPool/EllipticCurveModularity/Main.lean, line 24](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/EllipticCurveModularity/Main.lean#L24): “The Euler product of an elliptic curve over the rational numbers extends to an entire function. Its product with a gamma factor and an exponential factor extends to an entire function that satisfies a functional equation relating s and 2 - s.”

## Project

- Authors: OpenAI.
- Source: *On the Modularity of Elliptic Curves over Q: Wild 3-Adic Exercises* by Christophe Breuil, Brian Conrad, Fred Diamond, Richard Taylor, [https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/RankCircuits/LT/Coda.lean](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/RankCircuits/LT/Coda.lean), [paper](https://math.stanford.edu/~conrad/papers/tswfinal.pdf).
- Mathematical source, as the card gives it: “Theorem A is the classical modularity theorem. The pinned OpenAI Lean development proves the analytic variant with a cusp form of some level and derives the continuation and functional equation. OpenAI's preprint On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q supplies background on the rank question.”
- Project repository: [openai/math](https://github.com/openai/math), at commit [25d68c07](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11F11, 11G05, 11G40.
- In Lean Pool: [LeanPool/EllipticCurveModularity](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/EllipticCurveModularity), from the card [LeanPool/projects/elliptic-curve-modularity.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/elliptic-curve-modularity.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/elliptic-curve-modularity.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/elliptic-curve-modularity.yaml)
- [Lean Pool at e17b2049: LeanPool/EllipticCurveModularity](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/EllipticCurveModularity)
