---
declaration: theorem
origin: cited
lean: ShelahAlephOmegaPowerBound.shelah_aleph_omega_power_bound
statement: formalized
---

# Shelah's bound on $2^{\aleph_\omega}$

> A cardinal $\kappa$ is a strong limit if $2^\lambda\lt \kappa$ for every cardinal $\lambda\lt \kappa$.
> The question is whether $2^{\aleph_\omega}\lt \aleph_{\omega_1}$ whenever $\aleph_\omega$ is a strong
> limit cardinal.
>
> Shelah proved the weaker bound $2^{\aleph_\omega}\lt \aleph_{\omega_4}$. The bound $\aleph_{\omega_1}$
> remains open. Relative consistency results from large cardinals do not settle the ZFC question.
>
> *References:*
> - [Sh94] S. Shelah, *Cardinal arithmetic*, Oxford Logic Guides 29, Oxford University Press, 1994.
> - [Mi92] W. J. Mitchell, *On the singular cardinal hypothesis*, Trans. Amer. Math. Soc. **329**
>   (1992), 507–530.
> - [Wikipedia](https://en.wikipedia.org/wiki/Singular_cardinals_hypothesis)

*Quoted from [FormalConjectures/Paper/ShelahAlephOmegaPowerBound.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/ShelahAlephOmegaPowerBound.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements, counted here but not shown.

## `ShelahAlephOmegaPowerBound.shelah_aleph_omega_power_bound`

Open: stated without proof.

> If $\aleph_\omega$ is a strong limit cardinal, is $2^{\aleph_\omega}\lt \aleph_{\omega_1}$?

```lean
theorem shelah_aleph_omega_power_bound :
    Cardinal.IsStrongLimit (ℵ_ ω) → (2 : Cardinal) ^ ℵ_ ω < ℵ_ (ω_ 1)
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md). Declared in [FormalConjectures/Paper/ShelahAlephOmegaPowerBound.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/ShelahAlephOmegaPowerBound.lean#L74).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/ShelahAlephOmegaPowerBound.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/ShelahAlephOmegaPowerBound.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Singular_cardinals_hypothesis)
