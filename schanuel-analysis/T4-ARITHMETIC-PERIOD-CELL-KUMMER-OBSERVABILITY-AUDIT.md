# T4 arithmetic period-cell Kummer observability audit

Date: 2026-11-27

## 0. Verdict

Put

```text
L=log 3,                 tau=2*pi*i,
theta=2*pi*a/M,          z_alpha=L+(a/M)tau,
zeta=exp(2*pi*i*a/M),    K=Q(zeta),
q_theta(Z)=P(Z,3zeta)=sum_(j=0)^A q_j Z^j.          (0.1)
```

Then `q_j in O_K`, and the complete period-cell vector

```text
C_A(q_theta)=(q_theta(z_alpha+n tau))_(0<=n<=A)      (0.2)
```

is a genuine vector of matrix coefficients of the **same** finite Kummer
owner

```text
U_(A,K)=direct_sum_(j=0)^A M(3)_K^(tensor j).        (0.3)
```

Its cells are obtained by the integral unipotent monodromy `T^n`; no new
period is inserted at a distant cell.  The orbit lattice and the finite
difference lattice are related by a Pascal matrix of determinant one.
Thus the passage from all `A+1` cells to all `A+1` differences has no hidden
finite-place index.

This does **not** prove arithmetic period-cell observability.  The projection
to the first `r<A+1` cells has a kernel of dimension `A+1-r` on the universal
degree-`A` cell representation.  Its only monodromy-equivariant rank-one
quotient is the leading-coefficient line, and that quotient is

```text
Delta^A C_0=A! tau^A q_A,                            (0.4)
```

so it requires all `A+1` cells.  A non-equivariant target evaluation is not
an arithmetic quotient of the Kummer local system.

The full scalar coefficient-to-cell determinant is

```text
det((z_alpha+n tau)^j)_(0<=n,j<=A)
  =tau^S product_(k=1)^A k!,    S=A(A+1)/2.          (0.5)
```

It is a pure Tate period: `L` and the fractional phase both cancel.  This is
why determinants cannot retain the selected mixed period while repairing
observability.  Moreover, (0.5) is the determinant of the **universal
coefficient-to-cell map**.  One selected polynomial `q_theta` supplies one
scalar cell vector, not `A+1` independent columns in one realization.  Its
exterior power of degree at least two is zero.  It is therefore illegal to
use (0.5) as a nonzero exterior certificate attached to the selected
Roy-small polynomial without supplying the other coefficient directions,
whose smallness is unknown.  In monomial coordinates its archimedean/finite factorial
charge is `Theta(A^2 log A)=N^(12/5+o(1))`, above
`u=27/20`.  Divided powers move the same factorials into denominators.  The
integral Pascal normalization removes this coordinate index, but then merely
says that the **complete** orbit is an integral basis; it supplies no inverse
for the rank-deficient prefix projection.

There is consequently an exact dichotomy:

1. the full cell vector has the affordable unsigned norm
   `exp(N^(6/5+o(1)))`, but its short prefix does not coerce the missing
   coordinates;
2. a full-rank exterior certificate sees every coordinate, but its standard
   scalar comparison costs `N^(12/5+o(1))` and lands in a pure Tate line
   which has forgotten `q_theta(z_alpha)`.

Restricting the prefix map to the actual integral Roy coefficient lattice
might remove its formal kernel, but proving that restriction injective with a
subcritical inverse is precisely a quantitative lower bound for polynomials
in `log 3` and `2*pi*i`.  No existing Kummer, mixed-Hodge, product-formula, or
adelic norm theorem supplies it.  Therefore the proposed mixed-period owner is
constructed, while the observability theorem remains genuinely open.

