# RH I4 simultaneous auxiliary-prime selection: seven-asset package

Date: 2026-11-26

## 1. Status and exact claim

I4 is a uniform pre-host selector.  For each fixed character datum `chi`, one
existential package chooses an exponent constant and two distinct auxiliary
primes before any host is introduced:

```text
forall chi : PChar,
  exists C r1 r2,
    Prime r1 and Prime r2 and
    forall h : Host, h.chi = chi -> ...
```

The source route is reconciled.  Exact compiled dependency edges and the
axiom slice are not available, so source location is not reported as compiled
closure.

## 2. Asset 1 and graph A: causal supplier--consumer graph

```text
pK_pOne_prime_conditions + kstar + infinitude of primes
                         |
                         v
             U3.countI simultaneous selector
              r1 >= 30*N*pK+1; r2 >= r1+1
                         |
           discriminant exclusion for r1 and r2
                         |
                         v
PropGK -> U3.corGK -> U3.countI -> Z.Kato.caseI
                         |
                         v
              VwinOfLeaves.countI
                         |
                         v
       sumOut -> pointHV_of_counts -> vwin_of_counts
```

`CorGSumLog.lean` is the active `PropGK -> CorGK` bridge.  It applies the
single-prime theorem twice to obtain nonzero integers `n,n'`, uses the other
prime whenever the coefficient prime equals one auxiliary prime, and bounds
the weighted valuation sum by `log |n| + log |n'|`.

The older `HV.countI : CorG -> CountI` is a separate generic route.  The final
leaf assembly uses `Z.Kato.caseI`, hence `U3.corGK` and `U3.countI`; the two
routes must not be merged.

## 3. Asset 2 and graph B: object-normalization graph

```text
chi : PChar
  |-- N = chi.N
  |-- pK = pK(chi)
  |-- K = Kstar(pK), with |disc K| = pK
  |-- H <= (ZMod N)^x, character-orbit fiber orb(c,H)
  `-- r1,r2 : rational auxiliary primes

Host h with h.chi = chi
  |-- h.N is definitionally transported to chi.N
  |-- q1,d are the host-size coordinates
  `-- Big(t), CaseI and X(c,e) are downstream consumer data
```

The field used by `PropGK/CorGK` is exactly `Kstar(pK chi)`.  The
nondivisibility target is

```text
not r_i divides 30 * h.N * abs(disc(Kstar(pK chi))).
```

After `h.chi=chi` is substituted and `abs(disc Kstar)=pK`, this is the same
`30*N*pK` controlled by the selector threshold.  The coefficient-prime set
`Ls`, orbit fibers and `Vn/Vlen` are introduced only after the host and do not
affect `r1,r2`.

## 4. Asset 3 and graph C: threshold, quantifier and cost budget

The selection budget is:

```text
T  = 30 * chi.N * pK(chi) + 1
r1 = a prime with T <= r1
r2 = a prime with r1 + 1 <= r2
```

Consequently both primes satisfy the same base threshold `T`, and `r1 < r2`.
They are returned in the same existential tuple before `h`; this is stronger
than two unrelated statements `exists r1` and `exists r2`.

The host consumer must supply all four bounds

```text
r1 < h.q1, r1 < h.d, r2 < h.q1, r2 < h.d.
```

They are explicit hypotheses of `CountI`, not facts retroactively used to
choose the primes.  The common host-size requirement can therefore be
packaged as `max(r1,r2)+1 <= min(h.q1,h.d)`.

For either selected prime `p`, divisibility by
`30*N*abs(disc Kstar)` is split into divisibility by `30`, `N`, or `pK`.
The lower bound excludes `30` and `pK`; `hostIndex` classifies prime divisors
of `N` and the same size hypotheses exclude those cases.

`CorGK` contributes

```text
2*c5*phi([G:H])*(N*(e+1))^A*(log r1 + log r2).
```

`U3.countI` chooses `k` once so `16^k` absorbs the fixed two-prime logarithmic
factor, groups characters by the kernel of their unit character, applies
`sum_H phi([G:H]) <= N`, and uses `e+1 <= t` and `16 <= N` in the final
`absorb` step.  No host-dependent prime or exponent is introduced.

## 5. Asset 4: reusable selector interface

A transferable interface is:

```text
SimultaneousAuxPrimeSelector
  baseData        : CharacterData
  threshold       : Nat
  r1 r2           : Nat
  prime1 prime2   : Prime r1 / Prime r2
  commonLower     : threshold <= r1 and threshold <= r2
  distinct        : r1 != r2
  chosenPreHost   : selector depends only on baseData

HostAdmission
  hostMatches     : host.character = baseData
  bothBelowQ      : r1,r2 < host.q
  bothBelowD      : r1,r2 < host.d
  exclusions      : both primes avoid the arithmetic bad product
```

The consumer API should accept the pair as one object.  Splitting it into two
independent existential witnesses loses the quantifier-order guarantee.

## 6. Asset 5: failure certificates

Reject a purported transfer if any of the following occurs:

1. The theorem proves `forall host, exists r1 r2` instead of
   `exists r1 r2, forall host`.
2. Two separately obtained prime witnesses are treated as a simultaneous
   distinct pair.
3. `r2` is not chosen above `r1+1`, so distinctness is unproved.
4. Only one prime satisfies the common base threshold.
5. Any of `r1/r2 < q1/d` is missing at the host boundary.
6. Discriminant avoidance is asserted without reducing
   `abs(disc Kstar(pK))` to `pK` and checking all factors `30,N,pK`.
7. The coefficient-prime family `Ls` or the host is allowed to affect the
   earlier selector.
8. The older `CorG -> HV.countI` route is substituted for the active
   `PropGK -> U3.corGK -> U3.countI` route.
9. `SecondMomentBadEventsBound` is counted as a load-bearing selector.
10. Source call-graph evidence is reported as compiled dependency closure.

The Bernoulli interface is a particularly strong negative certificate:
`SecondMomentBadEventsBound` is declared inside
`Formalism.MainNotions.UnusedSlot33` and is absent from every active I4 source
file.  Its second-moment subset selection solves a different problem and
supplies neither `r1` nor `r2`.

## 7. Asset 6: applicability boundary

The pre-host quantifier pattern, sequential distinct-prime construction,
common host-admission threshold and two-witness valuation bound are reusable.
The following are specific to this proof:

- the bad product `30*N*abs(disc Kstar)`;
- the identity `abs(disc Kstar(pK))=pK`;
- the `hostIndex` classification of prime divisors of `N`;
- the `PChar`, orbit, `GD`, `Vn/Vlen` and Kato consumers;
- the final `sum_H phi([G:H]) <= N` aggregation.

For another problem, the selector remains valid only after replacing the bad
factorization and host-admission certificate with target-specific proofs.

## 8. Asset 7: formalization and low-memory tool boundary

`computations/rh_i4_seven_asset_audit.py` checks the three graphs, exact
quantifier order, both source-level prime choices, distinctness/common
threshold on finite models, the active consumer chain, Bernoulli absence from
that chain, and registry/gap-matrix wording.

It does not invoke Lean or infer `.olean` edges.  Compiled transitive closure
and axiom reconciliation remain open evidence boundaries.

