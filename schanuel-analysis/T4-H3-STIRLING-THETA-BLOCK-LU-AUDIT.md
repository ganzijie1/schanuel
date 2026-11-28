# Stirling contact block-LU and fraction-free theta lifting

Date: 2026-11-28

## 0. Verdict

For the integer contact matrix

\[
 M_{h;(k,r)}=(h)_r k!S(h-r,k),
\]

there are two compatible exact normal forms.

First, finite differences inside each fixed total-degree block give the
integral unimodular basis

\[
 W_{d,a}=z^{d-\ell-a}y^\ell(y-z)^a,
 \qquad \ell=\max(0,d-s+1),                         \tag{0.1}
\]

whose contact order is exactly (d+a).  In the augmented block (d=s),
which contains the fixed column (y^s), the top new channel still has
coefficient one.  Thus this first multiplicity lift preserves the literal
monic anchor, not merely a scalar multiple of it.

Second, after the unitriangular Pascal change from (y^k) to (e^{jz}),
the complete triangular contact space has an all-(s) integral block-LU.
If node (j) has multiplicity (m_j=s-j), repeat (j) exactly (m_j)
times in a list \(\lambda_0,\ldots,\lambda_{Q-1}\), where

\[
 Q=\frac{s(s+1)}2.
\]

Put

\[
 p_h(X)=\prod_{t<h}(X-\lambda_t).
\]

Replacing the derivative row (D^h|_0) by (p_h(D)|_0) is an integral
lower-unitriangular row operation.  In lexicographic column order
\((j,r)\), the resulting matrix is upper triangular, with diagonal

\[
 \delta_{j,r}=r!\prod_{i<j}(j-i)^{s-i}.             \tag{0.2}
\]

This proves full rank of every row prefix and the exact confluent
Vandermonde determinant without division.

Finally, the primitive Taylor-tail polynomials

\[
 \theta_m=(m-1)!y-\sum_{q=1}^{m-1}\frac{(m-1)!}{q!}z^q
\]

satisfy the fraction-free recurrence

\[
 \boxed{\theta_{m+1}=m\theta_m-z^m}.               \tag{0.3}
\]

On the formal exponential curve, \(\operatorname{ord}\theta_m=m\).
Hence two equal-order channels (P\theta_m) and (Pz^m) can be mixed
with coefficients ((m,-1)) to raise the order by one.  All correction
columns have (y)-degree below (s), so this multilevel operation never
changes the coefficient of (y^s).

The recurrence is exact, but its two-column determinant is (m), not one.
Consequently a proof still needs cross-channel saturation to cancel these
indices before measuring Archimedean height.  The integer-height gate and
Schanuel's conjecture remain open.

