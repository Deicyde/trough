---
declaration: theorem
origin: cited
lean: LogRankConjecture.log_lower_bound, LogRankConjecture.lovett_root_rank_bound, LogRankConjecture.sudakov_tomon_root_rank_bound, LogRankConjecture.log_rank_conjecture
statement: formalized
---

# The log-rank conjecture

> For a finite two-party Boolean function $f : X \times Y \to \mathrm{Bool}$, let $D(f)$ denote its
> deterministic communication complexity and let $M_f$ denote its $\{0, 1\}$-valued matrix over
> $\mathbb{R}$. Monochromatic rectangle decomposition yields
> $D(f) \ge \log_2 \operatorname{rank}_{\mathbb{R}}(M_f)$ whenever $f$ is not identically false.
>
> Lovász and Saks [LS88] conjectured that $D(f)$ is bounded above by a polynomial in
> $\log_2 \operatorname{rank}_{\mathbb{R}}(M_f)$. Lovett [Lo16] established
> $D(f) = O(\sqrt{\operatorname{rank}(M_f)} \log_2 \operatorname{rank}(M_f))$, and Sudakov and Tomon
> [ST23] removed the logarithmic factor to obtain $D(f) = O(\sqrt{\operatorname{rank}(M_f)})$.
>
> *References:*
> - [Wikipedia: Log-rank conjecture](https://en.wikipedia.org/wiki/Log-rank_conjecture)
> - [LS88] L. Lovász, M. Saks, *Lattices, Möbius functions and communication complexity*, in
>   *Proceedings of the 29th Annual Symposium on Foundations of Computer Science (FOCS 1988)*, IEEE,
>   1988, pp. 81–90.
> - [Lo16] S. Lovett, *Communication is bounded by root of rank*, J. ACM **63** (2016), no. 1,
>   Article 1, 1–9, https://doi.org/10.1145/2724704.
> - [ST23] B. Sudakov, I. Tomon, *Matrix discrepancy and the log-rank conjecture*,
>   [arXiv:2311.18524](https://arxiv.org/abs/2311.18524) (2023).

*Quoted from [FormalConjectures/Wikipedia/LogRankConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LogRankConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 1 open, 2 solved and 1 textbook result. It also has 2 test statements and 1 API statement, counted here but not shown.

## `LogRankConjecture.log_lower_bound`

Textbook result, stated without proof. A Lean proof is at [https://github.com/raidwaleed/formal-conjectures-proofs/blob/dcd634a738b4fd8aeeb9d6a1f03a7beb103a2fa6/FormalConjecturesProofs/Wikipedia/LogRankConjecture.lean#L129](https://github.com/raidwaleed/formal-conjectures-proofs/blob/dcd634a738b4fd8aeeb9d6a1f03a7beb103a2fa6/FormalConjecturesProofs/Wikipedia/LogRankConjecture.lean#L129).

> **Log-rank lower bound**: for every finite two-party Boolean function $f$ that takes the value
> `true` at least once, $\log_2 \operatorname{rank}_{\mathbb{R}}(M_f) \le D(f)$.

```lean
theorem log_lower_bound {X Y : Type*} [Fintype X] [Fintype Y]
    (f : X → Y → Bool) (hf : ∃ x y, f x y = true) :
    Real.logb 2 (commMatrix f).rank ≤ (detCommComplexity f : ℝ)
```

Category `textbook`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Wikipedia/LogRankConjecture.lean, line 136](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LogRankConjecture.lean#L136).

## `LogRankConjecture.lovett_root_rank_bound`

Solved: stated here without proof.

> **Lovett's root-rank bound** [Lo16]: there exists an absolute constant $C > 0$ such that every
> finite two-party Boolean function $f$ satisfies
>
> $$D(f) \le C \sqrt{\operatorname{rank}_{\mathbb{R}}(M_f)}
>   \log_2 \operatorname{rank}_{\mathbb{R}}(M_f) + C.$$
>
> The additive $+ C$ term absorbs the degenerate cases $\operatorname{rank}_{\mathbb{R}}(M_f) \le 1$,
> where $\log_2 \operatorname{rank}_{\mathbb{R}}(M_f) = 0$ and $D(f) \le 2$.

```lean
theorem lovett_root_rank_bound :
    ∃ C > (0 : ℝ), ∀ (X Y : Type) [Fintype X] [Fintype Y] (f : X → Y → Bool),
      (detCommComplexity f : ℝ) ≤
        C * Real.sqrt (commMatrix f).rank * Real.logb 2 (commMatrix f).rank + C
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Wikipedia/LogRankConjecture.lean, line 150](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LogRankConjecture.lean#L150).

## `LogRankConjecture.sudakov_tomon_root_rank_bound`

Solved: stated here without proof.

> **Sudakov–Tomon bound** [ST23]: there exists an absolute constant $C > 0$ such that every finite
> two-party Boolean function $f$ satisfies
> $D(f) \le C \sqrt{\operatorname{rank}_{\mathbb{R}}(M_f)} + C$.

```lean
theorem sudakov_tomon_root_rank_bound :
    ∃ C > (0 : ℝ), ∀ (X Y : Type) [Fintype X] [Fintype Y] (f : X → Y → Bool),
      (detCommComplexity f : ℝ) ≤ C * Real.sqrt (commMatrix f).rank + C
```

Category `research solved`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Wikipedia/LogRankConjecture.lean, line 162](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LogRankConjecture.lean#L162).

## `LogRankConjecture.log_rank_conjecture`

Open: stated without proof.

> **The log-rank conjecture** [LS88]: there exist universal constants $C > 0$ and $c > 0$ such that
> every finite two-party Boolean function $f$ satisfies
> $D(f) \le C (\log_2 \operatorname{rank}_{\mathbb{R}}(M_f))^c + C$.
> The additive $+ C$ term handles $\operatorname{rank}_{\mathbb{R}}(M_f) \le 1$, where
> $\log_2 \operatorname{rank}_{\mathbb{R}}(M_f) = 0$ and $D(f) \le 2$.

```lean
theorem log_rank_conjecture :
    ∃ C > (0 : ℝ), ∃ c > (0 : ℝ), ∀ (X Y : Type) [Fintype X] [Fintype Y] (f : X → Y → Bool),
      (detCommComplexity f : ℝ) ≤ C * (Real.logb 2 (commMatrix f).rank) ^ c + C
```

Category `research open`; AMS [15 Linear and multilinear algebra; matrix theory](../../by-subject/part-01/15-linear-and-multilinear-algebra-matrix-theory/README.md), [68 Computer science](../../by-subject/part-03/68-computer-science/README.md), [94 Information and communication, circuits](../../by-subject/part-03/94-information-and-communication-circuits/README.md). Declared in [FormalConjectures/Wikipedia/LogRankConjecture.lean, line 175](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LogRankConjecture.lean#L175).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/LogRankConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LogRankConjecture.lean)
- [Wikipedia: Log-rank conjecture](https://en.wikipedia.org/wiki/Log-rank_conjecture)
