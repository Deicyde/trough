---
declaration: theorem
origin: cited
lean: Erdos376.erdos_376, Erdos376.erdos_376.variants.prime
statement: formalized
---

# Erdős Problem 376

> *Reference:* [erdosproblems.com/376](https://www.erdosproblems.com/376)

*Quoted from [FormalConjectures/ErdosProblems/376.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/376.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/376](https://www.erdosproblems.com/376).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos376.erdos_376`

Open: stated without proof.

> Are there infinitely many $n$ such that ${2n\choose n}$ is coprime to $105$?

```lean
theorem erdos_376 : { (n : ℕ) | n.centralBinom.Coprime 105 }.Infinite
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/376.lean, line 34](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/376.lean#L34).

## `Erdos376.erdos_376.variants.prime`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000013](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000013).

> Erdős, Graham, Ruzsa, and Straus [EGRS75] have shown that, for any two odd primes $p$ and $q$,
> there are infinite many $n$ such that ${2n\choose n}$ is coprime to $pq$.

```lean
theorem erdos_376.variants.prime {p q : ℕ} (h₁ : p.Prime)
    (h₂ : Odd p) (h₃ : q.Prime) (h₄ : Odd q) :
    { (n : ℕ) | n.centralBinom.Coprime (p * q) }.Infinite
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/376.lean, line 43](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/376.lean#L43).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/376.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/376.lean)
- [erdosproblems.com/376](https://www.erdosproblems.com/376)