```text
PERIOD_CELL_KUMMER_OWNER:                       CONSTRUCTED
ALL_CELLS_SAME_MONODROMY_ORBIT:                 TRUE
ORBIT_TO_FINITE_DIFFERENCE_LATTICE_INDEX:       ONE
FULL_CELL_DETERMINANT:                          tau^S*PRODUCT_k(k!)
FULL_DETERMINANT_DEPENDS_ON_LOG3:               FALSE
MONODROMY_EQUIVARIANT_RANK_ONE_QUOTIENT:         LEADING_COEFFICIENT_LINE
RANK_ONE_QUOTIENT_VISIBLE_FROM_r_LE_A_CELLS:    FALSE
UNSIGNED_VECTOR_NORM_EXPONENT:                  6/5
MONOMIAL_EXTERIOR_COST_EXPONENT:                12/5
AVAILABLE_NEGATIVE_EXPONENT:                    27/20
SUBCRITICAL_ADELIC_PREFIX_INVERSE:              NOT_CONSTRUCTED
ARITHMETIC_PERIOD_CELL_OBSERVABILITY:            OPEN
SCHANUEL_PROVED:                                FALSE
```

## 1. The common Kummer owner

Use compatible Betti and de Rham bases for the Kummer object of `3`:

```text
Pi_3(L)=[[1,L],[0,tau]],
T_x=[[1,x],[0,1]],
T_x Pi_3(L)=[[1,L+x tau],[0,tau]].                (1.1)
```

For integral `n`, `T_n` is integral unipotent monodromy.  The fractional
phase uses `T_(a/M)` over `K` with denominators supported only at primes
dividing `M`.  Let `b_j` select the all-zero Betti row of the `j`-fold tensor
and let `v_j` select its all-one de Rham column.  Then

```text
b_j (T_(n+a/M) Pi_3(L))^(tensor j) v_j
   =(L+(n+a/M)tau)^j.                              (1.2)
```

On (0.3), put `b_q=direct_sum q_j b_j` and
`v_A=direct_sum v_j`.  Equations (0.1)--(1.2) give

```text
b_q (direct_sum_j (T_(n+a/M)Pi_3)^(tensor j))v_A
  =q_theta(z_alpha+n tau).                         (1.3)
```

Thus every component of (0.2), including the distant ones needed by the
periodic Euler reconstruction, belongs to one finite mixed Kummer tensor
object.  The construction is over `O_K[1/M]`; since `3zeta` is integral,
the phase specialization itself introduces no denominator.  A tensor degree
`j` pays at most `j log M` for the fractional branch frame, so a single
component has charge `O(A log M)=N^(6/5+o(1))` for the current parameters.

If `deg q_theta=d<A`, the cyclic orbit has rank `d+1`; all statements below
hold with `d` in place of `A`.  A uniform theorem must handle the worst case
`d=A`.

## 2. Integral monodromy and the finite lattices

Let `T=T_1` and work in the cyclic dual lattice generated by `b_q`.  Set

```text
e_n=b_q T^n,                  0<=n<=A,
d_k=b_q(T-1)^k,               0<=k<=A.               (2.1)
```

The binomial identities give

```text
e_n=sum_(k=0)^n binom(n,k)d_k,
d_k=sum_(h=0)^k (-1)^(k-h)binom(k,h)e_h.             (2.2)
```

Hence the orbit and difference lattices have exactly the same `O_K` span;
the Pascal transition and its inverse are integral with determinant one.
This remains true in every l-adic realization.  At `p=3` the semistable
Kummer realization has the already audited nonzero monodromy, and (2.2) is
still its integral unipotent orbit relation.  At primes dividing `M`, only
the initial fractional frame `T_(a/M)` needs localization; subsequent cell
translations remain integral.

There is no fixed positive-definite Hermitian metric which makes these branch
translations isometries.  If `T` is unitary for such a metric then it is
diagonalizable over `C`; a unipotent unitary is therefore the identity.  The
Kummer monodromy is nontrivial.  Already

```text
T_n=[[1,n],[0,1]]                                    (2.3)
```

has norm at least of order `|n|` in any fixed positive metric, up to fixed
metric-equivalence constants.  On tensor depth `j` the worst growth has degree
`j`.  Hence a branch-uniform metric must either vary with the branch (and pay
the metric comparison back) or charge `O(A log A)` by `n=Theta(A)`.  This is
subcritical for one vector, but it cannot be normalized away.

