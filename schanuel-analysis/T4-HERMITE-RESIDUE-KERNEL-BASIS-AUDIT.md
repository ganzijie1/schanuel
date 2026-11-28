# T4 Hermite residue kernel-basis audit

Date: 2026-11-27

## 0. Verdict

The origin-jet kernel has a closed, uniform rational basis.  Put

```text
q=A+1,       D=q(B+1),
Q_(A,B)(X)=prod_(j=0)^B (X-j)^q.
```

For `0<=s<D-T`, define

```text
R_s(z)=(1/(2 pi i)) integral_C X^s exp(zX)/Q_(A,B)(X) dX,       (0.1)
```

where `C` surrounds `0,...,B`.  Its residue expansion is an exponential
polynomial

```text
R_s(z)=sum_(j=0)^B sum_(i=0)^A w_(s;i,j) z^i exp(jz),           (0.2)
```

with the explicit rational coefficients

```text
w_(s;i,j)=1/(i!(A-i)!) *
  [d^(A-i)/dX^(A-i) (X^s/prod_(l!=j)(X-l)^q)]_(X=j).           (0.3)
```

At infinity, (0.1) gives

```text
R_s(z)=z^(D-1-s)/(D-1-s)!+O(z^(D-s)).                          (0.4)
```

Therefore every coefficient row `w_s` lies in the rational kernel of the
first `T` origin jets, and the distinct initial orders in (0.4) prove that
the `D-T` rows are independent.  They are consequently a complete rational
basis of `ker O_(A,B,T)`.

This replaces an arbitrary saturated-kernel basis by a canonical partial-
fraction transform.  If `K_res` is the matrix of the rows (0.3), then

```text
P_K=K_res^t (K_res K_res^t)^(-1) K_res,                         (0.5)
```

and the normalized return Gram is exactly

```text
F_c=H_c^(-1) E_c K_res^t (K_res K_res^t)^(-1)
                  K_res E_c^t H_c^(-t).                        (0.6)
```

Thus the open two-level lower bound is now an explicit Christoffel problem
for the partial-fraction coefficient transform of `1/Q_(A,B)`.  No HNF or
nullspace search is needed to describe its rational row space.

This is not yet the lower bound.  The denominators in (0.3) contain powers
of `j!` and `(B-j)!`; clearing the residue basis before forming (0.5) can
pay a supercritical determinant.  Formula (0.5) is invariant under rational
basis change, so a valid proof must cancel those factors inside the Gram or
adjacent-exterior ratio.  It may not treat `K_res` as a free integral basis.

```text
HERMITE RESIDUE BASIS OF ker_Q O:                  PROVED
RESIDUE BASIS SIZE:                                D-T
EXACT LEADING ORDERS:                              T,...,D-1
PROJECTOR FROM RESIDUE BASIS:                      EXACT
RETURN GRAM FROM RESIDUE BASIS:                    EXACT
RESIDUE DENOMINATORS ARE FREE IN THE LATTICE:      FALSE
HERMITE_RESIDUE_CHRISTOFFEL_RECURRENCE:             OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Residue calculation

Write

```text
G_j(X)=X^s/prod_(l!=j)(X-l)^q.
```

The coefficient of `(X-j)^(-(i+1))` in the partial fraction expansion of
`X^s/Q_(A,B)(X)` is

```text
G_j^(A-i)(j)/(A-i)!.
```

Taking the residue after multiplication by `exp(zX)` contributes the
additional factor `z^i exp(jz)/i!`, proving (0.2)--(0.3).

Expand the contour integrand instead in powers of `z`:

```text
R_s(z)=sum_(k>=0) z^k/k! *
       (1/(2 pi i)) integral_C X^(s+k)/Q_(A,B)(X) dX.           (1.1)
```

Since `Q_(A,B)` is monic of degree `D`, the contour integral in (1.1) is
zero for `s+k<D-1` and equals one for `s+k=D-1`.  This proves (0.4).

The coefficient of `z^k` in (0.2), multiplied by `k!`, is

```text
sum_(j=0)^B sum_(i=0)^A
  w_(s;i,j) (k)_i j^(k-i),                           (1.2)
```

which is precisely the pairing of `w_s` with origin row `k`.  Equation
(0.4) therefore proves `K_res O^t=0` through every `k<T`.

## 2. Completeness and basis invariance

The origin matrix has rational rank `T` in the active range, hence its
kernel has dimension `D-T`.  As `s` runs from `0` to `D-T-1`, the leading
orders `D-1-s` are distinct.  A nontrivial linear combination of the
`R_s` cannot cancel its smallest occurring order, so the rows are
independent and hence complete.

If `K_0` is any other full-row-rank rational basis of the same kernel, then
`K_res=U K_0` for an invertible rational `U`.  Direct cancellation gives

```text
K_res^t(K_res K_res^t)^(-1)K_res
 =K_0^t(K_0 K_0^t)^(-1)K_0.                          (2.1)
```

This proves (0.5), and substitution into the already established projector
formula proves (0.6).

## 3. New recurrence target

The entries of `K_res` are derivatives of one rational function with the
fixed denominator `Q_(A,B)`.  Multiplication of the numerator by `X`
therefore gives a finite recurrence in `s`; after the terminal degree it is
reduced by the coefficients of `Q_(A,B)`.  Consequently both
`K_res K_res^t` and `E_c K_res^t` are finite sections of explicit rational
moment/transfer matrices.

The next positive interface is

```text
HermiteResidueChristoffelRecurrence(A,B,T):
  derive a fraction-free recurrence for the adjacent exterior ratio of
  the c=3,9 normalized return Gram, and prove that all uncancelled
  coefficients have logarithmic size o(N^(27/20)).                 (3.1)
```

The phrase `fraction-free` is essential.  Clearing all rows of (0.3)
separately reintroduces the full confluent-Vandermonde determinant and does
not prove the desired estimate.

## 4. Reproduction

Run:

```powershell
python computations/check_t4_hermite_residue_kernel_basis.py
```

The checker verifies the residue formula, exact leading orders, full kernel
rank, projector invariance, and return-Gram invariance in bounded exact
windows.
