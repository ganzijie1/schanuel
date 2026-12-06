# 984. The literal Katz--Pade flag is not a period map

## Status

`BARRIER` for the literal full-flag realization proposed in Note 981.
The quotient Pade flag fails Griffiths transversality already in rank three.
The rank-two selected real flag also fails the natural pure polarization
test.  Exponential twists do exist in irregular Hodge theory, but the
available irregular objects are not period maps covered by the pure or
mixed Hodge Ax--Schanuel theorems and do not contain the Katz Gram
realization.

This note does not rule out a new geometric family whose full period matrix
has the quotient Pade matrix only as an associated-graded symbol or a minor.
Such a family would have to add horizontal correction terms and a compatible
crystalline realization.

## 1. The quotient Pade matrix

Let

```text
T_n(x)_(i,j)=x^(j-i)/(j-i)!       if j>=i, else 0,
E_n(i,j)=(-1)^(i-j) binom(i,j)    if i>=j, else 0.       (1.1)
```

The rank-`r` quotient matrix of Notes 975--978 is

```text
P_r(x)=[T_(2r)(x)(T_(2r)(x)E_(2r))^(-1)]_(first r rows,last r columns).
                                                               (1.2)
```

It is an invertible rational matrix for `x!=0`.  Notes 977--978 prove strong
sign regularity of all its minors in a small positive chamber.  Sign
regularity, however, is not the horizontality condition for a period map.

## 2. The rank-three Griffiths obstruction

Take `r=3` and write the columns of `P_3` as `v_0,v_1,v_2`.  Interpret the
natural ordered full flag as

```text
F^2=<v_0> subset F^1=<v_0,v_1> subset C^3.             (2.1)
```

For Hodge numbers `(1,1,1)`, Griffiths transversality requires

```text
dF^2/dx subset F^1,
```

and hence

```text
det[v_0,v_1,v_0']=0.                                   (2.2)
```

Direct exact calculation from (1.2) gives instead

```text
det[v_0,v_1,v_0']
 =x^15(x^3-18x^2+90x-120)/7464960.                     (2.3)
```

This is nonzero as a rational function and is nonzero near the positive
cusp.  More strongly, for every permutation `(a,b,c)` of `(0,1,2)`,

```text
det[v_a,v_b,v_a'] !=0.                                  (2.4)
```

Thus no ordering of the three quotient channels makes their coordinate full
flag horizontal.

The obstruction is intrinsic to the flagged curve.  A constant change of
the ambient flat basis multiplies (2.2) by its determinant.  Changing the
adapted frame by an upper-triangular matrix does not change the subspaces
`F^2,F^1`, so it cannot turn the nonzero second fundamental form (2.3) into
zero.  Consequently the literal `P_3` full flag is not the period flag of a
weight-two polarized VHS with Hodge numbers `(1,1,1)`.  The same calculation
also rules out a full-flag VMHS presentation whose successive Hodge levels
have the adjacent-step Griffiths condition used in (2.2).

This is stronger than a monodromy objection: it fails on a simply connected
small disk, before admissibility, integral monodromy, or boundary behavior
is considered.

## 3. The rank-two polarization boundary

For `r=2`, the first quotient column is

```text
v(x)=(x^4(x-3)/12, x^3(x-4)/4)^t.                      (3.1)
```

At positive real `x` it spans a real line.  With the standard symplectic
polarization

```text
J=[0 1;-1 0],
```

a weight-one Hodge line must satisfy

```text
i conjugate(v)^t J v>0.                                 (3.2)
```

For (3.1), the left side is zero.  Hence the literal rational comparison
frame lies on the boundary of the rank-two period domain, not in it.  The
same is true of the second column.

Unlike the rank-three result, this rank-two observation depends on using the
literal rational comparison frame: a constant complex enlargement could
move a local line into a period domain.  Such an enlargement does not repair
the rank-three determinant obstruction, and it would require new integral
and arithmetic comparison data.

A rank-two mixed-Tate extension can have a real extension coordinate, and
its Griffiths condition is automatic.  It nevertheless carries only one
unipotent extension parameter.  It cannot realize the all-rank middle
exterior Katz flag or identify its weakly special loci with integer
characters in the original exponential coordinates.

## 4. The closest irregular exponential object

There is a genuine irregular connection containing the desired exponential
factor.  On the affine line take

```text
E^x direct-sum E^(-x),
nabla=d+diag(dx,-dx),
Q=[0 1;1 0].                                             (4.1)
```

The pairing `Q` is flat, and a fundamental solution matrix is

```text
diag(exp(-x),exp(x)).                                    (4.2)
```

