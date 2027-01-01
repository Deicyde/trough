---
declaration: theorem
origin: cited
lean: Erdos263.erdos_263.parts.i, Erdos263.erdos_263.parts.ii, Erdos263.erdos_263.variants.folklore, Erdos263.erdos_263.variants.sub_doubly_exponential, Erdos263.erdos_263.variants.super_doubly_exponential, Erdos263.erdos_263.variants.super_doubly_exponential_eventual, Erdos263.erdos_263.variants.doubly_exponential_all_but_countable, Erdos263.erdos_263.variants.harmonic_floor_all_real, Erdos263.erdos_263.variants.log2_perturbation_all_real
statement: formalized
---

# Erdős Problem 263

> *Reference:* [erdosproblems.com/263](https://www.erdosproblems.com/263)

*Quoted from [FormalConjectures/ErdosProblems/263.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/263.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/263](https://www.erdosproblems.com/263).

The file states 9 research or textbook statements: 1 open and 8 solved.

## `Erdos263.erdos_263.parts.i`

Open: stated without proof.

> Is $a_n = 2^{2^n}$ an irrationality sequence in the above sense?

```lean
theorem erdos_263.parts.i : IsIrrationalitySequence (fun n : ℕ => 2 ^ 2 ^ n)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/263.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/263.lean#L67).

## `Erdos263.erdos_263.parts.ii`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015).

> Must every irrationality sequence $a_n$ in the above sense
> satisfy $a_n^{1/n} \to \infty$ as $n \to \infty$?
>
> The answer is no. [Liam Price's construction](https://www.erdosproblems.com/forum/thread/263#post-6338)
> gives a strictly increasing irrationality sequence with $\liminf a_n^{1/n} = 1$.

```lean
theorem erdos_263.parts.ii :
    ¬ (∀ a : ℕ → ℕ,
      IsIrrationalitySequence a →
        atTop.Tendsto (fun n : ℕ => (a n : ℝ) ^ (1 / (n : ℝ))) atTop)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/263.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/263.lean#L79).

## `Erdos263.erdos_263.variants.folklore`

Solved: stated here; a Lean proof is at [https://github.com/anatoliiohorodnyk/lean-fc-proofs/blob/5da9642575b26c2c816a49bcb56b33fed5456619/Proofs/T_Erdos263_erdos_263_variants_folklore.lean#L399](https://github.com/anatoliiohorodnyk/lean-fc-proofs/blob/5da9642575b26c2c816a49bcb56b33fed5456619/Proofs/T_Erdos263_erdos_263_variants_folklore.lean#L399).

> A folklore result states that any $a_n$ satisfying $\lim_{n \to \infty} a_n^{\frac{1}{2^n}} = \infty$
> has $\sum \frac{1}{a_n}$ converging to an irrational number.

```lean
theorem erdos_263.variants.folklore (a : ℕ -> ℕ)
    (ha : atTop.Tendsto (fun n : ℕ => (a n : ℝ) ^ (1 / (2 ^ n : ℝ))) atTop) :
    Irrational <| ∑' n, (1 : ℝ) / (a n : ℝ)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/263.lean, line 91](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/263.lean#L91).

## `Erdos263.erdos_263.variants.sub_doubly_exponential`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000001](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000001).

> Kovač and Tao [KoTa24] proved that any strictly increasing sequence $a_n$ such that
> $\sum \frac{1}{a_n}$ converges and $\lim \frac{a_{n+1}}{a_n^2} = 0$ is not
> an irrationality sequence in the above sense.
>
> [KoTa24] Kovač, V. and Tao T., On several irrationality problems for Ahmes series.
>          arXiv:2406.17593 (2024).

```lean
theorem erdos_263.variants.sub_doubly_exponential (a: ℕ -> ℕ)
    (ha' : StrictMono a)
    (ha'' : Summable (fun n : ℕ => 1 / (a n : ℝ)))
    (ha''' : atTop.Tendsto (fun n : ℕ => (a (n + 1) : ℝ) / a n ^ 2) (𝓝 0)) :
    ¬ IsIrrationalitySequence a
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/263.lean, line 106](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/263.lean#L106).

## `Erdos263.erdos_263.variants.super_doubly_exponential`

Solved: stated here; a Lean proof is at [https://github.com/arex1337/erdos-263-lean/blob/95de79a5cd49050df80e95be6cfc161580830799/Erdos263/Folklore.lean#L700](https://github.com/arex1337/erdos-263-lean/blob/95de79a5cd49050df80e95be6cfc161580830799/Erdos263/Folklore.lean#L700).

> On the other hand, if there exists some $\varepsilon > 0$ such that $a_n$ satisfies
> $\liminf \frac{a_{n+1}}{a_n^{2+\varepsilon}} > 0$, then $a_n$ is an irrationality sequence
> by the above folklore result `erdos_263.variants.folklore`.

```lean
theorem erdos_263.variants.super_doubly_exponential (a: ℕ -> ℕ)
    (ha : ∀ n : ℕ, a n > 0)
    (ha' : StrictMono a)
    (ha'' : ∃ ε : ℝ, ε > 0 ∧
      Filter.atTop.liminf (fun n : ℕ => (a (n + 1) : ℝ) / a n ^ (2 + ε)) > 0) :
    IsIrrationalitySequence a
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/263.lean, line 121](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/263.lean#L121).

## `Erdos263.erdos_263.variants.super_doubly_exponential_eventual`

Solved: stated here; a Lean proof is at [https://github.com/anatoliiohorodnyk/lean-fc-proofs/blob/5da9642575b26c2c816a49bcb56b33fed5456619/Proofs/T_Erdos263_erdos_263_variants_super_doubly_exponential_eventual.lean#L515](https://github.com/anatoliiohorodnyk/lean-fc-proofs/blob/5da9642575b26c2c816a49bcb56b33fed5456619/Proofs/T_Erdos263_erdos_263_variants_super_doubly_exponential_eventual.lean#L515).

> The same folklore result with the growth hypothesis stated as an eventual lower bound
> $a_{n+1} \geq c\, a_n^{2+\varepsilon}$. Unlike the real-valued `liminf` in
> `erdos_263.variants.super_doubly_exponential`, this form also covers sequences such as
> $a_n = 2^{(n+1)!}$, for which the ratio $a_{n+1} / a_n^{2+\varepsilon}$ tends to $+\infty$ and the
> real `liminf` defaults to $0$.

```lean
theorem erdos_263.variants.super_doubly_exponential_eventual (a : ℕ → ℕ)
    (ha : ∀ n : ℕ, a n > 0)
    (ha' : StrictMono a)
    (ha'' : ∃ ε c : ℝ, 0 < ε ∧ 0 < c ∧
      ∀ᶠ n in atTop, c * (a n : ℝ) ^ (2 + ε) ≤ (a (n + 1) : ℝ)) :
    IsIrrationalitySequence a
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/263.lean, line 138](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/263.lean#L138).

## `Erdos263.erdos_263.variants.doubly_exponential_all_but_countable`

Solved: stated here without proof.

> Koizumi [Ko25] showed that $a_n = \lfloor \alpha^{2^n} \rfloor$ is an irrationality sequence
> for all but countably many $\alpha > 1$, in the nondecreasing sense `IsWeakIrrationalitySequence`.
> The strictly increasing predicate would fail on the whole interval $1 < \alpha < 4/3$, where
> $a_0 = a_1 = 1$.
>
> [Ko25] Koizumi, J., Irrationality of the reciprocal sum of doubly exponential sequences,
>        arXiv:2504.05933 (2025).

```lean
theorem erdos_263.variants.doubly_exponential_all_but_countable :
    ∀ᶠ (α : ℝ) in .cocountable, α > 1 →
      IsWeakIrrationalitySequence (fun n : ℕ => ⌊α ^ 2 ^ n⌋₊)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/263.lean, line 156](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/263.lean#L156).

## `Erdos263.erdos_263.variants.harmonic_floor_all_real`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000071&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000071&version=1).

> For every real $c$ and positive integers $b_n$ with
> $b_n = \lfloor 2^{2^n} (1 + c/(n+1)) \rfloor$ for all sufficiently large $n$,
> the reciprocal sum is irrational. The eventual qualification also covers
> negative $c$ with arbitrary positive initial terms.
>
> Formalised in E. Jongsma, *Harmonic, Sub-Harmonic, Logarithmic, and
> Curvature-Band Irrationality Criteria for Erdős Problem #263*,
> Palomar Registry, Dec. 12, 2026.

```lean
theorem erdos_263.variants.harmonic_floor_all_real (b : ℕ → ℕ) (hpos : ∀ n, 0 < b n) (c : ℝ)
    (hfloor : ∀ᶠ n in Filter.atTop,
      b n = Nat.floor ((2 : ℝ) ^ (2 ^ n) * (1 + c / ((n : ℝ) + 1)))) :
    Irrational (∑' n : ℕ, (1 : ℝ) / (b n : ℝ))
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/263.lean, line 173](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/263.lean#L173).

## `Erdos263.erdos_263.variants.log2_perturbation_all_real`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000071&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-12-000071&version=1).

> For every real $c$, a logarithmic perturbation of $2^{2^n}$ at scale
> $c/(\lfloor\log_2(n+2)\rfloor+1)$, with exponentially small relative error,
> has irrational reciprocal sum. The floor and the added 1 give the constant
> plateaus used by the logarithmic criterion.
>
> Formalised in E. Jongsma, Palomar Registry, Dec. 12, 2026 (see above).

```lean
theorem erdos_263.variants.log2_perturbation_all_real (b : ℕ → ℕ)
    (hpos : ∀ n, 0 < b n) {c C ρ : ℝ} (hρ0 : 0 < ρ) (hρ1 : ρ < 1)
    (happrox : ∀ n, |(b n : ℝ) / (2 : ℝ) ^ (2 ^ n) -
      (1 + c / ((Nat.log 2 (n + 2) + 1 : ℕ) : ℝ))| ≤ C * ρ ^ n) :
    Irrational (∑' n : ℕ, (1 : ℝ) / (b n : ℝ))
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/263.lean, line 189](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/263.lean#L189).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/263.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/263.lean)
- [erdosproblems.com/263](https://www.erdosproblems.com/263)