Applying the comparison matrix to (2.2) yields scalar finite differences

```text
Delta^k q_theta(z_alpha)
 =sum_(h=0)^k(-1)^(k-h)binom(k,h)
      q_theta(z_alpha+h tau).                        (2.4)
```

The unimodularity of (2.2) is useful bookkeeping, but it assumes possession
of the complete `A+1` orbit.  It makes no statement about extending a prefix
of length `r<A+1`.

## 3. Determinant and exterior powers

For the universal coefficient space `K[Z]_(<=A)`, the scalar cell matrix is

```text
V_(n,j)=(z_alpha+n tau)^j,             0<=n,j<=A.     (3.1)
```

The Vandermonde formula gives (0.5).  More generally, a minor with monomial
columns `j_0<...<j_r` equals the ordinary Vandermonde factor times a Schur
polynomial in the nodes.  Proper exterior powers can therefore retain mixed
extension data.  The top exterior power cannot: translation invariance forces
all dependence on `z_alpha` to cancel, leaving the pure Tate period
`tau^S` times a rational factorial.

The same fact follows from weights.  Tensor powers of `M(3)` have graded
pieces `Q(k)`.  The top cyclic determinant takes one successive monodromy
depth in each degree, so its total Tate index is

```text
S=0+1+...+A=A(A+1)/2.                               (3.2)
```

Passing to `Gr^W` therefore retains (0.5), but it has erased the Kummer
extension coordinate.  It cannot be the desired rank-one owner of a selected
cell value.

Stirling's formula gives

```text
log product_(k=1)^A k!
  =sum_(k=1)^A (A+1-k)log k
  =(1/2)A^2 log A+O(A^2).                            (3.3)
```

With `A=N^(6/5+o(1))`, this has exponent `12/5`.  At a finite prime `p`, the
same coordinate comparison has index

```text
sum_(k=1)^A v_p(k!),                                 (3.4)
```

and divided monomials replace (3.4) by the corresponding denominators.  The
product formula accounts for rational factorials but does not turn the Tate
periods at infinity and in Fontaine rings into one algebraic scalar.  More
importantly, even a hypothetical normalized Tate metric on the determinant
line would only normalize the full determinant; it would not make the prefix
projection injective.

Explicitly, replacing `Z^j` by the divided column `Z^j/j!` gives

```text
det(((z_alpha+n tau)^j/j!))_(0<=n,j<=A)=tau^S.       (3.5)
```

The factorial has not disappeared arithmetically: the divided-power
superlattice modulo the monomial lattice has cardinality
`product_(j=1)^A j!`, with local denominator exponent
`sum_j v_p(j!)`.  The two normalizations place the same index on opposite
sides of the archimedean/finite comparison.

Finally, (3.1) has one column for every independent coefficient direction.
The selected `q_theta` maps to the single vector `V(q_0,...,q_A)^t`.  There is
no canonical operation turning this one vector into (0.5); wedging it with
itself is zero.  A nonzero use of the top exterior determinant must bring in
`A` additional coefficient vectors and prove their smallness separately.

## 4. Classification of rank-one quotients

Identify the universal cell representation with `K[X]_(<=A)`, where
monodromy acts by translation

```text
(T_m f)(X)=f(X+m).                                   (4.1)
```

Over characteristic zero every algebraic character of `G_a` is trivial.
Thus a monodromy-equivariant rank-one quotient must be trivial under
translation.  Infinitesimally its functional `lambda` satisfies

```text
lambda(d f/dX)=0.                                    (4.2)
```

Since the derivative image is exactly `K[X]_(<=A-1)`, the quotient is unique:
it extracts the coefficient of `X^A`.  In cell coordinates,

```text
lambda(f)=Delta^A f(0)/A!,                           (4.3)
```

and for the physical cell polynomial this is (0.4), up to the harmless choice
of divided versus ordinary normalization.

