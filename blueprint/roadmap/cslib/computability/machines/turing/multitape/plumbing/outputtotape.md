---
catalog: module
lean: Turing.MultiTapeTM.outputToTape, Turing.MultiTapeTM.outCfg, Turing.MultiTapeTM.outCfg_workTapes_last, Turing.MultiTapeTM.outCfg_workTapes_castSucc, Turing.MultiTapeTM.outCfg_workTapePos_last, Turing.MultiTapeTM.outCfg_workTapePos_castSucc, Turing.MultiTapeTM.outCfg_workTapeSymbols_castSucc, Turing.MultiTapeTM.outCfgHom, Turing.MultiTapeTM.initCfg_outputToTape, Turing.MultiTapeTM.space_map_outCfgHom_le
statement: formalized
proof: formalized
---

# Redirecting the output to a work tape

`Cslib.Computability.Machines.Turing.MultiTape.Plumbing.OutputToTape`, in [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/OutputToTape.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/OutputToTape.lean), by Christian Reitwiessner, Samuel Schlesinger.

> `outputToTape tm` behaves like `tm`, except that whatever `tm` would append to the write-only
> output tape is written on a fresh work tape instead, whose head always stands at the write
> frontier.
>
> Since the output is append-only, the frontier position is a *function of the configuration* —
> the length of the output so far — so the redirected machine mirrors the original through the
> configuration map `outCfg`, a homomorphism of step relations (`outCfgHom`), so each run path of `tm`
> maps to a run path of the redirected machine.

`Turing.MultiTapeTM.outputToTape` (definition, [line 33](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/OutputToTape.lean#L33))

> `tm`, with its output writes redirected onto a fresh last work tape, whose head always stands
> at the write frontier.

```lean
public noncomputable def outputToTape (tm : MultiTapeTM k Symbol State) :
    MultiTapeTM (k + 1) Symbol State
```

`Turing.MultiTapeTM.outCfg` (definition, [line 48](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/OutputToTape.lean#L48))

> A configuration of `tm`, as the redirected machine sees it: the output so far sits on the
> last work tape with the head at its end, and the real output is empty.

```lean
public def outCfg (c : Cfg k Symbol State input) :
    Cfg (k + 1) Symbol State input
```

`Turing.MultiTapeTM.outCfg_workTapes_last` (lemma, [line 56](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/OutputToTape.lean#L56))

```lean
public lemma outCfg_workTapes_last (c : Cfg k Symbol State input) :
    (outCfg c).workTapes (Fin.last k) = tapeOfList c.output
```

`Turing.MultiTapeTM.outCfg_workTapes_castSucc` (lemma, [line 61](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/OutputToTape.lean#L61))

```lean
public lemma outCfg_workTapes_castSucc (c : Cfg k Symbol State input) (j : Fin k) :
    (outCfg c).workTapes j.castSucc = c.workTapes j
```

`Turing.MultiTapeTM.outCfg_workTapePos_last` (lemma, [line 66](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/OutputToTape.lean#L66))

```lean
public lemma outCfg_workTapePos_last (c : Cfg k Symbol State input) :
    (outCfg c).workTapePos (Fin.last k) = (c.output.length : ℤ)
```

`Turing.MultiTapeTM.outCfg_workTapePos_castSucc` (lemma, [line 71](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/OutputToTape.lean#L71))

```lean
public lemma outCfg_workTapePos_castSucc (c : Cfg k Symbol State input) (j : Fin k) :
    (outCfg c).workTapePos j.castSucc = c.workTapePos j
```

`Turing.MultiTapeTM.outCfg_workTapeSymbols_castSucc` (lemma, [line 76](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/OutputToTape.lean#L76))

```lean
public lemma outCfg_workTapeSymbols_castSucc (c : Cfg k Symbol State input) (j : Fin k) :
    (outCfg c).workTapeSymbols j.castSucc = c.workTapeSymbols j
```

`Turing.MultiTapeTM.outCfgHom` (definition, [line 82](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/OutputToTape.lean#L82))

> The redirection preserves steps, so it maps run paths of `tm` to run paths of the redirected
> machine.

```lean
public noncomputable def outCfgHom (tm : MultiTapeTM k Symbol State) :
    (tm.stepRel input).Hom (tm.outputToTape.stepRel input)
```

`Turing.MultiTapeTM.initCfg_outputToTape` (lemma, [line 93](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/OutputToTape.lean#L93))

> The initial configuration of the redirected machine is the original's through `outCfg`.

```lean
public lemma initCfg_outputToTape (tm : MultiTapeTM k Symbol State) (input : List Symbol) :
    tm.outputToTape.initCfg input = outCfg (tm.initCfg input)
```

`Turing.MultiTapeTM.space_map_outCfgHom_le` (lemma, [line 101](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/OutputToTape.lean#L101))

> **Space of the output-redirected path.** The `k` inner tapes visit exactly what the original
> path visits, and the frontier head only walks up to the final length of the output, so the
> redirection costs at most the final output length plus one.

```lean
public lemma space_map_outCfgHom_le (tm : MultiTapeTM k Symbol State) (p : tm.RunPath input) :
    (p.map (outCfgHom tm)).space ≤ p.space + (p.last.output.length + 1)
```

## Depends on

- [Deterministic Multi-Tape Turing Machines](../deterministic.md)
- [Tapes holding words and configurations of such tapes](wordscfg.md)

## Sources

- [Cslib/Computability/Machines/Turing/MultiTape/Plumbing/OutputToTape.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Computability/Machines/Turing/MultiTape/Plumbing/OutputToTape.lean)
- [Declaration ledger](../../../../../../../sources/cslib/Cslib.Computability.Machines.Turing.MultiTape.Plumbing.OutputToTape.json)
