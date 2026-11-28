# Full-frontier Fitting/Bockstein audit

Date: 2026-11-28

## 0. Verdict

The proposed full-frontier affine Bockstein statement is not true without
an active-scale hypothesis.  The exact obstruction is visible in the top
Fitting ideal.  For

```text
(A,B,T,R)=(3,34,41,2)
```

the allowed family has the single direction `K_(0,2)`.  If

```text
M=[C | C K_(0,2)/16],       y0=C G_1/16,
```

then exact Smith computations give

```text
v2 Delta_43(M)       =494,
v2 Delta_43([M|y0]) =493.                              (0.1)
```

Thus the target has exact order two in `Z^43/im(M)` and is not cancelled.
At `T=40` the two valuations are both `464`, so the failure occurs at the
next jet and is not a numerical-rank effect.

In the row-Hermite basis of `im(M)`, `y0` has exactly one nonintegral
coordinate: coordinate 41 has denominator two.  All other coordinates are
integral.  This is a hidden carry in the integral lattice, not a claim that
an original-coordinate parity functional already detects the target.

This does **not** disprove the active asymptotic statement, where `A`, `B`
and the number of `q`-directions grow together.  It does show that parameter
count and mod-two independence in coefficient space cannot prove it.  A
valid active theorem must control the associated graded 2-primary image of
the observation cokernel, including the falling-factorial losses of the
ordinary `Z^q` shifts.

Because the finite-place target did not close, no Roy-small conclusion is
claimed here.  Archimedean smallness remains a separate problem.

```text
FITTING_BOCKSTEIN_CRITERION:                 PROVED
HURWITZ_DIVIDED_MOMENT_FORMULA:              PROVED
ORDINARY_Z_SHIFT_HAS_NONUNIT_PIVOTS:         PROVED
UNCONDITIONAL_FULL_FRONTIER_SURJECTIVITY:    FALSE
ACTIVE_SCALE_FULL_FRONTIER_SURJECTIVITY:     OPEN
FIXED_ORDER_TWO_COUNTEREXAMPLE:              PROVED
TRANSLATED_SAME_MARK_ENLARGEMENT:             PROVED_GOOD
TRANSLATED_ACTIVE_FITTING_EQUALITY:           OPEN
NEWTON_ORDER_FLAG_BINARY_LAYERS:              A+B-28
ACTIVE_ORDER_FLAG_LONGITUDINAL_DEFICIT:       T-A-B+O(1)
SPECTRAL_SMITH_MATCHING_BEYOND_ORDER_FLAG:    OPEN
CONFLUENT_TOEPLITZ_FACTORIZATION:             PROVED
SHIFTED_STIRLING_FITTING_COMPARISON:          OPEN
PARAMETERIZED_CONFLUENT_MINOR:                PROVED
PREFIX_MINOR_CONSECUTIVE_COLLISION_MINIMAL:   PROVED
UNIT_MINOR_ROUTE:                             FALSE
GLOBAL_QT_FITTING_OPTIMIZATION:               OPEN
MOD16_UNIVERSAL_QK_BLOCK:                     PROVED
LONGITUDINAL_M_C_SHALLOW_SMITH_MATCH:         PROVED
UNIVERSAL_SHALLOW_SPECTRUM:                   1^4,2^4,8^4
AUGMENTED_SHIFTED_WINDOW_FITTING:             OPEN
LONGITUDINAL_SEED_DP_INITIAL_FORM:            PROVED
POWER2_SEED_CONVOLUTION_MOD2_RANK:            T/4
SEED_CONVOLUTION_UNIT_ROUTE:                  FALSE
TARGET_T8_DIRECTION_MULTIPLIER_MOD8_ALIGNMENT: PROVED
MOD2_SEED_RANK_DEFICIT_SEPARATES_TARGET:      FALSE
ROY_SMALL_HITTING_AUDITED_AFTER_THIS_STEP:   NO
SCHANUEL_PROVED:                             FALSE
```

## 1. Exact Fitting criterion

Let `C: Z^D -> Z^r` have full row rank, let the divided direction columns
be `Y`, and set

```text
M=[C|Y],                 y0=C G_1/16.             (1.1)
```

Both `im(M)` and `im([M|y0])` are full-rank sublattices of `Z^r`.  The top
determinantal divisor is their index:

