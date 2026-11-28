# A=1 Toeplitz controllability determinant

## 1. Problem and status

For `B>=1`, put `n=B+1`, `b=(1,...,1)^T`, and

```text
D_ij = (i-j)/(q^(i-j)-1)  (i != j),     D_ii=0,
C_B(q) = [b,Db,...,D^B b].
```

This note proves the following uniform statement.

**Theorem.**  For every integer `B>=1` and every real `q>1`,

```text
det C_B(q) != 0.                                      (1)
```

In particular, the `q=2` controllability needed by the A=1 distributed
selector reduction holds for every `B`.

The stronger product formula in Section 6 is not yet proved.  It is recorded
as a conjecture and as a sharply specified recurrence target.

## 2. Self-adjoint and Loewner normalizations

Let

```text
Q=diag(1,q,...,q^B),       S=diag(1,q^(1/2),...,q^(B/2)).
```

Since

```text
D_ji = q^(i-j) D_ij,
```

we have

```text
D^T=Q D Q^(-1),           A=S D S^(-1)=A^T.          (2)
```

Write `x_i=q^i`.  Off the diagonal,

```text
A_ij = sqrt(x_i x_j) (log x_i-log x_j)
       / ((log q)(x_i-x_j)).                          (3)
```

Define the continuous diagonal value in (3) to be `1/log q`, and call the
resulting matrix `K`.  Then

```text
A=K-(1/log q) I.                                     (4)
```

Adding a scalar multiple of the identity changes the Krylov columns by a
unit upper-triangular binomial matrix.  It therefore does not change their
determinant.  Similarity by `S` also preserves cyclicity.  Thus (1) is
equivalent to cyclicity of

```text
v=S b=(sqrt(x_0),...,sqrt(x_B))^T
```

for `K`.

## 3. Strict total positivity of the logarithmic kernel

Set

```text
L(x,y) = (log x-log y)/(x-y),
L(x,x) = 1/x.
```

For positive `x,y`,

```text
L(x,y) = integral_0^infinity dt / ((x+t)(y+t)).       (5)
```

For increasing positive tuples `x_1<...<x_m` and `y_1<...<y_m`, Andreief's
identity gives

```text
det[L(x_i,y_j)]
 = 1/m! integral det[1/(x_i+t_k)] det[1/(y_j+t_k)] dt_1...dt_m.   (6)
```

On the ordered chamber `t_1<...<t_m`, both Cauchy determinants have the same
strict sign.  Their product is positive on a set of positive measure.
Therefore every minor in (6) is strictly positive.  Multiplication by
`sqrt(xy)/log q` preserves minor signs, so

```text
mathcal K(x,y)=sqrt(xy)L(x,y)/log q                  (7)
```

is a continuous symmetric strictly totally positive kernel, and `K` is its
collocation matrix on `x_i=q^i`.

We also need one boundary column.  As `y` decreases to zero,

```text
mathcal K(x,y)/(sqrt(y)|log y|) -> 1/(sqrt(x) log q). (8)
```

Strictness survives at this boundary.  Indeed, after removing the harmless
square-root factors, a minor with boundary column `1/x` and remaining
columns `L(x,y_j)` has the fixed-node Andreief representation

```text
1/(m-1)! integral
 det[1/x_i, 1/(x_i+t_1),...,1/(x_i+t_(m-1))]
 det[1/(y_j+t_k)] dt.                                (9)
```

The first determinant is a Cauchy determinant with the fixed node `t_0=0`;
again the two determinants have fixed matching signs.  Hence (9) is strictly
nonzero.  Thus

```text
w=(x_0^(-1/2),...,x_B^(-1/2))^T                     (10)
```

is a strict boundary kernel column.

## 4. Boundary-column cyclicity lemma

We use the standard finite oscillation consequence of strict total
positivity, stated here in the exact form needed.

**Lemma.**  Let `M=[mathcal K(x_i,x_j)]` be a symmetric collocation matrix of
a continuous strictly totally positive kernel, and let `w` be a strict
boundary kernel column as above.  Then `w` is cyclic for `M`.

**Proof.**  The oscillation theorem gives positive simple eigenvalues
`lambda_0>...>lambda_(n-1)` and an eigenvector `u_r` with exactly `r` sign
changes.  Its kernel transform

```text
f_r(y)=sum_i u_r(i) mathcal K(x_i,y)
```

