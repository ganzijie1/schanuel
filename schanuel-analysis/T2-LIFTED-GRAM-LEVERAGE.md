# T2: lifted Gram leverage audit

Date: 2026-11-25

## 1. Verdict

The literal expression used in the current T2 target,

```text
e^T (Phi_q Phi_q^T)^(-1) e,                           (1)
```

is usually undefined.  The lifted coefficient matrix is generally tall and
has linear relations among its rows.  For example, at

```text
(A,B,L,K,q)=(3,2,6,4,1)
```

it has shape `60 x 48` and exact rank `42`.  The correct quantity is

```text
lambda_e(Phi_q)
  = min { ||x||_2^2 : Phi_q x=e }
  = e^T (Phi_q Phi_q^T)^+ e,                           (2)
```

provided `e` belongs to the image.  Here `+` is the Moore--Penrose
pseudoinverse.  Equivalently, one may first restrict the codomain to
`im(Phi_q)` and then take an ordinary inverse.  This correction is not
cosmetic: any proof which expands an ordinary Gram determinant of all rows is
invalid for the actual lifted system.

After this correction, the desired estimate remains plausible on the tested
grid, but is not proved.  The audit below proves an exact general-rank
Cauchy--Binet formula and identifies the missing structural inequality.  It
also shows that testing only the highest spectral/highest derivative target
severely understates the worst leverage.

## 2. Exact lifted matrix

Use ordinary derivative coordinates.  Rows are indexed by

```text
(t,j,r),  0<=t<=q+A, 0<=j<=B, 0<=r<=A,
```

and columns by

```text
(s,m,k),  0<=s<=q, 0<=m<L, 0<=k<K.
```

The entry is

```text
[U^(t-s) N^r]
  2^(mj) exp(mUN) (j+N)^k,
```

or explicitly, with `u=t-s`,

```text
2^(mj) binom(r,u) m^u (k)_(r-u) j^(k-r+u),             (3)
```

when `0<=u<=r` and `r-u<=k`, and zero otherwise.  Thus `Phi_q`
is an integer matrix in this normalization.  A target `e_(j,r)` means the
constant-`U` row `(0,j,r)`.

Formula (3) fixes the metric convention.  Leverage is not invariant under
arbitrary rescaling of columns, so any later use of a "balanced basis" must
also carry the corresponding coefficient norm.  One cannot improve (2) by
rescaling columns and then silently return to the original Roy height.

There is a structural triangular support which explains much of the row-rank
defect.  Since `u=t-s<=r` and `s<=q`, every row with

```text
t > q+r                                                     (3a)
```

is identically zero.  Deleting these rows leaves, for each color, exactly

```text
sum_(r=0)^A (q+r+1)
  = (A+1)(q+1)+A(A+1)/2                                  (3b)
```

potentially active rows.  On the tested packets with enough node freedom this
triangular codomain has full row rank: (3b) gives `14` per color for
`(A,q)=(3,1)` and `25` per color for `(A,q)=(4,2)`, exactly matching the
observed ranks `42` at `B=2` and `75` at `B=2`.  With fewer nodes there can be
additional dependencies (for example rank `31`, rather than the active-row
count `33`, per color at `A=5,q=2,B=1`).  Thus one may use an ordinary inverse
after proving full row rank on the active triangular codomain in a stated
parameter range; the pseudoinverse formulation (2) is uniform and does not
presuppose that extra theorem.

## 3. Proved pseudoinverse and Pluecker identities

Let `C` be any real `M x N` matrix of rank `rho`, and let `e_a` be a standard
row coordinate lying in `im(C)`.  Then:

### Theorem 3.1 (minimum norm)

```text
min_(Cx=e_a) ||x||_2^2 = e_a^T (CC^T)^+ e_a.          (4)
```

This is the standard orthogonal decomposition of an affine solution space:
the minimum solution is `C^+ e_a`.

### Theorem 3.2 (all-chart positive formula)

Define

```text
D_r(C) = sum_(|R|=|I|=r) det(C[R,I])^2.
```

Then

```text
lambda_(e_a)(C) = D_(rho-1)(C with row a deleted) / D_rho(C).   (5)
```

**Proof.**  Put `G=CC^T`.  The sum of the `rho x rho` principal minors of
`G` is the pseudodeterminant of `G`, and Cauchy--Binet identifies it with
`D_rho(C)`.  Since `e_a` lies in `im(G)`, the matrix determinant lemma on
that image gives

```text
pdet(G+z e_a e_a^T)
  = pdet(G)(1+z e_a^T G^+ e_a).
```

The coefficient of `z` in the sum of principal `rho`-minors is the sum of
the `(rho-1)`-principal minors of `G` avoiding row `a`.  A second
Cauchy--Binet expansion gives `D_(rho-1)(C without a)`.  Comparing
coefficients proves (5).

Consequently T2 is exactly an adjacent all-chart Gram--Pluecker ratio, not a
single well-conditioned chart assertion.  This is the rigorous part of the
tensor/mean-width suggestion: retaining all charts produces a positive sum
and removes Bezout cancellation between arbitrarily selected minors.

### Corollary 3.3 (oversampling monotonicity)

Appending columns to `C` cannot increase (4).  Indeed, every old feasible
solution extends by zeros.  This remains true even when the image and rank
grow, whereas a naive comparison of singular row-Gram inverses does not make
sense.

## 4. What a generic estimate actually gives

Suppose the entries of the integral matrix `C` are bounded by `H`.  Since
`D_rho(C)` is a positive integer, it is at least one.  Hadamard applied to
the numerator of (5) gives the proved but crude bound

```text
log lambda_(e_a)(C)
 <= log binom(M-1,rho-1) + log binom(N,rho-1)
    + (rho-1)log(rho-1) + 2(rho-1)log H.               (6)
```

