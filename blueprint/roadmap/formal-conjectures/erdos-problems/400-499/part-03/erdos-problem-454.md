---
declaration: theorem
origin: cited
lean: Erdos454.erdos_454, Erdos454.erdos_454.variants.two_le_limsup
statement: formalized
---

# Erdős Problem 454

> *References:*
>  - [erdosproblems.com/454](https://www.erdosproblems.com/454)
>  - [Po79] Pomerance, Carl, The prime number graph. Math. Comp. (1979), 399-408.

*Quoted from [FormalConjectures/ErdosProblems/454.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/454.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/454](https://www.erdosproblems.com/454).

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Erdos454.erdos_454`

Open: stated without proof.

> Is it true that `limsup (fun n => (f n - 2 * n.nth Prime : ℕ∞)) atTop = ⊤`?

```lean
theorem erdos_454 : limsup (fun n => (f n - 2 * n.nth Prime : ℕ∞)) atTop = ⊤
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/454.lean, line 40](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/454.lean#L40).

## `Erdos454.erdos_454.variants.two_le_limsup`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000087](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000087).

> `limsup (fun n => (f n - 2 * n.nth Prime : ℕ∞)) atTop ≥ 2`, and this is proved in [Po79].

```lean
theorem erdos_454.variants.two_le_limsup : 2 ≤ limsup (fun n => (f n - 2 * n.nth Prime : ℕ∞)) atTop
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/454.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/454.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/454.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/ErdosProblems/454.lean)
- [erdosproblems.com/454](https://www.erdosproblems.com/454)
