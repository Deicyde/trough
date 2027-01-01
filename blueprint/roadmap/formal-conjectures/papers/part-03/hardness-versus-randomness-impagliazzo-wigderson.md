---
declaration: theorem
origin: cited
lean: HardnessVsRandomness.exists_polyTime_prg, HardnessVsRandomness.impagliazzo_wigderson_exp_circuit_lower_bound
statement: formalized
---

# Hardness versus Randomness (Impagliazzo–Wigderson)

> The **Hardness versus Randomness** paradigm, initiated by Nisan and Wigderson [NiWi94] and brought
> to its optimal worst-case form by Impagliazzo and Wigderson [ImWi97], establishes that strong
> circuit lower bounds for exponential-time computable languages yield deterministic polynomial-time
> pseudorandom generators (PRGs) capable of fully derandomizing $\mathrm{BPP}$.
>
> Specifically, two landmark classical theorems connect the open conjectures formalized below:
> 1. **PRG derandomization of $\mathrm{BPP}$** ([NiWi94, §2]): if every polynomial-time verifier
>    $V(x, r)$ using $p(|x|)$ random bits is $< 1/6$-fooled by a polynomial-time generator
>    $G(1^{|x|}, i)$ over $q(|x|)$ seeds (`HasPolyTimePRG` below), then taking the strict majority
>    vote over all $q(|x|)$ seeds deterministically decides any language in $\mathrm{BPP}$ (see the
>    proved arithmetic lemma `majority_eq_of_bpp_and_fooling`), yielding $\mathrm{P} = \mathrm{BPP}$.
> 2. **Hardness-to-randomness** ([ImWi97, Theorem 2]; using the Nisan–Wigderson generator
>    construction [NiWi94, §2] combined with worst-case-to-average-case hardness amplification via
>    derandomized XOR/error-correcting codes): if there exists a language
>    $L \in \mathrm{E} = \mathrm{DTIME}(2^{O(n)})$ requiring Boolean circuits of size $2^{\Omega(n)}$
>    on all sufficiently large input lengths (`ExpHardFunctionExists`), then there exist logarithmic-seed
>    polynomial-time circuit PRGs fooling polynomial-size circuits—which specialize directly to
>    `HasPolyTimePRG`—and consequently $\mathrm{P} = \mathrm{BPP}$ ([ImWi97, Theorem 2]).
>
> Both the existence of polynomial-time PRGs fooling $\mathrm{BPP}$ verifiers (`exists_polyTime_prg`)
> and the exponential circuit lower bound for $\mathrm{E}$
> (`impagliazzo_wigderson_exp_circuit_lower_bound`) remain major open conjectures.
>
> *References:*
> - [Wikipedia, BPP (complexity)](https://en.wikipedia.org/wiki/BPP_(complexity))
> - [ImWi97] Impagliazzo, R. and Wigderson, A. (1997). "P = BPP if E requires exponential circuits:
>   Derandomizing the XOR lemma." *Proceedings of the 29th Annual ACM Symposium on Theory of
>   Computing (STOC)*, pp. 220--229.
> - [NiWi94] Nisan, N. and Wigderson, A. (1994). "Hardness vs randomness." *Journal of Computer and
>   System Sciences*, 49(2):149--167.
> - [BaFoNiWi93] Babai, L., Fortnow, L., Nisan, N., and Wigderson, A. (1993). "BPP has
>   subexponential time simulations unless EXPTIME has publishable proofs." *Computational
>   Complexity*, 3(4):307--318.
> - [ArBa09] Arora, S. and Barak, B. (2009). *Computational Complexity: A Modern Approach*.
>   Cambridge University Press, Chapters 19 and 20.

*Quoted from [FormalConjectures/Paper/HardnessVsRandomness.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/HardnessVsRandomness.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 2 test statements and 3 API statements, counted here but not shown.

## `HardnessVsRandomness.exists_polyTime_prg`

Open: stated without proof.

> **Polynomial-Time Pseudorandom Generator Conjecture for $\mathrm{BPP}$** (verifier-specific
> formulation specializing Nisan–Wigderson circuit PRGs [NiWi94, §2]).
>
> Every polynomial-time randomized verifier with polynomial randomness admits a polynomial-time
> pseudorandom generator over polynomially many seeds that fools it with error strictly less than
> $1/6$. Any logarithmic-seed circuit PRG in the sense of [NiWi94, §2] implies this statement by
> hardwiring `x` into a polynomial-size circuit for `V (x, ·)` and choosing a polynomial size bound
> `s(|x|) ≥ 7`.

```lean
theorem exists_polyTime_prg : HasPolyTimePRG
```

Category `research open`; AMS [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Paper/HardnessVsRandomness.lean, line 181](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/HardnessVsRandomness.lean#L181).

## `HardnessVsRandomness.impagliazzo_wigderson_exp_circuit_lower_bound`

Open: stated without proof.

> **Impagliazzo–Wigderson Exponential Circuit Lower Bound Conjecture** ([ImWi97, Theorem 2]).
>
> There exists a language in $\mathrm{E} = \mathrm{DTIME}(2^{O(n)})$ requiring $B_2$ Boolean circuits
> of size $2^{\Omega(n)}$ on all sufficiently large input lengths.

```lean
theorem impagliazzo_wigderson_exp_circuit_lower_bound : ExpHardFunctionExists
```

Category `research open`; AMS [68 Computer science](../../by-subject/part-03/68-computer-science/README.md). Declared in [FormalConjectures/Paper/HardnessVsRandomness.lean, line 191](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/HardnessVsRandomness.lean#L191).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/HardnessVsRandomness.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/HardnessVsRandomness.lean)
- [Wikipedia, BPP (complexity)](https://en.wikipedia.org/wiki/BPP_%28complexity%29)
