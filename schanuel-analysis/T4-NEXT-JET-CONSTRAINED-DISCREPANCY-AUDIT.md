# Next-jet constrained-discrepancy audit

Date: 2026-11-28

## 0. Verdict

Vector balancing is a plausible construction language for the next-jet gate,
but the standard theorems do not prove that gate.  The exact object that has
to be bounded is an **integral affine-fibre lift gauge**, not ordinary
homogeneous discrepancy.

This audit concerns an intrinsically or adaptively anchored boundary block.
At the conservative corpus cutoff `T_cons=floor(U/(2 log U))`, Cauchy
integrality forces an additional collar longer than `r`, so the displayed
next-jet map is identically zero.  No discrepancy theorem can repair that
choice of anchor.

```text
BANASZCZYK / GRAM--SCHMIDT HOMOGENEOUS SIGNING:  INSUFFICIENT
REAL PARTIAL COLORING INSIDE ker(J):              LEAVES AN INTEGRAL REPAIR
CONTINUOUS QUOTIENT WIDTH OF J(K):                INSUFFICIENT
DISCRETE AFFINE-FIBRE SUCCESSIVE-MINIMUM GATE:    EXACT
UNIFORM CONSTRAINED RIGHT-INVERSE BOUND:          OPEN
(NJ_r) AT CONSERVATIVE T_cons:                    FALSE, RANK ZERO
(NJ_r) AT AN ADAPTIVE BOUNDARY:                   OPEN
SCHANUEL PROVED:                                  FALSE
```

## 1. Exact discrete quotient formulation

Let `Lambda` be the actual coefficient lattice, let `K` be the symmetric
Roy-short body (including every coefficient and analytic constraint), and let

```text
J: Lambda -> Z^r
```

be the block of next jets `b_T,...,b_(T+r-1)`.  Here `T` is henceforth a
declared boundary anchor outside the known forced-zero collar, not the
conservative lower cutoff.  Put

```text
S_K = span_Q(Lambda intersect K),
Y   = J(Lambda).
```

Then the next-jet statement is exactly

```text
(NJ_r) <=> rank_Q J(S_K)=r.                         (1.1)
```

Equivalently, define the discrete affine-fibre gauge

```text
rho_K(y)=inf{t>=0 : there is x in Lambda intersect tK with Jx=y},
```

with `rho_K(y)=infinity` if the fibre is empty.  Then

```text
(NJ_r) <=> span_Q{y in Y : rho_K(y)<=1}=Y_Q.         (1.2)
```

This is the correct quotient object.  In general it is not the Minkowski
functional of the continuous image `J(K)`, because a real lift in `K` need
not have an integral lift in the same body.

The smallest exact sufficient theorem is therefore:

### `RoyNextJetConstrainedRightInverse`

There are independent `y_1,...,y_r in Y` and integral lifts `x_j in Lambda`
such that

```text
J x_j=y_j,       x_j in K.                           (1.3)
```

It is not necessary that the `y_j` form a primitive basis of `Y`; rational
independence suffices for `(NJ_r)`.  This distinction avoids charging an
unneeded full Smith-basis construction.

## 2. Why continuous quotient geometry is not enough

Full dimension or large width of `J(K)` does not imply (1.2).  For example,
take

```text
Lambda=Z^r,  J=I_r,  K=[-a,a]^r,  0<a<1.
```

The continuous image `J(K)` is full-dimensional and has positive width in
every direction, while `Lambda intersect K={0}`.  Thus `J(S_K)=0`.

The polar identity

```text
(J K)^o={eta : J^t eta in K^o}                       (2.1)
```

is useful for real quotient widths, but cannot by itself bound `rho_K`.
One additionally needs an integral affine-fibre theorem, a saturation
statement, or a covering estimate for the kernel lattice in the relevant
cosets.

## 3. What a constrained partial coloring actually leaves

Suppose a real partial-coloring walk starts at a feasible `x_0` and uses only
directions in `ker_R J`.  Then `Jx=Jx_0` is preserved exactly.  Intersecting
`ker_R J` with the free-coordinate subspace shows the elementary stopping
rule:

```text
if more than r coordinates remain free, a nonzero feasible direction exists.
```