For (3), with `L=2(B+1)`, `K=A+1`, and `q=O(A)`, one has

```text
log H = O(B^2 + A log(A+B+2)),
rho <= (q+1)LK = O(A^2 B).
```

Thus (6) costs at least the generic scale

```text
O(A^2 B (B^2 + A log(A+B+2))),                         (7)
```

far above the requested

```text
O(A log A + A log B + B^2 log B + L^2).                (8)
```

Positivity alone therefore does not prove T2.  One needs an adjacent-minor
comparison which cancels almost the whole rank factor in (6).

## 5. Exact two-window Krylov structure

Let `n=(A+1)(B+1)`, let `M(U)` be the square raw selector chart using
`0<=m<=B` and `0<=k<=A`, and put `c=B+1`.  Since the operators

```text
A_U=2^S exp(UN),  J=S+N
```

commute, the constant-factor packet `0<=m<2(B+1)` has the exact factorization

```text
H(U) = [ M(U), A_U^c M(U) ].                           (9)
```

Hence its pointwise row Gram matrix is

```text
H H^* = M M^* + A_U^c M M^* (A_U^c)^*.                (10)
```

The second summand is a genuine stabilizing copy, not an unrelated set of
columns.  At the lifted level, `Phi_q` is the finite coefficient-Toeplitz
matrix of the two polynomial blocks in (9).  This is the most concrete route
to (8): prove a quantitative basis-extension inequality for the two-window
frame rather than estimate all minors independently.

There is, however, a precise boundary obstruction.  The dual variational
formula is

```text
lambda_e(Phi_q)^(-1)
  = min { ||Phi_q^T y||_2^2 : <e,y>=1,
          y perpendicular to ker(Phi_q^T) }.           (11)
```

In polynomial language, `Phi_q^T` retains only a finite interval of
coefficients of the correlations with the columns of (9).  A pointwise lower
frame bound for `H(exp(i theta))` controls the full Parseval norm, but does
not by itself control this truncated interval: dual mass can escape through
the two Toeplitz boundaries.  A matrix Christoffel--Darboux argument would
have to control exactly these boundary terms.  No self-adjoint three-term
recurrence or positive measure producing that control has yet been derived
for the commuting, nonnormal pair `(A_U,J)`.

### A proved low-height anchor at `U=0`

The central fiber itself has the correct height, and this can be proved
without a determinant estimate.  Fix a target `(J,d)`.  On the first window
`0<=m<=B`, let `c_m` be the unique weights such that

```text
sum_(m=0)^B c_m 2^(mj) = delta_(j,J),  0<=j<=B.        (11a)
```

Equivalently, the `c_m` are the monomial coefficients of the one target
cardinal polynomial

```text
L_J(z)=sum_(m=0)^B c_m z^m
      =product_(h != J) (z-2^h)/(2^J-2^h).             (11a')
```

Indeed, evaluating `(11a')` at `z=2^j` gives `(11a)`.  The superficially
similar statement that `c_m` is the coefficient of `z^J` in the `m`-th
cardinal polynomial would use the transpose of the required Vandermonde
inverse and is incorrect.

Let

```text
a_k = binom(d,k)(-J)^(d-k),  0<=k<=d,
```

so that `sum_k a_k X^k=(X-J)^d`.  Then the coefficient array

```text
x_(m,k)=c_m a_k                                           (11b)
```

satisfies at `U=0`

```text
sum_(m,k) x_(m,k) 2^(mj)(j+N)^k
 = delta_(j,J) N^d.                                      (11c)
```

This is an explicit right inverse of the central fiber.  Moreover,

```text
sum_k |a_k| = (J+1)^d <= (B+1)^A,
```

and, by taking the coefficient `l1` norm in `(11a')` and using only
`|2^J-2^h|>=1` and `1+2^h<=2^(h+1)`,

```text
sum_m |c_m|
 <= (B+1) 2^((B+1)(B+2)/2).
```

Consequently

```text
log ||x||_1
 <= A log(B+1) + ((B+1)(B+2)/2)log 2 + log(B+1).       (11d)
```

This proved anchor has exactly the acceptable `A log B+B^2` scale.  It also
shows why a single Vandermonde condition number is not intrinsically fatal:
the geometric-node interpolation is paid only once.  The missing step is to
extend (11b) through the nilpotent `U` direction while retaining this
one-time color cost.  A naive coefficient recurrence repeatedly applies the
central-fiber inverse and can charge `B^2` at each of `O(A)` layers, producing
the unacceptable `AB^2` term.  Popov or dual-minimal-basis balancing must
prove that the full two-window extension shares the color filter across all
layers.

## 6. Exact finite evidence

`computations/t2_exact_leverage.py` computes (2) over `Q`, one target at a
time, without symbolic Smith forms or maximal-minor enumeration.  For
`L=2(B+1)`, `K=A+1`, `q=floor(A/2)`, exhaustive small-grid maxima are:

| `(A,B)` | shape of `Phi_q` | rank | max `log lambda_e` | worst-target lesson |
|---|---:|---:|---:|---|
| `(1,1)` | `8 x 8` | 6 | 1.8512 | low derivatives dominate |
| `(2,1)` | `24 x 24` | 18 | 7.5872 | low derivatives dominate |
| `(2,2)` | `36 x 36` | 27 | 14.0127 | middle color, derivative 0 |
| `(3,1)` | `40 x 32` | 28 | 16.2127 | color 1, derivative 0 |
| `(3,2)` | `60 x 48` | 42 | 26.9643 | color 0, derivative 0 |

The previously reported highest target `(A,B,j,r)=(3,2,2,3)` has

```text
lambda = 17944.3034...,  log lambda = 9.7950...,
```

