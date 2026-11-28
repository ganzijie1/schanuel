# T4 complex-time radius--rank--height uncertainty audit

Date: 2026-11-27

## 0. Verdict

Allow arbitrary complex times, arbitrary `W` phases, rectangular packets of
time derivatives, Gaussian/theta weights, and near-confluent or q-binomial
nodes.  On the bidegree box

```text
V_(A,B)=span{Z^a W^j: 0<=a<=A, 0<=j<=B},
D=partial_Z+W partial_W,
E=W partial_W,                                      (0.1)
```

there is a sharp qualitative tradeoff.  For a nontrivial Fourier angle
`theta` (`exp(i theta)!=1`):

```text
few observations        => complex-time radius Theta(A);
radius o(A)              => observation/derivative order Omega(AB);
q-Hermite small radius   => a confluent denominator/determinant cost;
periodic Gaussian tail  => cannot have fewer than A+1 effectively active
                           sites at exponentially small uniform error.     (0.2)
```

More precisely, an exact formula using exactly `A+1` ordinary point values

```text
sum_(ell=0)^A w_ell exp(t_ell D)=exp(i theta E)      (0.3)
```

forces

```text
exp(t_ell)=exp(i theta),
t_ell=i theta+2 pi i n_ell,       n_ell in Z.        (0.4)
```

Thus its nodes have diameter at least `2 pi A`, and every containing disk
has radius at least `pi A`.  The centered consecutive-period construction
attains this bound up to an additive constant.  This proves that the
previous `Theta(A)` radius is optimal among all minimal-sample point-value
formulas; changing phases or using nonuniform/complex nodes cannot improve
it.

For `m` time nodes and the rectangular derivative packet
`0<=k<K`, put `rho=max |t_ell|`.  Tijdeman's zero estimate gives the rigorous
uncertainty inequality

```text
A(B+1) <= 3mK+4B rho.                               (0.5)
```

Consequently a construction confined to the current Roy disk
`rho=N^(33/50+o(1))` must have

```text
mK=Omega(N^(9/5+o(1))).                             (0.6)
```

This includes point samples (`K=1`), confluent derivatives, and polynomial
amplitudes produced by finite theta or Gaussian quadrature.  An actually
infinite series enters this statement only after an operator-norm
truncation; its retained number of nodes is its effective rank.  It explains
why reducing the radius returns the full `(A+1)(B+1)` rank.

There is an exact small-radius construction: take rational `q>1`, Hermite
interpolate a polynomial `Q(X)` at `X=q^j`, and write
`H(s)=Q(q^s)`.  It uses `R=(A+1)(B+1)` D-flow samples at
`t_l=l log q`.  Choosing `log q asymp rho/R` puts every node in radius
`rho`.  However the standard confluent Vandermonde/CRT clearing factor
contains

```text
prod_(0<=j<k<=B)(q^k-q^j)^((A+1)^2),                (0.7)
```

so its determinant ledger is at least product-rank and its safe common
clearing bound is `O(R^2 log(R/rho))`.  Even the more optimistic
single-block scale `R log(A/rho)` has power `9/5`, above
`u=27/20`.  This construction therefore improves radius only by moving the
obstruction into coefficient height/conditioning.

```text
MINIMAL_POINT_SAMPLE_COUNT:                         A+1
MINIMAL_SAMPLE_RADIUS_AT_COUNT_A_PLUS_1:             pi*A+O(1)
GENERAL_RECTANGULAR_JET_UNCERTAINTY:                 A(B+1)<=3mK+4B*rho
CURRENT_DISK_REQUIRED_JET_RANK_EXPONENT:             9/5
PERIODIC_WEIGHT_LOG_HEIGHT_EXPONENT:                 6/5
Q_HERMITE_OPTIMISTIC_HEIGHT_EXPONENT:                9/5
AVAILABLE_NEGATIVE_EXPONENT:                        27/20
SUBLINEAR_RADIUS_AND_SUBPRODUCT_RANK:                IMPOSSIBLE
COMPLEX_TIME_SUPPLIES_SUBCRITICAL_EULER_SELECTOR:    FALSE
SCHANUEL_PROVED:                                     FALSE
```

