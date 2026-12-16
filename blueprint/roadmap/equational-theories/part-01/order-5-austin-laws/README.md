# Order 5 Austin laws

[Finite implications and infinite models](../finite-implications-and-infinite-models/README.md) has useful background context for this chapter. As noted in [Finite implications and infinite models](../finite-implications-and-infinite-models/README.md): an *Austin law* is a law which admits infinite models, but no nontrivial finite models. Austin laws have order 5 or greater ([Kisielewicz 1997](https://doi.org/10.1007/s000120050057)). In this chapter we report partial results of a classification of laws of order 5 on whether they do or do not allow non-trivial finite or infinite models, with a particular interest in finding Austin laws. This work is also discussed in [this Zulip thread](https://leanprover.zulipchat.com/#narrow/channel/458659-Equational/topic/Some.20results.20from.20order.205/near/482118667) with results saved on [this git branch](https://github.com/vlad902/equational_theories/tree/order5).

There are 57,882 equations of order 5 (not including the 4,694 equations of order $\le 4$).

- 19,396 (33.5%) admit only trivial models.
- 38,360 (66.2%) have known satisfying finite models (and hence, also infinite models).
- 118 allow only trivial finite models. All of these are Austin laws.
- In 8 cases it is unknown whether they allow nontrivial finite models.

Of the equations with known satisfying finite models, a few had a minimum satisfying model size of order 17 (the largest minimum satisfying model size in order $\le 4$ is 7.) One equation was found with a satisfying model of order 26, but the smaller orders were not exhaustively searched so it cannot be established that the order is minimal.

## Equations with trivial finite models

106 equations were found that admitted only trivial finite models. Of these, Vampire decided that 10 allowed non-trivial infinite models; hence, they must be Austin laws. The set of 10 Austin laws includes [E28770](https://teorth.github.io/equational_theories/implications/?28770) $({x = (((y \diamond y) \diamond y) \diamond x) \diamond (y \diamond z)})$, an Austin law established in ([Kisielewicz 1997](https://doi.org/10.1007/s000120050057)). Note that Vampire's decision procedure also establishes that all 10 Austin laws are inequivalent to each other. These laws are listed in Table 1.

| $x = y \diamond (x \diamond (x \diamond (y \diamond (z \diamond z))))$ (4916) | $x = ((((y \diamond y) \diamond z) \diamond x) \diamond x) \diamond z$ (41082) |
| --- | --- |
| $x = y \diamond (((x \diamond (z \diamond z)) \diamond y) \diamond y)$ (15535) | $x = (y \diamond (y \diamond ((z \diamond z) \diamond x))) \diamond y$ (30591) |
| $x = (y \diamond z) \diamond (x \diamond (z \diamond (z \diamond z)))$ (17522) | $x = (((y \diamond y) \diamond y) \diamond x) \diamond (y \diamond z)$ (28770) |
| $x = (y \diamond y) \diamond ((z \diamond (x \diamond x)) \diamond z)$ (20034) | $x = (y \diamond ((x \diamond x) \diamond y)) \diamond (z \diamond z)$ (25964) |
| $x = (y \diamond (x \diamond x)) \diamond ((y \diamond z) \diamond y)$ (22455) | $x = (y \diamond (z \diamond y)) \diamond ((x \diamond x) \diamond y)$ (22818) |

**Table 1.** Austin laws

Of the 96 remaining equations, [E5834](https://teorth.github.io/equational_theories/implications/?5834) and its dual admit only trivial models (YanbiaoLab 2026).

The remaining 94 equations are Austin laws. Nontrivial infinite models were first given for them in (Xie et al. 2026, Zhao et al. 2026, YanbiaoLab 2026), [on Zulip](https://leanprover.zulipchat.com/#narrow/channel/458659-Equational/topic/A.20countably.20infinite.20model.20of.20Equation.205093/near/614739017), and [on GitHub](https://github.com/teorth/equational_theories/issues/1542).

## Remaining unknown equations

There were originally 24 equations for which we did not establish whether they admit nontrivial finite models. Of these, [E12294](https://teorth.github.io/equational_theories/implications/?12294) and its dual admit only trivial models, and [E17286](https://teorth.github.io/equational_theories/implications/?17286), [E21714](https://teorth.github.io/equational_theories/implications/?21714), [E21864](https://teorth.github.io/equational_theories/implications/?21864), [E21865](https://teorth.github.io/equational_theories/implications/?21865), [E21866](https://teorth.github.io/equational_theories/implications/?21866), [E22446](https://teorth.github.io/equational_theories/implications/?22446) and their duals are Austin laws (YanbiaoLab 2026). [E13102](https://teorth.github.io/equational_theories/implications/?13102) and its dual are also Austin laws: a nontrivial infinite model was given by Bruno Le Floch [on Zulip](https://leanprover.zulipchat.com/#narrow/channel/458659-Equational/topic/Some.20results.20from.20order.205/near/554572972), and finite triviality was shown by [singlelektron](https://github.com/singlelektron/sair-0034-countermodel/releases/tag/v0.1.0).

The remaining 8 equations are listed in Table 2. Nontrivial infinite models are known for [E17260](https://teorth.github.io/equational_theories/implications/?17260) (Zhao et al. 2026), [E20911](https://teorth.github.io/equational_theories/implications/?20911) and [E23337](https://teorth.github.io/equational_theories/implications/?23337) (YanbiaoLab 2026), and their duals, but it is unknown whether they admit nontrivial finite models. For [E23357](https://teorth.github.io/equational_theories/implications/?23357) and its dual, it is unknown whether they admit nontrivial finite or infinite models.

| $x = (y \diamond x) \diamond (z \diamond (x \diamond (z \diamond z)))$ (17260) | $x = (((y \diamond y) \diamond x) \diamond y) \diamond (x \diamond z)$ (28740) |
| --- | --- |
| $x = (y \diamond y) \diamond (((z \diamond x) \diamond x) \diamond z)$ (20911) | $x = (y \diamond (x \diamond (x \diamond y))) \diamond (z \diamond z)$ (25087) |
| $x = ((y \diamond x) \diamond x) \diamond (z \diamond (x \diamond z))$ (23337) | $x = ((y \diamond x) \diamond y) \diamond (x \diamond (x \diamond z))$ (23354) |
| $x = ((y \diamond x) \diamond y) \diamond (x \diamond (y \diamond z))$ (23357) | $x = ((y \diamond z) \diamond x) \diamond (z \diamond (x \diamond z))$ (23653) |

**Table 2.** Unknown whether they admit nontrivial finite models
