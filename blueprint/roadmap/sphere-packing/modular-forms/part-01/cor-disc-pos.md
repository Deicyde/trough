---
declaration: corollary
origin: cited
lean: Δ_imag_axis_pos
statement: formalized
proof: formalized
---

# disc-pos

$\Delta(it) > 0$ for all $t > 0$.

## Depends on

- [disc-definition](def-disc-definition.md)

## Proof

By [disc-definition](def-disc-definition.md), we have

$$
\Delta(it) = e^{-2 \pi t} \prod_{n \ge 1} (1 - e^{-2 \pi n t})^{24} > 0.
$$

## Lean

Formalized as [`Δ_imag_axis_pos`](https://thefundamentaltheor3m.github.io/Sphere-Packing-Lean/docs/find/#doc/Δ_imag_axis_pos).

## Sources

- [Sphere packing in dimension 8 blueprint: subsections/modular-forms.tex, line 255](https://github.com/thefundamentaltheor3m/Sphere-Packing-Lean/blob/7a41cfe89a71b30479e21c1a75d67027e82f18a4/blueprint/src/subsections/modular-forms.tex#L255)
