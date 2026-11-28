# Once-paid factorial CommonRoy return: adaptive finite model audit

Date: 2026-11-27

## 1. Verdict

On the square operator--Vandermonde coefficient packet there is an exact
adaptive rank-one return for every nonzero selected integral polynomial.
It is stronger than the fixed `p_(0,0)` extraction.

For source coordinates `(j,i)`, `0<=j<H`, `0<=i<=A`, put

```text
c_(H,j)=3^j j! (H-1-j)!.                             (1.1)
```

There is a primitive integral row `y_(j,i)` on the returned coefficient
packet satisfying

```text
y_(j,i) J_(A,H)=c_(H,j) e_(j,i)^T.                  (1.2)
```

The multiplier is minimal for that coordinate.  Hence, after a nonzero
Roy-small coefficient vector `P` has been selected, choose any nonzero
coefficient `p_(j,i)`.  Then

```text
n(P)=y_(j,i)J_(A,H)P=c_(H,j)p_(j,i)                 (1.3)
```

is a nonzero integer.  The whole source hyperplane `p_(j,i)=0` is invisible
to this scalar return, and the induced quotient map is multiplication by
`c_(H,j)`.  Thus algebraic nonvanishing and rank-one kernel invisibility are
closed in the finite model.

All factorial and power-of-three factors can be owned once: at finite places
they are the valuations of the single integer (1.3), and at infinity they
occur through the single extraction row `y_(j,i)`.  The full moment
determinant must not be credited as an additional gain or charged again.

This does not yet close the actual CommonRoy return.  The current Roy halo is
not identified with a uniform small norm on the same returned **coefficient**
packet `J_(A,H)P`.  Smallness of selected analytic values does not imply
smallness of the adaptive coefficient functional `y_(j,i)J_(A,H)P` without
a based evaluation/Cauchy comparison of subcritical height.  In addition,
the adaptive integer (1.3) is not the fixed actual endpoint owner `a=3`;
using it as an alternative scalar consumer requires a new same-object
evaluation theorem.

```text
ADAPTIVE FACTORIAL EXTRACTION ON SQUARE PACKET        PROVED
NONZERO INTEGER FOR EVERY NONZERO PACKET VECTOR       PROVED
EXTRACTION KERNEL INVISIBLE IN RANK-ONE QUOTIENT      PROVED
FACTORIAL FINITE/ARCHIMEDEAN OWNER CAN BE ONCE-PAID   PROVED FORMALLY
FULL MOMENT SMITH DETERMINANT IS EXTRA GAIN           FALSE
ROY HALO CONTROLS SAME OUTPUT COEFFICIENT NORM         NOT PROVED
ADAPTIVE INTEGER IS FIXED COMMONROY OWNER 3            FALSE
ACTUAL SAME-OBJECT EVALUATION RETURN                   OPEN
SCHANUEL PROVED                                        FALSE
```

## 2. Coordinatewise extraction theorem

After the proved integral unitriangular row reduction, `J_(A,H)` is the
direct sum, over coefficient degrees, of moment matrices

```text
M_H[h,j]=3^j j^h.                                    (2.1)
```

Fix `j_0`.  The integral Lagrange polynomial

```text
Q_(j_0)(X)=product_(0<=r<H,r!=j_0)(X-r)              (2.2)
```

vanishes at every `j!=j_0` and satisfies

```text
|3^j_0 Q_(j_0)(j_0)|
 =3^j_0 j_0!(H-1-j_0)!
 =c_(H,j_0).                                         (2.3)
```

Composing its coefficient row with the integral inverse Leibniz reduction
gives (1.2) for every coefficient degree `i`.  The leading coefficient of
`Q_(j_0)` is one, and the resulting row is primitive.

Minimality is equally exact.  Any integral row extracting only the
`j_0`-coordinate defines an integer polynomial `Q` of degree `<H` which
vanishes at the other `H-1` integers.  Hence it is an integer multiple of
(2.2), so its value at `j_0`, including the weight `3^j_0`, is divisible by
`c_(H,j_0)`.  The triangular coefficient-degree reduction is unimodular and
does not change this minimal multiplier.

For `j_0=0`, (1.1) reduces to the known universal multiplier

```text
c_(H,0)=(H-1)!.                                      (2.4)
```

Adaptive extraction is necessary for unconditional algebraic nonvanishing:
a nonzero `P` may have `p_(0,0)=0`, while at least one coordinate
`p_(j,i)` is nonzero.

## 3. Exact finite model at A=1, H=3

Order source and target coordinates by

```text
(j,i) and (h,d), with j,h=0,1,2 and i,d=0,1.
```

The exact operator is

```text
J=
[1 0 3 0  9  0]
[0 1 0 3  0  9]
[0 1 3 3 18  9]
[0 0 0 3  0 18]
[0 0 3 6 36 36]
[0 0 0 3  0 36].                                    (3.1)
```

For the coordinate `(j,i)=(1,1)`,

```text
c_(3,1)=3,
y_(1,1)=(0,0,0,2,0,-1),
y_(1,1)J=3e_(1,1)^T.                                 (3.2)
```

Take the selected primitive direction `P=e_(1,1)`.  Its fixed constant
coefficient `p_(0,0)` is zero, so the old row returns zero.  The adaptive row
returns

