# Round 29: fixed-prime cross-level audit and finite weight towers

## Status and normalization

This round contains exact finite computations, not an unbounded-divisibility
theorem.  The common prime is `p=59`.  For every level `Q`, put

```text
n_Q=Q^2-1,
rows = R_(K/2-1+3i),  0 <= i < n_Q.
```

The packet-coordinate basis is `1,x,...,x^(n_Q-1)`.  Left kernel vectors
therefore live in the weight-row cokernel and right kernel vectors in the
packet/domain defect line.

Checkers:

```text
check-round29-cross-q-p59-compatibility.py
check-round29-fixed-prime-weight-towers.py
check-q7-p59-weight-disc-normalization-audit.py
```

The first runs in about 10 seconds.  The larger finite weight scan is kept
separate and runs in about 42 seconds on the present machine.

## 1. The corrected local opening at `Q=7`

Put `u=lambda+1/2`.  For `Q=7`, sheets `12`, `K=4`, after dividing the 19
forced Hasse factors, the fully collected determinant is

```text
D_sat(lambda)=11*u+O(u^2) mod 59.
```

Precisions 8, 16, and 32 all give pivot valuations `(0^47,1)` and unit 11.
This is the local opening of the `p^2` fibre.

At the cusp, independently,

```text
D_sat(lambda)=40*lambda^24+O(lambda^25) mod 59
             =52*t^168+O(t^175) mod 59.
```

The cusp order 24 is only a global nonvanishing/content certificate.  It is
not the opening order at `lambda=-1/2`.

## 2. The primitive `Q=7` theta framing

For the fixed-centre saturated matrix write

```text
B(u)=B0+u*B1+O(u^2).
```

Both kernel lines are normalized so their first nonzero coordinate is 1.
In the original packet monomial basis, the right/domain line is

```text
r7=(1,43,51,53,3,19,42,43,8,37,28,41,52,7,47,35,
    29,21,40,26,32,27,27,55,51,27,39,33,9,0,11,34,
    45,18,39,15,38,9,0,12,58,50,47,12,41,14,16,52).
```

In the ordered weight-row basis, the left/cokernel line is

```text
l7=(1,57,25,23,32,51,51,7,9,17,47,41,47,56,44,41,
    22,43,16,52,17,24,30,42,8,5,34,7,22,14,6,36,
    41,55,42,21,30,4,37,30,32,38,22,36,17,15,36,27).
```

The exact centered derivative pairing is

```text
l7^T B1 r7 = 43 mod 59.
```

The determinant-line contribution of the complementary 47-dimensional
unit block is 3 in these normalized bases.  Hence the Schur formula gives

```text
[u] det B(u) = 3*43 = 11 mod 59.
```

Thus 11 is not literally the normalized kernel pairing; it equals that
pairing times the declared complementary unit 3.  This supplies a
reproducible orientation of the missing theta line.

## 3. Cross-`Q` comparison at `p=59`

The Hasse period for the six-step row tower is 29.  The page ranks are

| `Q` | size | Hasse-theta page ranks |
|---:|---:|---|
| 5 | 24 | `()` |
| 7 | 48 | `(19)` |
| 11 | 120 | `(91,62,33,4)` |

For `Q=5`, sheets `02`, `K=6`, the collected fixed-centre determinant has

```text
v_u=1, unit=15;  v_lambda at cusp=12, unit=53.
```

Its normalized centered derivative pairing is 4 and its complementary unit
is 48, so `15=48*4 mod 59`.  However `24<29`: there is no forced Hasse page
and no comparison class with which this defect can glue.  It is an ordinary
horizontal mod-59 defect, not a primitive `p^2` theta transmitter.

For `Q=7`, `48>29`: the 19 comparison directions and the residual line glue
to the verified `p^2` block.  This distinction prevents identifying the two
simple zeros merely because both have one-dimensional kernels.

For `Q=11`, sheets `12`, the raw Smith profiles are stable at `p`-adic
precisions 6 and 7:

```text
K=4: (0^29,1^29,2^29,3^30,4^3), volume 189
K=6: (0^29,1^29,2^29,3^29,4^4), volume 190.
```

These are raw profiles only.  The naive repeated operator
`(E-H^3)^h/p^h` fails its divisibility check on the fourth page.  A legitimate
primitive residual at `Q=11` requires a multilevel comparison matrix `j`
whose off-diagonal entries contain the higher Cartier/Hasse (equivalently
Witt-type) corrections.  Until that `j` is constructed and an integral
factorization `C=Bj` is verified, the one-unit volume deficit at `K=4` must
be treated as an endpoint/normalization warning, not as a residual.

## 4. Why the kernel coordinates do not transition across `Q`

The packet algebras have dimensions 24, 48, and 120.  A multiplication map
from a `Q'`-division packet to a `Q`-division packet preserving
`[Q]P=T` is naturally available when `Q` divides `Q'`, via `[Q'/Q]`.
The levels 5, 7, and 11 are pairwise coprime, so no such direct transition
exists.  In addition, the observed residuals use sheets `02` at `Q=5` and
`12` at `Q=7`.

