# Common--Roy `q=2` saturated quotient and lowering escape

Date: 2026-11-26

## 1. Exact result

For the actual minimal production map

```text
Phi_Z : Z^18 -> Z^16,
q=2, M=2, E=3, R=B=1,
```

the nonzero Smith factors are

```text
1 (thirteen times), 2.
```

Hence `rank Phi_Z=14`, and its image has index two in its saturation.  The
two free cokernel directions are the literally zero target rows 12 and 14.
Static saturation is therefore exceptionally cheap.

It does not solve the dynamic compatibility problem.  Let `K_Z` be the
saturated integral relation kernel and let `D=diag(T,T)`, where

```text
T(s,k)=-s k (s-1,k-1)
```

is the genuine Spencer lowering on each mode.  Then

```text
E_Z = Phi_Z D | K_Z
```

has rank four and nonzero Smith factors

```text
1,2,2,2.                                             (1.1)
```

Thus all four relation directions escape under lowering.  The naked
saturated quotient does not carry an induced Spencer lowering.

Current status:
`STATIC SATURATION INDEX 2; LOWERING ESCAPE RANK 4 OF SMITH TYPE 1,2,2,2`.

## 2. Saturated relation owner

A primitive integer basis of `K_Z` has four columns and Smith factors
`1,1,1,1`.  It is obtained from a rational nullspace basis by clearing
denominators and then adjoining the half-sum of the first and fourth initial
columns; this removes the residual index two.  Direct multiplication proves

```text
Phi_Z K_Z=0.
```

Because `K_Z` is primitive, this calculation concerns the actual integral
relation owner, not a finite-index sublattice of it.

## 3. Quotient descent criterion

A linear operator `D` on the source descends to `Q^18/ker(Phi)` precisely if

```text
D ker(Phi) subset ker(Phi),
```

equivalently `Phi D K=0`.  Here `rank(Phi D K)=4`, so the criterion fails in
every relation direction.  In particular there is no operator `L` on the
fourteen-dimensional production image satisfying

```text
L Phi = Phi D.                                      (3.1)
```

Saturating `im Phi_Z` changes its lattice but not its rational span, so it
cannot repair (3.1).

## 4. Minimum stabilization dimension

Suppose auxiliary typed columns form a map `C:Z^a->Z^16` and a correction
is intended to cancel lowering escape on all original relations.  Necessarily

```text
im(E_Z) subset im(C) over Q.
```

Since `rank E_Z=4`, every such column stabilization satisfies

```text
a>=4.                                                (4.1)
```

Moreover (1.1) shows that the escape lattice has index `2^3=8` in its
saturation.  One can place primitive auxiliary columns on that saturation,
but then the correction coefficients carry three even factors and one unit
factor.  Taking the escape columns themselves instead puts the same `2^3`
cost in their
Smith owner.  Either presentation must expose this 2-primary cost to the
global denominator/colength ledger.

This matches the qualitative folded-face observation that new typed
directions are 2-primary, but it is an independent calculation on the actual
minimal production packet.

## 5. Correct next target

The RH-inspired saturated-image method remains useful only after a dynamic
repair.  A valid `SaturatedRoyQuotientFrame` must therefore include at least
four auxiliary typed directions and prove simultaneously:

```text
1. the enlarged relation kernel is lowering invariant;
2. nested windows remain invariant;
3. the original endpoint is recovered by an integral projection or mapping
   cone, rather than discarded;
4. the 2^3 escape cost and the static image index 2 are paid once in D_N;
5. a weighted near-isometry and HS moment hold on the enlarged saturated
   owner.
```

This audit proves a lower bound and identifies the exact Smith obstruction.
It does not construct that stabilization.  G1, CRC-1, Gate I, and Schanuel
remain open.

## 6. Status

```text
rank Phi_Z                                                   14;
static image saturation index                                 2;
saturated relation-kernel rank                                4;
lowering escape rank                                          4;
lowering escape Smith factors                           (1,2,2,2);
naked saturated quotient carries lowering                 FALSE;
minimum auxiliary typed-column dimension              AT LEAST 4;
owner-retaining stabilized frame                           OPEN;
G1 / CRC-1 / GATE I / SCHANUEL                             OPEN.
```

Run

```text
python computations/check_commonroy_q2_saturated_quotient_lowering_escape.py
```

for the exact integer verification.
