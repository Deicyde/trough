---
declaration: theorem
origin: cited
lean: Erdos475.erdos_475
statement: formalized
---

# Erdős Problem 475

> *References:*
> - [erdosproblems.com/475](https://www.erdosproblems.com/475)
> - [Er73] Erdős, P., *Problems and results on combinatorial number theory* (1973).
> - [ErGr80] Erdős, P. and Graham, R., *Old and new problems and results in combinatorial number
>   theory*. Monographies de L'Enseignement Mathematique (1980).

*Quoted from [FormalConjectures/ErdosProblems/475.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/475.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/475](https://www.erdosproblems.com/475).

The file states 1 research or textbook statement: 1 open.

## `Erdos475.erdos_475`

Open: stated without proof.

> Let $p$ be a prime. Given any finite set $A\subseteq \mathbb{F}_p\backslash \{0\}$, is there always
> a rearrangement $A=\{a_1,\ldots,a_t\}$ such that all partial sums $\sum_{1\leq k\leq m}a_k$ are
> distinct, for all $1\leq m\leq t$?
>
> This is a problem of Graham, who proved it when $t=p-1$. Such an ordering is often called a valid
> ordering. It is known for $t\leq 12$ and for $p-3\leq t\leq p-1$, and it is known for all
> sufficiently large primes.

```lean
theorem erdos_475 : ∀ (p : ℕ), p.Prime → ∀ A : Finset (ZMod p), 0 ∉ A →
      ∃ l : List (ZMod p), IsValidOrdering A l
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/475.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/475.lean#L57).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/475.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/475.lean)
- [erdosproblems.com/475](https://www.erdosproblems.com/475)
