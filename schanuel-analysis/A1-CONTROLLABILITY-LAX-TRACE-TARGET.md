# A=1 controllability determinant: Lax-trace reduction

## 1. Purpose and theorem boundary

Put `n=B+1`, `b=(1,...,1)^T`, `t=log q`, and

```text
D_ij(t)=(i-j)/(exp(t(i-j))-1),  i != j,       D_ii=0,
Delta_B(t)=det[b,Db,...,D^B b].
```

The nonvanishing theorem in `A1-TOEPLITZ-CONTROLLABILITY-DETERMINANT.md`
shows that `Delta_B(t)` never vanishes for `t>0`.  This note gives a new
exact differential reduction of the remaining scalar problem.  It does not
claim the all-`B` trace identity below; that identity is now the sole missing
step in this route.

## 2. Infinitesimal feedback-similarity lemma

Let `D(t)` be any differentiable matrix and assume `(D,b)` is controllable,
with `b` independent of `t`.  There is a unique pair `(X,f)` satisfying

```text
Ddot = [X,D] + b f^T,                         (1)
X b = 0.                                      (2)
```

Indeed, write `W=[b,Db,...,D^(n-1)b]`.  Differentiating the Krylov columns
shows that `Wdot-XW` is obtained from `W` by a strictly upper-triangular
change of columns precisely when (1)--(2) hold.  Conversely, controllability
lets one prescribe `X` successively on the Krylov basis, and then recover
`f`; uniqueness follows in the same basis.  Taking determinants gives the
exact identity

```text
d/dt log |Delta_B(t)| = tr X(t).               (3)
```

Thus this is not merely a numerical Lax ansatz: for every `B` and `t>0`, the
Lax-feedback certificate exists uniquely, and its trace is exactly the
logarithmic derivative of the desired determinant.

For the present Toeplitz matrix there is also the useful entrywise identity

```text
Ddot_ij = -D_ij D_ji  (i != j),       Ddot_ii=0.     (4)
```

It permits construction of `(X,f)` without differentiating a determinant.

## 3. The sole trace target

There is an exact adjoint certificate that avoids constructing `X`.  Let
`(Z,z)` be the unique solution of

```text
D Z-Z D+b z^T=I,                              (5)
Z b=0.                                        (6)
```

Then, with the Frobenius pairing, equations (1)--(2) and (5)--(6) give

```text
tr X
 = tr((D Z-Z D+b z^T)X)
 = tr(Z(Ddot-b f^T))
 = tr(Z Ddot).                                (7)
```

The last feedback term vanishes because `Zb=0`.  Existence and uniqueness
of the adjoint pair follow from invertibility of the primal linear map in
Section 2.  Therefore the minimal scalar target is

```text
tr(Z Ddot),                                   (8)
```

where `Z` is independent of `Ddot`.  For the Toeplitz flow (4), this is the
explicit weighted entry sum

```text
tr(Z Ddot) = -sum_(i != j) Z_(j,i) D_(i,j)D_(j,i).  (9)
```

This is the preferred interface for a future displacement-rank proof: one
needs only this pairing, not a closed formula for every entry of `X` or `Z`.

Define

```text
E_B = B(B^2-1)/3,
a_(B,k) = 2(B-k+1)(B-2k+1),  2<=k<=B,
[k]_q=(q^k-1)/(q-1).
```

The conjectured product is equivalent, using its limit at `q=infinity`, to
the following single trace identity for the unique solution of (1)--(2):

```text
tr X(t)=tr(Z(t)Ddot(t))
 = E_B d/dt log(q-1)
   + sum_(k=2)^B a_(B,k) d/dt log [k]_q,       q=exp(t).       (10)
```

Explicitly,

```text
tr X(t)
 = E_B q/(q-1)
   + sum_(k=2)^B a_(B,k)
       (k q^k/(q^k-1) - q/(q-1)).             (11)
```

The checker solves (1)--(2) over `Q(q)` at exact rational specializations
and verifies (10)--(11), independently of determinant differentiation.  This is
finite evidence only.  The matrices `X` themselves have complicated
entries; their traces simplify drastically.  Consequently, searching for a
closed formula for every entry of `X` is unnecessary.  A direct trace
extraction from the displacement equation is the sharper remaining target.

## 4. Quantitative payoff at q=2

Once (10) is proved for all `B`, integration from `t=+infinity` proves the
candidate product.  At `q=2`, it immediately gives a stronger estimate than
the requested `O(B^2 log B)` bound.

The two elementary sums are

```text
sum_(k=2)^B a_(B,k) k = -2B(B-1),
E_B + sum_(k=2)^B a_(B,k)(k-1)=0.              (12)
```

