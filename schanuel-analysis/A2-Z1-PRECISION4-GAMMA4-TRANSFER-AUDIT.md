# A=2, z=1: precision-four transfer with the sharp Gamma=4 boundary

Date: 2026-11-27

## 0. Result

The residue-two obstruction at `r=26` is resolved one coefficient layer
deeper.  Over

```text
F_2[q]/(q^5),
```

the complete `r=22 -> 26` Laplace transfer has exactly two nonzero target
coordinates, both equal to `q^4`.  Thus the disappearance modulo `q^4` was
a genuine three-layer delay, but it does not continue through degree four.

The two target states are

```text
E={(2,1)}, H={(3,0),(3,2),(4,0),(5,0)};
E={(2,2)}, H={(3,0),(3,1),(4,0),(5,0)}.
```

No assertion is made yet about every later residue-two lift.  The theorem
proved here is the exact finite transfer at `r=22 -> 26`.

## 1. Why the 119-state matrix is no longer sufficient

At precision `q^4`, every source outside the 119 states had `Gamma>=4` and
could be discarded.  At precision `q^5`, the sharp equality cases must be
included.  The checker therefore repeats the bottom-row dynamic program
with cutoff four rather than assuming the old state family is closed.

For all 119 targets at order 26, the twelve bottom rows see at most eighteen
candidate columns.  Their finite matching envelope contains 2445 candidate
source corners.  Exact source assignment values reduce this to

```text
Gamma     0    1    2    3    4
edges    126   53  140  147  596.
```

There are 1062 edges in total.  Only 28 distinct sources occur, of which 25
belong to the old family and three are external.

## 2. The three external sources

The complete external source list is

```text
E={(1,1)}, H={(3,0),(3,2),(4,0),(5,2)};
E={(2,1)}, H={(3,0),(3,2),(4,1),(4,2)};
E={(2,1)}, H={(3,0),(3,2),(4,2),(5,0)}.
```

They occur on respectively 1, 33, and 4 raw edges, always with `Gamma=4`.
This is a strict refutation of precision-four closure on only 119 states:
the correct coefficient matrix has three additional source columns.

After computing the actual `12 by 12` bottom determinants, 13 external
matrix entries remain nonzero.  Nevertheless, the normalized source series
at `r=22` are

```text
q^4, 0, 0  (mod q^5).
```

Since every external coefficient already contains `q^4`, their products
vanish modulo `q^5`.  Hence the external columns are necessary for a correct
transfer construction but contribute zero to this particular state vector.

## 3. Internal coefficient cancellation

Of the 1062 raw edges, only 506 give nonzero polynomial matrix entries.
They split as

```text
internal Gamma 0,1,2,3,4:  76, 32, 69, 93, 223;
external Gamma 4:                              13.
```

Multiplying the 493 internal entries by the exact normalized source vector
at `r=22` leaves precisely the two `q^4` coordinates displayed in Section
0.  The external contribution is identically zero, so no cross-cancellation
is hiding the result.

Two independent `78 by 78` determinant-series eliminations at order 26
confirm these terms directly.  Their assignment bases are respectively

```text
11637 and 11649,
```

and both normalized series equal `q^4 mod q^5`.

## 4. Theorem, refutation, and open boundary

**Theorem.** The exact `r=22 -> 26` transfer over `F_2[q]/(q^5)`, including
every source with `Gamma<=4`, has two and only two fourth-order leading
coordinates.

**Refutation.** The precision-four transfer matrix is not a 119-by-119
closed system: three external source columns occur at the sharp gap four.

**Resolved question.** Residue two does have a fourth-order first term at
`r=26`; the complete degree-four packet does not cancel.

**Subsequent resolution.** This finite result alone did not prove an
all-order closure.  `A2-Z1-PRECISION4-ALLORDER-CLOSURE-AUDIT.md` later adds
the complete forced frontier: fourteen states give the minimal 133-state
coefficient-closed family and prove all-order closure modulo `q^5`.  The
119-state refutation here remains valid.

## 5. Status

```text
exact r=22 -> 26 transfer over F_2[q]/(q^5)       PROVED;
bottom candidate width at cutoff four                 <=18;
external Gamma=4 source states                         THREE;
119-state precision-four closure                       FALSE;
external contribution through degree four               ZERO;
rho=2 fourth-order first term at r=26             NONZERO;
surviving fourth-order target states                      TWO;
further delay at r=26                                  FALSE;
all-order 133-state coefficient closure        PROVED SUBSEQUENTLY;
PBH                                               NOT CLAIMED;
Schanuel                                          NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_precision4_gamma4_transfer_audit.py
```

for the exact low-memory certificate.