satisfies `f_r(x_j)=lambda_r u_r(j)`, hence has at least `r` zeros between
successive nodes.  The strong variation-diminishing theorem for a strict
totally positive kernel says that this transform has at most `r` zeros,
counting an endpoint boundary zero.  More explicitly, divide the kernel
column at `y>0` by the positive scalar `sqrt(y)|log y|`.  This column scaling
preserves strict total positivity, and (8)--(9) extend the scaled kernel
strictly to `y=0`, with boundary column `w/log q`.  The scaled transform has
the same signs at the positive nodes.  If `u_r^T w=0`, it has the `r`
interior zeros just found and one additional zero at the extended endpoint
`y=0`, contradicting strong variation diminution.  Thus every spectral
projection `u_r^T w` is nonzero.  Since the eigenvalues are distinct, the
Vandermonde spectral factorization of
`[w,Mw,...,M^(n-1)w]` is nonsingular.  QED.

The use of the oscillation/variation-diminishing theorem is legitimate here
because (6) and (9) verify its strict minor hypotheses, including the only
boundary point used in the proof.

## 5. Completion of the nonvanishing theorem

The geometric grid makes `K` symmetric Toeplitz: its entries depend only on
`|i-j|`.  Let `R` reverse the coordinates.  Then `RK=KR`, and

```text
v=q^(B/2) Rw.                                         (11)
```

The lemma makes `w` cyclic.  Commutation with `R` makes `v` cyclic as well.
Equations (2)--(4) transfer cyclicity back to `(D,b)`, proving (1).

There is also an exact Hankel certificate.  From `D^T Q=QD`,

```text
H_B = C_B^T Q C_B,
(H_B)_(r,s) = b^T Q D^(r+s)b,
det H_B = q^(B(B+1)/2) det(C_B)^2.                    (12)
```

Thus the theorem can equivalently be read as strict positivity of this
finite moment determinant.  Identifying its orthogonal polynomials remains
a plausible route to the missing product formula.

## 6. Product conjecture and exact recurrence target

All exact data through symbolic `B=4`, together with exact specializations
at larger `B`, support

```text
det C_B(q) = (-1)^(B(B+1)/2)
             (q-1)^(B(B^2-1)/3)
             product_(k=2)^B [k]_q^(2(B-k+1)(B-2k+1)),               (13)

[k]_q=(q^k-1)/(q-1).
```

This reproduces

```text
B=1: -1,
B=2: -(q-1)^2/(q+1)^2,
B=3:  (q-1)^8/(q^2+q+1)^4,
B=4:  (q-1)^20/((q^2+1)^6(q^2+q+1)^4),
B=5: -(q-1)^40(q+1)^8/([5]_q^8(q^2+1)^8).
```

No finite verification is used in the proof of (1), and (13) is not promoted
to a theorem.  An equivalent one-step target is

```text
Delta_B/Delta_(B-1)
 = (-1)^B (q-1)^(B(B-1))
   [B]_q^(-2(B-1))
   product_(k=2)^(B-1) [k]_q^(4B-6k+2).              (14)
```

Proving (14), for example by an explicit q-Newton/Lanczos pivot, would close
the full formula.  The total-positivity proof establishes that no additional
real zero can obstruct the selector for `q>1`, but it does not determine the
cyclotomic valuations required by (13).

## 7. Reproduction and theorem boundary

Run

```powershell
python computations/check_a1_toeplitz_controllability.py
```

The checker verifies the displacement, self-adjoint, Hankel, reversal and
finite product identities exactly.  The all-`B` nonvanishing statement rests
on the analytic strict-total-positivity proof above; the checker does not
mislabel bounded formula tests as an all-parameter proof.

The oscillation and strong variation-diminishing results used in Section 4
are the classical Gantmacher--Krein and Schoenberg--Karlin theorems.  A
finite-matrix reference is A. Pinkus, *Totally Positive Matrices*, Theorem
5.3, Cambridge University Press (2009),
https://doi.org/10.1017/CBO9780511691713.006.  The strict-kernel formulation
and its equivalence with strict variation diminution are reviewed in L.
Brown, I. Johnstone, and B. MacGibbon, *Variation Diminishing
Transformations*, Appendix 2,
https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Variation-diminishing-transformations.pdf.

Status:

```text
all B, all real q>1 nonvanishing: THEOREM;
q=2 nonvanishing for all B:       THEOREM;
general-q product (13):           OPEN;
recurrence (14):                  OPEN.
```