## 1. The dual exponential polynomial

At `(Z,W)=(0,1)`,

```text
(exp(tD) Z^a W^j)(0,1)=t^a exp(jt).                 (1.1)
```

Allow the first `K` time derivatives at each of `m` nodes.  A scalar
combination of these observations is represented by

```text
H(s)=sum_(ell=1)^m sum_(k=0)^(K-1)
       lambda_(ell,k) s^k exp(t_ell s),              (1.2)
```

because

```text
partial_t^k(t^a exp(jt))|_(t=t_ell)
 =partial_s^a(s^k exp(t_ell s))|_(s=j).              (1.3)
```

Therefore this combination equals `exp(i theta E)` on all of `V_(A,B)`
if and only if

```text
H(j)=exp(i theta j),
H^(a)(j)=0,       1<=a<=A, 0<=j<=B.                 (1.4)
```

In particular, `H'` has a zero of multiplicity at least `A` at each of
`0,1,...,B`.  Since the values in (1.4) are not constant, `H'` is not the
zero function.  This dualization is exact and does not assume that the
times are imaginary, equally spaced, algebraic, or distinct.

If different derivative depths are used, padding each node to the maximum
depth gives the same theorem with `mK` replaced by that rectangular
complexity.  This is the operational complexity of a jet packet; (0.5) is
not claimed as a sharp lower bound in terms of the number of isolated,
non-downward-closed derivative orders.

## 2. Exact rigidity at the minimal point count

Assume `K=1`, `m=A+1`, and the `t_ell` are distinct.  For fixed `j`, (1.4)
is the square Vandermonde moment system

```text
sum_ell (w_ell exp(jt_ell)) t_ell^a
 = exp(i theta j) delta_(a,0),       0<=a<=A.        (2.1)
```

Let `L_ell(0)` be the Lagrange weight for evaluation at zero from the nodes
`t_0,...,t_A`.  Uniqueness gives

```text
w_ell exp(jt_ell)=exp(i theta j)L_ell(0).            (2.2)
```

No node can be zero.  Indeed, if `t_r=0`, then the `j=0` system has
`w_r=1` and all other weights zero, while the `j=1` system would require
`1=exp(i theta)`.  Hence every `L_ell(0)` is nonzero.  Comparing (2.2) for
`j=0` and `j=1` proves (0.4).

The integers `n_ell` are distinct.  Any `A+1` distinct integers have range
at least `A`, so the time-node diameter is at least `2 pi A`.  A disk
containing them has radius at least half the diameter.  Conversely,
consecutive integers centered at `-theta/(2pi)` give maximum modulus
`pi A+O(1)`.  Thus the radius constant is optimal, not just its exponent.

For `theta=2pi a/M`, the centered periodic Lagrange weights are rational:

```text
w_n=prod_(r!=n) (-(a/M+r))/((a/M+n)-(a/M+r)).       (2.3)
```

Their numerator and denominator bit sizes are
`O(A log(A+M))`.  Under `A=N^(6/5+o(1))` this has exponent `6/5<u`; the
minimal construction is arithmetically cheap.  Its obstruction is solely
the necessary radius and the cost of propagating Roy smallness there.

## 3. Arbitrary nodes and derivatives: a zero-count uncertainty theorem

Tijdeman's refinement of the Baker--Balkema--Tijdeman zero estimate says
that a nonzero exponential polynomial

```text
F(s)=sum_(ell=1)^m sum_(k=0)^(K-1)
     a_(k,ell) s^k exp(omega_ell s),
Delta=max |omega_ell|,                               (3.1)
```

has at most

```text
3Km+4R Delta                                         (3.2)
```

