---
declaration: theorem
origin: cited
lean: Erdos446.erdos_446, Erdos446.erdos_446.variants.delta_one
statement: formalized
---

# Erdős Problem 446

> *References:*
> - [erdosproblems.com/446](https://www.erdosproblems.com/446)
> - [OEIS A399690](https://oeis.org/A399690) and [OEIS A399691](https://oeis.org/A399691): the
>   numerators and denominators of the rational numbers $\delta(n)$.
> - [OEIS A399697](https://oeis.org/A399697) and [OEIS A399698](https://oeis.org/A399698): the
>   numerators and denominators of the rational numbers $\delta_1(n)$.
> - [OEIS A074738](https://oeis.org/A074738): the constant $\alpha$.
> - [Be34] Besicovitch, A., *On the density of certain sequences of integers*. Math. Annalen (1934),
>   336--341.
> - [Er35] Erdős, Paul, *Note on Sequences of Integers No One of Which is Divisible By Any Other*.
>   J. London Math. Soc. (1935), 126--128.
> - [Er60] Erdős, P., *An asymptotic inequality in the theory of numbers*. Vestnik Leningrad. Univ.
>   (1960), 41--49.
> - [Fo08] Ford, Kevin, *The distribution of integers with a divisor in a given interval*. Ann. of
>   Math. (2) (2008), 367--433.
> - [Te84] Tenenbaum, G., *Sur la probabilité qu'un entier possède un diviseur dans un intervalle
>   donné*. Compositio Math. (1984), 243--263.

*Quoted from [FormalConjectures/ErdosProblems/446.lean](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/446.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [9eff2f0c](https://github.com/google-deepmind/formal-conjectures/tree/9eff2f0c9a99a20a3509096edee655025c1c44f1), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/446](https://www.erdosproblems.com/446).

The file states 2 research or textbook statements: 2 solved.

## `Erdos446.erdos_446`

Solved: stated here; a Lean proof is at [https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos446.lean#L57](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos446.lean#L57).

> Let $\delta(n)$ denote the density of integers which are divisible by some integer in $(n,2n)$.
> What is the growth rate of $\delta(n)$? If $\delta_1(n)$ is the density of integers which have
> exactly one divisor in $(n,2n)$ then is it true that $\delta_1(n)=o(\delta(n))$?
>
> Besicovitch [Be34] proved that $\liminf \delta(n)=0$. Erdős [Er35] proved that $\delta(n)=o(1)$.
> Erdős [Er60] proved that $\delta(n)=(\log n)^{-\alpha+o(1)}$ where
>
> $$\alpha=1-\frac{1+\log\log 2}{\log 2}=0.08607\cdots.$$
>
> This estimate was refined by Tenenbaum [Te84], and the true growth rate of $\delta(n)$ was
> determined by Ford [Fo08] who proved
>
> $$\delta(n)\asymp \frac{1}{(\log n)^\alpha(\log\log n)^{3/2}}.$$
>
> Erdős asked this at Oberwolfach in 1986, and wrote he was 'quite sure' that
> $\delta_1(n)=o(\delta(n))$, but that 'recent results of Tenenbaum throw some doubt on this'.
> Indeed, this was disproved by Ford [Fo08], who showed more generally that if $\delta_r(n)$ is the
> density of integers with exactly $r$ divisors in $(n,2n)$ then $\delta_r(n)\gg_r\delta(n)$.
>
> The statement below records all three results: Ford's growth rate, the lower bound
> $\delta_r(n)\gg_r\delta(n)$ for every fixed $r\geq 1$, and the negative answer to the second
> question.

```lean
theorem erdos_446 :
    (delta =Θ[atTop] growth446) ∧
      (∀ r : ℕ, 1 ≤ r → delta =O[atTop] (deltaR r)) ∧
        ¬ (deltaR 1 =o[atTop] delta)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/446.lean, line 112](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/446.lean#L112).

## `Erdos446.erdos_446.variants.delta_one`

Solved: stated here; a Lean proof is at [https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos446.lean#L72](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos446.lean#L72).

> The second question on its own: is it true that $\delta_1(n)=o(\delta(n))$? Ford [Fo08]
> proved that it is not.

```lean
theorem erdos_446.variants.delta_one : ¬ deltaR 1 =o[atTop] delta
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/446.lean, line 123](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/446.lean#L123).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/446.lean at 9eff2f0c](https://github.com/google-deepmind/formal-conjectures/blob/9eff2f0c9a99a20a3509096edee655025c1c44f1/FormalConjectures/ErdosProblems/446.lean)
- [erdosproblems.com/446](https://www.erdosproblems.com/446)
