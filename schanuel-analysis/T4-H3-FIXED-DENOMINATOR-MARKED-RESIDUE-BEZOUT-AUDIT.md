# Fixed-denominator marked residue and bordered-Bezout audit

Date: 2026-11-28

## 0. Result

Put

```text
M=s^2,              N=floor(M/2),
L=M-N=ceil(M/2),    Q(z)=prod_(j=0)^(s-1)(z-j)^s.   (0.1)
```

The Cauchy--apolar model identifies the homogeneous jet kernel with

```text
H_L={n(z)/Q(z):deg n<L}.                             (0.2)
```

Give rational functions their weighted principal-part inner product

```text
<f,g>_*=sum_(j=0)^(s-1) sum_(m=1)^s
          a_(j,m)(f)a_(j,m)(g)/((m-1)!)^2.          (0.3)
```

There are two canonical rational functions:

```text
D(z)=(Q(z)-Q(s))/((z-s)Q(z)),
E(z)=(s-1)!/(z-(s-1))^s.                            (0.4)
```

`D` is the complete evaluation-at-`s` vector and `E` is the corner unit.
If `P_L` is the orthogonal projector onto (0.2), then the exact marked
objects are

```text
xi_s=P_L E,
w_s=<E,(I-P_L)D>_*=<D,(I-P_L)E>_*.                 (0.5)
```

Thus the phase in the endpoint CVP is not missing from the rational model:
for any integral solution of `A_s c=-b_s`,

```text
<xi_s,delta_s> = w_s  (mod Z).                       (0.6)
```

The large cancellation is explicit.  Let `D_*=(I-P_L)D=n_*/Q` and define

```text
R_*(z)=Q(z)-(z-s)n_*(z).                             (0.7)
```

Then

```text
deg R_*<=L,       R_*(s)=Q(s)=(s!)^s,
w_s=R_*(s-1)/((s-1)!)^(s+1).                       (0.8)
```

The minimum-norm projection therefore cancels the raw `Q(s)` contribution
and leaves one value of a degree-`L` moving polynomial.

Finally, (0.8) has an exact bordered residue-Gram determinant formula.  It
is a Bezout/subresultant-type finite determinant, but in general it is a
signed sum of products of minors, not one classical Sylvester
subresultant.  Its denominator is positive; its numerator has no proved
all-`s` sign.

```text
EVALUATION_RATIONAL_FUNCTION_D:                      PROVED
CORNER_RATIONAL_FUNCTION_E:                          PROVED
CORNER_DUAL_AS_P_L_E:                                PROVED
MARKED_WEIGHT_AS_CROSS_PROJECTION:                   PROVED
MOVING_POLYNOMIAL_R_FORMULA:                         PROVED
INTEGER_BORDERED_RESIDUE_GRAM_FORMULA:               PROVED
CLASSICAL_SINGLE_SUBRESULTANT_REDUCTION:              NOT_PROVED
W_S_POSITIVE_FOR_ALL_S_FROM_THIS_FORMULA:             OPEN
```

## 1. Principal-part isometry

For `f=n/Q`, write

```text
f(z)=sum_(j=0)^(s-1) sum_(m=1)^s a_(j,m)(f)/(z-j)^m. (1.1)
```

The Cauchy--apolar transform proved previously gives the jet vector

```text
C(n)_(j,m)=a_(j,m)(n/Q)/(m-1)!,                    (1.2)
```

where the old jet index is `r=m-1`.  Consequently

```text
<n/Q,r/Q>_*=C(n)^t C(r),                            (1.3)
```

and `C` is an isometry from the rational model to the original Euclidean
jet coordinates.  The degree condition at infinity gives

```text
ker A_s=C({n:deg n<L}).                             (1.4)
```

No extra metric comparison is being used in this report.

For later computation, put

```text
Q_j(z)=Q(z)/(z-j)^s.
```

The residue matrix `C_L`, with columns `C(z^k)`, `0<=k<L`, has the explicit
entries

```text
(C_L)_((j,m),k)
 =1/((m-1)!(s-m)!)
   [partial_z^(s-m) (z^k/Q_j(z))]_(z=j).            (1.5)
```

Thus every matrix below is an explicit rational derivative/residue matrix
depending only on `Q`.

## 2. Evaluation at `s` and the corner unit

At infinity,

```text
D(z)=1/(z-s)-Q(s)/((z-s)Q(z))
    =sum_(h=0)^(M-1) s^h z^(-h-1)+O(z^(-M-1)).     (2.1)
```

The first `M` moments of `D` are therefore `s^h`.  Under (1.2),

