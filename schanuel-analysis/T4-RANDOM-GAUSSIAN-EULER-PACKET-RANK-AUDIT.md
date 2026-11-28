# T4 random/Gaussian Euler-packet effective-rank audit

Date: 2026-11-27

## 0. Scope and verdict

This note tests whether random analysis can convert the existing one-flow Roy
smallness into enough transverse Euler information at effective rank below

```text
h_E=1+t0+t1-2u=1/10,
(t0,t1,u)=(6/5,3/5,27/20).                           (0.1)
```

The methods audited are Gaussian projections and widths, small-ball
probability, random partial Fourier sampling, the analytic large sieve,
metric entropy/chaining, Dvoretzky sections, random signs and random
auxiliary polynomials.

They do not construct the missing supplier.  Randomization can remove bad
conditioning and can compress a **pre-existing sparse or low-dimensional
class**.  It cannot reduce the algebraic rank of the unrestricted
`B+1=N^(3/5+o(1))` Euler spectrum, nor can it infer transverse smallness from
smallness along the single flow `D=N+E`.

The decisive quantifier split is:

1. If `P` is fixed before a random measurement, a few Gaussian samples can
   estimate its Euler-vector norm with high probability, but no theorem makes
   those new samples exponentially small.
2. If the random measurements are fixed first and `P` is then selected to
   make them small, `P` is adaptive and can hide in their kernel.  Uniform
   control of the unrestricted Euler sphere requires `m>=B+1`; Gaussian width
   gives the same conclusion.

For a `k=N^(kappa+o(1))`-sparse spectral class, random Fourier recovery would
need only `m=N^(kappa+o(1))` rows up to logarithms.  But the active Roy box can
guarantee an auxiliary polynomial on `k` modes only if

```text
t0+kappa>2u-1,       hence kappa>1/2.                (0.2)
```

The Euler budget requires `kappa<1/10`.  These intervals are disjoint.

```text
FULL_EULER_RANK_EXPONENT:                            3/5
RANDOMIZED_ALLOWED_RANK_EXPONENT_AT_v_equals_u:      <1/10
FULL_SPHERE_GAUSSIAN_WIDTH_SQUARED_EXPONENT:         3/5
SPARSE_FOURIER_CONDITIONAL_SAMPLE_EXPONENT:          kappa
ROY_SMALL_SPARSE_CLASS_REQUIRES:                     kappa>1/2
EULER_BUDGET_REQUIRES:                               kappa<1/10
EXPECTATION_OR_L2_SMALL_IMPLIES_ALL_COMPONENTS_SMALL: FALSE
PARTIAL_FOURIER_EXACT_COEFFICIENT_SELECTOR:           FALSE_FOR_m<B+1
LARGE_SIEVE_UPPER_BOUND_IS_AN_INVERSE_THEOREM:        FALSE
DVORETZKY_POLYNOMIAL_NORM_SAVING_CLOSES_EXPONENTIAL_GAP: FALSE
RANDOM_ANALYSIS_EULER_RANK_REDUCTION:                 NO-GO_CURRENT_DATA
CONDITIONAL_RANDOM_SPARSE_INTERFACE:                  WELL_SPECIFIED / UNSUPPLIED
SCHANUEL_PROVED:                                      FALSE
```

## 1. The exact probabilistic small-ball cost

Let `c in C^r` be the Euler spectral vector, `r=B+1`, and let `g` be a
standard complex Gaussian vector normalized so that

```text
Z=<g,c>/||c||_2
```

has density `pi^(-1) exp(-|z|^2)`.  Then

```text
Pr(|Z|<=epsilon)=1-exp(-epsilon^2)<=epsilon^2.       (1.1)
```

For `m` independent rows,

```text
Pr(||Gc||_infinity<=epsilon||c||_2)
 <=epsilon^(2m).                                     (1.2)
```

At `epsilon=exp(-N^(v+o(1)))`, this is

```text
exp(-2m N^(v+o(1))).                                 (1.3)
```

Thus writing `m=N^(h+o(1))` does not make `m` exponentially small
conditions cost one condition.  A union over `K` random trials has success
probability at most `K epsilon^(2m)`; it needs
`log K >= 2m N^v` merely to neutralize the small-ball loss.  This is the
probabilistic form of the same volume term in the vector Minkowski audit,
not an independent source of volume.

For all `r` orthogonal Fourier components the probability is
`<=epsilon^(2r)`.  An expected-square estimate is not a simultaneous
smallness theorem.  Parseval computes the expectation/norm exactly; Markov
controls a large upper tail; neither turns one small draw into all
components being small.

The adaptive quantifier is essential.  For a fixed nonzero `c`, a constant
number of Gaussian rows estimates `||c||_2` to constant relative accuracy.
But if `G` is declared before the auxiliary choice and `m<r`, then
`ker G` has dimension `r-m` almost surely.  A coefficient vector selected
after seeing `G` can have `Gc=0` and arbitrary nonzero norm.  The Roy
auxiliary is selected after its constraints are declared, so the fixed-vector
norm-estimation quantifier is the wrong one.

## 2. Gaussian width and metric entropy

