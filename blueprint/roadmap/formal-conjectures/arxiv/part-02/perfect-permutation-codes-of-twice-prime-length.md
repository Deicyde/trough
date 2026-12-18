---
declaration: theorem
origin: cited
lean: Arxiv.«2303.02349».no_perfect_code_twice_prime
statement: formalized
---

# Perfect permutation codes of twice prime length

> The Kendall $\tau$ distance counts the fewest adjacent swaps needed to turn one permutation
> into another. A code is $1$-perfect when the closed balls of radius one about its codewords
> partition the symmetric group. Abdollahi et al. conjecture that no such code exists in
> $S_{2p}$ for prime $p\ge 3$.
>
> * A. Abdollahi, J. Bagherian, F. Jafari, M. Khatami, F. Parvaresh and R. Sobhani,
>   *New Upper Bounds on the Size of Permutation Codes Under Kendall $\tau$-Metric*,
>   [arXiv:2303.02349](https://arxiv.org/abs/2303.02349), Definition 2.8 and Conjecture 3.8.

*Quoted from [FormalConjectures/Arxiv/2303.02349/PerfectPermutationCodes.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2303.02349/PerfectPermutationCodes.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 4 test statements and 2 API statements, counted here but not shown.

## `Arxiv.«2303.02349».no_perfect_code_twice_prime`

Open: stated without proof.

> The code assertion of Conjecture 3.8. For each prime $p\ge 3$, there is no
> $1$-perfect permutation code of length $2p$ in the Kendall $\tau$ metric.

```lean
theorem no_perfect_code_twice_prime (p : ℕ) (hp : p.Prime) (hp3 : 3 ≤ p) :
    ¬ ∃ C : Finset (Equiv.Perm (Fin (2 * p))), IsOnePerfect C
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Arxiv/2303.02349/PerfectPermutationCodes.lean, line 91](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2303.02349/PerfectPermutationCodes.lean#L91).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2303.02349/PerfectPermutationCodes.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2303.02349/PerfectPermutationCodes.lean)
