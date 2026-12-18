---
declaration: theorem
origin: cited
lean: Arxiv.«2610.19597».erdos_odlyzko_sarkozy
statement: formalized
---

# The Erdős–Odlyzko–Sárközy conjecture on products of two primes

> Erdős, Odlyzko and Sárközy conjectured that for all large $q$, every reduced residue class modulo
> $q$ contains a product of two primes that do not exceed $q$.
>
> Matomäki and Teräväinen showed that for each $\varepsilon > 0$ and all sufficiently large $q$, at
> least $(2/3 - \varepsilon) \varphi(q)$ reduced residue classes contain a product of two primes at
> most $q$, so the proportion of such classes is at least $2/3 - \varepsilon$. They also showed that
> products of three primes $\le q$ reach every reduced class for all large cube-free $q$. Klurman,
> Mangerel and Teräväinen showed that three primes suffice when $q$ is sufficiently smooth. The paper
> below studies moduli that are powers of a fixed prime and shows that the third prime can be taken
> subpolynomially small. The binary conjecture itself remains open.
>
> *Reference:* [arxiv/2610.19597](https://arxiv.org/abs/2610.19597)
> **On the Erdős–Odlyzko–Sárközy conjecture for prime-power moduli**
> by *William Banks and Igor E. Shparlinski*

*Quoted from [FormalConjectures/Arxiv/2610.19597/ErdosOdlyzkoSarkozy.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.19597/ErdosOdlyzkoSarkozy.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2610.19597».erdos_odlyzko_sarkozy`

Open: stated without proof.

> **Erdős–Odlyzko–Sárközy conjecture.** For all sufficiently large $q$, every reduced residue class
> modulo $q$ contains a product of two primes $\ell_1, \ell_2 \le q$.

```lean
theorem erdos_odlyzko_sarkozy :
    ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q → ∀ a : (ZMod q)ˣ,
      ∃ ℓ₁ ℓ₂ : ℕ, ℓ₁.Prime ∧ ℓ₂.Prime ∧ ℓ₁ ≤ q ∧ ℓ₂ ≤ q ∧ ((ℓ₁ * ℓ₂ : ℕ) : ZMod q) = a
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2610.19597/ErdosOdlyzkoSarkozy.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.19597/ErdosOdlyzkoSarkozy.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2610.19597/ErdosOdlyzkoSarkozy.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2610.19597/ErdosOdlyzkoSarkozy.lean)
- [arxiv/2610.19597](https://arxiv.org/abs/2610.19597)
