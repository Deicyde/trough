---
catalog: module
lean: Cslib.Circuits.Synthesis.full_foldl_one, Cslib.Circuits.Synthesis.full_foldl_of_length_le, Cslib.Circuits.Synthesis.full_foldl, Cslib.Circuits.Synthesis.full_prod
statement: formalized
proof: formalized
---

# Aggregation in the full basis

`Cslib.Computability.Circuit.Full.Aggregation`, in [Cslib/Computability/Circuit/Full/Aggregation.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Circuit/Full/Aggregation.lean), by Samuel Schlesinger.

> This module synthesizes pointwise left folds over functions in a source set `s` using gates of
> the full basis of arity `k` (`fullInterpretation (k := k)`).
>
> Because the full basis contains every operation of arity at most `k`, any binary operation
> `op : U → U → U` on the carrier `U` can be iterated inside a single gate: given an initial
> accumulator function `init ∈ s` and up to `k - 1` functions `f_1, ..., f_r ∈ s`, one gate takes
> all `r + 1 ≤ k` wires and computes `op (... (op (op (init x) (f_1 x)) (f_2 x)) ...) (f_r x)`
> in one step (`full_foldl_one`).
>
> Chaining `b` such gates absorbs `fs` in chunks of at most `k - 1` functions, passing each gate's
> output wire as the accumulator input to the next gate (`full_foldl_of_length_le`):
>
> ```text
>              f_1 ... f_{k-1}        f_k ... f_{2k-2}                      ... f_m
>                 |   |   |               |   |   |                          |   |
>                 v   v   v               v   v   v                          v   v
>               +-----------+   acc_1   +-----------+  acc_2             +-----------+
>  init ------->| foldl op  |---------->| foldl op  |-------> ... ------>| foldl op  |--> result
>               +-----------+           +-----------+                    +-----------+
>                  gate 1                  gate 2                           gate b
> ```
>
> No algebraic laws (such as associativity, commutativity, or an identity element) are required
> of `op`. For `k > 1`, folding `fs` into `init` therefore takes at most `fs.length ⌈/⌉ (k - 1)`
> gates (`full_foldl`).
>
> For a nonempty list `fs` of `z > 0` functions in a monoid (or additive monoid), using the head
> of `fs` as `init` leaves `z - 1` remaining functions to fold in, giving the bound
> `(z - 1) ⌈/⌉ (k - 1)` for pointwise products (`full_prod`) and sums (`full_sum`), including zero
> gates for a singleton list.

`Cslib.Circuits.Synthesis.full_foldl_one` (theorem, [line 70](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Circuit/Full/Aggregation.lean#L70))

> Synthesize a pointwise left fold of at most `k - 1` functions from `s` into `init ∈ s` using
> a single gate of arity `k`.
>
> Because `fullInterpretation (k := k)` contains every operation of arity at most `k`, one gate
> takes `init` together with all elements of `fs` (`fs.length + 1 ≤ k` inputs in total) and
> evaluates the iterated left fold directly:
>
> ```text
>                 +----------+
>  init --------->|          |
>  f_1  --------->|          |
>   ...           | foldl op |--> op (... (op (op init f_1) f_2) ...) f_r
>  f_r  --------->|          |
>                 +----------+
>                   (1 gate; r + 1 <= k inputs)
> ```
>
> No algebraic laws are required of `op`.

```lean
theorem full_foldl_one (op : U → U → U)
    (fs : List ((Fin n → U) → U)) (init : (Fin n → U) → U)
    (hinit : init ∈ s) (hfs : ∀ f ∈ fs, f ∈ s) (hlen : fs.length + 1 ≤ k) :
    Synthesis (fullInterpretation (k := k)) s
      {fun x => fs.foldl (fun acc f => op acc (f x)) (init x)} 1
```

`Cslib.Circuits.Synthesis.full_foldl_of_length_le` (theorem, [line 94](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Circuit/Full/Aggregation.lean#L94))

> Synthesize a pointwise left fold of `fs` into `init` using at most `b` gates of arity `k`,
> whenever `fs.length ≤ b * (k - 1)`.
>
> Each gate folds a chunk of up to `k - 1` functions from `fs` into the running accumulator via
> `full_foldl_one`. No algebraic laws are required of `op`.

```lean
theorem full_foldl_of_length_le (op : U → U → U)
    (fs : List ((Fin n → U) → U)) (init : (Fin n → U) → U)
    (hinit : init ∈ s) (hfs : ∀ f ∈ fs, f ∈ s) (hb : fs.length ≤ b * (k - 1)) :
    Synthesis (fullInterpretation (k := k)) s
      {fun x => fs.foldl (fun acc f => op acc (f x)) (init x)} b
```

`Cslib.Circuits.Synthesis.full_foldl` (theorem, [line 139](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Circuit/Full/Aggregation.lean#L139))

> Synthesize a pointwise left fold of `fs` into `init` using at most `fs.length ⌈/⌉ (k - 1)`
> gates of arity `k > 1`. Each gate absorbs up to `k - 1` functions from `fs` into the running
> accumulator. No algebraic laws are required of `op`.

```lean
theorem full_foldl (hk : 1 < k) (op : U → U → U)
    (fs : List ((Fin n → U) → U)) (init : (Fin n → U) → U)
    (hinit : init ∈ s) (hfs : ∀ f ∈ fs, f ∈ s) :
    Synthesis (fullInterpretation (k := k)) s
      {fun x => fs.foldl (fun acc f => op acc (f x)) (init x)} (fs.length ⌈/⌉ (k - 1))
```

`Cslib.Circuits.Synthesis.full_prod` (theorem, [line 180](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Circuit/Full/Aggregation.lean#L180))

> Synthesize the pointwise product of a nonempty list `fs = [f_0, f_1, ..., f_{z-1}]` of
> functions in `s` using at most `(fs.length - 1) ⌈/⌉ (k - 1)` gates of arity `k > 1`.
>
> The head `f_0` serves as the initial accumulator, leaving `z - 1` functions to fold into it
> (`k - 1` per gate). In particular, a singleton list requires zero gates:
>
> ```text
>              f_1 ... f_{k-1}                ... f_{z-1}
>                 |   |   |                      |   |
>                 v   v   v                      v   v
>               +-----------+                +-----------+
>  f_0 -------->|  foldl *  |----> ... ----->|  foldl *  |--> f_0 * f_1 * ... * f_{z-1}
>               +-----------+                +-----------+
> ```

```lean
theorem full_prod [Monoid U] (hk : 1 < k) (fs : List ((Fin n → U) → U))
    (hne : fs ≠ []) (hfs : ∀ f ∈ fs, f ∈ s) :
    Synthesis (fullInterpretation (k := k)) s
      {fun x => (fs.map (fun f => f x)).prod} ((fs.length - 1) ⌈/⌉ (k - 1))
```

## Depends on

- [Simultaneous circuit synthesis](../synthesis.md)

## Proof depends on

- [Circuits over the full basis](../full.md)

## Sources

- [Cslib/Computability/Circuit/Full/Aggregation.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Circuit/Full/Aggregation.lean)
- [Declaration ledger](../../../../../sources/cslib/Cslib.Computability.Circuit.Full.Aggregation.json)