```text
Delta_r(M)=[Z^r:im(M)].                           (1.2)
```

Moreover `16y0=C G_1` belongs to `im(C)`, hence the class of `y0` modulo
`im(M)` is killed by 16.  Therefore

```text
Delta_r(M)/Delta_r([M|y0])
   = order of [y0] in Z^r/im(M),                  (1.3)
```

and this ratio is a power of two.  Consequently

```text
y0 in im(M)
 iff Delta_r(M)=Delta_r([M|y0])
 iff v2 Delta_r(M)=v2 Delta_r([M|y0]).            (1.4)
```

This is necessary and sufficient.  It packages all four possible
Bockstein carries at once and avoids enumerating affine parameters modulo
16.

## 2. Hurwitz/Mahler 2-adic filtration

For `H_s(W)=(W^(8s)-1)^2` and `h>=1`, its raw exponential moment is

```text
mu_h(s)=(16s)^h-2(8s)^h.
```

After the common division by 16,

```text
mu_h(s)/16
 =2^(3h-3)(2^(h-1)-1)s^h,                        (2.1)
```

so a variable-mask direction has

```text
(mu_h(s)-mu_h(1))/16
 =2^(3h-3)(2^(h-1)-1)(s^h-1).                    (2.2)
```

Formula (2.2) is the useful Mahler/Hurwitz structure, but it also exposes
the loss: at high `h` the divided direction lies very deep in the
2-primary filtration.  Reducing the coefficient polynomials modulo two
before applying `C/16` misses this depth completely.

There is a second loss in the `Z` direction.  For any polynomial `F`,

```text
J_h(Z^q F)=(h)_q J_(h-q)(F),
ell_a(Z^q F)=(a)_q ell_(a-q)(F),                  (2.3)
```

with `(n)_q=n(n-1)...(n-q+1)`.  Hence the apparent lower-triangular matrix
has diagonal pivots carrying `v2((n)_q)`, not 2-adic units.  A triangular
rank argument over `Q` or in coefficient space does not imply the required
integral image statement.

## 3. The fixed counterexample

For `A=3`, only `q=0` is allowed.  With `B=34`, only `s=2` is allowed, so
there is exactly one divided direction.  Exact Smith normal forms yield

```text
T=40: (v2 Delta(M),v2 Delta([M|y0]))=(464,464),
T=41: (v2 Delta(M),v2 Delta([M|y0]))=(494,493).    (3.1)
```

By (1.4), the affine family meets the exact kernel at `T=40` and fails at
`T=41`.  The one-unit drop at `T=41` proves that the residual class has
order exactly two.  Thus adding one observation row can expose a deeper
Bockstein class even though the direction remains modularly null and the
good six-column mark remains unchanged.

More explicitly, writing the target in the row-Hermite basis of `im(M)`
gives integer coordinates except at index 41, where the coordinate is

```text
1029210496922420842166006401409/2.                (3.2)
```

The odd numerator confirms the exact denominator two.  This coordinate is
basis-dependent, but its denominator and the order of the quotient class
are invariant.

## 4. Correct active target

The surviving statement must include the active schedule explicitly:

```text
ActiveFittingEquality(N):
 v2 Delta_r([C_(T_N,R_N)|Y_N])
 =v2 Delta_r([C_(T_N,R_N)|Y_N|y_(0,N)]).          (4.1)
```

A proof of (4.1) needs one of the following genuinely filtered inputs:

1. a unit minor in every nonzero associated-graded 2-primary layer;
2. a block elimination whose pivot valuations are paid by matching Smith
   factors of `C`, rather than discarded;
3. a enlarged good family with divided-power or translated-mask directions
   that supplies unit pivots after integral saturation.

Raw parameter rank `Theta(AB)` is insufficient.  Before attempting Roy
small hitting, (4.1) must be proved on the same active object.  Only then
should TLS, Poisson counting, or affine Siegel methods be applied to the
resulting exact affine lattice coset.

## 5. Same-mark translated enlargement

There is a larger family which stays on exactly the same coefficient
object and preserves exactly the same low six-row mark.  Put

```text
K_(q,t)=Z^q W^t G_1,
0<=q<=A-3,       8<=t<=B-18.                       (5.1)
```

Every `K_(q,t)` is supported in old-node `W`-degree at least eight.  It is
therefore invisible to the fixed old low rows, while after `W -> 2W` all
its coefficients acquire a factor divisible by 16.  Hence adding these
directions does not change the marked six-column certificate.

