# OM-3: a proved growing region for `MatrixHermiteMZ`

## 0. Result

Let

```text
A=N^(a+o(1)),   B=N^(b+o(1)),   J=N^(s0+o(1)),
s0=32/25,       u=27/20.
```

For fixed real `y_*!=0`, the explicit matrix `H` from
`OM3-OVERSAMPLED-COMMONROY-FRAME-REDUCTION.md` satisfies

```text
sigma_min(H)>=exp(-N^(kappa_H+o(1))),
kappa_H=max(a+b,2b),                                  (0.1)
```

throughout the growing region

```text
a+b<s0,       2b<u.                                   (0.2)
```

Thus `MatrixHermiteMZ` is proved, with a subcritical exponent, on a genuine
two-parameter region.  For example,

```text
(a,b)=(1,1/5) gives kappa_H=6/5<u,
```

and the fixed-spectral-degree branch `b=0`, `a=t0=6/5`, is also proved.

The proof uses the origin Hermite packet rather than the full row surplus.
Its exact boundary is

```text
(A+1)(B+1)<=J+1,       equivalently A=o(J/B).           (0.3)
```

At the actual Common--Roy point,

```text
a+b=t0+t1=9/5>s0=32/25,
(t0+t1)-s0=13/25.                                     (0.4)
```

Therefore this theorem misses the production parameters by the precise
origin-jet dimension gap `13/25`.  The second inequality in (0.2) is already
satisfied there, since `2t1=6/5<u`; it is not the current obstruction.

## 1. Origin matrix as Hermite evaluation

Put

```text
L=(A+1)(B+1)
```

and use the original integral basis `z^a exp(bz)`.  The origin jet matrix is

```text
W[k,(a,b)]=D^k(z^a exp(bz))|_(z=0)
          =(k)_a b^(k-a),             0<=k<L.          (1.1)
```

For a polynomial

```text
P(X)=sum_(k=0)^(L-1) v_k X^k,
```

one has the exact transpose identity

```text
(W^T v)_(a,b)=P^(a)(b).                                (1.2)
```

Thus `W^T` is ordinary Hermite evaluation at the integer nodes
`0,1,...,B`, each with multiplicity `n=A+1`.

## 2. Explicit equal-multiplicity Hermite basis

For each node `b`, define

```text
l_b(X)=product_(0<=h<=B,h!=b) (X-h)/(b-h),
l_b(b)=1.                                               (2.1)
```

Write, formally at `X=b+t`,

```text
l_b(b+t)^(-n)=sum_(j>=0) r_(b,j) t^j.                  (2.2)
```

For `0<=a<n`, put

```text
H_(b,a)(X)
 =(X-b)^a/a! * l_b(X)^n
   * sum_(j=0)^(n-a-1) r_(b,j)(X-b)^j.                 (2.3)
```

At every `h!=b`, the factor `l_b(X)^n` gives a zero of order `n`.  At `b`,
(2.2) and truncation give

```text
H_(b,a)(b+t)=t^a/a! mod t^n.                           (2.4)
```

Consequently

```text
H_(b,a)^(c)(h)=delta_(b,h) delta_(a,c),
0<=c<n.                                                (2.5)
```

The coefficient vectors of (2.3) are exactly the columns of
`(W^T)^(-1)`.  This is a constructive inverse, not a determinant lower
bound.

## 3. Uniform coefficient bound

The integer spacing makes (2.3) quantitatively inexpensive.

First,

```text
||l_b||_1
 <=product_(h!=b)(1+h)/(|b-h|)
 <=(B+1) 2^B.                                         (3.1)
```

Hence

```text
||l_b^n||_1<=exp(O(n B+n log(B+2))).                   (3.2)
```

For (2.2), take `|t|=1/2`.  Since every nonzero integer `b-h` has modulus
at least one,

```text
|l_b(b+t)|^(-n)
 <=exp(O(n sum_(d=1)^B 1/d))
 <=exp(O(n log(B+2))).                                 (3.3)
```

Cauchy's estimate then gives, for `j<n`,

```text
|r_(b,j)|<=2^j exp(O(n log(B+2))).                     (3.4)
```

The remaining shifts `(X-b)^(a+j)` cost at most
`(B+1)^(a+j)`.  Combining (3.2)--(3.4), summing at most `n` terms, and using
`L=n(B+1)`, gives the deliberately robust bound

```text
log ||W^(-1)||_2=O(L log(L+2)).                        (3.5)
```

The sharper leading contribution in this construction is `O(AB+A log B)`,
but (3.5) already has the optimal power `a+b` needed here.

This avoids the quadratic-in-`L` loss of the determinant inequality.  The
gain comes from constructing every Hermite cardinal polynomial explicitly.

## 4. Divided jets and available rows

The normalized matrix used in the MZ reduction has rows `D^k/k!` and
columns `z^a exp(bz)/a!`.  Restricting to the origin rows `0<=k<L` gives

```text
C_0=diag_(0<=k<L)(1/k!) W diag_(a,b)(1/a!).             (4.1)
```

Equations (3.5), (4.1), and `log(L!)=O(L log L)` imply

```text
sigma_min(C_0)>=exp(-O(L log(L+2))).                   (4.2)
```

These rows exist whenever `L<=J+1`.  In exponent notation, a strict
sufficient condition is `a+b<s0`.  Under it,

```text
sigma_min(C)>=sigma_min(C_0)
 >=exp(-N^(a+b+o(1))).                                 (4.3)
```

This already proves stable sampling for the original matrix on the region
`a+b<s0`, independently of translated nodes.

