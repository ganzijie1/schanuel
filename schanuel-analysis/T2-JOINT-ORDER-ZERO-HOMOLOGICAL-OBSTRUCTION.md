# T2 joint order-zero homological obstruction

Date: 2026-11-26

## 1. Outcome

The order-zero Schur equation separating the one-dimensional slope-one block
is exactly solvable for every `z>0`.  After that separation, the next
homological equation, which would split the square-zero block from the
zero-leading remainder, is not solvable.

The first obstruction is the constant resonant coefficient

```text
(B_0^Schur)_(1,2) = -32/5.                           (1)
```

Here the leading normal form is

```text
B_1(z)=-12z^2 E_(0,0)+E_(3,1),                      (2)
```

the square-zero block uses indices `K={1,3}`, and coordinate `2` belongs to
the seven-dimensional zero-leading remainder.  In target-row/source-column
convention, (1) is the passage `2 -> 1`.

Thus the complete actual ten-dimensional operator cannot be split, by the
standard first near-identity homological correction, into independent
slope-one, square-zero, and order-zero blocks.  The obstruction is independent
of `z`, hence uniform on every positive interval.

Current status:

```text
SLOPE-ONE BLOCK SEPARATED THROUGH ORDER ZERO;
SQUARE-ZERO/REMAINDER SEPARATION OBSTRUCTED BY -32/5;
ALL-ORDER BLOCK DIAGONALIZATION NOT OBTAINED.
```

## 2. Exact coefficient extraction

Starting from the actual joint matrix, apply the previously verified gauge

```text
G_0(e,z)=D(e)P(z).
```

For fixed `z`, write its expansion as

```text
G_0(e-2,z)^(-1)T(e,z)G_0(e,z)
   = e B_1(z)+B_0(z)+O(e^-1).                        (3)
```

The checker extracts the coefficients entry by entry from exact rational
functions.  If `n(e)/d(e)` has degree difference one, it uses

```text
[e^1] n/d = n_m/d_n,
[e^0] n/d = (n_(m-1)d_n-n_m d_(n-1))/d_n^2.         (4)
```

This avoids expanding or simplifying the entire transformed rational matrix.
Equation (2) is recovered exactly from the actual `e^1` coefficients.

## 3. Solvable slope-block Schur equation

Use a near-identity correction

```text
H(e,z)=I+X(z)/e+O(e^-2).                             (5)
```

At order zero, the transformed coefficient is

```text
B_0 -> B_0+[B_1,X].                                  (6)
```

Let `C={1,...,9}` and let `N_C` be the restriction of `E_(3,1)` to this
complement.  Since `N_C^2=0` and `-12z^2` is nonzero, the two off-diagonal
Schur equations use the invertible resolvent

```text
(-12z^2 I-N_C)^(-1).                                 (7)
```

One exact solution has the following nonzero entries:

```text
X_(0,1) = (532z^2+1)/(240z^3)
X_(0,2) = 2(2z^2+1)/(15z^3)
X_(0,3) = -5/(4z)
X_(0,5) = -(3z-2)/(12z^2)

X_(1,0) = -2(35z^2-3z+5)/(3z)
X_(2,0) = (40z^2-3z+10)/(48z)
X_(3,0) = -(40z^5-80z^4+10z^3+120z^2+3z-13)/(36z^3)
X_(4,0) = (28z^3+8z^2+3z-14)/(6z^2)
X_(5,0) = (16z^3-16z^2+3z-14)/(12z^2)
X_(7,0) = z^2/3
X_(9,0) = -z^2/3.                                  (8)
```

Substitution in (6) makes both the `0 x C` and `C x 0` blocks exactly zero.
The scalar block through order zero is

```text
-12z^2 e + 2(8z^3+87z^2-4)+O(e^-1).                (9)
```

All denominators in (7)--(8) are powers of `z`.  Therefore this Schur step
and its inverse bounds are uniform on every compact interval
`0<z_0<=z<=z_1`.

## 4. First unsolvable resonant class

After the Schur step, partition the complement into

```text
K={1,3},       R={2,4,5,6,7,8,9},
N_K = [0 0]
      [1 0].                                         (10)
```

For a correction from `R` to `K`, the homological image is

```text
X_(K,R) -> N_K X_(K,R).                              (11)
```

Every matrix in (11) has zero first row.  For the reverse block,