```text
A_s C(D)=b_s,       b_s=(1,s,...,s^(N-1))^t.        (2.2)
```

This is valid for the raw-derivative jet matrix.  Dividing row `h` and
`b_s(h)` by `h!` gives the same statement in the divided-power convention.

The only principal part of `E` is

```text
a_(s-1,s)(E)=(s-1)!,                               (2.3)
```

so (1.2) sends `E` exactly to `e_corner`.  Therefore the Euclidean
projector

```text
P_s=I-A_s^t(A_sA_s^t)^(-1)A_s                     (2.4)
```

is transported to `P_L`, proving the first formula in (0.5).

Let `d_*=A_s^t(A_sA_s^t)^(-1)b_s`.  Since `C(D)-d_*` is in the kernel and
`d_*` is perpendicular to it,

```text
C((I-P_L)D)=d_*.
```

Taking its corner coordinate gives

```text
w_s=e_corner^t d_*=<E,(I-P_L)D>_*.                 (2.5)
```

Self-adjointness of `P_L` gives the second equality in (0.5).

## 3. Exact endpoint phase

Let `c_0` be any integral endpoint-one certificate in the sign convention

```text
A_s c_0=-b_s,                                      (3.1)
```

and let `c_*=-d_*` be its orthogonal real representative.  Then
`delta_s=c_0-c_*` lies in the real kernel.  Since `xi_s=P_s e_corner` is in
the kernel,

```text
<xi_s,delta_s>
 =<e_corner-A_s^t(A_sA_s^t)^(-1)a_corner,c_0>
 =c_(0,corner)+a_corner^t(A_sA_s^t)^(-1)b_s
 =c_(0,corner)+w_s.                                (3.2)
```

The first term is integral, which proves (0.6).  In particular,

```text
dist(<xi_s,delta_s>,Z)=dist(w_s,Z).                 (3.3)
```

On any range where `0<w_s<1/2`, the phase distance is literally `w_s`.
This recovers the earlier finite exact observation without introducing a
second, unrelated phase quantity.

## 4. Moving-polynomial cancellation

Write

```text
d(z)=(Q(z)-Q(s))/(z-s),       D=d/Q.                (4.1)
```

Every element of the affine fiber `A_s c=b_s` is represented uniquely as

```text
n(z)=d(z)-h(z),       deg h<L.                      (4.2)
```

Equivalently, put

```text
R(z)=Q(z)-(z-s)n(z)=Q(s)+(z-s)h(z).                 (4.3)
```

Then

```text
deg R<=L,       R(s)=Q(s),                          (4.4)
```

and conversely every `R` satisfying (4.4) gives an element of the affine
fiber.  The continuous minimum-norm solution is the unique `n_*` orthogonal
to every numerator of degree `<L`; its `R_*` is (0.7).

At the corner,

```text
C(n_*)_corner=n_*(s-1)/((s-1)!)^(s+1).             (4.5)
```

Since `Q(s-1)=0` and `s-1-s=-1`, (0.7) gives
`R_*(s-1)=n_*(s-1)`.  Equations (2.5) and (4.5) prove (0.8).

The cancellation can now be seen before any matrix inversion:

```text
d(s-1)=Q(s),
n_*(s-1)=Q(s)-h_*(s-1),
w_s=[Q(s)-h_*(s-1)]/((s-1)!)^(s+1).                (4.6)
```

The problem is to control the signed remainder, not either large term
separately.

## 5. Bordered residue-Gram formula

Let

```text
H=C_L^t C_L,
u=C_L^t C(d),
v=(1,s-1,(s-1)^2,...,(s-1)^(L-1))^t,
F=((s-1)!)^(s+1).                                  (5.1)
```

`H` is positive definite because the principal-part map is injective on
degree-`<L` numerators.  The orthogonal projection in (4.2) has

```text
h_*(z)=(1,z,...,z^(L-1)) H^(-1)u.                  (5.2)
```

Substitution into (4.6) gives the first closed formula

```text
w_s=[Q(s)-v^t H^(-1)u]/F.                           (5.3)
```

Taking the Schur complement gives the bordered formula

```text
              det [ H    u  ]
                  [ v^t Q(s)]
w_s = ---------------------------------.            (5.4)
                 F det(H)
```

This is the requested exact residue/Bezout expression.  It exposes the
`Q(s)` cancellation and retains the marked endpoint.

The norm side is a genuinely positive quadratic Schur quantity:

```text
||xi_s||_*^2=v^t H^(-1)v/F^2
 =-det [ H   v ] / (F^2 det H) >0.                  (5.5)
       [ v^t 0 ]
```

