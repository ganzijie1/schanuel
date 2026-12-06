# Odd-degree banded Hilbert--Burch comparison

## 1. Homogeneous Sylvester generators

Let `L=2k+1` and homogenize the odd-checkerboard polynomials of note 216 by
replacing each integer root `q` by `qt`.  Write the resulting degree-`2k`
forms as

```text
G_0,G_1,...,G_k.                                             (1.1)
```

They generate the saturated projective checkerboard ideal.  This follows
from Theorem 2.1 and the odd-`L` resolution (4.1) of note 216: they form all
minimal generators, and the common zero scheme has the already computed
checkerboard Hilbert function.

Put

```text
ell_h=2h r+(L-2h)s-L(2h+1)t.                                (1.2)
```

## 2. A banded syzygy matrix

The first column has only two nonzero entries:

```text
H_(0,0)=-(s-t)ell_1,
H_(1,0)=(r-3t)(r-(2L-1)t).                                  (2.1)
```

For `1<=h<=k-1`, column `h` is supported in rows `h-1,h,h+1`.  Set

```text
R_h=(r-(2h+3)t)(r-(2L-1-2h)t),                              (2.2)

S_1=4L/(L-2)^2 (s-t)^2,                                     (2.3)

S_h=(2h/(L-2h))^2
    (s-(2h-1)t)(s+(2h-3)t),       h>=2,                      (2.4)
```

and define the middle quadratic by exact division

```text
M_h=-(S_h G_(h-1)+R_h G_(h+1))/G_h.                         (2.5)
```

### THEOREM 2.1 -- BANDED HILBERT--BURCH MATRIX

The quotient in (2.5) is a homogeneous quadratic polynomial.  The matrix
`H` with column zero (2.1) and columns

```text
(...,S_h,M_h,R_h,...)^T                                     (2.6)
```

is a Hilbert--Burch matrix of the odd proper checkerboard.

### Proof

For (2.1), cancel the common middle products in the factorizations of
`G_0` and `G_1`; the displayed identity is immediate.

For (2.5), both summands in the numerator are divisible by every `r`-root
factor and every `s`-root factor of `G_h`: (2.2) restores the two `r`
endpoints removed in passing to `G_(h+1)`, while (2.3)--(2.4) restore the
two new `s` endpoints.  Modulo the remaining linear factor `ell_h`, direct
substitution

```text
r=[-(L-2h)s+L(2h+1)t]/(2h)                                  (2.7)
```

makes the two terms cancel.  For `h=1` this gives the coefficient
`4L/(L-2)^2`; for `h>=2` it gives `(2h/(L-2h))^2`.  Thus `G_h` divides the
numerator.  Degree counting makes the quotient quadratic.

Every column is a syzygy.  At `t=0` the first column and the successive
three-term columns have distinct last nonzero rows and nonzero `r^2`
coefficients, so the `k` columns are independent.  Note 216 proves that the
minimal resolution has exactly `k` quadratic syzygies.  Hence these columns
are the full first-syzygy module, and Hilbert--Burch gives the claim. QED.

The even checkerboard for odd `L` follows by the affine reflection

```text
(s,r,t) -> (r-Lt,s+Lt,t),                                   (2.8)
```

which exchanges the two checkerboards and preserves total degree.

## 3. Jacobi specialization

At `t=0`, (2.5) becomes a three-term quadratic recurrence.  Its outer
coefficient ratio is

```text
(2h/(L-2h))^2,                                              (3.1)
```

apart from the normalized first boundary column.  The product of the
corresponding endpoint pivots is exactly the central-binomial determinant
of note 216.  Thus the previously conjectural Hahn/Jacobi band is the
special fibre of the explicit projective Sylvester resolution.

## 4. Exact remaining second-block map

On either frequency chart, an *external* tensor product of `H` with the
free second-block summand would preserve exactness.  The actual Appell chart
is not yet known to be that external tensor product: its amplitude and
frequency factors share the radial cone coordinate.  Therefore note 87's
strictness for the full rectangle does not automatically descend through
the checkerboard quotient.  Claiming odd-degree observability from formal
tensor exactness would simply restate the missing Tor-vanishing step.

Theorem 2.1 nevertheless replaces that abstract step by one explicit
complex.  Let `Phi_low(H)` be the matrix obtained by applying the lower
chart Appell comparison to every quadratic entry of `H`, and define
`Phi_up(H)` by reflection (2.8).

### REDUCTION 4.1 -- ODD SECOND-BLOCK TOR TEST

For odd `L>=3`, `PROPER-RECTANGLE SECOND-BLOCK COMPARISON` is equivalent to
exactness, in the paired total degrees, of

```text
Phi_low(H) on P_B(v)K[u,v]_(<B),
Phi_up(H)  on P_B(u)K[u,v]_(<B).                            (4.1)
```

There is no map between the two complexes before degree `2B` by note 86.
Each column in (4.1) has support on at most three adjacent Sylvester layers,
and its outer entries are the explicit split quadratics (2.2)--(2.4).

### Proof

Theorem 2.1 supplies the complete Rees resolution, so applying the chart
comparison computes the relevant derived tensor product.  Its positive
homology is exactly the possible checkerboard Tor.  Note 86 splits the
frequency ideal into the two chart summands with no intersection term, and
(2.8) identifies their amplitude resolutions.  Hence the original mapping
cone is acyclic exactly when the two complexes in (4.1) are acyclic. QED.

Thus the unknown odd-degree comparison is no longer an unspecified Rees
chain map: it is the nonvanishing of a banded quadratic Jacobi complex.
Even `L` additionally requires the analogous matrix with its single
degree-`L` generator or syzygy from (4.2)--(4.3) of note 216.

The exact symbolic check

```text
tools/verify-odd-checkerboard-hilbert-burch.py
```

verifies (2.1)--(2.5) directly for any requested odd degree.
