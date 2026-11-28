# T2 corrected three-step sign candidate and its boundary obstruction

Date: 2026-11-25

## 1. Exact actual-chain domain

Write `F_(j,e)` for the corrected ordinary transfer whose local triple is
`(e-2,e-1,e)`.  Along the Q-initial chain,

```text
e = 2(B-j)+2,
(j,e) -> (j+1,e-2).
```

Thus the ordinary three-step product is

```text
Q_(j,e)=F_(j+2,e-4) F_(j+1,e-2) F_(j,e).          (1)
```

For three colors to occur before the bottom cap one needs `j>=2` and
`e>=10`.  This is not yet sufficient for a segment of the actual chain.
Let `d=ceil(B/2)` be the defect color.  The color `d` is never ordinary; for
even `B`, color `d+1` is the special `8 -> 10` recovery and is not ordinary
either.  Hence the exact chain domain is

```text
B>=4, 2<=j<=B-4,
{j,j+1,j+2} disjoint from {d}                    (B odd),
{j,j+1,j+2} disjoint from {d,d+1}                (B even).
```

The first legal segment is `(B,j,e)=(9,2,16)`.  In particular, evaluating
(1) at arbitrary positive parameters is not by itself evidence about a
legal top-to-bottom orbit.

## 2. Uniform entry-sign candidate and exact reduction

Let

```text
l=(-,+,+,-,+,-,+,-,-,-),
r=(+,+,+,+,-,-,-,-,-,+).                         (2)
```

Every legal exact sample through `B=15` (25 segments, starting at
`(B,j,e)=(9,2,16)`) has the outer-product sign pattern (2): every entry of

```text
diag(l) Q_(j,e) diag(r)                            (3)
```

is strictly positive in those samples.  The proposed uniform statement is
that this remains true for all real `j>=2` and `e>=10`.  **That uniform
statement is not yet proved.**

There is an exact finite reduction of the proposed proof.  Let
`Delta_(e-2)=H(e-1)-H(e-2)`.  A fraction-free adjugate calculation gives

```text
M_e = P(e)/q(e),
q(e)=e(e-2)^2 (2e-3)^2
     (e^2-3e+3)(2e^2-6e+5)
     (3e^2-9e+8)(6e^2-18e+13)/746496.             (4)
```

Here `P(e)` is a `10 x 10` polynomial matrix and `q(e)>0` for `e>=6`.
Likewise, multiplying the positive color dilation `D((j+1)/j)` by
`j^3(j+1)>0` gives the polynomial diagonal matrix with weight-`w` entry

```text
j^(3-w)(j+1)^(w+1),  -1<=w<=3.                    (5)
```

After applying (4)--(5) to all three factors in (1), only a positive common
denominator has been removed.  This yields 100 explicit bivariate
polynomials of degree at most 12 in `j` and 47 in `e`.  A sufficient proof
would be: after translating `j=2+x`, `e=10+y` and multiplying entry `(i,k)`
by `l_i r_k`, all coefficients lie in `Q_(>0)`.  The implementation is

```text
python computations/t2_threestep_signed_positivity.py --symbolic
```

It uses polynomial-domain matrix arithmetic and never constructs a symbolic
rational inverse or a growing global determinant.  On the present machine,
two complete coefficient-expansion attempts exceeded five minutes before
returning a certificate.  They produced no negative coefficient, but a
timeout is not evidence of positivity.  Consequently (3) remains a
well-supported candidate, not a theorem.  Future work should run the same
check in ten independent row blocks or use exact Bernstein coefficients;
no new mathematical derivation is needed for that finite step.

## 3. Why this does not close the cap-to-bottom chain

Even if the candidate above is later certified, it will not be the missing
T2 closure theorem, for three independent reasons.

First, `l != r`.  Therefore (3) maps the standard `r`-signed vector orthant
to the `l`-signed vector orthant, while the next three-step block expects the
`r`-signed orthant again.  Consecutive blocks do not iterate as one invariant
orthant.

Second, the number of ordinary steps is not uniformly divisible by three.
Before the defect it is `d-2`.  After an odd-`B` defect it is `B-d-2`; after
an even-`B` defect and its mandatory recovery it is `B-d-3`.  Their residues
modulo three vary with `B`, so top, defect, recovery, and bottom cannot be
covered by disjoint ordinary three-step blocks without one- or two-step
remainders.

Third, T2 propagates a four-plane before the defect and a two-plane after
it.  Entrywise positivity is only an order-one statement.  At the first
legal sample `(B,j,e)=(9,2,16)`, the sign-gauged matrix (3) has 100 positive
entries, but its compounds have mixed signs:

| compound | positive | negative | zero |
|---|---:|---:|---:|
| order 2 | 1210 | 815 | 0 |
| order 4 | 21871 | 22229 | 0 |

The first negative order-two minor uses rows `(0,1)`, columns `(0,2)`; the
first negative order-four minor uses rows and columns `(0,1,2,3)`.  Hence
three-step entry positivity is not total positivity and supplies neither a
positive `wedge^4` transfer nor a positive `wedge^2` transfer.  This agrees
with the separate exact result that the actual top, defect, and bottom
Plucker states are not diagonally reorientable into one standard positive
Grassmannian.

## 4. Status and usable consequence

The corrected three-step family has a stable exact order-one sign law on all
25 legal segments through `B=15`, and its uniform extension has been reduced
to a finite bivariate coefficient check.  At present it is bounded evidence,
not an entrywise norm theorem.  Independently, the exact C2/C4 witnesses
prove that even entrywise positivity would not establish the required
Grassmann transport.  This route does **not** prove the final cap-to-bottom
pairing is nonzero, does not remove the central `4 -> 2` defect, and does not
close T2.  Any use in a full proof must add either:

1. an exterior-power cone compatible with the mixed compound signs and the
   boundary states; or
2. a direct factorization of the final cap-to-bottom scalar that permits
   the oriented-matroid mutations seen along the actual orbit.

The low-cost regression is

```text
python computations/t2_threestep_signed_positivity.py
```

and the complete compound counts in the table are reproduced with
`--full-compounds`.