They are also modularly null for every longitudinal and transverse row.
Indeed multiplication on the analytic curve by `Z^q W^t` becomes
`z^q exp(tz)`, so Leibniz expresses its jets as integral combinations of
the already 16-divisible jets of `G_1`.  For the transverse row,

```text
E(W^t G_1)=W^t(EG_1+tG_1),                        (5.2)
```

and the same argument applies.  The directions are independent modulo two
because multiplication by the nonzero polynomial `G_1` is injective in
`F_2[Z,W]`.  Their number is

```text
(A-2)(B-25)=Theta(AB).                             (5.3)
```

This family removes the extra Hurwitz factor `s^h-1`.  If

```text
u_h=J_h(G_1)/16,        v_a=ell_a(G_1)/16,
```

then its divided observations are explicitly

```text
J_h(K_(q,t))/16
 =(h)_q sum_(k=0)^(h-q) binom(h-q,k)t^(h-q-k)u_k,

ell_a(K_(q,t))/16
 =(a)_q sum_(k=0)^(a-q) binom(a-q,k)t^(a-q-k)
                         (v_k+t u_k).              (5.4)
```

Thus the active matrix is a coupled confluent-Pascal block, not an
unstructured affine map.

For consecutive `t=8+i`, the integral change of basis

```text
W^(8+i)  <->  W^8(W-1)^k                          (5.5)
```

is unitriangular with determinant one.  In the finite-difference basis the
analytic multiplier is `exp(8z)(exp(z)-1)^k`, exposing its exact vanishing
order and factorial pivot.  This is the appropriate associated-graded
form in which to compare pivot valuations against the Smith factors of
`C`; no denominator or rational divided power has been introduced.

The fixed failed box from (3.1) is repaired:

```text
(A,B,T,R)=(3,34,41,2):
  scale-only family:       fails,
  translated family (5.1): succeeds.               (5.6)
```

This is evidence for an improved active target, not a proof.  The next
finite-place theorem is the Fitting equality (4.1) with `Y_N` replaced by
the translated columns (5.1), proved through the coupled block (5.4) in
the unitriangular basis (5.5).  The ordinary `Z^q` falling-factorial
valuations still have to be matched to the Smith filtration of `C`.

## 6. Exact Newton leading layers and the active deficit

The first divided longitudinal and transverse jets of the fixed seed are

```text
J_h(G_1)/16=0       for h<8,
J_8(G_1)/16=-71232,        v2=6=v2(8!)-1,           (6.1)

ell_a(G_1)/16=0     for a<2,
ell_2(G_1)/16=-240,         v2=4.                   (6.2)
```

In the Newton basis (5.5), the multiplier
`Z^q W^8(W-1)^k` has analytic leading term `z^(q+k)`.  Therefore its first
longitudinal pivot occurs at `n=8+q+k` and equals

```text
(n!/8!)(-71232).                                    (6.3)
```

For every `n>=8`,

```text
v2((n!/8!)(-71232))=v2(n!)-1.                       (6.4)
```

The ordinary jet column at total Newton degree `n` has factorial Smith
content `n!`.  Thus (6.4) is an exact associated-graded statement: each
new total order supplies one binary class, precisely one power of two
above the ordinary column lattice.  It is not a unit pivot over `Z_2`, and
it supplies only one class for a fixed sum `q+k`.

The ranges in (5.1) give

```text
0<=q<=A-3,       0<=k<=B-26.
```

Hence the number of distinct Newton total orders is only

```text
(A-3)+(B-26)+1=A+B-28.                              (6.5)
```

This proves a partial layer theorem, not full active surjectivity.  At the
active exponents

```text
A=N^(6/5+o(1)),  B=N^(3/5+o(1)),  T=N^(27/20+o(1)),
```

the longitudinal rows not explained by the order flag number

```text
T-(A+B)+O(1)=N^(27/20+o(1)).                        (6.6)
```

The transverse leading pivot at `n=2+q+k` is

```text
(n!/2!)(-240),
v2((n!/2!)(-240))=v2(n!)+3.                         (6.7)
```

so it is deeper than the ordinary factorial layer and does not itself
supply the missing binary gain.  Although the number of distinct orders
is larger than the active `R=N^(6/5+o(1))/log N`, valuation matching is
still required.

