# Cross-diagonal second Bockstein fan at the first additive overrun

Date: 2026-11-28

## 0. Verdict

For the literal ordinary-derivative endpoint problem, set

```text
y=e^z-1,                 v=z/y=log(1+y)/y.
```

The old finite-difference/log-Toeplitz columns are `y^k z^r =
y^(k+r)v^r`, with `0<=k<M` and `0<=r<q`.  At the first row beyond the
known additive zero range there is an exact two-diagonal contraction.

Assume

```text
q>=2,                    M>=q,                      T=M+q.       (0.1)
```

Define two highest finite differences on adjacent total-order diagonals:

```text
R0=y^(M-1)(v-1)^(q-1),
R1=y^M v(v-1)^(q-2).                                      (0.2)
```

Both are integral combinations of old columns.  Their leading terms have
the same total degree `M+q-2` and opposite ratio `-2`, so the second-layer
combination

```text
Q=R1+2R0                                                   (0.3)
```

cancels that complete layer.  The next coefficient is

```text
Q = (-1)^(q-2) z^(M+q-1)/(3*2^(q-1)) mod z^(M+q).          (0.4)
```

Every new endpoint column `E_i=y^M z^i`, `0<=i<q`, first reduces on its
own diagonal to a tail whose only retained coefficient is

```text
Tail_i = z^(M+q-1)/2^(q-1-i) mod z^(M+q).                  (0.5)
```

Consequently

```text
Tail_i = (-1)^(q-2) 3*2^i Q mod z^(M+q),                  (0.6)
```

an **integer** old-column combination.  Hence the old and augmented literal
jet lattices are equal, not merely equal after tensoring with `Z_2`:

```text
L_M(q,M+q)=L_(M+1)(q,M+q),          M>=q.                  (0.7)
```

For `(q,M,T)=(6,6,12)`, this gives the requested explicit certificate
`Q=z^11/96 mod z^12`; the six multipliers are `3,6,12,24,48,96`.

```text
TWO_DIAGONAL_SECOND_BOCKSTEIN_FAN:                PROVED
FIRST_ADDITIVE_OVERRUN_ENDPOINT_EQUALITY:          PROVED
PROTOTYPE_6_6_12_LITERAL_JET_EQUALITY:             PROVED
FACTOR_THREE_SOURCE:                               LOGARITHMIC_QUADRATIC_CARRY
GENERAL_THREEFOLD_REDUNDANCY_ODDNESS_THEOREM:      OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. Same-object and integrality check

The finite-difference transform of the literal ordinary-derivative jet
matrix is an integral unimodular column operation and produces the columns
`y^k z^r`, up to the common factorial row factors in both the old and
augmented systems.  Equations (0.2)--(0.6) use only integer combinations of
those columns.  Therefore multiplying every coefficient row by its common
factor preserves the relations.  No divided-power lattice is substituted,
and no denominator in (0.4) is inverted: (0.4) is multiplied only by the
integer in (0.6) before it is used as a lattice relation.

Expanding (0.2) shows this directly.  In `R0`, the powers of `v` are
`0,...,q-1` and their node powers are `M-1-r`; these lie in `[0,M-1]`
because `M>=q`.  In `R1`, the powers are `1,...,q-1` and the node powers
are `M-r`, again in `[0,M-1]`.  The binomial coefficients are integers.

## 2. The two-dimensional carry

Write

```text
v-1=-y/2+y^2/3+O(y^3).                                (2.1)
```

Both `R0` and `R1` begin in degree `N=M+q-2`.  Their leading coefficients
are respectively `(-1/2)^(q-1)` and `(-1/2)^(q-2)`, proving cancellation
in (0.3).  To compute the next `z` coefficient, use

```text
[z^(N+1)]y^N=N/2.                                    (2.2)
```

The contribution from (2.2), the linear coefficient `-1/2`, and the
quadratic coefficient `1/3` in (2.1) simplifies to

```text
[z^(N+1)]Q=(-1)^(q-2)/(3*2^(q-1)).                   (2.3)
```

The cancellation first occurs within each diagonal (the powers of `v` in
`R0` and `R1`) and then between the two residuals.  It is therefore a
genuine two-dimensional, second-Bockstein move.  The factor `3` is the
denominator carried by the quadratic logarithmic term; in divided-power
coordinates this is the same second carry encoded by the first two odd
coefficients of `log(1+y)` modulo 2.

## 3. Contracting every endpoint

For an endpoint `E_i=y^(M+i)v^i`, put `s=q-1-i`.  Since `M>=q`, all
same-diagonal powers `v^(i+1),...,v^(q-1)` are old.  The geometric identity

```text
v^i = v^(i+1) sum_(a=0)^(s-1)(1-v)^a + v^i(1-v)^s  (3.1)
```

has an integral old part.  Its tail begins in degree

```text
M+i+s=M+q-1=T-1.                                    (3.2)
```

Since `1-v=y/2+O(y^2)`, truncation modulo `z^T` gives (0.5).  Dividing
(0.5) by (0.4) only as an equality of rational coefficients gives the
integer ratio `(-1)^(q-2)3*2^i`.  Substitution into (3.1) proves (0.7).

This is a contracting homotopy for the first overrun layer: the first
diagonal differential leaves the tails (0.5), and `Q` contracts all of them
at the second layer.

## 4. Exact prototype

For `(q,M,T)=(6,6,12)`,

```text
R0=y^5(v-1)^5,
R1=y^6 v(v-1)^4.
```

Through degree 11,

```text
R0=-z^10/32-5z^11/96,
R1= z^10/16+11z^11/96,
R1+2R0=z^11/96.                                     (4.1)
```

Thus the previously unexplained Smith oddness has an explicit integral
column certificate.  Direct Smith computation also shows the complete
invariant-factor lists agree:

```text
[1,1,1,1,2,2,2,2,8,24,24,24]                       (4.2)
```

for both six and seven nodes.

## 5. Boundary of the result

The contraction proves exactly one row beyond `T<=M+q-1`, under
`M>=q`.  The missing `M=q-1` boundary is not covered: there `R0` would
require the nonexistent old column with node power `-1`.  It does not yet
iterate through an arbitrary number of overrun layers.  At the next row,
cubic and mixed logarithmic coefficients enter,
and a wider fan must be coupled.  Therefore this theorem supplies a real
cross-diagonal differential and a base case for a recursive complex, but it
does not by itself prove the general threefold condition.

## 6. Reproduction

Run

```powershell
python computations/check_t4_cross_diagonal_second_bockstein_fan.py
```
