---
declaration: theorem
origin: cited
lean: Erdos367.erdos_367.parts.i, Erdos367.erdos_367.variants.parts_i_of_abc, Erdos367.erdos_367.parts.ii, Erdos367.erdos_367.variants.k_le_two, Erdos367.erdos_367.variants.k_ge_three_lower, Erdos367.erdos_367.variants.higher_full_parts, Erdos367.erdos_367.variants.five_full_lower, Erdos367.erdos_367.variants.three_full_lower, Erdos367.erdos_367.variants.odd_full_lower, Erdos367.erdos_367.variants.higher_full_parts_even, Erdos367.erdos_367.variants.higher_full_parts_abc_two
statement: formalized
---

# Erdős Problem 367

> *References:*
> - [erdosproblems.com/367](https://www.erdosproblems.com/367)
> - [ErGr80] P. Erdős and R. L. Graham, *Old and New Problems and Results in Combinatorial Number Theory*, L'Enseignement Mathématique (1980).

*Quoted from [FormalConjectures/ErdosProblems/367.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/367.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/367](https://www.erdosproblems.com/367).

The file states 11 research or textbook statements: 11 solved.

## `Erdos367.erdos_367.parts.i`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000058](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000058).

> Let $B_2(n)$ be the $2$-full part of $n$ (that is, $B_2(n)=n/n'$ where $n'$ is the product of all
> primes that divide $n$ exactly once). Is it true that, for every fixed $k \geq 1$,
> $\prod_{n \leq m < n+k} B_2(m) \ll n^{2+o(1)}$?
>
> The answer is yes: Høystad gave a Lean proof, registered as
> [PALOMAR-2026-12-19-000058](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000058).

```lean
theorem erdos_367.parts.i : ∀ k : ℕ, 1 ≤ k →
    ∃ e : ℕ → ℝ,
      e =o[atTop] (1 : ℕ → ℝ) ∧
      ∀ᶠ n in atTop,
        ((∏ m ∈ .Ico n (n + k), B 2 m : ℕ) : ℝ) ≤ (n : ℝ) ^ (2 + e n)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/367.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/367.lean#L51).

## `Erdos367.erdos_367.variants.parts_i_of_abc`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000078&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000078&version=1).

> The abc conjecture implies part (i): for every fixed $k \geq 1$,
> $\prod_{n \leq m < n+k} B_2(m) \ll n^{2+o(1)}$. Conditional on `ABC.abc`, by bounding the product by
> $n^{2+\varepsilon}$ for every $\varepsilon > 0$ with the argument of de Weger and van de Woestijne
> (1999, Prop. 3.3) and turning that bound into the $o(1)$ exponent.

```lean
theorem erdos_367.variants.parts_i_of_abc (habc : type_of% ABC.abc) :
    ∀ k : ℕ, 1 ≤ k →
    ∃ e : ℕ → ℝ,
      e =o[atTop] (1 : ℕ → ℝ) ∧
      ∀ᶠ n in atTop,
        ((∏ m ∈ .Ico n (n + k), B 2 m : ℕ) : ℝ) ≤ (n : ℝ) ^ (2 + e n)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/367.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/367.lean#L66).

## `Erdos367.erdos_367.parts.ii`

Solved: stated here without proof.

> Or perhaps even $\prod_{n \leq m < n+k} B_2(m) \ll_k n^2$?
>
> van Doorn notes in the comments that this fails for all $k \geq 3$.

```lean
theorem erdos_367.parts.ii : ¬ ∀ k : ℕ, 1 ≤ k →
    (fun n ↦ ((∏ m ∈ .Ico n (n + k), B 2 m : ℕ) : ℝ)) =O[atTop]
      fun n ↦ (n : ℝ) ^ (2 : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/367.lean, line 80](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/367.lean#L80).

## `Erdos367.erdos_367.variants.k_le_two`

Proved here.

> van Doorn notes in the comments that for $k \leq 2$ we trivially have
> $\prod_{n \leq m < n+k} B_2(m) \ll n^2$.

```lean
theorem erdos_367.variants.k_le_two : ∀ k : ℕ, k ≤ 2 →
    (fun n ↦ ((∏ m ∈ .Ico n (n + k), B 2 m : ℕ) : ℝ)) =O[atTop]
      fun n ↦ (n : ℝ) ^ (2 : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/367.lean, line 116](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/367.lean#L116).

## `Erdos367.erdos_367.variants.k_ge_three_lower`

Solved: stated here without proof.

> But this fails for all $k \geq 3$, and in fact
> $\prod_{n \leq m < n+3} B_2(m) \gg n^2 \log n$ infinitely often.

```lean
theorem erdos_367.variants.k_ge_three_lower :
    ∃ c > (0 : ℝ), ∃ᶠ (n : ℕ) in atTop,
      c * ((n : ℝ) ^ 2 * Real.log (n : ℝ)) ≤
        ((∏ m ∈ .Ico n (n + 3), B 2 m : ℕ) : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/367.lean, line 133](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/367.lean#L133).

## `Erdos367.erdos_367.variants.higher_full_parts`

Solved: stated here; a Lean proof is at [https://github.com/kusasyu36/erdos367-higher-full-parts/blob/9c995fbb1ec62bd675ac9bc162f9e2337d6db4f9/Erdos367HigherFullParts.lean#L57](https://github.com/kusasyu36/erdos367-higher-full-parts/blob/9c995fbb1ec62bd675ac9bc162f9e2337d6db4f9/Erdos367HigherFullParts.lean#L57).

> It would also be interesting to find upper and lower bounds for the analogous product with $B_r$
> for $r \geq 3$, where $B_r(n)$ is the $r$-full part of $n$ (that is, the product of prime powers
> $p^a \mid n$ such that $p^{a+1} \nmid n$ and $a \geq r$). Is it true that, for every fixed
> $r \geq 3$ and $k \geq 2$, there is some $\epsilon = \epsilon(r, k) > 0$ with
> $\limsup \frac{\prod_{n \leq m < n+k} B_r(m)}{n^{1+\epsilon}} = \infty$?
>
> The webpage writes "for every fixed $r,k \geq 2$ and $\epsilon > 0$", but van Doorn observes in
> the [comments](https://www.erdosproblems.com/forum/thread/367#post-1766) that the intended
> reading lets $\epsilon$ depend on $r$ and $k$. Since $B_r(m) \mid m$, the product is at most
> $\prod_{n \leq m < n+k} m$, so the reading with $\epsilon$ universally quantified is false.
>
> The answer is yes: $\epsilon = 1/(2r)$ works. For $j \geq r$ let $x = 2^j + 1$ and $n = x^r - 1$;
> then $B_r(n+1) = x^r$ and $2^j \mid n$ gives $B_r(n) \geq 2^j$, so the product over $[n, n+k)$ is at
> least $2^j x^r \geq (\sqrt{x}/2)\, n^{1 + 1/(2r)}$, which is unbounded. A stronger exponent
> (any $\epsilon < (r+1)/r^2$) is claimed in the [forum](https://www.erdosproblems.com/forum/thread/367)
> but is not formalised.

```lean
theorem erdos_367.variants.higher_full_parts :
    ∀ r k : ℕ, 3 ≤ r → 2 ≤ k → ∃ ε : ℝ, 0 < ε ∧
      atTop.limsup (fun n ↦
        ((∏ m ∈ .Ico n (n + k), B r m : ℕ) / (n : ℝ) ^ (1 + ε) |>.toEReal)) = ⊤
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/367.lean, line 160](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/367.lean#L160).

## `Erdos367.erdos_367.variants.five_full_lower`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000004&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000004&version=1).

> For $r = 5$: for every $k \geq 2$ and $\epsilon > 0$ there are infinitely many $n$ with
> $\prod_{n \leq m < n+k} B_5(m) \geq n^{5/4 - \epsilon}$.
>
> On the solutions of the Pell equation $x^2 - 77y^2 = 1$ (fundamental solution $(351, 40)$) the
> identity
>
> $$(x^2+6xy-35y^2)^5 (x^2-30xy+253y^2) - (x^2-77y^2)^6 = 1728\, y^5 E_7(x,y),$$
>
> with $E_7$ an explicit binary form of degree $7$, gives $n = 1728\, y^5 E_7(x,y)$ and
> $n + 1 = (x^2+6xy-35y^2)^5 (x^2-30xy+253y^2)$. Then $B_5(n) \geq y^5$,
> $B_5(n+1) \geq (x^2+6xy-35y^2)^5$ and $n \asymp y^{12}$, so the product is at least
> $n^{15/12 - o(1)}$. This improves the exponent $1 + 6/25$ claimed in the
> [forum](https://www.erdosproblems.com/forum/thread/367). Under the $abc$ conjecture the exponent
> $5/4 = r/(r-1)$ cannot be improved (compare de Weger and van de Woestijne, 1999, Prop. 3.3, stated
> there for the $k$-th-power-free part; the same radical argument applies to $B_r$).

```lean
theorem erdos_367.variants.five_full_lower :
    ∀ k : ℕ, 2 ≤ k → ∀ ε : ℝ, 0 < ε →
      ∃ᶠ n : ℕ in atTop,
        (n : ℝ) ^ ((5 : ℝ) / 4 - ε) ≤ ((∏ m ∈ .Ico n (n + k), B 5 m : ℕ) : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/367.lean, line 183](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/367.lean#L183).

## `Erdos367.erdos_367.variants.three_full_lower`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000004&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000004&version=1).

> For $r = 3$: for every $k \geq 2$ and $\epsilon > 0$ there are infinitely many $n$ with
> $\prod_{n \leq m < n+k} B_3(m) \geq n^{3/2 - \epsilon}$.
>
> The identity $x^3(9x-8y) - 64y(x-y)^3 = (3x^2-12xy+8y^2)^2$ on the solutions of
> $3x^2 - 12xy + 8y^2 = -1$ (the orbit of $(3, 1)$ under $(x, y) \mapsto (19x - 16y, 6x - 5y)$)
> gives $n = 64y(x-y)^3$ and $n + 1 = x^3(9x-8y)$, with $B_3(n) B_3(n+1) \geq (x-y)^3 x^3$ and
> $n \asymp y^4$. For example $512 = 2^9$ and $513 = 3^3 \cdot 19$. The identity is the classical
> $X_0(3)$ Hauptmodul identity, and evaluating such identities on a Pell conic is the Fermat-Pell
> method of Danilov and Elkies. Together with the upper bound $3/2$ under $abc$ noted in the forum,
> this gives exponent exactly $3/2$ for $r = 3$ under $abc$.

```lean
theorem erdos_367.variants.three_full_lower :
    ∀ k : ℕ, 2 ≤ k → ∀ ε : ℝ, 0 < ε →
      ∃ᶠ n : ℕ in atTop,
        (n : ℝ) ^ ((3 : ℝ) / 2 - ε) ≤ ((∏ m ∈ .Ico n (n + k), B 3 m : ℕ) : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/367.lean, line 203](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/367.lean#L203).

## `Erdos367.erdos_367.variants.odd_full_lower`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000004&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000004&version=1).

> For every odd $r \geq 5$, every $k \geq 2$ and every $\epsilon > 0$ there are infinitely many
> $n$ with
>
> $$\prod_{n \leq m < n+k} B_r(m) \geq n^{1 + \frac{r^2+1}{r(r^2-r+1)} - \epsilon}.$$
>
> This exponent is larger than the exponent $1 + (r+1)/r^2$ claimed in the
> [forum](https://www.erdosproblems.com/forum/thread/367), since $r(r^2+1) > r^3 + 1$.
>
> Let $P(t) = \kappa \int_0^t (u^r-1)^{r-1}\,du$ with $P(1) = 1$. Then $P(\zeta t) = \zeta P(t)$ for
> $\zeta^r = 1$, and $(t^r-1)^r$ divides $P(t)^r - 1 = (t^r-1)^r L(t^r)$. Taking $n + 1 = P(z)^r$ for
> suitable integers $z$ gives $B_r(n+1) = n+1$ and $B_r(n) \geq (z^r - 1)^r$, and a Hensel lift of a
> simple root of $L(z^r)$ modulo a prime $p$ adds a factor $p^{rj} \gg z$ to $B_r(n)$. The polynomial
> $P$ is Langevin's (Langevin 2001, Theorems 2 and 3), and the Hensel step is the Schur-Hensel device
> from the forum post of Hughes; the new ingredient is combining the two.

```lean
theorem erdos_367.variants.odd_full_lower :
    ∀ r k : ℕ, 5 ≤ r → Odd r → 2 ≤ k → ∀ ε : ℝ, 0 < ε →
      ∃ᶠ n : ℕ in atTop,
        (n : ℝ) ^ (1 + ((r : ℝ) ^ 2 + 1) / ((r : ℝ) * ((r : ℝ) ^ 2 - r + 1)) - ε) ≤
          ((∏ m ∈ .Ico n (n + k), B r m : ℕ) : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/367.lean, line 225](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/367.lean#L225).

## `Erdos367.erdos_367.variants.higher_full_parts_even`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000004&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-09-000004&version=1).

> For every even $r \geq 2$ and every $k \geq 2$, every $\epsilon < 1/(r-1)$ works in
> `erdos_367.variants.higher_full_parts`:
> $\limsup \frac{\prod_{n \leq m < n+k} B_r(m)}{n^{1+\epsilon}} = \infty$.
> This improves the exponent $(r+1)/r^2$ claimed in the forum for even $r$.
>
> Let $z_0 = x \geq 2$ and $z_{i+1} = 2 z_i^r - 1$, and put $n = z_L^r - 1$. Then $B_r(n+1) = z_L^r$.
> Since $z_{i+1}^2 - 1 = 4 z_i^r (z_i^r - 1)$ and $z^2 - 1 \mid z^r - 1$ for even $r$, induction on
> $L$ gives $(z_0 z_1 \cdots z_{L-1})^r \mid n$, so $B_r(n) \geq (z_0 \cdots z_{L-1})^r$.
> As $x \to \infty$ with $L$ fixed this gives the exponent $1 + r^{-1} + \cdots + r^{-L}$, and
> $L \to \infty$ gives $r/(r-1)$.

```lean
theorem erdos_367.variants.higher_full_parts_even :
    ∀ r k : ℕ, 2 ≤ r → Even r → 2 ≤ k → ∀ ε : ℝ, ε < 1 / ((r : ℝ) - 1) →
      atTop.limsup (fun n ↦
        ((∏ m ∈ .Ico n (n + k), B r m : ℕ) / (n : ℝ) ^ (1 + ε) |>.toEReal)) = ⊤
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/367.lean, line 246](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/367.lean#L246).

## `Erdos367.erdos_367.variants.higher_full_parts_abc_two`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000010&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000010&version=1).

> Conditional on the $abc$ conjecture (`ABC.abc`), the exponent $1/(r-1)$ is optimal for $k = 2$:
> for every $r \geq 2$ and every $\epsilon > 1/(r-1)$,
> $\frac{B_r(n) B_r(n+1)}{n^{1+\epsilon}} \to 0$.
> Together with `erdos_367.variants.higher_full_parts_even`, under $abc$ the threshold for $k = 2$
> and even $r$ is exactly $1/(r-1)$.
>
> Write $P = B_r(n) B_r(n+1)$ and $R = \operatorname{rad}(n(n+1))$. Every prime exponent of $B_r(m)$
> is at least $r$, which gives $R^r P^{r-1} \leq (n(n+1))^r$. The $abc$ conjecture applied to the
> triple $(n, 1, n + 1)$ gives $n + 1 \leq R^{1+\eta}$ for all large $n$, and hence
> $P \ll n^{(1+2\eta) r/(r-1)}$ for every $\eta > 0$. This bound is known in substance: de Weger and van de Woestijne (Acta Arith. 90 (1999), Prop. 3.3); see also Shorey and Tijdeman (2016, Thm 8.1(a)).

```lean
theorem erdos_367.variants.higher_full_parts_abc_two (habc : type_of% ABC.abc) :
    ∀ r : ℕ, 2 ≤ r → ∀ ε : ℝ, 1 / ((r : ℝ) - 1) < ε →
      Tendsto (fun n ↦ ((∏ m ∈ .Ico n (n + 2), B r m : ℕ) : ℝ) / (n : ℝ) ^ (1 + ε))
        atTop (nhds 0)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/367.lean, line 266](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/367.lean#L266).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/367.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/367.lean)
- [erdosproblems.com/367](https://www.erdosproblems.com/367)
