# The Siegel-height gate after anchor consistency

## 1. Fixed arithmetic lattices

Let `K_0` define `W` and choose a fixed projective arithmetic model and an
ample hermitian line bundle. Equip the filtered polynomial spaces `A_L` and
the quotient section spaces `R_d` with their natural integral lattices and
quotient/sup norms.

Arithmetic Hilbert--Samuel gives

```
rank R_d=O(d^r),
average arithmetic slope of R_d=O(d)
```

for this fixed model. The constants may depend on `W` and its chosen model,
but not on `d,L,N,T`.

## 2. Height of the multicenter jet map

In monomial coordinates:

1. pullback by `[k]` sends `x^a y^nu` to
   `k^|a| x^a y^(k nu)`, costing `O(L log N)` for `k<=N`;
2. `D^alpha` has coefficients bounded logarithmically by
   `O(T log(L+T+1))` for `|alpha|<T`;
3. the target quotient in degree at most `NL` has average slope `O(NL)`;
4. forming the direct sum adds only the logarithm of the number of blocks
   to the operator norm and uses the weighted average for its arithmetic
   degree.

Thus the arithmetic height per target rank of `J_(L,N,T)` is bounded by

```
O_W(NL+T log N+L log N+T log(L+T+1)).
```

The term `T log N` is forced by the exact dilation-Wronskian scaling in
note 177.  It may be moved into row denominators by rescaling the local jet
parameter, but cannot be dropped from the arithmetic lattice.

This formulation avoids choosing a Groebner basis whose naive repeated
reduction could give a spurious exponential bound.

## 3. Absolute Siegel lemma

Assume the kernel has rank at least `eta dim A_L` for a fixed `eta>0`.
Bombieri--Vaaler's absolute Siegel lemma, equivalently the standard slope
bound for the kernel of a morphism of hermitian lattices, gives a nonzero
kernel vector `P` with

```
h(P)
 <= C_(W,eta)(NL+T log N+T log(L+T+1)+L log N).
```

If the affine slice

```
J_(L,N,T)(P)=0,       P(o)=1
```

is nonempty, the inhomogeneous form of the same lattice argument, applied
to the augmented matrix, gives the same asymptotic bound for a normalized
solution. The consistency of this affine slice is precisely the relative
anchor problem of note 44 and is not asserted here.

### THEOREM 3.1 (height gate conditional only on anchor consistency)

For a fixed-margin parameter sequence, `RELATIVE-ANCHOR-INTERPOLATION`
implies the existence of an anchor-normalized auxiliary polynomial with the
height bound above.

The imported inputs are arithmetic Hilbert--Samuel for the fixed coherent
quotient sheaves and the absolute Siegel lemma; no transcendence assertion
is used.

## 4. Comparison with the defect-one scale

Use

```
L=N^(m+1),
T asymp L N^(1/m).
```

Then

```
NL/(NT)=L/T asymp N^(-1/m),
T log(L+T)/(NT)=O(log N/N),
T log N/(NT)=O(log N/N),
L log N/(NT)=O(log N/N^(1+1/m)).
```

Therefore

```
h(P)=o(NT).
```

The optimized two-radius gain is actually of order

```
NT log(T/L) asymp (NT/m) log N,
```

so the height is smaller by an additional logarithmic margin.

### COROLLARY 4.1

`JET-SIEGEL-HEIGHT` is closed once the anchor-normalized affine system is
known to be consistent with fixed kernel margin.

## 5. Remaining scope

This note does not prove the affine system is consistent, nor does it handle
an anchor lying in every `W_k`. Those are exactly the alternatives in note
44. It proves that no new leading-order height obstruction appears after
that geometric interpolation theorem is supplied.

The same per-target-rank estimate applies to the smaller radial jet map of
note 182. In that setting `T=L N^beta`, `0<beta<1`, and
`L=N^ell`, `ell>1+beta/m`, make every displayed height term `o(NT)`.
Thus the conclusion survives the corrected radial/global degree ledger;
it is still conditional on pointed consistency.