zeros, with multiplicity, in a closed disk of radius `R`.  Apply this to
`F=H'`.  Differentiation does not increase the polynomial amplitude degree,
`Delta=rho`, the disk `|s|<=B` contains `0,...,B`, and (1.4) supplies at
least `A(B+1)` zeros.  This proves (0.5).

The explicit statement `h<=3KL+4R Delta` is recorded in Theorem 6.1(ii),
lines 5105--5137, of the interpolation survey below, which attributes the
disk estimate to Baker and the sharp constants to Tijdeman:

<https://digital.library.adelaide.edu.au/server/api/core/bitstreams/897b2266-3361-44af-9b44-3fe2f4b7af0f/content>.

Substitute the active exponents

```text
A=N^(6/5+o(1)), B=N^(3/5+o(1)),
rho<=r=N^(33/50+o(1)).                               (3.3)
```

Then `A(B+1)` has exponent `9/5`, whereas `B rho` has exponent
`3/5+33/50=63/50`.  Since `63/50<9/5`, (0.5) forces `mK` to have exponent
`9/5`.  Thus arbitrary phases, near-confluent nodes, and derivative samples
cannot simultaneously keep both radius and observation rank subcritical.

Notice what this proves and what it does not.  It is an unconditional rank
or jet-depth lower bound.  Cardinality alone contributes only `log(mK)`
when bounded observations are summed.  To rule out a miraculous uniformly
well-conditioned product-rank frame one additionally needs a coefficient
norm or arithmetic height estimate.  Section 5 computes that cost for the
natural exact q-Hermite realization; no universal height lower bound for
all conceivable product-rank frames is asserted here.

## 4. Periodic infinite theta/Gaussian weights do not evade effective support

First restrict to the only phase-degenerate sites that attain the minimal
rank:

```text
t_n=i(theta+2pi n),       x_n=alpha+n,
alpha=theta/(2pi) notin Z.                            (4.1)
```

Let `S` contain at most `A` such sites and set

```text
p_S(x)=prod_(n in S)(x-x_n).                          (4.2)
```

Then `deg p_S<=A`, every sampled value is zero, but `p_S(0)!=0`.  After
normalizing by coefficient l1 norm,

```text
error >= |p_S(0)|/||p_S||_1
      >= prod_(n in S) |x_n|/(1+|x_n|).              (4.3)
```

The product is minimized, up to an `alpha`-dependent constant, by taking
the integers nearest `-alpha`; pairing the positive and negative tails
telescopes and gives

```text
error >= c_alpha (|S|+1)^(-2).                       (4.4)
```

Hence no formula with at most `A` effectively active periodic sites can
approximate Euler rotation uniformly on the coefficient-l1 unit ball to
error `exp(-N^u)`.  For an infinite Gaussian/theta formula, remove any
chosen `A` sites.  If the remaining tail had operator norm below
`c_alpha(A+1)^(-2)`, the truncation would contradict (4.4).  Therefore an
infinite tail is not an exponentially negligible substitute for the
`A+1` distant sites.  Gaussian decay only hides the support; it does not
lower its effective rank at the accuracy required by the Roy argument.

This statement concerns uniform operator accuracy, which is what is needed
before the auxiliary polynomial is selected.  It does not exclude an
accidental approximation for one already known polynomial, because that
would not be a valid common-Roy supplier.

## 5. Exact q-Hermite small-radius construction and its price

The zero-count lower bound is essentially attained in rank.  Let

```text
r=A+1, n=B+1, R=rn,
q>1, X_j=q^j, z=exp(i theta).                         (5.1)
```

Confluent Hermite interpolation/Chinese remaindering gives a unique
polynomial `Q(X)` of degree `<R` satisfying

```text
((X d/dX)^a Q)(X_j)=z^j delta_(a,0),
0<=a<=A, 0<=j<=B.                                   (5.2)
```

Put `h=log q` and `H(s)=Q(q^s)`.  Since
`d/ds=h X d/dX`, equations (5.2) are exactly (1.4).  Writing

```text
Q(X)=sum_(ell=0)^(R-1)c_ell X^ell
```