One could pass through a common level such as 35 and choose trace/pullback
maps, but compatibility with packet projection, Hasse saturation, and the
primitive determinant lattice would then need proof.  Consequently the
displayed kernel vectors remain oriented lines in different modules; their
coordinates, or accidental coordinate prefixes, are not cross-`Q`
invariants.

## 5. One explicit Hensel step

Lift the `Q=7` saturated determinant to modulo `59^2`.  At
`lambda0=-1/2` the checker finds

```text
D(lambda0)=3186=59*54 mod 59^2,
D'(lambda0)=11 mod 59.
```

Therefore

```text
a=-(54)/11=38 mod 59,
lambda*=lambda0+59*38=501 mod 59^2.
```

Direct 48-by-48 determinant evaluation verifies

```text
D(lambda*)=0 mod 59^2.
```

Since the derivative is a unit, Hensel's lemma gives a unique `59`-adic root
and hence arbitrarily high divisibility along successively moving
specializations.  This varies `lambda`; it is not unbounded divisibility on
the fixed section `lambda=-1/2`, and no height control for the lifted
specializations is asserted.

## 6. Finite fixed-geometry weight towers

At `Q=5,p=41`, sheets `02`, the first weight period has a residual only at
`K=8`.  Along

```text
K=8+40j, 0<=j<=40,
```

the usual profile is `(0^20,1^3,2)`; at `j=15`, `K=608`, it becomes
`(0^20,1^3,3)`.  Thus a `p^2` block repeats and one `p^3` lift occurs.
Here `608=8+40*15`, so the first higher hit is the residue `j=15 mod 41`
above the base weight 8.

At `Q=7,p=59`, sheets `12`, the first period has residuals at `K=4,32`.
Along both branches

```text
K=4+58j and K=32+58j, 0<=j<=58,
```

the usual profile is `(0^29,1^18,2)`.  The two `p^3` lifts are

```text
K=3048: (0^29,1^18,3),
K=3194: (0^29,1^18,3).
```

More precisely,

```text
3194=4+58*55,
3048=32+58*52.
```

All displayed `p^2` and `p^3` blocks refer to the **raw** Smith matrices.
After removing the single Hasse comparison page, the ordinary cases have a
single `p` residual block in `B`, while the higher hits have a single `p^2`
residual block in `B`.

No `p^4` block occurs in either finite scan.  These results demonstrate
periodic recurrence and one higher lift, not an unbounded fixed-weight or
fixed-section tower.  In particular, “no `p^4`” means only the stated ranges
`0<=j<=40` and `0<=j<=58`.

For completeness, define the residual determinant function on a branch by

```text
F(j)=det(B_j)/p mod p.
```

Interpolation over all residues gives the following data for the unique
degree-`<p` polynomial representing this finite function:

```text
Q=5, start 8:  j=15, F'(j)=0, det(B)/p^2=20 mod 41.
Q=7, start 4:  j=55, F'(j)=11, det(B)/p^2=7 mod 59.
Q=7, start 32: j=52, F'(j)=39, det(B)/p^2=55 mod 59.
```

The formal next digits obtained from the two `Q=7` representatives are 53
and 47.  They are not Katz-disc Hensel digits.  Values on `F_p` do not
determine an analytic derivative: adding `X^p-X` changes the derivative by
`-1` modulo `p` without changing any sampled value.

The stronger necessary continuity test fails for the current recurrence
basis.  An integral analytic matrix in the coordinate `s` must satisfy

```text
B(s+59)=B(s) mod 59.
```

For the branches starting at 4 and 32, the raw matrices violate this in
1223 and 1226 of 2304 entries, respectively.  Even the residual determinant
values change from `(54,23)` and `(30,39)` at `s,s+59`.  At the two observed
roots, direct same-residue raw divided differences give

```text
start 4,  j=55: G=7,  H_raw=31, formal digit=15;
start 32, j=52: G=55, H_raw=34, formal digit=14.
```

These digits also are noncanonical because the raw gauge fails the analytic
continuity test.  No weight-disc Hensel digit is presently certified.

Across weights, multiplication by the Hasse invariant gives a natural map
only after reduction modulo `p`.  Comparing the primitive defect lines on
higher Bockstein pages requires a chosen integral Hasse lift and a compatible
Gauss--Manin/Cartier gauge.  The present matrices do not supply that
transition, so the repeated Smith types alone do not form a coherent
inverse system.

The fixed multiplier `-64` is not the obstruction.  Modulo 59 it is the
declared `H^3` multiplier, and replacing it by `-64+59u` changes each high
divided row by `-u` times its corresponding low row.  This is a
determinant-one lower unitriangular transformation.  Since analytic
invertible gauges would preserve the failed `s -> s+59` congruence, they
cannot repair the recurrence packet lattice.  The missing theorem must
instead reconstruct the matrix in one Katz--Mahler/Eisenstein--Iwasawa
lattice, or provide a noninvertible elementary modification with an
explicitly controlled torsion cone, together with a primitive rank-one
residual subquotient over that complex.
