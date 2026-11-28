# OM-3 coherent frame: a confluent divided-difference near-kernel

Date: 2026-11-26

## 0. Outcome

Let

```text
G_M[(m,k),(a,h)]
 =1/(a!k!) D^a[x^k exp(myx)]|_(x=h),
0<=m<=M, 0<=h<=B, 0<=k<=J, 0<=a<=A,                  (0.1)
```

where `y` is a fixed real number.  Put

```text
L=(A+1)(B+1),   n=L-1,   R=(M+1)(J+1).                (0.2)
```

There is an explicit nonzero vector `x` on the columns of `G_M` such that

```text
||G_M x||_2/||x||_2
 <=sqrt(RL) exp(B+|y|MB)
   [2B(1+|y|M)]^n/n!.                                 (0.3)
```

Consequently, when `A/(M+1)` tends to infinity,

```text
-log sigma_min(G_M)
 >=L log(A/(C_y M))-O_y(L+MB+log(J+M+2)).             (0.4)
```

In particular, on the Common--Roy epsilon track

```text
A=N^(1+o(1)), B=N^(epsilon+o(1)),
J=N^(1+epsilon/4+o(1)), M=N^(1/2+epsilon/8+o(1)),
0<epsilon<8/29,
```

one has

```text
-log sigma_min(G_M)
 >=N^(1+epsilon+o(1)).                                (0.5)
```

This contradicts the proposed max-type estimate, already for the full
node-oversampled coherent matrix,

```text
-log lambda_min(G_M^*G_M)
 <=O(A polylog A+B^2 polylog B+J polylog N),           (0.6)
```

whose power is only `1+epsilon/4`.  Thus the direct matrix-valued
Christoffel target in (0.6) is false at the production parameters.  This is
an actual near-kernel of the full rectangular matrix, including every one of
the `M+1` node rows.  It is not a square-minor or determinant argument.

The result does not prove or disprove OM-3 itself.  In particular, the type
audit `OM3-ACTUAL-RELATION-MAP-TYPE-AND-GRAM-AUDIT.md` shows that no current
production map quotients the Roy coefficient lattice in the required
direction.  A successful replacement must therefore build the corrected
certificate/resultant endpoint, or first declare a genuinely new restricted
domain and prove that it still contains the required Roy-small vector.
Schanuel's conjecture is not claimed.

## 1. The column vector

List each integer node `0,1,...,B` exactly `A+1` times.  Let `Delta_n` be
the order-`n` confluent divided difference on this list.  Equivalently,
`Delta_n(f)` is the leading coefficient of the degree-at-most-`n` Hermite
interpolant satisfying all jets of orders `0,...,A` at all the nodes.
There are unique coefficients `lambda_(a,h)` such that

```text
Delta_n(f)=sum_(h=0)^B sum_(a=0)^A lambda_(a,h) f^(a)(h).
                                                                    (1.1)
```

They are completely explicit.  Set

```text
omega(z)=product_(j=0)^B (z-j)^(A+1),
omega_h(z)=omega(z)/(z-h)^(A+1),
1/omega_h(h+t)=sum_(q>=0)c_(h,q)t^q.                  (1.2)
```

The contour formula for confluent divided differences is

```text
Delta_n(f)=1/(2 pi i) integral f(z)/omega(z) dz.
```

Taking the residues at the integer nodes gives

```text
lambda_(a,h)=c_(h,A-a)/a!.
```

Define

```text
x_(a,h)=a! lambda_(a,h)=c_(h,A-a).                   (1.3)
```

Then the `(m,k)` entry of `G_M x` is exactly

```text
(G_M x)_(m,k)=Delta_n(x^k exp(myx)/k!).                (1.4)
```

This uses all `L` columns and all `R` rows.  No minor is selected.

## 2. A lower bound for the norm of the functional

Apply `Delta_n` to the monic polynomial `P(X)=X^n`.  Since every order-`n`
divided difference of `P` is one,

```text
1=Delta_n(P)
  =sum_(h,a) x_(a,h) binom(n,a) h^(n-a).              (2.1)
```

Cauchy--Schwarz and `0<=h<=B` give, for `B>=1`,

```text
1<=||x||_2 sqrt(L) (2B)^n,
1/||x||_2<=sqrt(L)(2B)^n.                             (2.2)
```

This deliberately coarse estimate is sufficient.  It prices normalization
of the divided-difference functional without computing any determinant.

## 3. Uniform annihilation of every polynomial row

The Hermite--Genocchi formula, valid also when nodes coalesce, gives

```text
|Delta_n(f)|<=sup_(0<=t<=B)|f^(n)(t)|/n!.             (3.1)
```

For

```text
f_(m,k)(t)=t^k exp(my t)/k!,                          (3.2)
```

Leibniz' rule yields