whereas the worst target in the same matrix has log leverage `26.9643`.
Thus a proof for only the top coordinate cannot supply the stated
every-coordinate T2 theorem.

For the apparently worst low target `(j,r)=(0,0)` at fixed `B=1`, exact
values are:

| `A` | `q` | `log lambda_(0,0)` |
|---:|---:|---:|
| 1 | 0 | 1.8512 |
| 2 | 1 | 7.5867 |
| 3 | 1 | 16.2126 |
| 4 | 2 | 23.6385 |
| 5 | 2 | 32.5982 |
| 6 | 3 | 43.0384 |

This is compatible with `O(A log A)` with a nontrivial constant; it does not
prove that rate.  At fixed `A=2`, the same target has log leverage

```text
B=1,2,3,4,5,6:
7.5867, 13.7956, 16.9428, 18.3237, 19.2422, 19.5142.
```

The observed `B` growth is much smaller than the allowed `B^2 log B` term.
These are exact rational computations, but only finite evidence.

Three additional low-target checks give

```text
(A,B,q)=(4,2,2): log lambda = 42.9608,
(A,B,q)=(3,3,1): log lambda = 32.3871,
(A,B,q)=(4,3,2): log lambda = 49.9539.
```

They remain compatible with (8) and reinforce that the joint worst case must
be tested in low derivative directions.

## 7. The exact missing lemma

By (5), the corrected T2 theorem is equivalent to proving, uniformly for
every admissible target row `a`,

```text
D_(rho-1)(Phi_q without row a)
 <= exp(O(A log A + A log B + B^2 log B + L^2))
    D_rho(Phi_q).                                      (12)
```

A sufficient structure-preserving proof would be a bounded basis-extension
map: associate to every nonzero `(rho-1)`-minor in the numerator a bounded
number of `rho`-minors in the denominator so that the squared determinant
loss, including multiplicity, has logarithm bounded by (8).  In matroid
language this is a quantitative exchange theorem for the two-window
confluent Krylov frame.  Ordinary basis exchange gives no determinant ratio;
Hadamard gives the excessive rank factor (7).

An alternative sufficient lemma is a finite-section frame inequality for the
coefficient-Toeplitz operator in (9), with an explicit boundary correction of
height (8).  Pointwise invertibility, mean width, CAT(0) convexity, and a
generic matrix Christoffel bound do not supply that correction.

## 8. Status for the Schanuel gate

What is now **proved**:

1. the ordinary inverse in the old T2 statement must be replaced by a
   pseudoinverse or image-restricted inverse;
2. the corrected leverage is the exact adjacent all-chart positive ratio
   (5);
3. it decreases under oversampling;
4. the packet is the structured two-window frame (9);
5. generic determinant estimates miss the Roy budget by a rank factor.

What remains **open** is (12), or an equivalent Toeplitz-boundary theorem.
The finite computations support rather than refute the requested asymptotic
scale, but they also show that the earlier highest-target evidence was not a
worst-case test.  Therefore T2 is sharper and better posed after this audit,
but it is not closed and cannot yet be used as a proved Schanuel step.

## 9. Popov/minimal-basis balancing and its metric cost

The T1 observation about a possible `A/2` balanced degree has a precise
source.  In the raw `n x 2n` polynomial matrix (9), row `(j,r)` has degree at
most `r`.  Therefore the total natural row-degree budget is

```text
(B+1) sum_(r=0)^A r = (B+1)A(A+1)/2 = nA/2.           (13)
```

If a right-prime row-reduced form is a minimal basis and `K(U)` is a dual
right minimal basis, the standard dual-minimal-basis degree identity makes
the sum of the `n` right minimal indices equal to the row-degree sum.  Thus a
balanced distribution would indeed have average index `A/2`.  This explains
the observed `floor(A/2)` degrees conceptually.

There are two gaps between (13) and the needed theorem.

First, the displayed raw rows are not automatically row reduced.  The top
`U^r` coefficient in row `(j,r)` is

```text
2^(mj) m^r j^k.
```

For `j=0`, only `k=0` survives, so the `A+1` leading rows in that color are
supported on only `L=2(B+1)` distinct `m` columns.  If

```text
A+1 > 2(B+1),
```

this part of the leading-row matrix already has deficient rank.  One must
first compute a shifted/Popov row profile; the equality `delta=nA/2` cannot
be asserted uniformly from the natural degrees.  Even when the total dual
degree is at most `nA/2`, a bound on the sum does not prove that the largest
minimal index is `O(A)` or `floor(A/2)`.

Second, degree balancing does not imply Gram balancing.  Suppose a polynomial
column completion is chosen in the form

```text
W(U)=[R(U),K(U)],       H(U)W(U)=[I_n,0],              (14)
```

where `R` is a right inverse and `K` a kernel basis.  In balanced coordinates
the equation is trivial, but the original coefficient norm is

```text
||x||_2 = || W(U)y(U) ||_(coefficient l2),             (15)
```

not `||y||_2`.  On finite coefficient sections the convolution matrix
`T(W)` gives the comparison

```text
sigma_min(T(W))^2 ||y||_2^2
 <= ||T(W)y||_2^2
 <= sigma_max(T(W))^2 ||y||_2^2.                       (16)
```

Hence using the identity Gram in Popov coordinates without charging `T(W)`
changes the theorem.  In particular, for every target,

```text
||R e||_2^2 >= lambda_e(Phi_q),
```

so any completion containing that right-inverse column satisfies

```text
log ||T(W)|| >= (1/2) log lambda_e(Phi_q).             (17)
```

The exact `B=1,A=6` low-target computation gives the lower bound

```text
log ||T(W)|| >= 21.519...
```

in the original monomial/ordinary-jet metric.  This is compatible with the
allowed `O(A log A)` term, but proves that a nontrivial height cost is real.
The role of a successful Popov argument is therefore to show

