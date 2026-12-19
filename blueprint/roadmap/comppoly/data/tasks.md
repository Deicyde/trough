---
catalog: module
lean: CompPoly.Tasks.joinGo, CompPoly.Tasks.join, CompPoly.Tasks.spawnAll, CompPoly.Tasks.spawnAfter, CompPoly.Tasks.get_bind, CompPoly.Tasks.get_spawn, CompPoly.Tasks.get_joinGo, CompPoly.Tasks.get_join, CompPoly.Tasks.map_get_spawnAll, CompPoly.Tasks.map_get_spawnAfter
statement: formalized
proof: formalized
---

# Task graphs

`CompPoly.Data.Tasks`, in [CompPoly/Data/Tasks.lean](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/Tasks.lean), by Gregor Mitscha-Baude.

> `spawnAll` runs independent tasks, `spawnAfter` runs tasks once a set of tasks is done, and
> `join` collects results without blocking a worker. The lemmas state the results as plain
> computations, so proofs about a task graph reduce to proofs about the functions it runs.

`CompPoly.Tasks.joinGo` (definition, [line 23](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/Tasks.lean#L23))

> Wait for the tasks `ts`, after the results `as` collected so far, latest first. A list collects
> the results, so no result array is copied while a finished task still holds it.

```lean
def joinGo : List (Task α) → List α → Task (Array α)
```

`CompPoly.Tasks.join` (definition, [line 28](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/Tasks.lean#L28))

> Wait for every task without blocking a worker; results keep the task order.

```lean
def join (ts : Array (Task α)) : Task (Array α)
```

`CompPoly.Tasks.spawnAll` (definition, [line 31](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/Tasks.lean#L31))

> `f i` for every `i < n`, as tasks.

```lean
def spawnAll (n : Nat) (f : Nat → α) : Array (Task α)
```

`CompPoly.Tasks.spawnAfter` (definition, [line 36](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/Tasks.lean#L36))

> `f xs i` for every `i < n`, as tasks that start once every task of `deps` is done; `xs` are
> their results.

```lean
def spawnAfter (deps : Array (Task α)) (n : Nat) (f : Array α → Nat → β) :
    Array (Task β)
```

`CompPoly.Tasks.get_bind` (theorem, [line 42](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/Tasks.lean#L42))

> A dependent task's result is its continuation's result on the dependency's result.

```lean
theorem get_bind (t : Task α) (f : α → Task β) (prio : Task.Priority) (sync : Bool) :
    (t.bind f prio sync).get = (f t.get).get
```

`CompPoly.Tasks.get_spawn` (theorem, [line 46](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/Tasks.lean#L46))

> A spawned task's result is its function's result.

```lean
theorem get_spawn (fn : Unit → α) (prio : Task.Priority) :
    (Task.spawn fn prio).get = fn ()
```

`CompPoly.Tasks.get_joinGo` (theorem, [line 50](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/Tasks.lean#L50))

> `joinGo`'s results: those collected so far, then the tasks'.

```lean
theorem get_joinGo (ts : List (Task α)) (as : List α) :
    (joinGo ts as).get = (as.reverse ++ ts.map Task.get).toArray
```

`CompPoly.Tasks.get_join` (theorem, [line 59](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/Tasks.lean#L59))

> Joining tasks keeps their results in order.

```lean
theorem get_join (ts : Array (Task α)) : (join ts).get = ts.map Task.get
```

`CompPoly.Tasks.map_get_spawnAll` (theorem, [line 64](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/Tasks.lean#L64))

> The results of independent tasks.

```lean
theorem map_get_spawnAll (n : Nat) (f : Nat → α) :
    (spawnAll n f).map Task.get = (Array.range n).map f
```

`CompPoly.Tasks.map_get_spawnAfter` (theorem, [line 70](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/Tasks.lean#L70))

> The results of dependent tasks, given the results of their dependencies.

```lean
theorem map_get_spawnAfter (deps : Array (Task α)) (n : Nat) (f : Array α → Nat → β) :
    (spawnAfter deps n f).map Task.get = (Array.range n).map (f (deps.map Task.get))
```

## Depends on

Its statements use no other CompPoly module's declarations.

## Sources

- [CompPoly/Data/Tasks.lean at 565d0759](https://github.com/Verified-zkEVM/CompPoly/blob/565d0759ea4a8e6541f833fa170937f22390bf00/CompPoly/Data/Tasks.lean)
- [Declaration ledger](../../../sources/comppoly/CompPoly.Data.Tasks.json)