Equations (6.4)--(6.6) isolate the remaining theorem: the spectral
confluent blocks for different `t` must contribute beyond their common
vanishing-order initial form, and those contributions must be matched to
the higher Smith factors of the same augmented matrix `C`.  A proof using
only the Newton order flag cannot close active Fitting equality.

## 7. Exact confluent-Toeplitz factorization

The spectral contribution can be separated exactly.  Write

```text
u_h=J_h(G_1)/16,             v_a=ell_a(G_1)/16,
M_(r;q,t)=(r)_q t^(r-q)      (r>=q),                (7.1)
```

and define the binomial Toeplitz operator

```text
L(x)_(h,r)=binom(h,r)x_(h-r).                       (7.2)
```

For the translated columns, the longitudinal and transverse divided
observation matrices satisfy

```text
Y_J=L(u)M,
Y_ell=L(v)M+L(u)M diag(t).                          (7.3)
```

This is an equality over the integers, directly from Leibniz and (5.2).
After the unitriangular finite-difference change in `t`, the right factor
becomes

```text
M_(r;q,k)=(r)_q k! S_8(r-q,k),                      (7.4)
```

where

```text
k! S_8(n,k)=sum_(i=0)^k (-1)^(k-i)binom(k,i)(8+i)^n.
```

Thus the unresolved spectral matrix is an explicit shifted-Stirling block.
No analytic approximation is involved.

On rows starting at eight, `L(u)` is lower triangular after the shift, with
diagonal

```text
d_r=binom(r+8,8)u_8.
```

By (6.1),

```text
v2(d_r)=6+v2(binom(r+8,8)).                         (7.5)
```

Consequently, whenever a square shifted-Stirling minor `M_I` is selected,
the corresponding initial-row minor of the product has the exact valuation

```text
v2 det(L(u)M_I)
 =v2 det(M_I)
  +sum_r [6+v2(binom(r+8,8))].                      (7.6)
```

Formula (7.6) is the desired layer-by-layer separation of the seed cost
from the spectral cost.  It also shows precisely what remains: prove that
the Fitting ideals generated by the redundant shifted-Stirling minors in
the active rectangle compensate (7.5) relative to the Smith ideals of the
same `C`.  Existing column-content bounds for `(r)_q k!S_8(r-q,k)` give
necessary lower valuations, but do not prove the required target-specific
Fitting equality.  This is now the single finite algebra gate for the
translated family.

## 8. Parameterized spectral minor and unavoidable collision cost

Return temporarily to the consecutive-node basis `t`, which is integrally
equivalent to the shifted-Stirling basis.  Choose distinct nodes `t_j` and
at node `t_j` choose derivative columns

```text
q=0,...,m_j-1,             sum_j m_j=T'.             (8.1)
```

The first `T'` rows form the standard confluent Vandermonde minor, with
exact determinant

```text
det = +/- product_j product_(q=0)^(m_j-1) q!
          product_(i<j)(t_j-t_i)^(m_i m_j).          (8.2)
```

Thus a fully parameterized family of nonzero maximal minors is available.
For equal multiplicity `m` at `n` nodes (`T'=mn`), its 2-adic valuation is

```text
n F_2(m)+m^2 E_2(t_1,...,t_n),                       (8.3)

F_2(m)=sum_(q=0)^(m-1)v2(q!),
E_2=sum_(i<j)v2(t_j-t_i).                            (8.4)
```

The collision energy has the exact residue-layer expression

```text
E_2=sum_(a>=1) sum_(r mod 2^a) binom(n_(a,r),2),     (8.5)
```

where `n_(a,r)` counts selected nodes in residue `r mod 2^a`.  Convexity
shows that each summand is minimized when the residue counts differ by at
most one.  Consecutive nodes achieve this simultaneously for every `a`.
Therefore consecutive nodes minimize the 2-adic collision energy among all
sets of `n` distinct integers.

In particular,

```text
E_2(0,...,n-1)=n^2/2+O(n log n),
F_2(m)=m^2/2+O(m log m),                              (8.6)
```

and (8.3) has leading size `T'^2/2` **within this equal-multiplicity prefix
family**.  Consecutive nodes are optimal only after fixing the prefix sets
`q=0,...,m-1` at every node.