```text
degree(W)=O(A),
log ||T(W)||=O(A log A+A log B+B^2 log B),             (18)
```

not merely the first statement.  A one-chart confluent Vandermonde inverse
can have a much worse apparent condition number; the desired proof has to
construct `W` from the full two-window frame so that adjacent Pluecker
cancellation is retained.  Equation (5) is the invariant way to measure
whether that construction has succeeded.

## 10. Barycentric conjugation: a concrete height mechanism

There is a promising way to reconcile the one-time `B^2` interpolation cost
with `O(A)` nilpotent layers.  It is more specific than an appeal to generic
Popov form.

Put `x_j=2^j` and

```text
beta_j = product_(h != j)(x_j-x_h),   w_j=beta_j^(-1),
L_J(z) = product_(h != J)(z-x_h)/beta_J.
```

For `j != J`, direct cancellation gives the exact identity

```text
L_J'(x_j)
 = beta_j/(beta_J(x_j-x_J))
 = (w_J/w_j)/(x_j-x_J).                              (19)
```

Thus the apparently large cross-color derivative matrix is diagonally
similar to a matrix containing only reciprocal node gaps.  If `D=diag(w_j)`,
then the `w_J/w_j` factor in (19) disappears from `D M D^(-1)`.  For the
standard double-Hermite cardinal polynomial

```text
C_J(z) = (1-2L_J'(x_J)(z-x_J)) L_J(z)^2,              (20)
```

which satisfies `C_J(x_j)=delta_(j,J)` and `C_J'(x_j)=0`, the off-diagonal
leading factors are squared and the corresponding balancing uses
`diag(w_j^2)`.

The cost of returning to the unbalanced basis is paid only at the two
endpoints of a product.  Since

```text
log |beta_j| <= sum_(h != j) log(2^j+2^h)=O(B^2),
```

one has

```text
log cond(diag(w_j^a))=O_a(B^2).                       (21)
```

It does not multiply by the number of nilpotent layers.  Inside the balanced
basis, logarithmic derivatives involve ratios

```text
x_j/(x_j-x_h).
```

For `h<j` these are uniformly `O(1)`, while for `h>j` they decay
geometrically; hence

```text
sum_(h != j) |x_j/(x_j-x_h)| = O(B).                  (22)
```

Standard elementary-symmetric bounds then suggest an `s`-th Taylor-layer
cost `(CB)^(O(s))`, i.e. logarithmic cost `O(s log(B+1))`, after
conjugation.  Combining (21) with `s<=A` has precisely the desired shape

```text
O(B^2 + A log(B+1)).                                  (23)
```

Equations (19), (21), and (22) are proved elementary identities/bounds.  What
is not yet proved is that the full two-window, additive-jet Popov completion
can be organized entirely in this conjugated Hermite basis with no extra
`AB^2` loss at the finite Toeplitz boundaries.  A closure proof should:

1. use the double cardinal family (20) to obtain a color projector flat to
   first order in `UN`;
2. express every higher correction in the `D`-balanced color basis;
3. show by a majorant-series recurrence that the order-`s` correction is at
   most `(C(A+1)(B+1))^(Cs)` after divided-power normalization;
4. conjugate back only once and combine with the additive shift polynomial
   `(X-J)^d` from (11b).

This would prove a right-inverse coefficient bound of the T2 scale and, by
Theorem 3.1, the leverage bound.  It would simultaneously explain why the
right minimal indices balance near `A/2`: two-window Hermite interpolation
removes the constant and first color-motion defects before the nilpotent
recurrence starts.  At present this is a sharply formulated proof program,
not a completed recurrence theorem.

## 11. One-time color conditioning and the exact Toeplitz boundary matrix

The `B^2` cost can be separated from the finite-section problem rigorously.
This reduces the remaining gap to one explicit matrix Padé estimate.

Let `M(U)` be the first `n x n` window in (9), put

```text
M_0=M(0),  T(U)=A_U^(B+1),  T_0=T(0),
```

and use the constant column preconditioner

```text
C=diag(M_0^(-1), M_0^(-1)T_0^(-1)).                  (24)
```

Then the two-window matrix has the exact form

```text
H(U)C = [F(U),G(U)],
F(U)=M(U)M_0^(-1),
G(U)=T(U)F(U)T_0^(-1),
F(0)=G(0)=I_n.                                        (25)
```

Every column of `M_0^(-1)` is exactly the central-fiber selector (11b).
Therefore the proved bound (11d), applied to all `(J,d)`, gives

```text
log ||M_0^(-1)||_2
 <= ((B+1)(B+2)/2)log 2
    + A log(B+1) + O(log((A+1)(B+1))).                (26)
```

The diagonal matrix `T_0^(-1)` has entries `2^(-(B+1)j)` and operator norm
at most one.  Hence (26) also bounds the second block of `C`.  If
`z` solves the preconditioned lifted equation, then `Cz` solves the original
one, and

```text
lambda_e(Phi_q(H))
 <= ||C||_2^2 lambda_e(Phi_q([F,G])).                 (27)
```

Thus the full geometric-Vandermonde conditioning is paid **once** in (27).
No recurrence is allowed to reinsert it.

There is also an explicit formula for the columns of `F`.  If its input
coordinate is `(J,d)`, then on color block `j` it is

```text
F_(j;J,d)(U,N)
 = L_J(2^j exp(UN)) (j-J+N)^d mod N^(A+1).            (28)
```

