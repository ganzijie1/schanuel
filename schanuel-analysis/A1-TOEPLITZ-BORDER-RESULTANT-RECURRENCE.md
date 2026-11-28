# A=1 Toeplitz border-resultant recurrence

Date: 2026-11-28

## 0. Verdict

The product conjecture (13), equivalently (14), is not proved here and no
counterexample was found.  There is, however, an exact all-`B` reduction to
two border resultants of one lower matrix.

Let `D_B` be the `(B+1) x (B+1)` Toeplitz matrix in
`A1-TOEPLITZ-CONTROLLABILITY-DETERMINANT.md`, let `Delta_B` be its
controllability determinant, and put

```text
N_B=B(B+1)/2.
```

Border `D_B` as

```text
D_B=[D_(B-1)  u_B]
    [v_B^T     0 ],                                  (0.1)
```

and define polynomials of degree at most `B` by

```text
p=det(zI-D_(B-1)),
alpha=v_B^T adj(zI-D_(B-1)) u_B,
beta =v_B^T adj(zI-D_(B-1)) 1,
p_B=z p-alpha.                                       (0.2)
```

Then the following identity holds over `Q(q)` for every `B>=1`:

```text
Delta_B(q)^2
 =(-1)^N_B q^N_B
   Res_z(p_B,p+beta)^2 / Res_z(p_B,p).               (0.3)
```

Thus the Krylov determinant is reduced to a scalar quotient of resultants
of degrees `B+1` and `B`.  No powers of `D_B` occur on the right.

If

```text
rho_B=Res(p_B,p+beta)^2/Res(p_B,p),       rho_0=1,    (0.4)
```

and `R_B(q)` denotes the proposed one-step factor in formula (14), then
(14) is exactly the recurrence

```text
rho_B/rho_(B-1)=(-1)^B q^(-B) R_B(q)^2.              (0.5)
```

Formula (0.5) is the new sharply localized open target.  It asks for one
border-resultant quotient, not the inverse Krylov matrix, the full Lax
certificate, or a growing Hankel determinant.

```text
BLOCK TRANSFER-FUNCTION UPDATE:                 PROVED ALL B
HANKEL / RESULTANT IDENTITY:                    PROVED ALL B
BORDER-RESULTANT FORMULA (0.3):                 PROVED ALL B
EQUIVALENCE OF (14) AND RESULTANT RECURRENCE:   PROVED
RESULTANT RECURRENCE (0.5):                     OPEN
PRODUCT FORMULA (13)/(14):                      OPEN
COUNTEREXAMPLE:                                 NONE FOUND
```

## 1. The square border update

Write

```text
A=D_(B-1),       Q=diag(1,q,...,q^(B-1)),
R(z)=(zI-A)^(-1),       h(z)=z-v_B^T R(z)u_B.        (1.1)
```

The self-adjointness identity for the bordered matrix gives

```text
A^T Q=QA,             Q u_B=q^B v_B.                 (1.2)
```

Consequently

```text
1^T Q R u_B=q^B v_B^T R 1.                          (1.3)
```

Define the scalar transfer function

```text
g_B(z)=1^T Q_B (zI-D_B)^(-1)1,
Q_B=diag(1,q,...,q^B).                               (1.4)
```

The Schur inverse of the block matrix in (0.1), followed by (1.3), gives
the exact square update

```text
g_B(z)=g_(B-1)(z)
 +q^B (1+v_B^T R(z)1)^2/h(z).                       (1.5)
```

This is where the rank-two displacement and `Q`-self-adjointness do real
work: the four border terms combine into one square.  A generic bordered
matrix has four unrelated terms and does not yield (1.5).

Let

```text
g_(B-1)=s_(B-1)/p,       g_B=s_B/p_B.                 (1.6)
```

Since

```text
h=p_B/p,       v_B^T R1=beta/p,                      (1.7)
```

(1.5) is equivalent to the polynomial identity

```text
p s_B=s_(B-1)p_B+q^B(p+beta)^2.                      (1.8)
```

In particular the right side is divisible by `p`.  This divisibility is a
consequence of the same-object block inverse; it is not a finite-data
conjecture.

## 2. Hankel determinants are resultants

For an arbitrary controllable `Q`-self-adjoint pair `(D,1)`, put

```text
P(z)=det(zI-D),
S(z)=1^T Q adj(zI-D)1,
mu_k=1^T Q D^k 1.                                    (2.1)
```

Then

```text
det[mu_(i+j)]_(0<=i,j<n)
 =(-1)^(n(n-1)/2) Res_z(P,S).                        (2.2)
```

To prove this, work first where `P` has distinct roots `lambda_i`.  The
partial fraction expansion is

```text
S(z)/P(z)=sum_i w_i/(z-lambda_i),
w_i=S(lambda_i)/P'(lambda_i).                        (2.3)
```

The Hankel matrix factors as a Vandermonde matrix, `diag(w_i)`, and its
transpose.  Its determinant is

```text
product_i w_i product_(i<j)(lambda_j-lambda_i)^2.    (2.4)
```

On the other hand, `Res(P,S)=product_i S(lambda_i)` and

```text
product_i P'(lambda_i)
 =(-1)^(n(n-1)/2) product_(i<j)(lambda_j-lambda_i)^2.
```