This restriction is essential.  For arbitrary column selections, different
`q` values can remain independent when two nodes coalesce.  For example,
the two columns `(q,t)=(0,t_0),(1,t_1)` have a `2 by 2` initial minor equal
to one, with no factor `t_1-t_0`.  Therefore the cross exponent
`m_i m_j` in (8.2) is not a universal divisor of arbitrary minors, and the
global Fitting minimum may be much smaller than `T'^2/2`.

There is still no unit-minor route in the active range: the all-minor column
content theorem for the shifted-Stirling form gives

```text
v2 Delta_T >= sum_(r>=1) max(0,T-M_r),              (8.7)
```

where `M_r` counts pairs `(q,k)` with
`v2(q!)+v2(k!)<r`.  This bound is positive, and in the active thin rectangle
has size at least `T^2/(8(B+1))+O(T)`.  Unlike the prefix calculation, it is
valid for every maximal minor.

The translated interval has length `B-O(1)` and the active number of fully
occupied prefix nodes would be

```text
n=ceil(T/(A-2))=N^(3/20+o(1)) << B.                 (8.8)
```

Thus the displayed prefix configuration fits inside both the translated
multiplier box and the full coefficient box of `C`, but this supplies only
a common upper bound for their Fitting valuations.  It does not identify
either gcd.  The convolution factor in (7.6) adds only

```text
6T'+sum_(r<T')v2(binom(r+8,8))=O(T' log T'),         (8.9)
```

which is lower order, and the target longitudinal column also factors as

```text
u=L(u)e_0.                                           (8.10)
```

The unresolved point is the global optimization over pairs `(q,t)`, not
only over node multiplicities.  One needs a confluent `2`-ordering or
straightening theorem that computes the minimum valuation among all mixed
derivative minors, followed by compatibility with the augmented transverse
block.  The prefix `T'^2/2` term must not be used as the global Fitting
valuation.

## 9. Universal mod-16 shallow Smith block

There is an exact fixed-precision reduction for the joint `(q,k)` problem.
Every shifted-Stirling column contains `q!k!`.  Since

```text
v2(6!)=4,
```

all columns with `q>=6` or `k>=6` vanish modulo 16.  Once the active box
contains `0<=q,k<=5`, its entire shallow image is therefore controlled by
the fixed `6 by 6` column block

```text
M_(r;q,k)=(r)_q k!S(r-q,k),      0<=q,k<=5.         (9.1)
```

The frequency shift by eight is absent in (9.1), because multiplication by
`exp(8z)` is a lower unitriangular integral Pascal operation on rows and
does not change Smith factors.

The first 36 rows of (9.1) form a square block.  Its exact Smith computation
has, below valuation four,

```text
alpha=0: multiplicity 4,
alpha=1: multiplicity 4,
alpha=2: multiplicity 0,
alpha=3: multiplicity 4.                             (9.2)
```

Equivalently, modulo 16 its nonzero shallow Smith spectrum is

```text
1^4, 2^4, 8^4.                                      (9.3)
```

This spectrum is stable after appending rows.  The 36 column sequences are
polynomial-exponential sequences at six nodes with multiplicity six, hence
satisfy the monic order-36 recurrence with characteristic polynomial

```text
product_(k=0)^5 (X-k)^6.                             (9.4)
```

Every later row is therefore an integral combination of the first 36 rows.
Columns outside the block are zero modulo 16, so they cannot change (9.3).

The same argument applies to the full longitudinal jet matrix `C`: its
finite-difference normal form contains the identical block, and all other
columns vanish in the shallow quotient.  Thus, for active boxes and
`T>=36`, the longitudinal translated multiplier matrix and the
longitudinal part of `C` have the same Smith spectrum below valuation four.

This is a consistency theorem, not the target Fitting equality.  The seed
Toeplitz factor shifts the relevant window.  Exact divided seed values give

```text
min_{u_h!=0} v2(u_h)=5,       u_h=J_h(G_1)/16,
min_{v_a!=0} v2(v_a)=4,       v_a=ell_a(G_1)/16.     (9.5)
```

Consequently the target-specific class probes deeper Smith factors of `C`,
roughly the windows shifted by five longitudinally and four transversely.
The shallow equality (9.3) cannot be promoted to closure without computing
those shifted windows and the coupled action
`L(v)M+L(u)M diag(t)`.  This is the remaining augmented Fitting gate.

