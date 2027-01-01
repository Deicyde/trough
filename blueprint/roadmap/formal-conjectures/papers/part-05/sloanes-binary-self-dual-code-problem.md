---
declaration: theorem
origin: cited
lean: SelfDualCode72.self_dual_code_72
statement: formalized
---

# Sloane's binary self-dual code problem

> Sloane asks whether a binary self-dual linear code of length $72$ and dimension $36$
> can have minimum Hamming distance $16$. Duality uses the standard binary dot product.
>
> Sloane also requires every codeword to have weight divisible by four. This follows
> from Rains's Theorem 5 with $m = 3$, since every binary self-dual code with parameters
> $[24m,12m,4m+4]$ is doubly even.
>
> *References:*
> * N. J. A. Sloane, *Is there a $(72,36)$ $d = 16$ self-dual code?*,
>   [IEEE Trans. Inf. Theory 19 (1973), p. 251](https://doi.org/10.1109/TIT.1973.1054975).
> * E. M. Rains, [Shadow bounds for self-dual codes](https://doi.org/10.1109/18.651000),
>   Theorem 5, p. 136.
> * J.-H. Baek and J.-L. Kim, *The automorphism group of a self-dual $[72,36,16]$ code
>   has order at most 2*, [Sections 1 and 2](https://arxiv.org/abs/2612.10610).

*Quoted from [FormalConjectures/Paper/SelfDualCode72.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/SelfDualCode72.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements and 1 API statement, counted here but not shown.

## `SelfDualCode72.self_dual_code_72`

Open: stated without proof.

> Does a binary self-dual $[72,36,16]$ code exist?

```lean
theorem self_dual_code_72 :
    ∃ C : Submodule (ZMod 2) (Fin 72 → ZMod 2),
      Module.finrank (ZMod 2) C = 36 ∧
      C = C.orthogonalBilin (dotProductBilin (ZMod 2) (ZMod 2)) ∧
      HasMinimumDistance C 16
```

Category `research open`; AMS [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Paper/SelfDualCode72.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/SelfDualCode72.lean#L73).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/SelfDualCode72.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/SelfDualCode72.lean)
- [IEEE Trans. Inf. Theory 19 (1973), p. 251](https://doi.org/10.1109/TIT.1973.1054975)