Regard `C^r` as `R^(2r)`.  The Gaussian width of its Euclidean unit sphere is

```text
w(S^(2r-1))=E||g||_2=sqrt(2r+O(1)),
w(S^(2r-1))^2=Theta(r).                              (2.1)
```

Gordon's escape-through-a-mesh threshold therefore needs `m=Theta(r)`
random real codirections to avoid all nonzero vectors in the unrestricted
class.  In exponent notation this is `h=t1=3/5`, not `h<1/10`.

The same obstruction appears in entropy.  For fixed `0<eta<1`,

```text
log N(S^(2r-1),eta)=Theta(r log(1/eta)).              (2.2)
```

At the arithmetic resolution `eta=exp(-N^u)`, the entropy logarithm has
scale

```text
r N^u=N^(t1+u+o(1))=N^(39/20+o(1)).                 (2.3)
```

Chaining can replace a crude union bound by the Gaussian width, but for the
full sphere that width is still `Theta(sqrt(r))`; it does not change the
rank exponent.

For the union `Sigma_k` of `k`-sparse unit vectors,

```text
w(Sigma_k)^2=Theta(k log(e r/k)).                    (2.4)
```

This is the genuine positive interface behind compressed sensing.  Partial
Fourier or Gaussian observations can use `m` of order `k polylog(r)` rather
than `r`.  But it is conditional on sparsity existing before measurement.
It does not prove that the Roy-selected polynomial is sparse.

In the present box, restricting to `k=N^kappa` modes leaves coefficient
dimension `N^(t0+kappa+o(1))`.  The Waldschmidt loss is
`N^(2u-1+o(1))=N^(17/10+o(1))`; hence (0.2).  Combining compressed sensing
with the Euler budget would require simultaneously

```text
kappa>1/2       and       kappa<1/10.                (2.5)
```

There is no parameter chamber.

## 3. Partial Fourier rows cannot be an exact selector

Let `F_r=(zeta^(aj))_(0<=a,j<r)` be the full Fourier matrix and let `S` be a
proper subset of its rows.  For every coordinate vector `e_j`, its unique
expansion in the full Fourier row basis has coefficients

```text
(1/r) zeta^(-aj),       0<=a<r,                     (3.1)
```

all nonzero.  Therefore

```text
e_j notin rowspan(F_S)       whenever |S|<r.         (3.2)
```

So no proper partial Fourier sample gives an exact universal selector for
even one prescribed spectral coefficient.  For an `m x r` Gaussian matrix,
a fixed `e_j` lies in the random row space with probability zero when
`m<r`; the finite union over `j` still has probability zero.

This is stronger than a conditioning complaint.  The rational endpoint
needs an exact nonzero coefficient/section for the product formula.  A
Johnson--Lindenstrauss or norm-estimation statement only preserves a norm
approximately and does not place a coordinate functional in the arithmetic
row span.

Compressed sensing evades (3.2) only by restricting the possible `c` to a
sparse nonlinear class.  Then a decoder, not a linear coordinate selector
on all of `C^r`, can recover `c`.  Section 2 shows why the required sparse
class is not produced by the current Roy theorem.

There is an equivalent moment formulation.  A polynomial

```text
R(X)=sum_(b=0)^m alpha_b X^b
```

acts by `R(E)W^j=R(j)W^j`.  To isolate mode `j0` on the unrestricted spectrum
one needs `R(j)=0` for every `j!=j0`, hence `deg R>=B=r-1`.  Randomizing the
`alpha_b` at degree `m<B` almost surely gives no extra exact roots.  It cannot
replace the missing `B+1` Euler moments.

## 4. Random Fourier samples and the large sieve

For a trigonometric polynomial

```text
S(x)=sum_(j=0)^B c_j exp(2 pi i j x)
```

and points separated modulo one by `delta`, the Montgomery--Vaughan large
sieve gives

```text
sum_a |S(x_a)|^2 <= (B+1+delta^(-1)) sum_j |c_j|^2. (4.1)
```

This is an upper frame bound.  It controls samples from a known coefficient
norm.  It does not infer the coefficient norm from a small sampled sum.
When `m<B+1`, the evaluation map has a kernel of dimension at least
`B+1-m`: a nonzero polynomial can vanish at all sampled points.  A uniform
lower frame bound on the unrestricted spectrum therefore requires at least
`B+1` independent samples.  For all equally spaced Fourier nodes, Parseval
then gives the exact full-rank identity.

Randomly sampling `m` nodes does not alter this dimension fact.  High
probability restricted lower bounds are available only on sparse or other
low-complexity classes, returning to (2.4)-(2.5).

There is also no transfer from the existing Roy grid to these random
Fourier nodes.  Roy translations are `exp(sD)` and remain functions of the
one operator `D=N+E`; random transverse rotations are new observations.
Declaring them as auxiliary constraints costs their actual rank.  Sampling
them after choosing `P` produces typical, not Roy-small, values.

## 5. Dvoretzky and random sections save norms, not exponentials

Dvoretzky-type results can find almost Euclidean sections of a normed
space.  For coordinate/supremum norms the useful distortion factors are
polynomial or logarithmic in `r`; a typical bound has the scale

