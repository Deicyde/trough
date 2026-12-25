---
declaration: theorem
origin: cited
lean: RadoNu.rado_last_exception, RadoNu.rado_eq_LB, RadoNu.not_forced_cstar, RadoNu.nu_iff, RadoNu.nu_5_eq_66
statement: formalized
proof: formalized
---

# The Last Exception for Two-Colour Rado Numbers

> Determines the exact last exception c\*(k) for the 2-colour Rado number R(c, k) of x + y + c = kz for every integer k ≥ 3, where c\*(k) = k(k² + k − 4)/2 for odd k and k(k² − 2)/2 for even k. Proves the upper range and exact boundary value in pure core Lean 4 (zero Mathlib imports): (1) an original reflection proof (x ↦ N + 1 − x) combined with Martinelli and Schaal's lower bound showing R(c, k) = LB(c, k) for every valid c > c\*(k) (k odd or c even), and (2) a boundary colouring and a reflection argument showing R(c\*(k), k) = LB(c\*(k), k) + 1. As a corollary, the project characterizes the cutoff ν(k) and settles the Kim–Song–Hwang (2023) conjecture ν(5) = 66.

*Quoted from the card [LeanPool/projects/rado-numbers-last-exception.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/rado-numbers-last-exception.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 8 main results, each with its informal statement quoted from the card. The scan finds 8 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`RadoNu.rado_last_exception`](https://leanpool.github.io/lean-pool/LeanPool/RadoNumbersLastException/UpperHalf.html#RadoNu.rado_last_exception) (theorem; a main declaration), declared in [LeanPool/RadoNumbersLastException/UpperHalf.lean, line 908](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RadoNumbersLastException/UpperHalf.lean#L908): “For every k ≥ 3, (1) for every valid c > c\*(k) (meaning k is odd or c is even), every 2-colouring of [1, LB(c, k)] has a monochromatic solution of x + y + c = kz while some 2-colouring of [1, LB(c, k) − 1] has none, and (2) some 2-colouring of [1, LB(c\*(k), k)] has no monochromatic solution of x + y + c\*(k) = kz.”
- [`RadoNu.rado_eq_LB`](https://leanpool.github.io/lean-pool/LeanPool/RadoNumbersLastException/UpperHalf.html#RadoNu.rado_eq_LB) (theorem; a main declaration), declared in [LeanPool/RadoNumbersLastException/UpperHalf.lean, line 880](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RadoNumbersLastException/UpperHalf.lean#L880): “For every k ≥ 3 and every valid c > c\*(k), the 2-colour Rado number R(c, k) of x + y + c = kz equals the Martinelli–Schaal lower bound LB(c, k).”
- [`RadoNu.not_forced_cstar`](https://leanpool.github.io/lean-pool/LeanPool/RadoNumbersLastException/UpperHalf.html#RadoNu.not_forced_cstar) (theorem; a main declaration), declared in [LeanPool/RadoNumbersLastException/UpperHalf.lean, line 886](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RadoNumbersLastException/UpperHalf.lean#L886): “For every k ≥ 3, [1, LB(c\*(k), k)] is not forced for x + y + c\*(k) = kz, i.e., there exists a 2-colouring of [1, LB(c\*(k), k)] avoiding monochromatic solutions.”
- [`RadoNu.nu_iff`](https://leanpool.github.io/lean-pool/LeanPool/RadoNumbersLastException/UpperHalf.html#RadoNu.nu_iff) (theorem; a main declaration), declared in [LeanPool/RadoNumbersLastException/UpperHalf.lean, line 943](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RadoNumbersLastException/UpperHalf.lean#L943): “For every k ≥ 3 and natural number v, R(c, k) = LB(c, k) holds for all valid c ≥ v if and only if c\*(k) < v; hence the least integer cutoff is c\*(k) + 1 and the least valid cutoff ν(k) is c\*(k) + 1 for odd k and c\*(k) + 2 for even k.”
- [`RadoNu.nu_5_eq_66`](https://leanpool.github.io/lean-pool/LeanPool/RadoNumbersLastException/UpperHalf.html#RadoNu.nu_5_eq_66) (theorem; a main declaration), declared in [LeanPool/RadoNumbersLastException/UpperHalf.lean, line 968](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RadoNumbersLastException/UpperHalf.lean#L968): “Settles the Kim–Song–Hwang (2023) conjecture ν(5) = 66: R(c, 5) = LB(c, 5) for all c ≥ 66, and fails for c = 65.”
- [`RadoNu.boundary_value`](https://leanpool.github.io/lean-pool/LeanPool/RadoNumbersLastException/BoundaryValue.html#RadoNu.boundary_value) (theorem), declared in [LeanPool/RadoNumbersLastException/BoundaryValue.lean, line 64](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RadoNumbersLastException/BoundaryValue.lean#L64): “For every k ≥ 3, the 2-colour Rado number at the last exception c\*(k) equals LB(c\*(k), k) + 1.”
- [`RadoNu.rado_last_exception_rado`](https://leanpool.github.io/lean-pool/LeanPool/RadoNumbersLastException/UpperHalf.html#RadoNu.rado_last_exception_rado) (theorem), declared in [LeanPool/RadoNumbersLastException/UpperHalf.lean, line 930](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RadoNumbersLastException/UpperHalf.lean#L930): “Restates the both-halves characterization using IsRado and Forced, including that any Rado number R satisfying IsRado (c\*(k)) k R must strictly exceed LB(c\*(k), k).”
- [`RadoNu.nu_small_values`](https://leanpool.github.io/lean-pool/LeanPool/RadoNumbersLastException/UpperHalf.html#RadoNu.nu_small_values) (theorem), declared in [LeanPool/RadoNumbersLastException/UpperHalf.lean, line 957](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RadoNumbersLastException/UpperHalf.lean#L957): “Verifies by kernel decide that the least valid cutoffs ν(k) for k = 3..10 equal 13, 30, 66, 104, 183, 250, 388, and 492.”

## Project

- Authors: Tyler B. Hughes.
- Source: *Two-color Rado number of x + y + c = kz for large c* by Byeong Moon Kim, Byung Chul Song, Woonjae Hwang, [doi:10.1016/j.disc.2023.113597](https://doi.org/10.1016/j.disc.2023.113597), [https://mathdiscoveries.org/results/rado-numbers-last-exception/](https://mathdiscoveries.org/results/rado-numbers-last-exception/).
- Project repository: [mathdiscoveries/rado-numbers-last-exception](https://github.com/mathdiscoveries/rado-numbers-last-exception), at commit [8c0c3e40](https://github.com/mathdiscoveries/rado-numbers-last-exception/tree/8c0c3e402d081b1315530ff3e0e509c5589a9de3).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05D10, 11B75.
- In Lean Pool: [LeanPool/RadoNumbersLastException](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RadoNumbersLastException), from the card [LeanPool/projects/rado-numbers-last-exception.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/rado-numbers-last-exception.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/rado-numbers-last-exception.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/rado-numbers-last-exception.yaml)
- [Lean Pool at 51313807: LeanPool/RadoNumbersLastException](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/RadoNumbersLastException)
