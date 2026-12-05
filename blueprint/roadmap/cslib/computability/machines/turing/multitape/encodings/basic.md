---
catalog: module
lean: Turing.MultiTapeTM.ComputesFunInTimeAndSpace.of_realizes, Turing.MultiTapeTM.ComputableInTimeAndSpace.of_realizes
statement: formalized
proof: formalized
---

# Machines on encoded values

`Cslib.Computability.Machines.Turing.MultiTape.Encodings.Basic`, in [Cslib/Computability/Machines/Turing/MultiTape/Encodings/Basic.lean](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Basic.lean), by Christian Reitwiessner.

> Machines see only code words, and the machines for the default encodings of `Cslib.Encoding`
> usually do not depend on the encodings of the components of a value. The complexity of a function
> on encoded values is therefore obtained in two steps: a machine computes a function on Boolean
> words, and this function realizes the function on values in the sense of `Cslib.Encoding.Realizes`.
>
> ## Main results
>
> * `Turing.MultiTapeTM.ComputesFunInTimeAndSpace.of_realizes`: a machine that computes a function
>   on Boolean words computes every function realized by it, within the same bounds.
> * `Turing.MultiTapeTM.ComputableInTimeAndSpace.of_realizes`: a function realized by a computable
>   function on Boolean words is computable within the same bounds.

`Turing.MultiTapeTM.ComputesFunInTimeAndSpace.of_realizes` (theorem, [line 40](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Basic.lean#L40))

> A machine that computes a function `g` on Boolean words computes every function on encoded
> values that `g` realizes, within the bounds of `g` taken at the code word of the input.

```lean
theorem ComputesFunInTimeAndSpace.of_realizes {k : ℕ} {State : Type*}
    {tm : MultiTapeTM k Bool State} (hg : tm.ComputesFunInTimeAndSpace encBits encBits g t s)
    (h : Realizes g f encIn encOut) :
    tm.ComputesFunInTimeAndSpace encIn encOut f (fun a => t (encIn a)) (fun a => s (encIn a))
```

`Turing.MultiTapeTM.ComputableInTimeAndSpace.of_realizes` (theorem, [line 48](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Basic.lean#L48))

> A function on encoded values that is realized by a computable function `g` on Boolean words is
> computable within the bounds of `g`, taken at the code word of the input.

```lean
theorem ComputableInTimeAndSpace.of_realizes (hg : ComputableInTimeAndSpace g encBits encBits t s)
    (h : Realizes g f encIn encOut) :
    ComputableInTimeAndSpace f encIn encOut (fun a => t (encIn a)) (fun a => s (encIn a))
```

## Depends on

- [Default encodings](../../../../encoding/basic.md)
- [Deterministic Multi-Tape Turing Machines](../deterministic.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Encodings/Basic.lean at 63e8565c](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Computability/Machines/Turing/MultiTape/Encodings/Basic.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Encodings.Basic.json)