## 10. Divided-power initial form of the seed convolution

The longitudinal shift by five in (9.5) has an exact characteristic-two
model.  Put

```text
a_h=(J_h(G_1)/16)/2^5=J_h(G_1)/512.                 (10.1)
```

The closed jet formula, reduced modulo 1024, gives for every `h>=0`

```text
a_h=1 mod 2  iff  h>=8 and h mod 8 is in {2,3,4,5}.
                                                               (10.2)
```

This is an all-order statement.  Since `G_1` has `Z`-degree three and
finitely many integral frequencies, its odd-frequency jet terms modulo
1024 have period dividing 1024 after including the falling-factorial
coefficients; its even-frequency terms vanish after a bounded transient.
Checking the transient and one full period proves (10.2).  The checker
uses two periods as a redundant exact certificate.

The binomial Toeplitz multiplication `L(a)` is multiplication in the
divided-power algebra.  Over `F_2`,

```text
Gamma_F2 = F_2[x_0,x_1,...]/(x_i^2),
x_i=gamma_(2^i),                                    (10.3)
```

because Lucas' theorem identifies `gamma_h` with the squarefree monomial
whose variables are the one-bits of `h`.

For the truncation `0<=h<2^m`, equation (10.2) becomes

```text
A_m=(1+x_0)(x_1+x_2)
       ( product_(i=3)^(m-1)(1+x_i)-1 ).            (10.4)
```

The factor `1+x_0` is a unit.  Multiplication by `x_1+x_2` has rank one
half on the low-variable algebra.  On the high-variable algebra, put

```text
S=product_(i=3)^(m-1)(1+x_i)-1.
```

The substitution replacing `x_3` by `S` is an algebra automorphism: the
coefficient of `x_3` is the unit `product_(i=4)^(m-1)(1+x_i)`.  Hence
multiplication by `S` is conjugate to multiplication by one square-zero
variable and also has rank one half.  The low and high variables are
disjoint, so

```text
rank_F2 multiplication_by_A_m = 2^m/4.              (10.5)
```

Thus, after removing the common longitudinal factor `2^5`, the seed
convolution has an exact three-quarter rank deficit in every power-of-two
window.  It is not a 2-adic unit Toeplitz operator.  This does not yet prove
failure of the target Fitting equality, because `C`, the multiplier image,
and the transverse block are coupled.  It does prove that any positive
argument must absorb the rank loss (10.5) in the same shifted Smith window;
simple cancellation of a common seed factor is invalid.

## 11. Why the rank deficit is not yet a target obstruction

The rank loss (10.5) does not separate the target from the first translated
direction.  Take `K_(0,8)=W^8G_1`.  On longitudinal jets its multiplier is
`exp(8z)`.  Applying the inverse Pascal row operation corresponding to
`exp(-8z)` changes

```text
K_(0,8) -> G_1,
G_1     -> exp(-8z)G_1.                              (11.1)
```

This row operation is integral and unitriangular.  Moreover

```text
exp(-8z)=1 mod 8                                    (11.2)
```

in raw-jet coordinates: every positive derivative is `(-8)^h` and is
divisible by eight.  Thus target and first translated direction have the
same multiplier through the first three binary layers.

The transverse identity is compatible with the same conclusion:

```text
E(W^8G_1)=W^8(EG_1+8G_1).                           (11.3)
```

After the inverse translation, the additional term is explicitly a
multiple of eight.  Equivalently, for every cutoff `T,R`,

```text
C_(T,R)(W^8G_1)/16 = C_(T,R)G_1/16 mod 8.           (11.4)
```

Equation (11.4) is an entrywise congruence in the observation lattice.  It
does not by itself prove equality of their cokernel classes, because deep
Smith factors of `C` can retain information after multiplication by eight.
It does prove that the mod-two divided-power rank deficit (10.5) cannot be
used as a target-specific counterexample: target and direction lie in the
same initial multiplier class.  The remaining comparison begins in the
deeper shifted Smith window, where `exp(-8z)-1` first becomes visible.

## 12. Reproduction

```text
python computations/check_t4_full_frontier_fitting_bockstein.py
```

The checker constructs only the two fixed matrices in (3.1), computes exact
Smith forms with FLINT, verifies the moment formula, and checks the status
markers above.  It performs no parameter sweep.