Since `log(2^k-1)=k log 2+log(1-2^(-k))`, the product formula yields

```text
-log |Delta_B(2)|
 = 2B(B-1) log 2
   - sum_(k=2)^B a_(B,k) log(1-2^(-k)).        (13)
```

For `k>=2`, `|log(1-2^(-k))| <= (4/3)2^(-k)` and
`|a_(B,k)| <= 2(B+1)^2`.  Hence

```text
-log |Delta_B(2)|
 <= 2B(B-1) log 2 + (4/3)(B+1)^2 = O(B^2).    (14)
```

Thus no additional asymptotic analysis is required after the trace identity:
the desired arithmetic loss is quadratic, not merely `O(B^2 log B)`.

## 5. Current status

```text
all-B existence/uniqueness of (X,f):       PROVED;
identity d log|Delta|/dt = tr X:           PROVED;
entrywise flow Ddot_ij=-D_ij D_ji:         PROVED;
adjoint formula tr X=tr(Z Ddot):           PROVED;
trace formula (10), finite exact checks:   VERIFIED BY CHECKER;
trace formula (10), all B:                 OPEN;
q=2 bound (14):                            CONDITIONAL ON (10).
```

The reduction is useful because the previous product problem involved an
entire determinant, whereas the remaining object is one scalar linear
functional of the unique solution to a rank-one-feedback commutator equation.

## 6. Independent spectral lower-bound route

There is a second route that would prove only the required lower bound and
would avoid the exact product.  Under the symmetric normalization,

```text
A=SDS^(-1),
A_ij = (i-j)/(q^((i-j)/2)-q^(-(i-j)/2))  (i != j),
K=A+(1/log q)I.
```

Thus `K` is a symmetric analytic Toeplitz matrix.  If its ordered eigenvalues
`lambda_j` and the boundary vector `w_i=q^(-i/2)` admitted the quantitative
bounds

```text
|lambda_i-lambda_j| >= c B^(-C)|i-j|     (with B^(-2) endpoint scale allowed),
|<u_j,w>| >= exp(-C B log B),
```

then the spectral factorization

```text
det[w,Kw,...,K^B w]
 = (product_j <u_j,w>) product_(i<j)(lambda_j-lambda_i)
```

would give `-log|Delta_B(2)|=O(B^2 log B)` directly.

The existing strict-total-positivity argument supplies only simple spectrum
and nonzero projections.  It supplies neither displayed quantitative bound.
In particular, qualitative oscillation must not be cited as a quantitative
separation estimate.  A usable theorem would need a uniform eigenvalue-gap
result for this specific strictly monotone analytic Toeplitz symbol together
with a quantitative endpoint cyclic-vector estimate.  No such theorem has
yet been installed in the proof chain, so this remains an audited alternative,
not a completed lower bound.

## 7. Rank-two diagonal displacement and its exact pairing

Let

```text
J=diag(0,1,...,B),   Q=diag(1,q,...,q^B),
u=Jb,                c=Qb,                 d=Jc.
```

The special Toeplitz matrix has the rank-two displacement

```text
Q D-D Q = u c^T-b d^T.                       (15)
```

Pairing (15) with the adjoint equation gives a genuine scalar boundary
identity.  Namely,

```text
tr(Z(QD-DQ)) = c^T Z u
              = tr Q-z^T c.                 (16)
```

Here the second rank-one term disappears because `Zb=0`.  More generally,
telescoping `Q^mD-DQ^m` gives rank at most `2m` and

```text
tr(Z(Q^mD-DQ^m)) = tr(Q^m)-z^T Q^m b.        (17)
```

These identities are exact for every `B`; the checker verifies them.

They do not yet determine the target.  Indeed

```text
Ddot_ij=-|i-j|^2 sum_(m>=1) m q^(-m|i-j|),   i != j,             (18)
```

so `tr(ZDdot)` sees symmetric diagonal sums of `Z`, whereas (17) controls
geometric row/column moments.  An additional boundary conversion identity is
still required.  This precisely identifies why rank-two displacement alone
does not close the proof.

## 8. Strictly scalar size recurrence

Write

```text
T_B(q)=tr(Z_B Ddot_B),    T_0(q)=0,
L_k(q)=k q^k/(q^k-1)-q/(q-1).
```

The all-`B` trace formula is equivalent to the one-dimensional recurrence

```text
T_B-T_(B-1)
 = B(B-1) q/(q-1)
   + sum_(k=2)^(B-1) (4B-6k+2)L_k(q)
   - 2(B-1)L_B(q).                            (19)
```

Thus a bordering proof need not recover either dual matrix: it only has to
evaluate the single scalar difference on the left.  The checker constructs
the two independent adjoint certificates and verifies (19) exactly at finite
sizes.  Formula (19) remains open for arbitrary `B`.

