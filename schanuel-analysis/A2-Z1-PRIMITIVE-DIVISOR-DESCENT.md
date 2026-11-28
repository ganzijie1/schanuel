# A=2, z=1: primitive-divisor descent for the first Darboux factor

Date: 2026-11-26

## 0. Outcome

Write

```text
D_n(i,j)=(i-j)/(2^(i-j)-1)  (i!=j),   D_n(i,i)=0,
0<=i,j<n.
```

The first factor `C=[J,T]` in
`A2-Z1-LEADING-EXPONENTIAL-VANDERMONDE.md` is diagonally similar to
`D_n`.  A balanced primitive-divisor reduction proves

```text
det C != 0 for every n>=2.                              (0.1)
```

This closes the odd-order gap left in that note.  A second, one-corner
descent is also recorded because it exposes useful finer arithmetic, but
its tempting unit-minor shortcut fails at `n=15`, `p=43`.

## 1. Symmetric Toeplitz form

Put `S=diag(2^(-i/2))`.  Directly from

```text
D_n(j,i)=2^(i-j) D_n(i,j)
```

one obtains the real symmetric Toeplitz matrix

```text
(S^(-1) D_n S)_(i,j)
 = (i-j)/(2^((i-j)/2)-2^(-(i-j)/2))   (i!=j),
 = 0                                   (i=j).             (1.1)
```

This is useful for spectral work, but it does not by itself prove
nonsingularity.  In fact its inertia changes with `n`; positivity of the
associated nonzero-diagonal kernel cannot be substituted for the required
zero-diagonal statement.

## 2. Balanced primitive-divisor certificate

We first prove (0.1).  For `n>=4`, choose

```text
d=floor(n/2),                    if floor(n/2)!=6,
d=5,                             if n=12 or n=13.        (2.1)
```

Then

```text
2d <= n <= 3d.                                          (2.2)
```

Bang--Zsigmondy gives a primitive prime divisor `p` of `2^d-1`: its only
relevant exponent exception is `d=6`, which is exactly why (2.1) uses
`d=5` at `n=12,13`.  Put

```text
e=v_p(2^d-1),    u=(2^d-1)/p^e.
```

The order condition `ord_p(2)=d` implies `d | p-1`; in particular `p` is
odd and neither `d` nor `2d` is divisible by `p`.

Every entry of `p^e D_n` is `p`-integral.  Its reduction modulo `p` is zero
unless `d` divides `i-j`.  If `i-j=ell d`, where `ell` is one of
`+/-1,+/-2`, lifting the exponent and reducing the geometric quotient give

```text
p^e (ell d)/(2^(ell d)-1) = d/u (mod p).                (2.3)
```

The same formula for negative `ell` follows either directly or from
`D(j,i)=2^(i-j)D(i,j)`.

Order the indices by their residue modulo `d`.  By (2.2), every residue
class has size `s=2` or `s=3`.  Equations (2.2)--(2.3) therefore give the
block diagonal reduction

```text
p^e D_n = direct_sum_r A (J_(s_r)-I_(s_r))  (mod p),
A=d/u != 0 (mod p),       s_r in {2,3}.                 (2.4)
```

Here `J_s` is the all-ones matrix.  Since

```text
det(J_s-I_s)=(-1)^(s-1)(s-1),                           (2.5)
```

every block in (2.4) is invertible, including the size-three block when
`p=3`.  Hence

```text
v_p(det D_n)=-ne,
det D_n != 0.                                           (2.6)
```

The two remaining sizes are direct:

```text
det D_2=-2,      det D_3=16/3.
```

This proves (0.1) for every `n>=2`.  Notice why balancing matters: it makes
all residue blocks have size two or three, so no zero singleton block can
survive in (2.4).

## 3. One-corner primitive-divisor descent

Let `m=n-1`.  Suppose that an odd prime `p` is a primitive prime divisor of
`2^m-1`, that is,

```text
ord_p(2)=m,
```

and put `e=v_p(2^m-1)`.  Since `m | p-1`, the integer `m` is a `p`-adic
unit.  For every `0<d<m`, `p` does not divide `2^d-1`.  Consequently the
only entries of `D_n` with negative `p`-adic valuation are the two corners