Consequently a generic edge walk can freeze all but at most `r` coordinates.
It does **not** normally freeze the last `r` coordinates.  Turning the final
point into an integral vector requires solving an `r`-coordinate correction
system.  If `P` is the corresponding `r x r` pivot block of `J`, the repair
has denominators and height governed by the Smith data of `P`.

Thus the constrained walk does not remove the arithmetic gate.  It factors it
as

```text
real low-discrepancy affine walk
       + selected-pivot integral repair.             (3.1)
```

This factorization can still be useful: the walk may reduce the analytic
cost before the repair.  To close `(NJ_r)`, however, one must prove that some
reachable pivot has subcritical inverse/Smith height and that the repair does
not destroy Roy shortness.  Restricted invertibility over `R` alone does not
give that conclusion.

## 4. Why standard vector balancing does not supply rank r

Banaszczyk-type vector balancing and the Gram--Schmidt walk produce one
signing with a small homogeneous discrepancy vector.  Applied repeatedly,
their outputs may all lie in `ker J`; small discrepancy supplies neither
anti-concentration of `Jx` nor independence of several `Jx` values.

Adding `M J` as high-penalty rows to an analytic observation matrix does not
force exact constraints through the standard column-normalized theorem.  The
column norm, and hence the discrepancy bound, scales by the same factor `M`.
After division by `M` there is no automatic error below `1/2`, so integrality
cannot round the jet error to zero.

Linear discrepancy is closer in form: it rounds a prescribed fractional
point while controlling a matrix image.  But an application here still needs
either

1. exact preservation of `Jx=y`, or
2. a jet error strictly below one lattice unit after all normalizations.

Neither follows from the general theorem without special structure of the
literal jet matrix.

## 5. A viable theorem interface

Let `A_an` collect the normalized analytic observations defining the Roy body.
A useful new theorem would have the following form.

### `IntegralAffineFibreBalancing(J,A_an)`

For an explicitly specified rank-`r` target lattice `Y_0 subset J(Lambda)`,
there are independent `y_1,...,y_r in Y_0` and `x_j in Lambda` satisfying

```text
Jx_j=y_j,
||A_an x_j|| <= epsilon_N,
||x_j||_box <= H_N,                                  (5.1)
```

where `epsilon_N` and `H_N` are the actual subcritical Roy bounds.

There are three plausible suppliers for (5.1), each with a separate missing
clause:

| supplier | useful part | missing clause |
|---|---|---|
| subspace partial coloring | preserves a real affine constraint and controls analytic discrepancy | integral completion of the last `r` coordinates |
| linear discrepancy / rounding | starts from a prescribed fractional lift | exact jet preservation with subcritical normalized error |
| kernel-lattice transference | controls integral points in an affine coset | a projected-slope bound for the actual anisotropic Roy kernel |

The third item is the same arithmetic content already exposed by the
same-lattice projected-slope and discriminant-class audits.  Discrepancy
theory can reorganize that content but cannot presently eliminate it.

## 6. Consequence for the active program

The failed one-affine-box pigeonhole estimate should not be replaced by an
unconditioned random-signing claim.  The next useful experiment is narrower:

1. choose a candidate jet pivot or target lattice from the actual
   overcomplete Hermite pool;
2. run the analytic balancing only in its exact affine fibre;
3. compute the final pivot Smith height and analytic repair cost;
4. test whether overcompleteness permits selecting `r` independent fibres
   with uniformly subcritical repair.

This connects vector balancing to `(NJ_r)` without losing the integer-height
owner.  Until step 4 is proved uniformly, `(NJ_r)` remains open.

## 7. Primary literature boundary

The relevant general results are the Gram--Schmidt walk of
[Bansal--Dadush--Garg--Lovett](https://arxiv.org/abs/1708.01079),
partial-coloring/edge-walk methods such as
[Lovett--Meka](https://arxiv.org/abs/1203.5747), and
[linear discrepancy](https://arxiv.org/abs/2008.00044) as worst-case
fractional rounding.  Their role here is limited to the real balancing or
rounding component described above; none of their standard statements
includes the literal integral affine-fibre and rank-`r` conclusion (1.3).
