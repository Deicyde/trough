---
declaration: theorem
origin: cited
lean: Erdos475.erdos_475.variants.card_le_three, Erdos475.erdos_475, Erdos475.erdos_475.variants.primes_below_eight
statement: formalized
---

# Erdős Problem 475

> *Reference:* [erdosproblems.com/475](https://www.erdosproblems.com/475)

*Quoted from [FormalConjectures/ErdosProblems/475.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/475.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/475](https://www.erdosproblems.com/475).

The file states 3 research or textbook statements: 1 open and 2 textbook results. It also has 2 test statements and 15 API statements, counted here but not shown.

## `Erdos475.erdos_475.variants.card_le_three`

Textbook result, proved here.

> Every set of at most three nonzero elements of an abelian group has a valid ordering.

```lean
theorem erdos_475.variants.card_le_three (A : Finset G) (hzero : (0 : G) ∉ A)
    (hcard : A.card ≤ 3) : HasValidOrdering A
```

Category `textbook`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/475.lean, line 99](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/475.lean#L99).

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

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/475.lean, line 192](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/475.lean#L192).

## `Erdos475.erdos_475.variants.primes_below_eight`

Textbook result, proved here.

> Every set of nonzero residues modulo a prime $p < 8$ has a valid ordering.

```lean
theorem erdos_475.variants.primes_below_eight : ∀ p : ℕ, p < 8 → Nat.Prime p → ModulusStatement p
```

Category `textbook`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/475.lean, line 322](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/475.lean#L322).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/475.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/475.lean)
- [erdosproblems.com/475](https://www.erdosproblems.com/475)