This proves (2.2) on a dense set, hence as a polynomial identity.  It also
proves it at multiple roots by specialization.

For the present pair, the already proved Hankel certificate is

```text
det[mu_(i+j)] =q^N_B Delta_B^2.                      (2.5)
```

Combining (2.2) and (2.5) gives

```text
Res(p_B,s_B)=(-1)^N_B q^N_B Delta_B^2.               (2.6)
```

## 3. Elimination of the old transfer numerator

At every root `lambda` of `p_B`, equation (1.8) gives

```text
p(lambda)s_B(lambda)
 =q^B(p(lambda)+beta(lambda))^2.                     (3.1)
```

Taking the product over all `B+1` roots yields

```text
Res(p_B,s_B)
 =q^(B(B+1)) Res(p_B,p+beta)^2/Res(p_B,p).           (3.2)
```

The identity is first read in the rational function field.  Its
cross-multiplied form holds without a coprimality assumption.  The
denominator is not the zero rational function: for real `q>1`, the symmetric
Loewner normalization is strictly totally positive, and the classical
strict interlacing theorem for its consecutive principal collocation
matrices makes `p_B` and `p` coprime.  One such specialization already
suffices to prove nonzero-ness over `Q(q)`.

Since `B(B+1)=2N_B`, substitution of (3.2) into (2.6) proves (0.3).

An important feature is that `s_(B-1)` has disappeared.  The remaining
objects `p,alpha,beta` are all boundary resolvent polynomials of the single
matrix `D_(B-1)`.

## 4. Exact recurrence equivalent to the product

Let

```text
R_B(q)=(-1)^B (q-1)^(B(B-1)) [B]_q^(-2(B-1))
       product_(k=2)^(B-1)[k]_q^(4B-6k+2).           (4.1)
```

By (0.3),

```text
Delta_B^2/Delta_(B-1)^2
 =(-1)^B q^B rho_B/rho_(B-1).                       (4.2)
```

Therefore `Delta_B/Delta_(B-1)=R_B`, with the known sign fixed by the
`q -> infinity` triangular limit, is equivalent to (0.5).

For possible `q`-Vandermonde or Calogero--Moser attacks, (0.5) can be used
without square roots.  It is enough to prove

```text
Res(p_B,p+beta)^2 Res(p_(B-1),p_(B-2))
 =(-1)^B q^(-B) R_B(q)^2
   Res(p_B,p) Res(p_(B-1),p_(B-2)+beta_(B-1))^2.     (4.3)
```

All terms in (4.3) are explicit resultants of characteristic and border
resolvent polynomials.  This is a fraction-free determinant identity.

## 5. What the four proposed methods do and do not provide

### Loewner/Cauchy

The integral representation of the logarithmic Loewner kernel proves
strict total positivity and hence the coprimality needed to read (3.2)
without formal cancellation.  It does not evaluate either resultant.
Iterating the Cauchy Gram representation creates a Cauchy-chain integral;
no justified Selberg evaluation for that chain is presently available.

### Displacement rank / Calogero--Moser

This route produces the actual progress: (1.2) collapses the border update
to the square (1.5).  The remaining task is to evaluate the two boundary
resultants.  A formula for every entry of the Lax or adjoint matrix is not
needed.

### q-Vandermonde

The conjectured determinant is cleaner for `r=q^(-1)`:

```text
Delta_B=(-1)^N_B (1-r)^(2B(B-1))
 product_(k=2)^B(1-r^k)^(2(B-k+1)(B-2k+1)).          (5.1)
```

All bare powers of `r` cancel.  This strongly suggests a fraction-free
`q`-Newton evaluation of (4.3), but the direct inverse Krylov rows already
have large noncyclotomic intermediate numerators at `B=3,4`.  Their final
cancellation is not a proof of a `q`-Newton basis.

### Dodgson condensation

Condensation of the moment Hankel matrix gives the standard two-dimensional
Toda identity for shifted minors at fixed `B`.  It does not compare
`D_B` with `D_(B-1)`, because their moments are different.  Applying
Dodgson directly to the Krylov matrix introduces four non-Krylov minors.
Thus ordinary condensation does not close (14).  Formula (4.3) is a more
economical fraction-free recurrence: it records exactly the two border
minors which survive the Schur complement.

## 6. Finite evidence and boundary

For orientation only, the first border resultants are

```text
B=1:
  Res(p_B,p)      =-q/(q-1)^2,
  Res(p_B,p+beta) =-1/(q-1);

B=2:
  Res(p_B,p)      =-q^3/((q-1)^2(q+1)^4),
  Res(p_B,p+beta) =-(q-1)/(q+1)^4;

B=3:
  Res(p_B,p)      =q^6(q-1)^4/((q+1)^4(q^2+q+1)^6),
  Res(p_B,p+beta) =(q-1)^10/((q+1)^2(q^2+q+1)^7).
```

These factorizations support (0.5), but they are not extrapolated to all
`B`.  In particular, (0.3) alone does not prove that the resultants have no
noncyclotomic factors.

Run

```powershell
python computations/check_a1_toeplitz_border_resultant.py
```

The checker verifies the polynomial update, resultant collapse, Hankel
identity, (0.3), the first factorizations, and agreement with the candidate
on bounded exact examples.  Its bounded checks are labelled evidence; the
all-`B` statements are proved above.