```text
a=D_n(0,m)=m 2^m/(2^m-1),
b=D_n(m,0)=m/(2^m-1),
v_p(a)=v_p(b)=-e.                                      (3.1)
```

Every determinant term using both corners forces the transposition
`0 <-> m`; summing all such terms gives exactly

```text
-a b det D_(n-2).                                      (3.2)
```

All terms using at most one corner have valuation at least `-e`.  It
follows that

```text
v_p(det D_(n-2)) < e
  ==> v_p(det D_n)=-2e+v_p(det D_(n-2))
  ==> det D_n != 0.                                    (3.3)
```

This is an all-order implication, not a finite-data inference.  Bang--
Zsigmondy supplies a primitive divisor for `2^m-1` for every `m>1` except
`m=6`; the exceptional target is `n=7`.  What Zsigmondy does not supply is
the strict valuation inequality in (3.3).

## 4. The unit-minor shortcut is false

A tempting strengthening of (3.3) is

```text
det D_(m-1) is a p-adic unit whenever ord_p(2)=m.        (4.1)
```

It is false.  At

```text
n=15,  m=14,  p=43,  ord_43(2)=14,
```

exact rational arithmetic gives

```text
v_43(det D_13)=1,     v_43(2^14-1)=1.                  (4.2)
```

Hence the double-corner contribution (3.2) ties the one-corner terms at
valuation `-1`; it cannot certify the determinant alone.  The full
determinant nevertheless satisfies

```text
v_43(det D_15)=-1,
43 det D_15 = -1 (mod 43).                              (4.3)
```

So `n=15` is a counterexample to the proposed proof shortcut, not a
counterexample to `det C!=0`.

There is an exact all-order finite-field model for this obstruction.  Let
`q` have order `m` in a field whose characteristic does not divide `m`, and
let

```text
V_(i,j)=q^(ij),  0<=i,j<=m-2.
```

Deleting the last row and column from the full size-`m` Fourier matrix and
using its explicit inverse gives

```text
(V^(-1))_(i,j)=m^(-1)(q^(-ij)-q^(1+i+j)).               (4.4)
```

This identity follows directly by multiplication and is valid in every
such field.  With `J=diag(0,...,m-2)` and `T=V J V^(-1)`, put
`C=[J,T]`.  For the node polynomial

```text
Pi(X)=(X^m-1)/(X-q^(-1))
```

the usual Lagrange calculation gives

```text
Z=diag(z_i),  z_i=q^i Pi'(q^i)=m/(q^i-q^(-1)),
Z^(-1) C Z = ((i-j)/(q^(i-j)-1))_(i,j),                 (4.5)
```

with zero diagonal.  Thus the residual-unit question is exactly the
invertibility of the explicit Fourier compression commutator (4.5), not an
unstructured determinant question.

For `m=14`, `p=43`, `q=2`, (4.5) has rank `12` and right null vector

```text
(22,0,3,21,2,33,0,5,21,35,24,0,1)^t  (mod 43).         (4.6)
```

The sparse-looking vector (4.6) is a concrete target for a root-of-unity
classification of the exceptional residual kernels.

The next viable arithmetic target is now precise: compute the coefficient
of `p^(-e)` in the exact four-part expansion

```text
det D_n = -a b det D_(n-2) + a A_n + b B_n + R_n,       (4.7)
```

where `A_n,B_n,R_n` are `p`-integral corner cofactors, and prove that the
first tied coefficient cannot vanish.  Formula (4.7) is also the correct
place to exploit the relation `a=2^m b` and `2^m=1 (mod p)`.

## 5. Consequences for the A2 program

The balanced certificate proves `det C!=0` in every order, while the
one-corner descent isolates finer exceptional behavior.  The remaining
open items are

```text
det E_n != 0 for every n>=3;
PBH controllability or observability for every n.
```

The second Darboux factor `E_n` is not touched by the certificate.  The
one-corner shortcut still cannot be cited without controlling its residual
valuation, even though the balanced argument now proves `det C!=0` by a
different choice of cyclotomic order.

Run

```powershell
python computations/check_a2_z1_primitive_divisor_descent.py
```

for exact checks of the similarity, the balanced block reduction, the
corner decomposition, the valuation implication on representative orders,
and the exact `n=15` obstruction.  Bounded checks in that script are
regression evidence for the displayed all-order algebra, not a replacement
for the proof in Section 2.
