---
declaration: theorem
origin: cited
lean: ReturnWindow.gridSparsity, ReturnWindow.valueSparsity, ReturnWindow.translatedBound, ReturnWindow.logBound, ReturnWindow.windowBound
statement: formalized
proof: formalized
---

# Uniform bounds for visits to rational grids in OEIS A096535

> Start with two ones and reduce each subsequent Fibonacci sum modulo its index. For a positive integer q and a nonnegative integer K, count i in [s,s+X) once when |q a(i) - i j| is at most q K for some integer j from zero to q. We give an explicit bound of order X/log X for fixed q and K, uniformly in the starting index s. Each fixed value occurs with upper Banach density zero. These estimates on individual visits leave the infinite recurrence conjecture open.

*Quoted from the card [LeanPool/projects/moving-modulus-returns.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/moving-modulus-returns.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`ReturnWindow.gridSparsity`](https://leanpool.github.io/lean-pool/LeanPool/MovingModulusReturns/Bounds.html#ReturnWindow.gridSparsity) (theorem; a main declaration), declared in [LeanPool/MovingModulusReturns/Bounds.lean, line 26](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MovingModulusReturns/Bounds.lean#L26): “For any positive denominator q and any nonnegative integer tolerance K, the individual grid hits have upper Banach density zero, uniformly over nonnegative starting indices.” Its source, as the card gives it: “https://github.com/Ranbaixin/moving-modulus-returns/blob/d60152908b88837e82b563f84294a457276b274b/Solution.lean\#L9-L12”
- [`ReturnWindow.valueSparsity`](https://leanpool.github.io/lean-pool/LeanPool/MovingModulusReturns/Bounds.html#ReturnWindow.valueSparsity) (theorem; a main declaration), declared in [LeanPool/MovingModulusReturns/Bounds.lean, line 33](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MovingModulusReturns/Bounds.lean#L33): “For every nonnegative integer k, the indices at which a(i) = k have upper Banach density zero.” Its source, as the card gives it: “https://github.com/Ranbaixin/moving-modulus-returns/blob/d60152908b88837e82b563f84294a457276b274b/Solution.lean\#L14-L24”
- [`ReturnWindow.translatedBound`](https://leanpool.github.io/lean-pool/LeanPool/MovingModulusReturns/Bounds.html#ReturnWindow.translatedBound) (theorem; a main declaration), declared in [LeanPool/MovingModulusReturns/Bounds.lean, line 47](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MovingModulusReturns/Bounds.lean#L47): “Let q be positive and take natural K and g with 2^g > 2q(2K+9). For each natural w and every interval of length X, the visit count is at most (2K+5)q F(w) plus (4q^2+1+8g) times the ceiling of X/(w+1).” Its source, as the card gives it: “https://github.com/Ranbaixin/moving-modulus-returns/blob/d60152908b88837e82b563f84294a457276b274b/Solution.lean\#L26-L32”
- [`ReturnWindow.logBound`](https://leanpool.github.io/lean-pool/LeanPool/MovingModulusReturns/Bounds.html#ReturnWindow.logBound) (theorem; a main declaration), declared in [LeanPool/MovingModulusReturns/Bounds.lean, line 183](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MovingModulusReturns/Bounds.lean#L183): “Let q be a positive integer and let K and g be nonnegative integers with 2^g > 2q(2K+9). For every starting index s ≥ 0 and length X ≥ 1, the grid count V(s,X) satisfies (1 + floor(log₂ X)) V(s,X) ≤ (4q² + 1 + 8g) X.” Its source, as the card gives it: “https://github.com/Ranbaixin/moving-modulus-returns/blob/d60152908b88837e82b563f84294a457276b274b/Solution.lean\#L160-L188”
- [`ReturnWindow.windowBound`](https://leanpool.github.io/lean-pool/LeanPool/MovingModulusReturns/Bounds.html#ReturnWindow.windowBound) (theorem; a main declaration), declared in [LeanPool/MovingModulusReturns/Bounds.lean, line 215](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MovingModulusReturns/Bounds.lean#L215): “For positive q and natural K and g with 2^g > 2q(2K+9), every interval of length w+1 beginning at or beyond (2K+5)q F(w) contains at most 4q^2+1+8g visits.” Its source, as the card gives it: “https://github.com/Ranbaixin/moving-modulus-returns/blob/d60152908b88837e82b563f84294a457276b274b/Solution.lean\#L190-L197”

## Project

- Authors: Ran Baixin.
- Source: *Sparse returns in a Fibonacci recurrence with a moving modulus*.
- Project repository: [Ranbaixin/moving-modulus-returns](https://github.com/Ranbaixin/moving-modulus-returns), at commit [d6015290](https://github.com/Ranbaixin/moving-modulus-returns/tree/d60152908b88837e82b563f84294a457276b274b).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0.
- MSC2020: 11B37, 11B39, 11B05.
- In Lean Pool: [LeanPool/MovingModulusReturns](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MovingModulusReturns), from the card [LeanPool/projects/moving-modulus-returns.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/moving-modulus-returns.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/moving-modulus-returns.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/moving-modulus-returns.yaml)
- [Lean Pool at e17b2049: LeanPool/MovingModulusReturns](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/MovingModulusReturns)