This follows by substituting the product coefficients `c_m a_k` from
(11a')--(11b).  Formula (28) is the exact point where barycentric conjugation
(19) applies.  It also displays the additive translation matrices
`(j-J+N)^d`; their products obey the translation group law, so a successful
path expansion should charge `A log(B+1)` at its endpoints rather than at
every intermediate color.

### Exact finite Toeplitz reduction

Write

```text
F(U)=sum_(r=0)^A F_r U^r,
G(U)=sum_(r=0)^A G_r U^r.
```

For polynomial inputs `a,b` of degree at most `q`, set `u=a+b`, `v=b`.
The selector equation becomes

```text
F u+(G-F)v=e.                                         (29)
```

Since `F(0)=I`, it has a unique formal inverse.  Define

```text
P(U)=F(U)^(-1)=sum_(t>=0) P_t U^t,
R(U)=P(U)(G(U)-F(U))=sum_(t>=1) R_t U^t,
p(U)=P(U)e=sum_(t>=0) p_t U^t.                        (30)
```

Multiplying (29) by `P` gives

```text
u+Rv=p.                                               (31)
```

For a chosen `v_0,...,v_q`, the low coefficients uniquely determine

```text
u_t=p_t-sum_(s=0)^t R_(t-s)v_s,  0<=t<=q.             (32)
```

The original polynomial residual has degree at most `q+A`.  Consequently it
vanishes identically if and only if the next `A` formal coefficients vanish:

```text
sum_(s=0)^q R_(q+i-s)v_s = p_(q+i),  1<=i<=A.         (33)
```

Indeed, (32)--(33) say that the formal residual in (31) vanishes through
degree `q+A`; multiplying by `F` gives a polynomial residual of degree at
most `q+A`, hence zero.  The converse is immediate.

Define the finite block-Hankel/Toeplitz boundary matrix

```text
B_q(R) = [ R_(q+i-s) ]_(1<=i<=A, 0<=s<=q).            (34)
```

Then T1 is equivalent to solvability of

```text
B_q(R) v = (p_(q+1),...,p_(q+A))^T                   (35)
```

for every constant target `e`, and T2 reduces to a norm bound for a solution
of (35), followed by reconstruction (32) and the one-time factor (27).
This is an exact equivalence, not a heuristic use of pointwise Gram matrices.

The remaining unproved estimate can now be stated without any ordinary
inverse of the singular lifted row Gram:

```text
min_(B_q(R)v=p_tail) (||v||_2^2+||p_low-(Rv)_low||_2^2)
 <= exp(O(A log A+A log B))                            (36)
```

after the barycentric and additive translation balancing implicit in
(28).  Equations (26)--(27) then add `O(B^2+A log B)` exactly once and yield
the desired T2 scale.

Generic Toeplitz or Padé estimates still multiply the coefficient height by
the block rank and do not prove (36).  What is now missing is narrower: a
balanced boundary controllability estimate for the single matrix (34).
The two key structural facts available for that estimate are `R_0=0` and
the representation (28), whose barycentric transition ratios telescope by
(19).  A counterexample would have to make the selected right-hand sides
`p_tail` exponentially ill-conditioned in this balanced boundary system;
none occurs in the exact all-target grid of Section 6.

## 12. Why existing block Christoffel--Darboux theory does not close (36)

The closest identified reference is A. Sakhnovich,
*Discrete self-adjoint Dirac systems: asymptotic relations, Weyl functions
and Toeplitz matrices*, [arXiv:1912.05213](https://arxiv.org/abs/1912.05213).
Its hypotheses are substantially stronger than the presence of a block
Toeplitz array:

1. the moments satisfy `s_k=s_(-k)^*` and every square block Toeplitz section
   `S(N)={s_(k-i)}>0`;
2. `S(N)` obeys a self-adjoint displacement identity
   `AS-SA^*=i Pi J Pi^*`;
3. the transfer matrices come from a self-adjoint discrete Dirac recurrence;
4. positivity/Herglotz structure supplies the reproducing kernel and the
   sign used in the Christoffel--Darboux telescoping formula.

The paper's Theorem 3.1 telescopes products
`W_k(mu)^* C_k W_k(lambda)` using precisely that recurrence.  It is not a
theorem for an arbitrary coefficient-Toeplitz matrix, and its asymptotic
result would not by itself give the explicit finite arithmetic height in
(36).

Our exact boundary object fails the entry hypotheses before quantitative
issues arise.  `B_q(R)` is generally rectangular; even when square it is not
symmetric, and it has a large kernel.  The positive matrix
`B_q(R)B_q(R)^*` is therefore singular in the typical tall cases.  Passing to
its row image is legitimate, but no shift-invariant Hermitian moment sequence
or self-adjoint Dirac recurrence on that quotient has been constructed.
The commuting pair `(A_U,J)` is simultaneously triangular but nonnormal in
the coefficient metric; commutativity does not replace self-adjointness.

`computations/t2_toeplitz_boundary.py` constructs (24)--(35) exactly.  The
first cases give:

| `(A,B,q)` | shape of `B_q(R)` | rank | symmetric? | rank of `BB^T` |
|---|---:|---:|---:|---:|
| `(1,1,0)` | `4 x 4` | 2 | no | 2 |
| `(2,1,1)` | `12 x 12` | 6 | no | 6 |
| `(3,1,1)` | `24 x 16` | 12 | no | 12 |
| `(2,2,1)` | `18 x 18` | 9 | no | 9 |

The selected low target is exactly solvable in every case.  The observed
rank equals `nA/2`, the natural row-degree total (13), in this small range.
This is evidence for the minimal-basis interpretation, not a theorem: when
`A+1>2(B+1)` the leading-row defect discussed in Section 9 can lower the
Popov degree, and larger symbolic cases require a modular implementation.

Accordingly, importing the Sakhnovich formula would be circular: one would
first have to construct the missing positive quotient recurrence, and that
construction would already contain the hard boundary estimate.  A valid
replacement sufficient for T2 is now precisely one of the following:

```text
(a) a positive self-adjoint displacement identity on im(B_q(R)^T),
    with boundary terms of height O(A log A+A log B); or

(b) a direct singular-value/right-inverse bound for (34) in the
    barycentric-translation balanced metric, again with that height.
```

No such identity is currently proved.  This is a real obstruction, not a
missing citation.  The strict progress is that all geometric-color
conditioning has already been isolated in the one-time constant map (24),
so (a) or (b) is forbidden from paying another `B^2` at each recurrence
step.

## 13. A rigorous pathwise bound, and why it is not yet (36)

The endpoint-telescoping part of the proposed argument can in fact be
proved exactly.  It is useful to separate it from the still-missing
controllability estimate.

Let `x_j=2^j`, let `w_j=beta_j^(-1)` as in (19), and let `D` act by `w_j`
on every additive-jet coordinate in color `j`.  Put `z=UN`.  Formula (28)
gives the following exact entries of `D F D^(-1)`.  On the diagonal they
contain

```text
 (w_j/w_j)L_j(x_j exp(z))
   = product_(h != j) (1+a_(jh)(exp(z)-1)),            (37)
 a_(jh)=x_j/(x_j-x_h),
```

and off the diagonal they contain

```text
 (w_j/w_J)L_J(x_j exp(z))
   = a_(jJ)(exp(z)-1)
     product_(h != j,J) (1+a_(jh)(exp(z)-1)).          (38)
```

These are identities, not asymptotic comparisons.  Moreover

```text
 sum_(h != j) |a_(jh)| <= B+2.                         (39)
```

Indeed, the terms with `h<j` are bounded by a convergent correction to
`j`, while those with `h>j` form a convergent geometric tail.  Expanding
first in `t=exp(z)-1`, the coefficient of `t^s` in (37)--(38) is bounded
by `(2(B+2))^s/s!` (the factor `2` also covers the distinguished
off-diagonal factor in (38)).  Since

```text
 [z^r](exp(z)-1)^s = s! S(r,s)/r!,
```

and `sum_s S(r,s) X^s <= (C(X+1))^r r!` for `X>=1`, it follows that, for
`0<=r<=A`, every coefficient in (37)--(38) is at most

```text
 (C(B+1))^r.                                          (40)
```

The remaining factor in (28) is a literal translation.  If `Tau_c` is the
matrix of `p(N) -> p(N+c)` on polynomials of degree at most `A`, then

```text
 Tau_c Tau_d = Tau_(c+d),
 ||Tau_c|| <= (A+1)^(1/2)(1+|c|)^A.                   (41)
```

Consequently a product along an arbitrary color path pays the translation
cost only for the endpoint displacement.  The barycentric ratios telescope
at the same time:

```text
 product_l (w_(j_(l+1))/w_(j_l)) = w_(j_end)/w_(j_start). (42)
```

Equations (40)--(42) prove a genuine **pathwise height theorem**: after one
endpoint barycentric factor of height `O(B^2)`, a path using at most `A`
Taylor layers has logarithmic height

```text
 O(A log(B+1)+A log(A+1)).                            (43)
```

They rigorously rule out the feared `A B^2` loss for any fixed path.
`computations/t2_balanced_path_identities.py` checks (37)--(39) and the
exact group law (41) over `Q` in a bounded grid.

This still does **not** prove (36).  The boundary matrix sums many such
paths, and a bound on the norm of each summand gives an upper bound for
`B_q(R)`, whereas (36) needs a lower bound on its nonzero singular values
in the selected target directions.  Destructive interference between paths
is invisible to (37)--(43).  Equivalently, endpoint telescoping controls
coefficient height but not the Bezout coefficients needed to solve (35).

Nor can cancellation simply be removed by declaring the boundary matrix
totally nonnegative in the current coordinates.  A necessary condition for
row and column sign changes to make a matrix entrywise nonnegative is that
the product of the four signs on every nonzero bipartite `4`-cycle be
positive.  This condition is invariant under the diagonal barycentric
conjugation.  In the exact case `(A,B,q)=(2,1,1)`, rows `1,5` and columns
`0,2` of `B_q(R)` form

```text
[ -6   6 ]
[ -3  -7 ],                                             (44)
```

whose four-entry sign product is negative.  Analogous negative cycles occur
for `(3,1,1)` and `(2,2,1)`.  Hence a direct totally-nonnegative planar-path
model, even after diagonal sign/barycentric scaling, is impossible.  A
non-diagonal basis change could still reveal positivity, but constructing
one with controlled condition number is again substantive.  The exact
check is `computations/t2_boundary_sign_obstruction.py`.

There is also a precise obstruction to using the T1 killer as the missing
inverse by itself.  The second-order killer (15) is multiplication by a
polynomial of `X`-degree `2B+2`; multiplication does not preserve the fixed
rectangle defining `M(U)` unless one also chooses a reduction map.  The
power-compression proposition (T1, Section 10) proves that its `r`-th Rees
class has both `X`- and `Y`-degree at least `r(B+1)`.  Thus an iteration of
that single killer cannot supply a rectangle-preserving representative via
ambient `(F,G)` reduction.  (Multiplication followed by reduction in the
directional-jet quotient is of course an endomorphism, but bounding that
reduction is exactly the issue.)  Choosing such reductions back into the
rectangle requires target-dependent trimmed-Sylvester syzygies whose
bounded Bezout norm would prove (36).  Invoking them without constructing
and bounding them would therefore be circular.

Finally, the phrase "after ... balancing" in (36) must be made literal in
any future proof: the displayed Euclidean norm changes under `D` and
`Tau_c`.  Equations (21) and (41) give the endpoint comparison back to the
original coefficient norm, but an unspecified balanced norm is not itself
a theorem.  The remaining valid gate is therefore narrower than before:

```text
construct a target-dependent trimmed-Sylvester/path homotopy on (34)
whose balanced Bezout coefficients satisfy (43), then charge D and Tau
exactly once when returning to the original coefficient metric.           (45)
```

No such homotopy is presently proved.  The new result proves all local and
pathwise height estimates needed by (45), while isolating cancellation and
rectangle closure as the sole unsolved global step.

## 14. Explicit balanced metric and the twisted Weyl coefficients

The jet--Weyl factorization makes the metric and the location of the color
twist completely explicit.  Work in divided `X`-jet coordinates and write

```text
 F_s=L^s C^s/s!,
 G_s=D L^s(C+cI)^sD^(-1)/s!,
 Delta_s=G_s-F_s,
 c=B+1,  D_(j,r)=2^(cj).                              (46)
```

Thus `G-F=sum_(s>=1) U^s Delta_s`; equivalently

```text
 Delta_s=L^s(D(C+cI)^sD^(-1)-C^s)/s!,                (47)
```

because `D` commutes with `L`.  This is precisely the coefficient operator
hidden in (37)--(38), not a different recurrence.

Here is one literal balanced norm.  Set `h=B+1` and

```text
 Q_(j,r)=w_j h^r,
 ||z||_bal=||Qz||_2,
 ||(z_0,...,z_q)||_bal^2=sum_t ||Qz_t||_2^2.          (48)
```

The signs of the `w_j` do not affect this norm.  The `w_j` factor is exactly
the barycentric conjugation in (37)--(38).  The factor `h^r` makes additive
translation uniformly controlled: for `|a|<=B`,

```text
 ||Q Tau_a Q^(-1)||_2 <= sqrt(A+1) 2^A.              (49)
```

Indeed its `(r,d)` entry is
`binom(d,r)(a/h)^(d-r)`, so every column has `l1` norm at most `2^d`, and
the Frobenius bound proves (49).  Also

```text
 QL^sQ^(-1)=h^sL^s,
 cond_2(D)=2^(B(B+1)).                                (50)
```

Equations (37)--(42), now read in (48), give for every fixed matrix-product
path built from the `F_s` a logarithmic bound

```text
 O(A log(A+1)+A log(B+1)).                            (51)
```

For a path whose final coefficient is `G_s`, (47) adds the single endpoint
comparison `cond(D)`, hence `O(B^2)` once.  This is important: in the exact
boundary reduction

```text
 P_t=sum_(-1)^ell F_(s_1)...F_(s_ell),
 R_t=sum_(a+b=t) P_a Delta_b,                         (52)
```

where the first sum runs over compositions `s_1+...+s_ell=t`, every path in
`P_t` has no `D`, and every path in `R_t` has exactly one terminal
`Delta_b`.  It therefore cannot accumulate an `A B^2` cost.  There are at
most `2^(t-1)` compositions, and expanding intermediate indices contributes
at most `n^t` paths.  For `t<=q+A=O(A)`, these combinatorial multiplicities
add only

```text
 O(A log n)=O(A log(A+1)+A log(B+1)).                 (53)
```

Consequently (46)--(53) prove the following coefficient-side estimate in
the explicit norm (48):

```text
 log ||Q P_t Q^(-1)||,
 log ||Q R_t Q^(-1)||
   <= O(B^2+A log(A+1)+A log(B+1)),  t<=q+A.          (54)
```

This connects the path lemma directly to the twisted operators requested by
the Weyl normal form and removes the ambiguity in the phrase "after
balancing".  It also pinpoints what (54) does not do.  It is an **upper**
bound for the coefficient operators.  Inequality (36) asks for a bounded
solution of the finite system made from the `R_t`, hence a selected lower
singular-value/Bezout bound.  Neither (47) nor (54) prevents the negative
four-cycle cancellation in (44).  The only remaining analytic T2 gate is
therefore the target-direction lower bound for this explicit, twisted,
weighted controllability matrix; all norm conversions and all individual
coefficient heights are now accounted for.

## 15. The first twisted transfer is an exact double Vandermonde

The first coefficient in (47) has more structure than its rank suggests.
Put

```text
 K=DCD^(-1)-C+cI,  so Delta_1=LK,  c=B+1.             (55)
```

Order jet data first by derivative order and then by color.  The operator
`K` is upper block triangular in derivative order, and every diagonal block
is the same `(B+1)x(B+1)` matrix `K_0`.  To see this uniformly, filter
`P_(A,B)` by `X`-degree.  The Euler operator `Y partial_Y` preserves the
filtration.  On the quotient of exact `X`-degree `r`, the divided `r`-th
derivative identifies the color data with evaluation of a degree-`B`
polynomial at `x_j`; hence the induced block is independent of `r`.

Let `V_0=(x_j^m)_(0<=j,m<=B)` and
`C_0=V_0 diag(0,...,B)V_0^(-1)`.  Then

```text
 (C_0)_(jJ)=x_j L_J'(x_j).
```

With `S=diag(w_j)`, identity (19) gives, including the diagonal by taking
the limit,

```text
 (S K_0 S^(-1))_(jJ)
   = x_j/x_J^c * (x_j^c-x_J^c)/(x_j-x_J)
   = sum_(k=1)^c (x_j/x_J)^k.                         (56)
```

Therefore, if

```text
 V_+=(x_j^k)_(0<=j<=B,1<=k<=c),
 V_-=(x_j^(-k))_(0<=j<=B,1<=k<=c),
```

then the exact factorization is

```text
 S K_0 S^(-1)=V_+ V_-^T.                             (57)
```

In particular `K_0` is invertible and

```text
 det K_0
 =(-1)^(B(B+1)/2)
   product_(i<j)(x_j-x_i)^2 / product_j x_j^B.        (58)
```

For `x_j=2^j`, (58) becomes

```text
 (-1)^(B(B+1)/2)
 product_(d=1)^B (2^d-1)^(2(B+1-d))
 / 2^(B(B+1)(B+2)/6).                                (59)
```

The full determinant is `(det K_0)^(A+1)`.  Formula (57) also gives an
explicit inverse.  Standard Lagrange coefficient estimates at the geometric
nodes `2^j` and `2^(-j)` yield

```text
 log ||(S K_0 S^(-1))^(-1)|| = O(B^2).               (60)
```

There is an exact coherent inverse for the whole upper-triangular `K`.
Indeed the central-fiber selector for coordinate `(J,d)` is simply

```text
 L_J(Y)(X-J)^d.                                       (61)
```

Applying `Y partial_Y` and taking divided `X`-jets gives

```text
 C_((j,r),(J,d))
 = (C_0)_(jJ) binom(d,r)(j-J)^(d-r).                 (62)
```

Therefore, with `Tau_a` as in (41), every color block satisfies

```text
 K_(jJ)=(K_0)_(jJ) Tau_(j-J).                        (63)
```

Let `mathcal T=diag(Tau_0,...,Tau_B)`.  The translation group law now gives
the global similarity

```text
 K=mathcal T (K_0 tensor I_(A+1)) mathcal T^(-1).     (64)
```

Combining (49), (57), and (64) proves the full, coherent estimate

```text
 log ||Q K^(-1)Q^(-1)||
   =O(B^2+A log(B+1)+log(A+1)).                       (65)
```

Thus the first transfer has no hidden color-rank or height defect:
`Delta_1=LK` has rank exactly `(B+1)A`, and its color part can be inverted
at the admissible cost.  What remains is not repeated inversion of `K_0`.
It is the joint finite-horizon controllability of
`R_1,...,R_A`: `L` loses the bottom jet layer, and in (34) `R_1` occurs only
in the first boundary row, while later boundary rows are governed by higher
`R_s`.  Formula (65) normalizes the first transfer but does not make those
higher transfers triangular or positive.  The second-order killer or an
equivalent homotopy is still needed to couple the missing layers without
destructive cancellation.

`computations/t2_first_transfer_vandermonde.py` verifies the block
triangularity, (57), (58), and (64) exactly on a bounded grid.  The identities
above prove them for all `A,B`; the computation is only a regression test.

### Exact remaining finite-horizon lemma

The first transfer can now be normalized away without hiding any metric
cost.  Define

```text
 widehat R_t=R_t K^(-1),  y_s=K v_s.                 (66)
```

Then

```text
 widehat R_1=L                                             (67)
```

and (35) is exactly

```text
 sum_(s=0)^q widehat R_(q+i-s)y_s=p_(q+i),
 1<=i<=A.                                             (68)
```

All rows of (68) in additive derivative zero vanish identically.  Indeed
`F_s=L^sC^s/s!` and `Delta_s` have a left factor `L` for `s>=1`;
expanding the formal inverse with `F P=I` shows that every `P_t`, `t>=1`,
also has image in `im L`.  Hence `p_t=P_t e` and every `R_t`, `t>=1`, lie in
`im L`.  Removing these redundant bottom rows is legitimate and does not
use a pseudoinverse.

The sole unproved T2 statement is now the following concrete one:

```text
For q=floor(A/2), the truncated matrix in (68), after deleting its
zero derivative rows and using the explicit norm (48), has a right inverse
on the subspace of all tails (p_(q+1),...,p_(q+A)) arising from constant
targets, with logarithmic norm O(A log A+A log(B+1)).                    (69)
```

Equation (65) then restores `v_s` with one additional
`O(B^2+A log(B+1))` endpoint cost, and (32) reconstructs `u`.  Thus (69),
not inversion of the first color transfer, is the precise finite-horizon
obstruction left by this audit.  It involves the joint operators
`widehat R_2,...,widehat R_A`; neither their individual coefficient bounds
nor the rank of `widehat R_1=L` proves it.

## 16. Relative endpoint compatibility: the first nontrivial case

`FINITE-JET-TRANSLATION-BOUNDARY-LEMMA.md` and
`T2-TARGET-SUBSPACE-FESHBACH-AUDIT.md` refine (69) further.  After
conjugating by the translation blocks, the full finite-horizon map is a
moving-mode bulk plus an endpoint map reading top jet bands.  The bulk is
not onto the constant-target space from `A=3` onward, so ordinary Woodbury
is invalid; one must first solve in the cokernel of the bulk and then invert
the residual Schur map.

For `A=1` this program is complete: `q=0`, `widehat R_1=L`, and
`p_1=-LCe`, so `y=-Ce` is an explicit lift with logarithmic balanced norm
`O(log(B+1))`.

For `A=3,q=1`, `T2-A3-ENDPOINT-COMPATIBILITY.md` proves the exact raw-mode
formula for the endpoint columns and identifies a candidate compatibility
basis.  Exact computations for `B<=3` and modular computations through
`B=12` show, for `B>=2`,

```text
 compatibility rank = 4B-2,
 projected constant-target rank = 4B-3,
```

with all projected targets compatible.  The compatibility image is
generated by four top-jet channels.  In falling-color coordinates a
candidate basis consists of first-window degrees `1,...,B-1` and
second-window degrees `0,...,B-1`, in each of the two multiplier layers.
Appending these columns to the bulk and deleting six fixed Ferrers-boundary
rows gives a square matrix that is nonsingular on the checked grid.

These rank formulas are **evidence, not a uniform theorem**.  The exact
remaining `A=3` algebraic gate is nonvanishing of that fixed
confluent-Ferrers minor for every `B`.  The metric gate is a controlled
Neville/Popov inverse for the same minor.  A generic determinant or cofactor
bound, and a bare appeal to total positivity of `exp(xy)`, do not establish
the required mixed-jet triangular equivalence or the norm estimate.