```text
|f_(m,k)^(n)(t)|
 <=exp(|my|B) sum_(r=0)^min(n,k)
      binom(n,r)|my|^(n-r) B^(k-r)/(k-r)!.
```

Since `B^q/q!<=exp(B)` for every `q>=0`, and `|my|<=|y|M`,

```text
sup |f_(m,k)^(n)|
 <=exp(B+|y|MB)(1+|y|M)^n.                            (3.3)
```

Crucially, (3.3) is uniform in `k`; adding arbitrarily many polynomial rows
does not remove the near-kernel.  Combining (1.4), (2.2), (3.1), and (3.3),
and summing the `R` row squares proves (0.3).

## 4. Asymptotics

Stirling's lower bound `n!>=(n/e)^n` turns (0.3) into

```text
sigma_min(G_M)
 <=sqrt(RL) exp(B+|y|MB)
   [2eB(1+|y|M)/n]^n.                                 (4.1)
```

For `A,B>=1`, `n=(A+1)(B+1)-1>=A(B+1)`, so the bracket is at most

```text
2e(1+|y|M)/A.                                         (4.2)
```

Equations (4.1)--(4.2) prove (0.4).  On the epsilon track,

```text
n=N^(1+epsilon+o(1)),
log(A/M)=(1/2-epsilon/8+o(1))log N,
MB=N^(1/2+9epsilon/8+o(1)),
log R=O(log N),                                       (4.3)
```

and `1/2+9epsilon/8<1+epsilon`; hence the positive main term is
`N^(1+epsilon+o(1))`, proving (0.5).

Because `lambda_min(G_M^*G_M)=sigma_min(G_M)^2`, (0.5) is incompatible with
(0.6), not merely outside the reach of a known proof.

## 5. Full node oversampling and the spectral cardinal transform

Estimate (0.3) already includes every original node row `0<=m<=M`; hence
the surplus `M/B` does not remove the near-kernel.  Restricting to the square
packet `0<=m<=B` gives the matrix `G=G_B` in the earlier cardinal reduction.

The earlier exact reduction is

```text
H=(C tensor I_(J+1))G.                                (5.1)
```

Therefore the same vector satisfies

```text
sigma_min(H)<=||C||_2 sigma_min(G).                   (5.2)
```

Whenever the once-paid real spectral transform obeys the already proved

```text
log||C||_2=O_y(B^2 polylog(B+2)),                     (5.3)
```

its cost is lower order than `L log(A/B)` on the epsilon track.  Thus the
near-kernel persists after the cardinal transform as well.  Left
preconditioning by `C` cannot repair it.

This does not contradict the proved origin-Hermite region `L<=J+1`: there
`J` can have the same exponential scale as `L`, whereas the epsilon track
has `log R=O(log N)` and the decisive factorial ratio in (4.1) remains.

## 6. Consequence for the proof architecture

The following routes are now rigorously excluded at the epsilon production
point:

1. a direct lower frame bound for the full column space of `G` with
   max-type loss;
2. a matrix-valued Christoffel--Darboux estimate implying such a bound;
3. repairing that estimate only by the once-paid spectral cardinal
   transform.
4. repairing it only by restoring the discarded node rows `B<m<=M`.

A viable OM-3 argument cannot merely assert that an arithmetic relation
quotient annihilates this direction: the actual all-window relation operator
maps *from* the Roy coefficient lattice to relation normal forms, and the
literal divided-power coefficient map is diagonal.  The next valid object is
the corrected certificate/resultant endpoint.  If a restricted domain is
introduced instead, two facts must be proved on the same labelled map: it
removes the vector (1.3), and it retains the Waldschmidt--Roy small vector.
Otherwise the restriction has changed the consumer rather than solved it.

## 7. Status

```text
CONFLUENT_DIVIDED_DIFFERENCE_COLUMN_VECTOR = EXPLICIT
FULL_NODE_OVERSAMPLED_NEAR_KERNEL_BOUND     = PROVED
UNIFORMITY_IN_ALL_POLYNOMIAL_ROWS           = PROVED
EPSILON_TRACK_LOSS_AB_LOG_A_OVER_M          = PROVED
MAXTYPE_COHERENT_GRAM_TARGET                = FALSE
PERSISTENCE_UNDER_B2_SPECTRAL_TRANSFORM      = PROVED
CURRENT_RELATION_QUOTIENT_ESCAPE             = TYPE-INVALID
CORRECTED_CERTIFICATE_RESULTANT_ENDPOINT      = OPEN
OM3                                          = OPEN
SCHANUEL                                     = NOT CLAIMED
```

## 8. Reproduction

Run

```powershell
python computations/check_om3_coherent_divided_difference_near_kernel.py
```

The checker constructs the confluent divided-difference weights over the
rationals in small nontrivial cases, verifies (1.1)--(1.3), checks the
uniform derivative majorant numerically, and verifies the epsilon-track
exponent inequalities.  It uses constant small matrices.