Formula (4.3) uses every one of the `A+1` cells.  For any prefix
`0,...,r-1`, `r<=A`, the rational polynomial

```text
F_r(X)=product_(h=0)^(r-1)(X-h)                     (4.4)
```

vanishes on the prefix and has nonzero leading coefficient.  Therefore the
leading-coefficient quotient does not factor through the prefix.  Still less
can all target evaluations factor through one line: their span in the dual of
`K[X]_(<=A)` has dimension `A+1`.

The witness (4.4) is a structural witness on the universal period-cell
representation.  Written as a polynomial in the original additive coordinate
it involves `(Z-z_alpha)/tau`, so it is **not** asserted to be an admissible
integral Roy polynomial.  This distinction exactly locates the remaining
possibility: an arithmetic theorem could conceivably separate the actual Roy
lattice from this formal kernel.  Such a theorem is not a consequence of the
Kummer representation alone.

## 5. Archimedean norm ledger

For `0<=n<=A`, the elementary coefficient bound gives

```text
log^+|q_theta(z_alpha+n tau)|
 <=N+O(A log(A+2)+B)=N^(6/5+o(1)).                  (5.1)
```

The operator norm of `T^n` on tensor degree at most `A` has the same logarithmic
scale `O(A log(A+2))`.  Hence a maximum or Euclidean norm on the complete cell
vector is arithmetically affordable.  But the prefix seminorm

```text
||(C_0,...,C_(r-1))||                               (5.2)
```

has a genuine kernel on the owner, so no finite uniform constant can bound
the complete vector norm by (5.2).

One may remove the kernel by taking a determinant or all singular directions.
The standard monomial comparison then pays (3.3), of exponent `12/5>27/20`.
Using the Pascal lattice avoids that numerical determinant cost, but does so
only after all differences, including `Delta^A`, have been supplied.  It does
not create those differences from the first `r=o(A)` cells.

This rules out both common shortcuts:

* a cheap vector norm is not observability because restriction has a kernel;
* an exterior norm is not a cheap selected mixed-period quotient because its
  top line is pure Tate and the scalar comparison is supercritical.

## 6. Why a number-field product formula does not close the gap

Working over `K=Q(zeta_M)` makes `3zeta_M` and all `q_j` algebraic integers.
It does not make any cell value algebraic:

```text
C_n in K[log 3,2*pi*i].                              (6.1)
```

Consequently the ordinary product formula of `K` does not apply to `C_n`.
Taking a field norm over the cyclotomic phase only replaces (6.1) by a product
of conjugate mixed periods.  It neither removes `log 3,2*pi*i` nor produces a
finite-place scalar absolute value.

An adelic period metric on the mixed Kummer owner could assign norms at all
places, but a product formula on its determinant controls a covolume, not an
individual coordinate omitted by a rank-deficient projection.  To deduce the
distant cells it would need a lower bound for the least singular value of the
prefix restriction on the **actual integral Roy lattice**.  At the numerical
place this is exactly a quantitative separation of integral polynomials in
`log 3` and `2*pi*i` from the formal kernel (4.4).  Existing one-log measures
already exceed the Roy budget; no two-period theorem of the required strength
is known.

Thus there is no constructed rational or number-field rank-one quotient, and
no existing adelic norm, which both:

1. is attached to the same selected Roy polynomial;
2. is controlled by only the known `r=o(A)` small cells;
3. controls all `A+1` cells;
4. has total charge `o(N^u)`.

The exact surviving target remains `ArithmeticPeriodCellObservability`, now
with its mixed-period owner, its integral orbit lattice, and the failed
rank-one alternatives explicitly identified.

## 7. Reproduction

Run

```text
python computations/check_t4_arithmetic_period_cell_kummer_observability.py
```

The checker verifies the Kummer tensor cell coefficients, monodromy shift,
Pascal unimodularity, Vandermonde/Tate determinant, finite differences,
prefix rank defect, uniqueness and non-observability of the invariant
rank-one quotient, finite factorial valuations, and the exponent ledger.
