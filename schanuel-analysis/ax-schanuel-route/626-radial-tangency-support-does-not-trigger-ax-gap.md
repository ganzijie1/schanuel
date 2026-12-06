# Radial tangency support does not by itself trigger the Ax gap

## Status

`GEOMETRIC AUDIT / CORRECTED TARGET`.  The radial dimension gap in Note 157
is valid.  The proposed use of the tangency locus in Notes 159--161 needs an
additional pointed-closure statement: a proper tangency locus in the generic
support does not contain the selected counterexample point, so its radial
saturation cannot be fed into Note 157.

## 1. The valid dimension statement

Let

```text
G=Ga^m x Gm^m,
W=Zcl_Qbar(p),   p=(c,exp(c)),   dim W=m-1,
U subset W_sm,
```

and let `R=sum_i x_i(partial_xi+yi partial_yi)`.  Write `nu_R` for the
normal section of `R` along `U`.  Differential Ax--Schanuel, as used in Note
157, implies `nu_R` is not identically zero.  Therefore

```text
T={u in U:nu_R(u)=0}
```

is a proper closed subset and

```text
dim T <= m-2.                                  (1.1)
```

If `Sat_R(T)` denotes the image of the local radial flow of `T`, then every
irreducible component of its constructible closure has dimension at most

```text
dim T+1 <= m-1.                                (1.2)
```

This is a useful lower-order estimate for the symbol complex.

## 2. Why this is not an Ax contradiction

Because `p` is the evaluation-generic point of `W`, it lies in every
nonempty `Qbar`-open subset of `W`.  Equivalently, if `f` is a nonzero
rational function on `W`, then `f(p)` is nonzero.  Since `T` is a proper
`Qbar`-closed subset, this gives

```text
p notin T.                                     (2.1)
```

The same need not hold for `Sat_R(T)`: the flow of a point of `T` can meet
`p` only if an explicit incidence equation is proved.  In general it does
not.  For example, in the model affine variety `W=A^1` with vector field
`R=x partial_x`, the tangency locus of the restriction to a transverse
embedding may be `{0}`, whose flow saturation is still `{0}`; a generic
point `p != 0` is not reached.  Thus (1.2) plus `R`-stability does **not**
give a contradiction to the following theorem from Note 157:

```text
an R-stable algebraic Z containing p has dim Z >= m+1. (2.2)
```

The missing hypothesis is exactly `p in Z`.

## 3. Corrected geometric lemma

The following implication is rigorous and is the form needed by the radial
program.

### LEMMA 3.1 -- POINTED LOW-DIMENSIONAL SATURATION

Let `B` be a closed subset of `U` with `dim B<=m-2`.  Suppose there exists an
algebraic `R`-stable variety `Z` satisfying

```text
B subset Z,       p in Z,       dim Z<=m.        (3.1)
```

Then the minimal counterexample is impossible.

### Proof

The hypotheses make `Z` an `R`-stable algebraic variety containing `p` of
dimension at most `m`.  Note 157 gives `dim Z>=m+1`, a contradiction. QED.

The lemma is deliberately pointed.  Replacing `p in Z` by `B subset Z` is
invalid, even if `B` is the full tangency locus.

## 4. What the filtered-complex argument must prove

The zero-section alternative in Notes 157--161 should therefore be replaced
by one of the following two statements:

1. **Pointed base-locus statement.**  The failure of the anchor/socle map
   forces an `R`-stable closure `Z` with `p in Z` and `dim Z<=m`.
2. **Transport statement.**  A finite comparison section extends from the
   tangency locus to a section whose zero set contains the selected point
   `p`; its radial saturation has dimension at most `m`.

The generic Koszul calculation only proves that positive-normal-degree
homology is supported over `T`.  It proves neither (1) nor (2).  In
particular, a Fitting ideal supported on `T` is a lower-dimensional error
term, not an exceptional variety through the selected fibre.

## 5. Relation to the arithmetic bridge

This audit does not weaken the useful local results:

- Note 159 still gives the normal Koszul contraction off `T`;
- Note 160 still gives the generic curvilinear quotient
  `F[[s]]/(s^T)`;
- Note 161 still gives the generic socle pairing.

It changes only the global implication.  To finish the Ax--Schanuel route,
the finite source-to-socle comparison must carry a *pointed* class from the
rational anchor or from the selected point `p`.  Lower-dimensional support
estimates alone cannot replace that arithmetic specialization step.

## Verdict

`PROVED`: tangency support has dimension at most `m-2`, and its radial
saturation has dimension at most `m-1`.

`INVALID SHORTCUT`: “support on the tangency/zero section implies an
`R`-stable obstruction through `p`.”

`REQUIRED NEXT LEMMA`: a pointed base-locus or transport theorem producing
an `R`-stable variety of dimension at most `m` that actually contains `p`.