```text
||x||_infinity <= C sqrt(log r/r) ||x||_2.           (5.1)
```

Even granting the ideal form (5.1), its logarithmic gain is only
`O(log r)=O(log N)`.  The target arithmetic smallness has logarithm
`N^u`.  Thus Dvoretzky geometry can improve constants and polynomial
conditioning but cannot create `exp(-N^u)` smallness from an uncontrolled
Euler norm.

Nor does a random low-dimensional section automatically contain the
integral auxiliary vector or preserve the chosen nonzero certificate.  To
use a `k`-dimensional section arithmetically one must construct a based
integral sublattice, show the Roy short space meets it, and descend the exact
selector.  The dimension test for such an intersection is again (0.2).

## 6. Random auxiliary polynomials and random signs

Random coefficients do not make exact spectral sparsity likely.  If each of
the `(A+1)r` integral coefficients is sampled uniformly from a box of size
`Q=2H+1`, the probability that at most `k` of the `r` mode blocks are active
is at most

```text
binom(r,k) Q^(-(r-k)(A+1))                           (6.1)
```

up to summing over smaller supports.  This is an exponentially rare
coordinate-variety event, not a source of a uniform sparse auxiliary.  For
a distribution on the Roy short subspace independence is absent, so (6.1)
cannot simply be reused; but no theorem forces that subspace to intersect a
`k`-mode coordinate plane.  The deterministic dimension audit already
shows that `k<N^(1/10)` is far below the guaranteed intersection threshold.

Random signs can certify that some scalar combination of a fixed nonzero
vector is nonzero with positive probability.  They do not make that same
combination Roy-small.  If the signs are implemented as weights `R(j)` of
an Euler polynomial, interpolation needs degree `B`; if implemented by a
Fourier row, the observation is a new transverse value.  In either model the
missing operator/smallness has merely been renamed.

A random evaluation modulo a large prime can also certify nonvanishing by a
Schwartz--Zippel bound.  This is finite-place information.  It does not give
smallness of the corresponding complex evaluation, so it cannot by itself
enter the same-section product formula.

Finally, one can select a random rational transverse value `W=a`.  A
nonzero polynomial in `W` is unlikely to vanish identically there, but the
result is a polynomial in `log 3`, not a rational coefficient.  The audited
one-log transcendence measure has cost exponent `18/5`, far above `u=27/20`.
Random nonvanishing therefore does not replace the rational Euler selector.

## 7. The only viable randomized interface

Random analysis would become useful if a new theorem first supplied a
low-complexity arithmetic class:

```text
RandomSparseEulerSupplier(N):
  class          a predeclared E-stable integral class K_N;
  complexity     Gaussian width squared N^(kappa+o(1)), kappa<1/10;
  membership     the same Roy-small selected P_N lies in K_N;
  measurement    m=O(width(K_N)^2 polylog B) algebraic Fourier/Gaussian
                 analogues, declared before P_N is selected;
  uniformity     a restricted lower frame bound over all of K_N, not a
                 fixed-vector expectation;
  arithmetic     exact decoder/selector with controlled denominators and
                 all conjugate embeddings;
  survival       the arbitrary-relation certificate remains nonzero;
  cost           o(N^u).
```

For ordinary `k`-mode sparsity, current selection forces `kappa>1/2`, so
this interface cannot be instantiated.  A genuinely different structured
class could in principle have width exponent below `1/10` while retaining
source dimension above `17/10`; constructing such an unusually wide but
low-width arithmetic class, together with an exact Euler decoder, is the
precise positive target.  No Gaussian-width, Dvoretzky or large-sieve theorem
creates it automatically.

## 8. Source boundary

The external results used here support only the general random-analysis
interfaces; all active exponents and algebraic rank claims are computed in
this note.

* Y. Gordon, *On Milman's inequality and random subspaces which escape
  through a mesh in R^n*, LNM 1317 (1988), 84--106,
  https://doi.org/10.1007/BFb0081737 .
* E. Candes, J. Romberg and T. Tao, *Robust uncertainty principles: exact
  signal reconstruction from highly incomplete frequency information*,
  https://arxiv.org/abs/math/0409186 .
* S. Mendelson, *Extending the scope of the small-ball method*,
  https://arxiv.org/abs/1709.00843 .
* H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20
  (1973), 119--134, https://doi.org/10.1112/S0025579300004708 .
* B. Klartag and R. Vershynin, *Small ball probability and Dvoretzky
  theorem*, https://arxiv.org/abs/math/0410001 .

These theorems do not assert Euler smallness, arithmetic integrality or
certificate survival.  Those remain required parts of the proposed
supplier.

## 9. Reproduction

Run

```text
python computations/check_t4_random_gaussian_euler_packet_rank.py
```

The checker verifies the active exponent incompatibility, complex Gaussian
small-ball formula, full-sphere Gaussian-width scale, exact partial-Fourier
row-space obstruction, partial-sampling kernels, low-degree moment-selector
failure, Parseval/full-Fourier recovery and the random sparsity bound.
