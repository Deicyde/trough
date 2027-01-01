---
declaration: theorem
origin: cited
lean: FermatCatalanConjecture.fermat_catalan, FermatCatalanConjecture.fermat_catalan.variants.of_abc, FermatCatalanConjecture.fermat_catalan.variants.darmon_granville
statement: formalized
---

# Fermat-Catalan conjecture

> *Reference:* [Wikipedia](https://en.wikipedia.org/wiki/Fermat-Catalan_conjecture)

*Quoted from [FormalConjectures/Wikipedia/FermatCatalanConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/FermatCatalanConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 solved.

## `FermatCatalanConjecture.fermat_catalan`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000149](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000149).

> The **Fermat–Catalan conjecture** states that the equation
> $a^m + b^n = c^k$ has only finitely many solutions $(a,b,c,m,n,k)$ with distinct triplets of values
> $(a^m, b^n, c^k)$ where $a, b, c$ are positive coprime integers and $m, n, k$ are positive integers satisfying
> $\frac 1 m + \frac 1 n + \frac 1 k < 1$.
>
> The conjecture holds: Høystad gave a Lean proof, registered as
> [PALOMAR-2026-12-19-000149](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000149).

```lean
theorem fermat_catalan : fermatCatalanConjecture
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/FermatCatalanConjecture.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/FermatCatalanConjecture.lean#L64).

## `FermatCatalanConjecture.fermat_catalan.variants.of_abc`

Proved here.

> Assuming the $abc$ conjecture, only finitely many distinct triples $(a^m,b^n,c^k)$ satisfy
> the Fermat–Catalan conditions. See Waldschmidt, §3.3, Conjecture 11
> [PDF](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/abcLahoreProceedings.pdf).

```lean
theorem fermat_catalan.variants.of_abc (habc : type_of% ABC.abc) : fermatCatalanConjecture
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/FermatCatalanConjecture.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/FermatCatalanConjecture.lean#L73).

## `FermatCatalanConjecture.fermat_catalan.variants.darmon_granville`

Solved: stated here without proof.

> By the **Darmon-Granville** theorem,
> for any fixed choice of positive integers m, n and k satisfying $\frac 1 m + \frac 1 n + \frac 1 k < 1$,
> only finitely many coprime triples $(a, b, c)$ solving $a^m + b^n = c^k$ exist.

```lean
theorem fermat_catalan.variants.darmon_granville
    (m n k : ℕ) (hm : 0 < m) (hn : 0 < n) (hk : 0 < k)
    (H : (1 / m : ℝ) + 1 / n + 1 / k < 1) :
    {(a, b, c) : ℕ × ℕ × ℕ | 0 < a ∧ 0 < b ∧ 0 < c ∧ a^m + b^n = c^k ∧
      Nat.Coprime a b ∧ Nat.Coprime b c ∧ Nat.Coprime a c}.Finite
```

Category `research solved`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/FermatCatalanConjecture.lean, line 126](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/FermatCatalanConjecture.lean#L126).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/FermatCatalanConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/FermatCatalanConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Fermat-Catalan_conjecture)
