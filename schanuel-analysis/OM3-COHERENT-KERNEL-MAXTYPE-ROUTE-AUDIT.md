# OM-3 coherent kernel: max-type route audit

Date: 2026-11-26

## 0. Outcome

**Subsequent resolution.**  Section 5's remaining possibility has now been
excluded.  `OM3-COHERENT-DIVIDED-DIFFERENCE-NEAR-KERNEL.md` constructs a
full-rectangular near-kernel with loss `AB log(A/B)` on the square packet
and `AB log(A/M)` with all original node rows.  Hence the direct
matrix-Christoffel max-type bound is false on the epsilon production track.
The route-level obstructions below remain correct, but the type audit shows
that a restricted relation quotient is not a current production map.  The
open target must be replaced by the corrected certificate/resultant endpoint.

For

```text
G[(m,k),(a,h)]
 =1/(a!k!) d^a/dx^a [x^k exp(myx)] at x=h,
```

there is an exact two-sided confluent-kernel representation

```text
p_m=my, q_h=h,
G[(m,k),(a,h)]
 =1/(a!k!) partial_p^k partial_q^a exp(pq)|_(p_m,q_h). (0.1)
```

This representation gives a useful split.

* A single explicit column proves a necessary loss
  `A log(A/(1+B|y|))+O(A)`.  On the power-separated epsilon production
  track this has order `A log A`, so it is compatible with, and shows the
  necessity of, the proposed additive factorial term there.
* A Taylor-feature or scalar orthogonal-polynomial proof cannot use fewer
  than `(A+1)(B+1)` features on the column side.  The canonical first-feature
  inverse therefore returns to an `AB log(AB)` factorial scale.
* The literal constant-coefficient ODE annihilator has coefficient height
  `Theta_y(J B log B)`.  On the epsilon production track this is
  supercritical.  Thus an ODE/exponential-B-spline proof cannot expand that
  annihilator, or charge its factors independently, and still meet the
  declared budget.

These are strict route-level obstructions, not a counterexample to a
max-type Gram theorem.  A genuinely simultaneous positive-kernel or
matrix-valued Christoffel argument could still avoid both bad
factorizations.  No such lower frame bound is proved here, and neither OM-3
nor Schanuel's conjecture is claimed.

## 1. Mixed derivative form

The elementary identity

```text
1/(a!k!) partial_p^k partial_q^a exp(pq)
 =exp(pq) sum_(r=0)^min(a,k)
   p^(a-r) q^(k-r)/((a-r)!(k-r)!r!)                  (1.1)
```

proves (0.1).  Its double generating function is

```text
sum_(a,k>=0) G[(m,k),(a,h)] t^a z^k
 =exp((q_h+t)(z+p_m)),                                (1.2)
```

so it is the same coherent kernel already isolated in the preceding audit.
The new point is that both confluences act on the single totally positive
kernel `exp(pq)`.  Consequently scalar elimination on either side discards
the other side's oversampling.

## 2. A necessary `A log A` loss

Take the column `(a,h)=(A,0)`.  Formula (1.1) reduces exactly to

```text
G[(m,k),(A,0)]
 =(my)^(A-k)/((A-k)!k!),  0<=k<=A,
 =0,                      k>A.                        (2.1)
```

Therefore

```text
||v_(A,0)||_2
 <=sqrt(B+1) (1+B|y|)^A/A!,                           (2.2)
sigma_min(G)<=||v_(A,0)||_2.                          (2.3)
```

Indeed, for each `m`, the `l2` norm is at most the `l1` norm and the
binomial theorem gives

```text
sum_(k=0)^A |my|^(A-k)/((A-k)!k!)=(1+|my|)^A/A!.
```

For fixed `y!=0`, whenever `A/(1+B|y|)` tends to infinity, Stirling's
formula gives

```text
-log sigma_min(G)
 >= A log(A/(e(1+B|y|)))-O(log B).                    (2.4)
```

This is not an obstruction to the desired estimate.  On the epsilon track
`A=N`, `B=N^epsilon`, it has size
`(1-epsilon+o(1)) A log N`, exactly of admissible max type.  It does rule
out any proposed bound which omits the `A log A` term.

## 3. Taylor and scalar orthogonal-polynomial bottleneck

The kernel has the exact feature expansion

```text
1/(a!k!) partial_p^k partial_q^a exp(pq)
 =sum_(n>=max(a,k))
   binom(n,k) p^(n-k) binom(n,a) q^(n-a)/n!.          (3.1)
```

Let `Q_K` be its column-side feature matrix with `0<=n<=K`:

```text
Q_K[n,(a,h)]=binom(n,a) h^(n-a),
0<=a<=A, 0<=h<=B.                                    (3.2)
```

There are `L=(A+1)(B+1)` columns, hence

```text
rank Q_K<=K+1,
Q_K can have full column rank only if K+1>=L.          (3.3)
```