Thus both ingredients of the earlier height obstruction now use the same
residue matrix `H`: the norm is a positive diagonal pairing, whereas the
phase weight (5.4) is an unprotected cross pairing.

There is also a basis-free mixed-minor form.  Since

```text
C_L^t E=v/F,       <E,D>_*=Q(s)/F,                 (5.6)
```

define the `M x (L+1)` matrices

```text
X=[C_L,E],       Y=[C_L,C(d)].                      (5.7)
```

Then

```text
w_s=det(X^tY)/det(C_L^tC_L)
   =sum_(|I|=L+1) det(X_I)det(Y_I)
      /sum_(|J|=L) det((C_L)_J)^2.                 (5.8)
```

The second equality is Cauchy--Binet.  The denominator is a positive sum of
squares.  The numerator is a **mixed signed sum**, not a sum of squares.
This is the precise algebraic location of the sign problem.

## 6. Integerization and subresultant boundary

All quantities in (5.4) are rational and can be converted to integer
determinants with one common denominator.  Let `kappa_s` clear the entries of
`C_L` and `C(d)`, and put

```text
C_hat=kappa_s C_L,        d_hat=kappa_s C(d),
H_hat=C_hat^t C_hat,      u_hat=C_hat^t d_hat.      (6.1)
```

Then `H_hat,u_hat` are integral and

```text
              det [ H_hat    u_hat ]
                  [   v^t       Q(s)]
w_s = ---------------------------------------.      (6.2)
                   F det(H_hat)
```

One explicit, deliberately coarse, valid choice is

```text
kappa_s=(s-1)! lcm_(0<=j<s) |Q_j(j)|^s,
|Q_j(j)|=(j!(s-1-j)!)^s.                            (6.3)
```

Indeed, Taylor recursion for `1/Q_j` shows that a coefficient through order
`s-1` has denominator dividing `Q_j(j)^s`, and `(s-1)!` clears the weight in
(1.2).  The least common denominator used computationally is usually much
smaller.

Consequences:

1. `det(H_hat)>0` is an integer.
2. The bordered numerator in (6.2) is an integer.
3. `det(H_hat)R_*(z)` is an integer polynomial.
4. The denominator of reduced `w_s` divides `F det(H_hat)`.

The residue matrix is an inverse-confluent-Hermite matrix, so its minors can
also be written as complementary confluent Vandermonde minors.  Formula
(5.8) is therefore subresultant-like.  It does **not**, without an additional
minor-summation identity, collapse to one standard Sylvester subresultant or
one classical Bezoutian.  Calling (5.4) a classical subresultant would hide
the mixed signs that are exactly the unresolved issue.

## 7. Exact small-order check

The checker evaluates all derivatives and determinants over `Q` and compares
four independent expressions:

```text
a_corner^t(A_sA_s^t)^(-1)b_s,
<E,(I-P_L)D>_*,
R_*(s-1)/F,
the integer bordered determinant (6.2).             (7.1)
```

It obtains

```text
s=2: L=2,  w_s=3/5,
s=3: L=5,  w_s=234/341,
s=4: L=8,  w_s=4322623453881594/9917356889451071.  (7.2)
```

All four formulas agree exactly; `R_*` has degree `L` in these cases.  The
weights are positive, while the known interval `0<w_s<1/2` begins at `s=4`,
consistent with `w_3>1/2`.

Run:

```powershell
python computations/check_t4_h3_fixed_denominator_marked_residue.py
```

The default exact scan is `2<=s<=4`; `--max-s` raises the symbolic cutoff.

## 8. What is now closed and what remains

The marked phase has been completely transported into the fixed-denominator
model.  The remaining analytic/arithmetic problem is exactly one of the
following equivalent statements:

```text
dist(w_s,Z) >= exp(-o(s^2)),

dist(R_*(s-1)/F,Z) >= exp(-o(s^2)),

the bordered integer determinant in (6.2) has sufficiently large
least residue modulo F det(H_hat).                  (8.1)
```

Positive definiteness proves `det(H_hat)>0` and the norm identity (5.5).  It
does not determine the sign or least residue of the phase bordered numerator.
Likewise, integrality of
(6.2) proves nonvanishing only after a separate argument and gives at best a
unit lower bound divided by the full determinant, which may be much too
small.

The new formula nevertheless narrows the next tool search sharply: one needs
a signed mixed-minor identity, a reflection pairing of the terms in (5.8),
or a modular non-cancellation theorem for the single bordered determinant.
No further translation between the corner phase and the rational model is
needed.