## 9. Krylov-coordinate triangularization and its limitation

Let `W=[b,Db,...,D^(n-1)b]`, `C=W^(-1)DW`, and
`Z'=W^(-1)ZW`.  Then

```text
C Z'-Z'C+e_0 h^T=I,    Z'e_0=0.
```

Consequently `h_0=n`, `Z'` is strictly upper triangular, and its first
superdiagonal is

```text
(n-1,n-2,...,1).
```

The remaining upper entries follow recursively from `h_1,...,h_(n-1)` and
the last companion column of `C`.  This is an exact reduction of the adjoint
shape.

It does not by itself calculate the target.  If
`A=W^(-1)Wdot`, differentiation of `D=WCW^(-1)` gives

```text
W^(-1)Ddot W = Cdot+[A,C].
```

Pairing with `Z'` uses `[C,Z']=I-e_0h^T`, `Ae_0=0`, and returns
`tr A=d log(det W)/dt`, exactly the original unknown.  Thus discarding the
moving-basis connection would be circular.  Any successful use of this
triangularization must combine it with an independent Toeplitz boundary
formula such as (15)--(17).

## 10. Rank-two shift-resolvent boundary identity

The symmetric diagonal weights occurring in (18) are generated by
Kac--Murdock--Szego matrices.  Let `S` be the lower shift and

```text
L_r=(I-rS)^(-1),
R_r=L_r+L_r^T-I,        (R_r)_(i,j)=r^|i-j|.
```

If `a_k=D_(i,j)` for `k=i-j`, define

```text
alpha=(a_(-1),a_(-2),...,a_(-(n-1)),0)^T,
beta =(0,a_(-(n-1)),a_(-(n-2)),...,a_(-1))^T.
```

Finite Toeplitz multiplication gives

```text
[D,S]=e_0 alpha^T-beta e_(n-1)^T,
[D,L_r]
 = r L_r(e_0 alpha^T-beta e_(n-1)^T)L_r.       (20)
```

Thus the commutator has rank at most two for every dimension.  Pairing (20)
with the adjoint certificate yields the boundary-only identity

```text
r(alpha^T L_r Z L_r e_0
  -e_(n-1)^T L_r Z L_r beta)
 = -tr L_r+z^T L_r b.                          (21)
```

The transpose resolvent gives the analogous upper-boundary identity.  The
target can be written

```text
tr(ZDdot)
 = -sum_(m>=1) m (r d/dr)^2 tr(ZR_r)|_(r=q^(-m)).  (22)
```

Equations (20)--(22) convert the problem to boundary resolvent data of a
rank-two commutator.  However, (21) controls a boundary bilinear form, not
`tr(ZR_r)` itself.  A scalar resolvent identity relating those two quantities
is the remaining closure needed for this route.  The rank-two claims and
pairing are exact all-`B` statements; the missing closure is not asserted.

## 11. KMS inverse test and the commutant obstruction

The inverse KMS matrix is explicitly tridiagonal:

```text
R_r^(-1) = 1/(1-r^2) times
  diag(1,1+r^2,...,1+r^2,1),
  with adjacent off-diagonals -r.              (23)
```

Consequently

```text
[R_r^(-1),D]
 = 1/(1-r^2)(-r[S+S^T,D]
   -r^2[e_0e_0^T+e_(n-1)e_(n-1)^T,D]),        (24)
```

which has rank at most eight (and in the checked family has rank at most
four).  Pairing the adjoint equation with `R_r^(-1)` gives only

```text
tr(Z[R_r^(-1),D])
 = tr(R_r^(-1))-z^T R_r^(-1)b.                 (25)
```

Thus the tridiagonal inverse again produces boundary data; it does not
produce `tr(ZR_r)`.

There is a structural reason.  For every test matrix `M`, the adjoint
equation supplies exactly

```text
tr(Z[M,D])=tr M-z^T M b.                       (26)
```

These identities see only the component of `Z` orthogonal to the commutant
of `D`.  Since `D` has simple spectrum, that commutant has dimension `n`
(the polynomials in `D`).  The condition `Zb=0` fixes this missing component,
but doing so requires the full cyclic interpolation data; it is not recovered
by combining the upper/lower rank-two commutator traces.  In particular,
using (23) in (26) cannot by itself close `H_B(r)`.

This is an exact obstruction to the proposed *trace-pairing-only* closure,
not a counterexample to the determinant product.  A successful proof must
add one of:

```text
(a) an explicit cyclic interpolation formula for the commuting component;
(b) a genuine bordering identity proving the scalar recurrence (19); or
(c) an independent quantitative spectral argument.
```