```text
y_(1,1)JP=3.                                         (3.3)
```

For the integral vector `2P`, it returns `6`.  Every vector in

```text
K_(1,1)=ker(e_(1,1)^T)                               (3.4)
```

is killed after applying `J` and then `y_(1,1)`.  Since

```text
Z^6=Z e_(1,1) direct-sum K_(1,1),                    (3.5)
```

the returned cyclic quotient is literally

```text
Z --times 3--> Z.                                    (3.6)
```

There is no hidden rank-growing torsion kernel in this finite scalar model.

## 4. Once-paid finite and infinite ledger

Let `m=p_(j,i)!=0` and `n=c_(H,j)m`.  For every rational prime `ell`,

```text
v_ell(n)=j v_ell(3)+v_ell(j!)+v_ell((H-1-j)!)+v_ell(m). (4.1)
```

This is the complete finite-place ledger for the scalar integer.  Summing
with logarithmic weights gives exactly `log|n|`; no determinant of the other
`H-1` moment directions belongs to this rank-one return.

At infinity, if the returned coefficient vector `q=JP` obeys

```text
||q||_infinity<=eta,                                  (4.2)
```

then

```text
1<=|n|=|y_(j,i)q|<=||y_(j,i)||_1 eta.                (4.3)
```

The factorial multiplier in (4.1) is already present in the coefficients of
the row in (4.3).  Multiplying the right side by `c_(H,j)` again would double
charge it.

Uniformly in `j`,

```text
log c_(H,j)=O(H log H),
log(1+||y_(j,i)||_1)=O(H log H)                       (4.4)
```

for the fixed-width coefficient extraction, by the Lagrange coefficients
and integral Leibniz inverse.  Thus at the active `H=N^(33/50+o(1))`, this
single scalar row has subcritical height relative to `u=27/20`.

If one wedges `r` disjoint scalar returns, the cost becomes `rH log H` and
must be checked separately.  The present direct alternative needs only one
nonzero coordinate and one scalar return.

## 5. The exact same-object gap

Equation (4.3) is useful only if the actual Roy theorem controls the norm of
the same based coefficient vector `q=J_(A,H)P`, or supplies a based map

```text
analytic halo values --C_N--> coefficient packet q                  (5.1)
```

with

```text
log(1+||C_N||)=o(N^u).                                (5.2)
```

For example, a genuine disk supremum bound on each returned polynomial can
control its coefficients by Cauchy's inequality, but the disk radius,
normalization, coefficient basis and all factorials must be those of the
actual packet.  A finite set of point values does not control coefficients
without an interpolation inverse, whose cost was already identified as
potentially critical.

The minimal counterexample is

```text
J=diag(1,c),       P=e_2,       y=(0,1),              (5.3)
```

so `yJP=c!=0`.  An analytic halo which reads only the first coordinate sees
zero on `P`, however.  Perfect smallness of that analytic scalar says nothing
about the adaptive return.  Declaring the second coordinate small after
choosing `P` changes the evaluation object.

Adaptivity is harmless only if the predeclared Roy estimate is uniform over
all coordinatewise extraction rows, or if one proves (5.1) before selecting
the nonzero coordinate.  Otherwise the row choice depends on data outside the
controlled halo.

There is a second ownership distinction.  The integer
`c_(H,j)p_(j,i)` varies with `P` and with the selected coordinate.  It is a
perfectly valid nonzero integer for a direct `|n|<1` contradiction if (4.3)
is available.  It is not the fixed actual endpoint owner `3`, and it cannot
be substituted into an existing CommonRoy chain/product formula without a
new same-object augmentation showing that this exact scalar is the declared
consumer.

## 6. Conditional once-paid return theorem

**OncePaidFactorialCommonRoyReturn.**  Suppose the actual selected nonzero
integral vector `P_N` lies in the based square packet of `J_(A,H)`, and:

1. all coordinates of `q_N=J_(A,H)P_N`, or all adaptive rows
   `y_(j,i)q_N`, have a predeclared Roy bound `eta_N`;
2. the analytic-to-coefficient comparison proving that bound is a based
   same-object map of logarithmic height `o(N^u)`;
3. one nonzero coefficient of `P_N` is selected and the corresponding
   primitive row (1.2) is used;
4. the scalar integer `n_N=c_(H,j)p_(j,i)` is the declared product-formula
   consumer, with every valuation in (4.1) charged once and no later division
   by `c_(H,j)`;
5. `log ||y_(j,i)||_1-log eta_N^{-1}<-omega(N^u)` with a strict margin.

Then (4.3) contradicts `n_N!=0`.  The extraction kernel is invisible by
(3.4)--(3.6), and no global seven-layer Gram is used.

The present corpus supplies (1.2), the height budget and the algebraic
kernel statement.  It does not supply assumptions 1--2 on the same actual
Roy object, nor an augmentation identifying the adaptive integer with the
existing CommonRoy endpoint.  Therefore this is a sharper conditional
alternative, not a completed Schanuel proof.

## 7. Exact checker

Run

```powershell
python computations/check_t4_once_paid_factorial_commonroy_return.py
```

The checker verifies the coordinatewise minimal multipliers for several
`A,H`, the exact `A=1,H=3` model, adaptive nonvanishing, quotient-kernel
invisibility, prime-valuation accounting and the minimal same-evaluation
counterexample.