Adding a trivial summand gives a rank-three example.  Exponential twists of
mixed Hodge modules carry irregular Hodge filtrations in the theories of
Sabbah and Yu.  See:

- C. Sabbah and J.-D. Yu, *On the irregular Hodge filtration of
  exponentially twisted mixed Hodge modules*,
  <https://arxiv.org/abs/1406.1339>;
- C. Sabbah, *Irregular Hodge theory*,
  <https://arxiv.org/abs/1511.00176>.

This does not realize Notes 960--982.  The period matrix (4.2) is diagonal,
not `P_r`; it has no binomial-moment Gram block, no permutation packet, and
no middle Newton tail.  Its polarization belongs to the irregular
twistor/Stokes formalism rather than to an integral graded-polarized period
domain of the kind used by existing Hodge Ax--Schanuel theorems.

The currently applicable Ax--Schanuel results assume an actual admissible
integral graded-polarized VHS or VMHS:

- B. Bakker and J. Tsimerman, *The Ax--Schanuel conjecture for variations
  of Hodge structures*, <https://arxiv.org/abs/1712.05088>;
- Z. Gao and B. Klingler, *The Ax--Schanuel conjecture for variations of
  mixed Hodge structures*, <https://arxiv.org/abs/2101.10938>;
- K. C. T. Chiu, *Ax--Schanuel for variations of mixed Hodge structures*,
  <https://arxiv.org/abs/2101.10968>.

These theorems do not supply an Ax--Schanuel statement for the irregular
connection (4.1).

## 5. The Katz Gram is not yet a second realization

Note 960 gives the exact local identity

```text
K_r=D_r G_r D_r,
D_r=diag(7^i i!),                                      (5.1)
```

where `G_r` is a binomial-moment Gram matrix.  This is a valuable integral
factorization, but it is not by itself a crystalline or etale realization
of the complex quotient flag.  In particular, the construction presently
has no common rational local system, Frobenius, weight filtration,
comparison isomorphism, or flat polarization.  Even `det G_r!=0` remains an
explicit condition in Note 960.

There is also a quick warning against reading the integers

```text
e_i=i+v_7(i!)                                           (5.2)
```

as the slopes of one pure polarized self-dual realization.  Such slopes
would have to be symmetric about a common mean after a Tate twist.  At
`r=8`,

```text
(e_0,...,e_7)=(0,1,2,3,4,5,6,8),                       (5.3)
```

whose opposite pair sums are `8,7,7,7`, not a constant.  Thus the literal
pure self-dual interpretation is impossible.  A mixed interpretation is
not excluded abstractly, but it would require an explicit weight filtration
and polarizations on its graded pieces.  Neither is present in the current
Katz--Pade packet.

## 6. Artificial enlargements do not close the bridge

One can embed an arbitrary holomorphic matrix curve into a larger period
domain after adding dual copies, symmetrizing blocks, or restricting to a
small analytic disk.  Such a construction does not establish
`PERIOD-FLAG REALIZATION` in the sense required by Note 981.  It must also:

1. be algebraic and admissible over the arithmetic base;
2. recover the quotient Pade Schubert coordinates from one horizontal
   period map;
3. carry an integral lattice and graded polarizations;
4. have a compatible `7`-adic realization whose normalized middle exterior
   degree is the Katz surplus; and
5. transport Hodge weak specialness to a nonzero integer character in the
   original additive--multiplicative coordinates.

An artificial local embedding proves none of items 2--5 and may have a
Mumford--Tate group unrelated to the exponential graph.

## Verdict

`PROVED BARRIER`: the literal quotient-Pade full flag violates Griffiths
transversality in rank three for every column ordering.

`POINTWISE WARNING`: the literal rank-two real flag is not a polarized pure
Hodge point.

`AVAILABLE BUT INSUFFICIENT`: exponential irregular Hodge modules provide
`exp(+-x)`, but not the Katz--Pade period flag and not an Ax--Schanuel exit.

`NOT YET A REALIZATION`: the Katz binomial Gram is a local arithmetic
presentation, not a proven `7`-adic companion of the quotient-Pade object.

`MINIMAL VIABLE REPLACEMENT`: construct a geometric Gauss--Manin or normal-
function family whose full horizontal period matrix repairs (2.3), with
`P_r` appearing only as a controlled minor or associated-graded symbol, and
construct its compatible crystalline companion.  Without those additions,
Bridge B of Note 981 is not available.

## Machine check

`tools/check-period-flag-rank3-obstruction.py` constructs `P_2` and `P_3`
from (1.1)--(1.2), verifies (2.3), checks all six column orders in (2.4),
and verifies the rank-two real-polarization boundary calculation.