therefore gives the exact operator identity

```text
sum_(ell=0)^(R-1)c_ell exp(ell h D)=exp(i theta E)
on V_(A,B).                                         (5.3)
```

All sample times lie in `[0,(R-1)h]`.  Taking rational
`q=1+1/Q_0` with `Q_0 asymp R/rho` makes `h asymp rho/R`, so (5.3) fits in
any prescribed growing radius `rho`.  This is the promised construction
with radius better than `Theta(A)`; it pays the rank `R=Theta(AB)` forced
by (0.5).

Its arithmetic conditioning is not free.  The confluent Vandermonde
determinant for multiplicity `r` at every `X_j` is, up to factorial units,

```text
det V_conf = prod_(0<=j<k<=B)(X_k-X_j)^(r^2).        (5.4)
```

For `q=1+1/Q_0`, clearing (5.4) gives the safe ledger

```text
log denominator <= O(r^2 B^2 log Q_0+R^2 log R)
                 =O(R^2 log(R/rho)).                (5.5)
```

This is a determinant upper ledger, not a lower bound for the particular
right-hand side.  Even if one grants cancellation down to the optimistic
single-functional scale, each of the `R` confluent conditions sees mesh
`h asymp rho/R`; the natural scale is

```text
R log(A/rho).                                        (5.6)
```

For the current `rho=N^(33/50)`, (5.6) has power `9/5`, already larger
than `u=27/20`; (5.5) is worse.  q-binomial bases can triangularize the
matrix and improve constants or factorial bookkeeping, but cannot change
the rank in (0.5), and their q-factorials encode the same small mesh.

Periodic infinite Gaussian weights approximate (5.3) by replacing its finite
Hermite inverse with a regularized inverse.  If regularization lowers the
coefficient norm, it leaves a residual in (1.4); Section 4 shows that an
exponentially tiny uniform residual cannot be obtained from sub-`A`
effective periodic support.  If it retains exactness in a small radius,
the zero-count theorem forces product effective rank.

For a genuinely continuous or nonperiodic infinite frequency measure,
neither the finite-sum zero theorem nor (4.4) applies without a quantitative
finite-rank approximation.  Such a measure already has infinite observation
rank.  Turning it into an arithmetic Roy operation would require a new
operator-norm truncation and denominator theorem; no conclusion about that
unproved interface is smuggled into the finite-rank result above.

## 6. Consequence for the Schanuel assembly

There are now two extremal exact realizations of the same Euler selector:

| realization | sample/jet rank | radius | coefficient ledger |
|---|---:|---:|---:|
| periodic Lagrange | `A+1` | `pi A+O(1)` | `O(A log(A+B))` |
| local Hermite jet | `Theta(AB)` | `0` | product-depth scale |
| q-Hermite points | `Theta(AB)` | chosen `rho` | confluent mesh scale |

The uncertainty inequality (0.5) joins the first and the other two: it is
not possible to interpolate between them with both `rho=o(A)` and
`mK=o(AB)`.  In active powers the alternatives are therefore

```text
radius exponent 6/5, then analytic continuation loses exponent 9/5; or
rank/height exponent 9/5 inside the current disk.                   (6.1)
```

Both exceed the available negative exponent `27/20` at the point where
their respective missing cost is charged.  A successful complex-time
repair must consequently use structure not present in scalar sampling:
a new same-object norm theorem whose product-rank decoder has only
subcritical logarithmic norm, or a genuinely transverse arithmetic
smallness theorem.  Merely changing nodes, phases, derivative basis,
theta kernel, or q-binomial coordinates does not supply that theorem.

## 7. Reproduction

Run

```text
python computations/check_t4_complex_time_radius_rank_height_uncertainty.py
```

The checker verifies the dual identity, minimal-point periodic rigidity on
exact finite examples, the optimal radius, the zero-count exponent ledger,
the polynomial certificate for truncated periodic support, and an exact
finite q-Hermite selector.