## 5. Transfer to the reduced matrix `H`

For the node packet `0<=m<=B`, let

```text
U[m,h]=exp(h m y_*),
H=(U^(-1) tensor I) C_nodes.                            (5.1)
```

Equivalently,

```text
C_nodes=(U tensor I) H.                                (5.2)
```

Since `C_nodes` contains the origin rows,

```text
sigma_min(C_nodes)>=sigma_min(C_0).                    (5.3)
```

Also (5.2) gives

```text
||H x||_2>=||C_nodes x||_2/||U||_2.                    (5.4)
```

For fixed real `y_*`, every entry of `U` has logarithm at most
`O_(y_*)(B^2)`, so

```text
log ||U||_2=O_(y_*)(B^2+log(B+2)).                    (5.5)
```

Combining (4.2)--(5.5) proves (0.1).  If `Re(y_*)=0`, then
`||U||_2<=B+1`, and the `2b` term disappears.  Notice that this transfer
uses the norm of `U`, not its inverse; spectral separation is unnecessary
for the lower bound once `H` has already been defined and `U` is invertible.

## 6. Jet-order convolution and its noncommutative boundary

Let `ell_beta` be the spectral cardinal polynomial from the preceding
reduction and define

```text
D_s[h,beta]
 =1/s! partial_x^s ell_beta(exp(x y_*))|_(x=h),
F_r[k,h]=h^(k-r)/(r! (k-r)!),       k>=r.              (6.1)
```

Leibniz applied to the exact formula for `H` gives

```text
H[(beta,k),(a,h)]
 =sum_(r+s=a) D_s[h,beta] F_r[k,h],
D_0[h,beta]=delta_(h,beta).                            (6.2)
```

This is a jet-order lower-triangular convolution.  Moreover it has a
once-paid formal inverse.  With

```text
U[m,h]=exp(h m y_*),       0<=m,h<=B,
```

and matrix orientation `mathsf D(t)[beta,h]`, one has

```text
mathsf D(t)
 :=sum_(s>=0) D_s^T t^s
 =U^(-1) diag_(0<=m<=B)(exp(m y_* t)) U,                (6.3)

mathsf D(t)^(-1)
 =U^(-1) diag_(0<=m<=B)(exp(-m y_* t)) U.               (6.4)
```

Thus the formal `D_s` convolution itself need not pay a fresh spectral
condition number at every jet order.

However, (6.2) is not a product of `mathsf D` with a block-diagonal Hermite
frame.  In matrix notation its summands contain

```text
D_s^T diag_h(F_r[k,h]),                                 (6.5)
```

and the diagonal multiplier depends on `h`.  In general

```text
[D_s^T, diag_h(F_r[k,h])] !=0.                          (6.6)
```

Consequently (6.4) cannot be applied to the sampled `k` rows to cancel all
cross-colour terms.  Treating the lower-order terms by scalar confluent
annihilation requires separating all sequences

```text
k |-> h^(k-r) (k)_r,       0<=h<=B, 0<=r<a,
```

whose recurrence order is `a(B+1)`.  At the top level this again requires

```text
J+1 >= (A+1)(B+1),                                  (6.7)
```

which is precisely the already proved region (0.3), not an enlargement.

Equations (6.3)--(6.6) sharpen the open target: a production proof needs a
noncommutative block-observability/Gram estimate exploiting all `beta`
channels before scalar annihilation.  Merely citing the triangular identity
or the once-paid inverse of `mathsf D(t)` is insufficient.

## 7. Exact frontier relative to production

The proved region and the actual point compare as follows:

```text
proved origin-Hermite capacity:       a+b<s0=32/25;
proved real-ray metric condition:     2b<u=27/20;
actual coefficient exponent:          t0+t1=9/5;
actual real-ray metric exponent:       2t1=6/5<u;
missing origin capacity:               13/25.
```

Therefore the next theorem cannot be another improvement of the Hermite
coefficient bound at one node.  It must convert the translated-node surplus
`s1-t1=3/50` and derivative surplus `s0-t0=2/25` into a genuinely
rectangular Gram lower bound.  The total surplus `7/50` is positive, but the
one-node deficit `13/25` is much larger; a raw coordinate subpacket cannot
bridge it.

## 8. Status

```text
EXPLICIT_EQUAL_MULTIPLICITY_HERMITE_INVERSE     = PROVED
INVERSE_LOG_NORM_O(L_LOG_L)                    = PROVED
TWO_PARAMETER_REGION_A_B_O(J)                  = PROVED
FIXED_B_GROWING_A_AT_a=6/5                     = PROVED
MATRIX_HERMITE_MZ_KAPPA_MAX(a+b,2b)            = PROVED IN REGION (0.2)
JET_ORDER_CONVOLUTION_IDENTITY                  = PROVED
FORMAL_D_CONVOLUTION_INVERSE_PAID_ONCE          = PROVED
COMMUTATIVE_FACTORISATION_OF_FULL_H             = FALSE IN GENERAL
ACTUAL_POINT_ONE_NODE_DIMENSION_GAP             = 13/25
FULL_OVERSAMPLED_MATRIX_HERMITE_MZ              = OPEN
RESTRICTED_OM3                                  = OPEN
SCHANUEL                                        = NOT CLAIMED
```

## 9. Reproduction

Run

```powershell
python computations/check_om3_matrix_hermite_mz_subrayleigh.py
```

The checker constructs (2.3) over the rationals, verifies every Hermite jet
identity in nontrivial growing small cases, identifies its coefficient
matrix with the exact inverse transpose of (1.1), and checks all rational
parameter margins.
