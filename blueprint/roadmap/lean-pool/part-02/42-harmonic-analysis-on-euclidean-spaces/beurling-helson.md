---
declaration: theorem
origin: cited
lean: FourierBank.FourierChallenge.theorem1, FourierBank.FourierChallenge.corollary2, FourierBank.FourierChallenge.theorem11, FourierBank.FourierChallenge.corollary12
statement: formalized
proof: formalized
---

# A quantitative Beurling-Helson theorem at every power

> Proves a lower bound for the Wiener norm of each sufficiently large integer power of a continuous unimodular circle function whose phase is not affine. The bound is an eighth root of a logarithm of the power, up to an iterated logarithm. It follows from an explicit bound on how far the argument of a unimodular Fourier-Stieltjes transform on the real line is from affine. The project also treats transforms of modulus close to one and functions on compact connected abelian groups.

*Quoted from the card [LeanPool/projects/beurling-helson.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/beurling-helson.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 4 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`FourierBank.FourierChallenge.theorem1`](https://leanpool.github.io/lean-pool/LeanPool/BeurlingHelson/Main.html#FourierBank.FourierChallenge.theorem1) (theorem; a main declaration), declared in [LeanPool/BeurlingHelson/Main.lean, line 54](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/BeurlingHelson/Main.lean#L54): “Let a complex measure on the real line have total variation at most M, with M at least 1, and let its Fourier-Stieltjes transform be the exponential of i times a continuous real function p. Then any two increments of p over the same step differ by at most the exponential of C times the eighth power of M times the square of log 2M, for an explicit constant C.”
- [`FourierBank.FourierChallenge.corollary2`](https://leanpool.github.io/lean-pool/LeanPool/BeurlingHelson/Main.html#FourierBank.FourierChallenge.corollary2) (theorem; a main declaration), declared in [LeanPool/BeurlingHelson/Main.lean, line 66](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/BeurlingHelson/Main.lean#L66): “Let f be a continuous unimodular function on the circle whose lifted phase is not affine, and let d be the largest difference between two increments of the phase over the same step. For every integer n with |n|d large enough, the sum of the absolute values of the Fourier coefficients of the n-th power of f is at least a constant times the eighth root of the ratio log(|n|d) / (log log(3 + |n|d))².”
- [`FourierBank.FourierChallenge.theorem11`](https://leanpool.github.io/lean-pool/LeanPool/BeurlingHelson/Main.html#FourierBank.FourierChallenge.theorem11) (theorem; a main declaration), declared in [LeanPool/BeurlingHelson/Main.lean, line 81](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/BeurlingHelson/Main.lean#L81): “The bound for the increments of the phase also holds when the modulus of the transform differs from one by at most an explicit tolerance depending on M.”
- [`FourierBank.FourierChallenge.corollary12`](https://leanpool.github.io/lean-pool/LeanPool/BeurlingHelson/Main.html#FourierBank.FourierChallenge.corollary12) (theorem; a main declaration), declared in [LeanPool/BeurlingHelson/Main.lean, line 102](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/BeurlingHelson/Main.lean#L102): “Let f be continuous on a compact connected abelian group with absolutely summable Haar Fourier coefficients whose absolute values sum to at most M, with M at least 1. Suppose its modulus differs from one by at most tolerance M at every point. After normalization, f is a character times the exponential of i times a bounded continuous real phase P, with log(2 + |P(x) − P(y)|) bounded by C M⁸ (log 2M)² for all pairs of group elements. The character is unique and the phase is unique up to a constant integer multiple of 2π among such continuous factorizations. For a unimodular f that is not a constant multiple of a character, the signed power n satisfies the lower bound of Corollary 2 when |n|d is at least exp(exp(1)), with d equal to the attained maximum of |P(x) − P(y)| over group elements.”

## Project

- Authors: John Tripodo.
- Source: *A Quantitative Beurling-Helson Theorem at Every Power*.
- Project repository: [jjtripodo-lgtm/beurling-helson-every-power-lean](https://github.com/jjtripodo-lgtm/beurling-helson-every-power-lean), at commit [5e458050](https://github.com/jjtripodo-lgtm/beurling-helson-every-power-lean/tree/5e4580500fd421590f17ee432c80c4df34099a7c).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 42A20, 43A25, 43A10.
- In Lean Pool: [LeanPool/BeurlingHelson](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/BeurlingHelson), from the card [LeanPool/projects/beurling-helson.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/beurling-helson.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/beurling-helson.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/beurling-helson.yaml)
- [Lean Pool at e17b2049: LeanPool/BeurlingHelson](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/BeurlingHelson)