```text
X_(R,K) -> -X_(R,K)N_K,                              (12)
```

every image has zero second column.  These two zero rows/columns are the
cokernel projections of the homological operator.

For the actual order-zero matrix, the exact projections are

```text
first row of (B_0^Schur)_(K,R):
  coordinate 2 -> -32/5; all other coordinates -> 0,

second column of (B_0^Schur)_(R,K):
  identically zero.                                  (13)
```

The nonzero row in (13) is not in the image (11), proving (1).  An invertible
change of basis in `R`, or a leading-normal-form-preserving change in `K`,
can move or rescale this nonzero row but cannot turn it into zero.  It is the
first order-zero extension class between the nilpotent chain and the
zero-leading remainder.

This is a no-go for the proposed three-way block diagonalization by the
standard formal near-identity recursion.  It is not a claim that every more
general enlargement, ramification, or non-rational transformation is
impossible.

## 5. Slowly varying parameter connection

Let the output parameter be

```text
z_out=z+eta/e+O(e^-2).                               (14)
```

The connection generator of the explicit basis is

```text
K(z)=P(z)^(-1)P'(z),

K_(0,0)=1/z,
K_(3,0)=2/(3z^2),
K_(4,0)=-2/z,
K_(5,0)=-1/z.                                       (15)
```

At order zero, (14) contributes

```text
-eta K(z)B_1(z):

(0,0)  12 eta z,
(3,0)   8 eta,
(4,0) -24 eta z,
(5,0) -12 eta z.                                    (16)
```

All off-diagonal terms in (16) lie in the slope-column Schur sector and can
be absorbed by the already invertible equation (7).  The scalar correction
`12 eta z` remains in (9), as it should.  Crucially, (16) has no columns in
`K` or `R`, so it does not change the resonant projection `-32/5` in (13).

The exact finite connection from `z` to `z'` is the identity except for

```text
C(z',z)=P(z')^(-1)P(z),

C_(0,0) = z/z',
C_(3,0) = (z-z')(z+z')/(3z(z')^2),
C_(4,0) = -2(z-z')/z',
C_(5,0) = -(z-z')/z'.                               (17)
```

On `z,z' in [z_0,z_1]`, its nonidentity entries obey the explicit bounds

```text
|C_(0,0)-1| <= |z-z'|/z_0,
|C_(3,0)|   <= 2z_1 |z-z'|/(3z_0^3),
|C_(4,0)|   <= 2|z-z'|/z_0,
|C_(5,0)|   <= |z-z'|/z_0.                          (18)
```

## 6. Exact four-step connection identity

For arbitrary positive `z_0,...,z_4`, the checker verifies

```text
C(z_4,z_3) C(z_3,z_2) C(z_2,z_1) C(z_1,z_0)
  = C(z_4,z_0).                                      (19)
```

Thus pure basis-connection terms telescope exactly across four steps; their
bound depends only on the endpoint change through (18).  This is the correct
four-step statement available at the present stage.

Equation (19) does not make the full dynamical remainder telescope, because
the matrices `B_1`, `B_0`, and lower coefficients occur between connection
factors.  A four-difference accumulated-remainder theorem for that interlaced
product is not proved here.

## 7. Methodological boundary

The calculations above are low-order formal Schur/Newton reduction.  The
nonzero slope block is still irregular, and the extension class (1) prevents
the requested three-way block splitting at the first resonant order.
Therefore no discrete Levinson theorem is invoked.

Formal additive difference-module canonical-form theory can interpret (13)
as an extension between Newton pieces, but any use of such a theorem must
retain the actual hypotheses verified here: rational coefficients, `z>0`,
invertibility on compact positive intervals, the nonvanishing spectral gap
`12z^2`, and the explicit connection cocycle (17)--(19).

Not proved:

```text
all-order block diagonalization;
vanishing of the resonant extension after enlarging the state;
summability of the formal corrections;
the interlaced four-difference remainder estimate;
any all-B endpoint or Schanuel conclusion.
```

## 8. Reproduction

Run

```text
python computations/check_t2_joint_order_zero_homological_obstruction.py
```

The checker reconstructs the actual ten-dimensional step, extracts its first
two Laurent layers, solves the slope Schur equation, evaluates both cokernel
projections of the square-zero homological equation, and verifies the exact
finite and four-step connection identities.  It never forms the exterior
45-dimensional system.