```text
FIXED_TOTAL_DEGREE_UNIMODULAR_THETA2_LIFT:          PROVED
MONIC_ANCHOR_SURVIVES_AUGMENTED_BLOCK:              PROVED
NODE_ADAPTED_INTEGRAL_BLOCK_LU:                     PROVED
ALL_ROW_PREFIXES_FULL_RANK_OVER_Q:                  PROVED
FRACTION_FREE_MULTILEVEL_THETA_RECURRENCE:          PROVED
CROSS_LEVEL_TRANSFORM_UNIMODULAR_FOR_m_GT_1:        FALSE
SUBQUADRATIC_INTEGER_MONIC_HEIGHT:                  OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Unimodular total-degree blocks

For (0\le d\le2s-2), the columns in the rectangle (0\le k,r<s)
with (k+r=d) are

\[
 C_{d,k}=z^{d-k}y^k,
 \qquad \ell\le k\le u,
\]

where \(\ell=\max(0,d-s+1)\) and \(u=\min(d,s-1)\).  For
\(0\le a\le u-\ell\), define (0.1).  Then

\[
 W_{d,a}=\sum_{q=0}^a(-1)^{a-q}\binom aq C_{d,\ell+q}. \tag{1.1}
\]

The change-of-basis matrix is lower unitriangular.  It is therefore an
automorphism over every \(\mathbf Z_p\), and it preserves all determinantal
ideals of the contact matrix.

Since (y=z+O(z^2)) and (y-z=z^2/2+O(z^3)),

\[
 \operatorname{ord}_0W_{d,a}=d+a,
 \qquad
 W_{d,a}^{(d+a)}(0)=\frac{(d+a)!}{2^a}.             \tag{1.2}
\]

The right side is an integer, as it must be from (1.1).  Thus (1.1) is a
genuine one-step simulated-multiplicity lift of the Stirling channels.

To include the anchor, take the block (d=s) with (1\le k\le s).  Then

\[
 y^s=y\{z+(y-z)\}^{s-1}
     =\sum_{a=0}^{s-1}\binom{s-1}{a}W_{s,a}.        \tag{1.3}
\]

The coefficient of (W_{s,s-1}=y(y-z)^{s-1}) is exactly one, while all
lower original channels affect only (a<s-1).  This proves literal anchor
preservation.

For (d<s), (0.1) reduces to (z^{d-a}(y-z)^a).  Therefore the
total-degree triangular correction lattice

\[
 \mathcal T_s=\langle z^b(y-z)^a:a+b<s\rangle_{\mathbf Z}             \tag{1.4}
\]

is a unimodular copy of \(\langle z^by^a:a+b<s\rangle\), of rank (Q).

## 2. Exact node-adapted block-LU

The substitution (y=e^z-1) identifies the rational span of (1.4) with

\[
 \{z^re^{jz}:0\le j<s,\ 0\le r<s-j\}.              \tag{2.1}
\]

In fact the change is integral unitriangular: expand
((e^z-1)^k\) by the signed Pascal matrix, separately for each allowed
power of (z).

Let (A_{h;(j,r)}=(h)_rj^{h-r}) be the derivative matrix for (2.1).
Order the columns by (j), then (r), and use the same repeated-node
order for the rows.  The coefficient matrix taking (D^h) to (p_h(D))
is lower unitriangular over \(\mathbf Z\), because (p_h) is monic of
degree (h).

If a column ((j,r)) precedes row ((j_0,q)), then either (j<j_0), in
which case (p_h(D)) contains ((D-j)^{m_j}), or (j=j_0,r<q), in which
case it contains ((D-j)^q).  The transformed entry is zero.  On the
diagonal,

\[
 p_h(D)(z^re^{jz})|_{z=0}
 =r!\prod_{i<j}(j-i)^{m_i},
\]

which is (0.2).  Consequently

\[
 |\det A|
 =\prod_{j=0}^{s-1}\prod_{r=0}^{s-j-1}r!
  \prod_{0\le i<j<s}(j-i)^{(s-i)(s-j)}.             \tag{2.2}
\]

More strongly, the first (T) derivative rows have rank (T) for every
\(T\le Q\): after the prefix-unitriangular row transform, their first
(T\) columns form an upper-triangular minor with nonzero diagonal.

At the target (N=\lfloor s^2/2\rfloor),

\[
 Q-N=\lceil s/2\rceil.                              \tag{2.3}
\]

Thus a monic order-(N) contact solution exists over \(\mathbf Q\) using
only total-degree-(<s) corrections.  This is not yet an integral
grade-one solution: clearing its denominators changes the monic marker.

## 3. Smith-content sandwich

Let \(\Delta_T\) be the gcd of the (T\)-minors of the first (T) rows.
Every column ((j,r)) of (A) is divisible by (r!).  For a prime (p),
sort the multiset

\[
 \{v_p(r!):0\le j<s,\ 0\le r<s-j\}
\]

as \(\beta_{p,1}\le\cdots\le\beta_{p,Q}\).  Column content and the
leading LU minor give the rigorous all-(s) sandwich

\[
 \sum_{a=1}^T\beta_{p,a}
 \le v_p(\Delta_T)
 \le\sum_{h<T}v_p(\delta_h),                        \tag{3.1}
\]

where \(\delta_h\) denotes (0.2) in repeated-node order.  Equality on the
right holds at (T=Q).  Exact Smith computations for (2\le s\le6)
show that the Smith factors of the target row prefix are the corresponding
initial factors of the full matrix, but no all-(s) proof of that stronger
prefix statement is claimed here.

## 4. Fraction-free multilevel theta recurrence

For (m\ge1), define

\[
 \theta_m(z,y)=(m-1)!y-
 \sum_{q=1}^{m-1}\frac{(m-1)!}{q!}z^q.              \tag{4.1}
\]

It is primitive because its (z^{m-1})-coefficient is (-1).  Along
(y=e^z-1),

\[
 \theta_m=\frac{z^m}{m}+O(z^{m+1}),                 \tag{4.2}
\]

and direct subtraction proves (0.3).  If (P\) is any integral correction
channel for which both inputs stay inside the degree rectangle, the column
operation

\[
 (Pz^m,P\theta_m)\longmapsto
 (Pz^m,P\theta_{m+1})=(Pz^m,-Pz^m+mP\theta_m)       \tag{4.3}
\]

has determinant (m).  It raises the second contact order by one and uses
no division.  It is unimodular only for (m=1), the exceptional
\(\theta_2=y-z\) layer of Section 1.

For a fixed level (m\ge2), the closed staircase

\[
 \mathcal S_m=\{z^b\theta_m^a:
 0\le a\le A,\ 0\le b<s-(m-1)a\},
 \quad A=\left\lfloor\frac{s-1}{m-1}\right\rfloor                 \tag{4.4}
\]

lies in the original rectangle.  Its transition determinant from the
corresponding standard monomial staircase has absolute value

\[
 ((m-1)!)^{E_m(s)},\qquad
 E_m(s)=\sum_{a=0}^A a\{s-(m-1)a\}.                 \tag{4.5}
\]

This records the exact lattice-index cost of performing one higher lift
on a whole staircase.  Treating each level independently therefore loses
the arithmetic gain.  A successful marked PM tree must saturate jointly
across levels before taking norms.

## 5. Difference from tail-Newton transport

This factorization is not the existing tail-Newton identity.  Tail-Newton
applies ordinary forward differences to rows after a PM split and factors
the tail through shifted nodes (j-1) and a jet block of determinant
(j^{md}).  Here:

1. the row transform is adapted to the full repeated-node list and
   annihilates all preceding confluent blocks;
2. the column transform is the formal-group recurrence (0.3);
3. the visible index is the level multiplier (m), not a node power
   (j^{md}).

The two identities are compatible inputs to a future saturated recursion,
but neither implies the other.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_stirling_theta_block_lu.py
```

The checker verifies (1.1)--(1.3), (0.2)--(2.2), the rank of target row
prefixes modulo two large primes through (s=15), (0.3)--(4.5), and the
small exact Smith data using integer arithmetic.