For `K=L-1`, `Q_K^T` is the ordinary equal-multiplicity Hermite evaluation
matrix and is invertible.  Thus (3.3) is sharp.  Any proof which first
truncates the scalar Taylor/monomial features and then inverts their column
map necessarily reaches degree at least `L-1`.  In the canonical diagonal
metric `1/n!`, coefficientwise inversion then exposes

```text
log((L-1)!)=Theta(L log L)=Theta(AB log(AB)).          (3.4)
```

Equation (3.4) is a strict diagnosis of that factorization, not a universal
lower bound for the full rectangular Gram.  A matrix-valued orthogonal
basis which uses the row oversampling before inverting `Q_K` is not covered
by this no-go and remains the relevant open possibility.

## 4. Constant-coefficient ODE and B-spline price

The row functions lie in the nullspace of the monic operator

```text
L_(B,J)(D)=product_(m=0)^B (D-my)^(J+1).               (4.1)
```

For fixed real `y!=0`, change `D` to `-D` if necessary so the nonzero
factors have nonnegative coefficients.  The sum of the absolute
coefficients of the nonzero part is exactly

```text
product_(m=1)^B (1+m|y|)^(J+1).                       (4.2)
```

As the degree is `B(J+1)`, at least one coefficient has logarithm

```text
(J+1) sum_(m=1)^B log(1+m|y|)-O(log(BJ))
 =Theta_y(J B log(B+1)).                               (4.3)
```

Hence a construction that expands the annihilator, or multiplies norms of
all its first-order factors, pays `JB log B`.  For the epsilon family

```text
B=N^(epsilon+o(1)), J=N^(1+epsilon/4+o(1)),
u=1+3epsilon/8,
```

the power of (4.3) is

```text
1+5epsilon/4,
(1+5epsilon/4)-u=7epsilon/8>0.                         (4.4)
```

Thus the literal growing-order ODE/exponential-B-spline route is
supercritical before any collocation inverse is priced.  A viable spline
argument would need a normalized local basis whose stability is proved
directly from the positive kernel, without passing through the coefficient
vector of (4.1).  Fixed-order compactness theorems do not provide this
uniform normalization.

## 5. What remains open

The exact Gram kernel remains positive and gains rows monotonically.  Sections
3--4 alone did not exclude a simultaneous matrix-valued
Christoffel--Darboux estimate of the target form

```text
-log lambda_min(G^*G)
 <=O(A log(A+2)+B^2 log(B+2)+J polylog N).             (5.1)
```

The subsequent divided-difference construction proves that this estimate is
false at production, even with full node oversampling and regardless of
proof architecture.  Before that
resolution, any proposed proof would have had to avoid all of the following:

1. scalar Taylor-feature inversion before row oversampling is used;
2. expansion of the full ODE annihilator;
3. one spectral or colour inverse per additive level;
4. a square confluent minor followed by a determinant-to-singular-value
   inequality.

The minimum unresolved theorem is now the max-type / finite-cutoff FREA
bound on the emitted corrected certificate/resultant
endpoint.  There is no actual coefficient-side relation quotient to which a
lower frame bound can presently be attached, and a full-column Christoffel
bound is no longer a valid target.

## 6. Status

```text
MIXED_CONFLUENT_EXPONENTIAL_KERNEL_IDENTITY = PROVED
EXPLICIT_HIGH_DERIVATIVE_COLUMN_BOUND        = PROVED
NECESSARY_A_LOG_A_ON_POWER_SEPARATED_TRACK   = PROVED
TAYLOR_FEATURE_DIMENSION_L_GE_AB              = PROVED
CANONICAL_TAYLOR_INVERSION_COST_AB_LOG_AB     = ROUTE-LEVEL NOGO
EXPANDED_ODE_HEIGHT_JB_LOG_B                  = PROVED
LITERAL_GROWING_ORDER_BSPLINE_ROUTE           = SUPERCRITICAL
DIRECT_MATRIX_CHRISTOFFEL_MAXTYPE_BOUND       = FALSE AT PRODUCTION
FULL_COLUMN_MATRIX_HERMITE_MZ_AT_PRODUCTION   = FALSE
CURRENT_RELATION_QUOTIENT_ESCAPE              = TYPE-INVALID
CORRECTED_CERTIFICATE_RESULTANT_ENDPOINT       = OPEN
RESTRICTED_OM3                                = OPEN
SCHANUEL                                      = NOT CLAIMED
```

## 7. Reproduction

Run

```powershell
python computations/check_om3_coherent_kernel_maxtype_route_audit.py
```

The checker uses only small exact rational matrices and symbolic affine
budget identities.  It verifies (1.1), (2.1)--(2.2), the sharp feature-rank
threshold (3.3), the annihilator coefficient identity (4.2), and all status
anchors.  It has constant, low memory use.
