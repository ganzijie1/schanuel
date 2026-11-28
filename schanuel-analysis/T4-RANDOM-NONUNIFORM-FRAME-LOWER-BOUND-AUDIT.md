# Random and nonuniform signed-permutation frame lower-bound audit

Date: 2026-11-27

## 1. Verdict

Randomization improves the deterministic Walsh family size for approximate
radial conditioning, but it does not produce a same-owner arithmetic
terminal.  The proposed universal `Omega(r)` lower bound for the norm of
linear-log recovery is too strong.  The sharp second-moment conclusion is

```text
linear recovery >= Omega(sqrt(r)),
or full-rank family/sample support >= r.                 (1.1)
```

The support alternative is exact.  A family of fewer than `r` transformed
rank-one logarithm vectors cannot have full-rank covariance.

For any probability distribution on signed permutation matrices `S`, put

```text
X=S L,
mu=E X,
Sigma=E XX^*,
M=E S.                                                   (1.2)
```

The averaged `P_L` frame operator is exactly

```text
G_bar=[1                 mu^*]
      [mu      t^2 I_r+Sigma],                           (1.3)
```

and its source Schur complement is

```text
t^2 I_r+Sigma-mu mu^*
 =t^2 I_r+Cov(X).                                        (1.4)
```

All probabilistic constructions reduce to these two moments.  If the second
moment is uniformly radial in the sense

```text
Sigma <= C ||L||^2/r I                                  (1.5)
```

for all relevant `L`, then Jensen/Cauchy--Schwarz gives

```text
M L L^* M^* =mu mu^* <=Sigma,
||M|| <=sqrt(C/r).                                       (1.6)
```

Whenever all linear logarithms are recovered through `mu=M L`,

```text
||M^(-1)|| >= sqrt(r/C).                                 (1.7)
```

No `Omega(r)` bound follows from arbitrary first and second moments.

The failure is not merely logical.  For every Hadamard order `r=2^q`, there
is an explicit family of exactly `r` signed permutation matrices `S_k` with

```text
sum_k S_k=H,
H^*H=rI,
M=H/r,
M^*M=I/r.                                                (1.8)
```

For the branch vector `L=sqrt(r)e_1`,

```text
(1/r)sum_k (S_k L)(S_k L)^*=I,
||M^(-1)||=sqrt(r).                                      (1.9)
```

With fixed `t=6`, the frame (1.3) has condition less than `40` for every
such `r`.  Thus bounded condition and recovery exactly `sqrt(r)` coexist.
The family size and averaging denominator are both `r`.  This refutes the
unqualified `Omega(r)` recovery claim and proves that (1.1) is the correct
general boundary.

There is a stronger same-owner obstruction.  For generic distinct ordered
nodes, the stabilizer of `(c_1,...,c_r)` inside the signed permutation group
is the identity.  Therefore a probability distribution on actual
automorphisms of the fixed branch-labelled owner is a point mass; its Gram is
the original ill-conditioned Gram.  Every nontrivial random construction
uses relabelled/inverted owners or an enlarged orbit stack.

Uniform random signed permutations have perfect radial second moment but zero
linear mean:

```text
E(S L)(S L)^*=||L||^2/r I,
E S=0.                                                   (1.10)
```

They are tight in expectation and completely linear-label blind.  Keeping a
nonzero mean permits recovery only with (1.7), a support/denominator charge,
or a distribution depending on the selected transcendental branch.

For empirical covariance, matrix Chernoff gives the sufficient scale

```text
N >= 3 r epsilon^(-2) log(2r/delta)                     (1.11)
```

to obtain relative covariance error at most `epsilon` with probability at
least `1-delta` in the isotropic bounded-orbit model.  Resolving a mean of
size `1/sqrt(r)` in operator norm has the same
`O(r log(r/delta)/epsilon^2)` scale.  Exact covariance needs at least `r`
samples by rank.  The exact Walsh/cyclic derandomization uses `O(r^2)`
channels for every `L`; the Hadamard family uses the optimal `r` channels for
the special orbit (1.9), but is not a universal radializer.

Randomization changes neither local arithmetic nor return:

```text
F_S V_S=pI,
(Lambda^(r+1)F_S)(Lambda^(r+1)V_S)=p^(r+1)I             (1.12)
```

in every channel.  An empirical mean introduces denominator `N`; rational
nonuniform weights introduce their common denominator; irrational
branch-optimized weights have no integral finite-place meaning.

```text
ARBITRARY_DISTRIBUTION_SUFFICIENT_STATISTICS: (mu,Sigma)
AVERAGED_SCHUR_COMPLEMENT: t^2I+Cov(SL)
UNIFORM_SIGNED_PERMUTATION_SECOND_MOMENT: (R^2/r)I
UNIFORM_SIGNED_PERMUTATION_LINEAR_MEAN: ZERO
GENERAL_LINEAR_RECOVERY_LOWER_BOUND: Omega(sqrt(r))
GENERAL_OMEGA_r_LINEAR_RECOVERY_CLAIM: FALSE
FULL_RANK_COVARIANCE_SUPPORT_LOWER_BOUND: r
HADAMARD_SHARP_RECOVERY: sqrt(r)
HADAMARD_SHARP_FAMILY_SIZE: r
HADAMARD_AVERAGING_DENOMINATOR: r
STRICT_GENERIC_SAME_OWNER_RANDOM_FAMILY: TRIVIAL
APPROXIMATE_SAMPLE_SIZE: O(r log(r/delta)/epsilon^2)
EXACT_UNIVERSAL_WALSH_DERANDOMIZATION: O(r^2)
F_V_RETURN_CHANGED_BY_RANDOMIZATION: FALSE
RANDOM_NEAR_TIGHT_ANALYTIC_CANDIDATE: EXISTS_AFTER_OWNER_ENLARGEMENT
RANDOM_NEAR_TIGHT_ARITHMETIC_TERMINAL: NOT_CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Exact moment reduction

For

```text
P_L=[1 L]
    [0 tI],
A_L=P_L^*P_L,                                            (2.1)
```

and `R_S=diag(1,S)`, direct multiplication gives

```text
R_S^* A_L R_S
 =[1                    (SL)^*]
  [SL       t^2I+(SL)(SL)^*].                            (2.2)
```

Taking expectation proves (1.3).  Formula (1.4) follows by taking the Schur
complement of the fixed source entry `1`.

This separates three notions:

```text
mean mu:
  the only linear-log information visible in the averaged Gram;

second moment Sigma:
  quadratic labels and conditioning;

covariance Sigma-mu mu^*:
  the genuinely redundant spread after the recoverable mean is removed.
```

An average can have an isotropic `Sigma` while its covariance becomes nearly
singular because the mean saturates one direction.  Therefore second-moment
isotropy alone is not identical to a well-conditioned full block (1.3);
the Schur complement (1.4) is the exact test.

## 3. Representation-theoretic uniform average

Let `W_r=(Z/2Z)^r semidirect S_r` be the signed permutation group in its
natural real representation.  The sign subgroup removes every off-diagonal
matrix coefficient, and the permutation subgroup equalizes the diagonal.
Thus its conjugation average on symmetric matrices is

```text
T(X)=(1/|W_r|)sum_(S in W_r) S X S^*
    =(tr X/r)I.                                          (3.1)
```

The natural representation has no invariant vector because `-I` belongs to
`W_r`.  Hence

```text
(1/|W_r|)sum_S S=0.                                     (3.2)
```

Equations (3.1)--(3.2) prove (1.10).  The uniform group average is an exact
quadratic radializer and an exact linear-label annihilator.

The full group is unnecessary.  Walsh characters implement the sign
orthogonality and cyclic permutations implement diagonal transitivity in
`O(r^2)` channels.  That exact design still has zero first moment.  Any
nonzero first moment breaks the full `W_r` symmetry.

## 4. General information lower bound

For every random vector, covariance is positive semidefinite:

```text
Sigma-mu mu^* >=0.                                      (4.1)
```

Under (1.5),

```text
||M L||^2=||mu||^2 <= C||L||^2/r.                       (4.2)
```

If the same estimate holds for every `L`, then

```text
||M|| <=sqrt(C/r).                                       (4.3)
```

For invertible `M`, `sigma_min(M)<=||M||`, giving (1.7).

This is an information bound: a radial second moment has energy
`||L||^2/r` per output direction, so a coherent linear mean cannot carry
more than its square root in every direction.

The square root is unavoidable.  Positivity controls `mu mu^*`, which is
quadratic in the mean.  Replacing (1.7) by `Omega(r)` requires extra
assumptions, for example a specific mixture model whose coherent weight is
itself `O(1/r)`, or an integrality/denominator statement.  It is not a theorem
for arbitrary probability distributions.

## 5. Exact Hadamard sharpness construction

Let `H` be a Sylvester Hadamard matrix of order `r=2^q`.  The support of `H`
is the complete bipartite graph.  Decompose its edges into the `r` cyclic
perfect matchings

```text
i=j+k mod r,               0<=k<r,                      (5.1)
```

and give each matched edge the sign `H_(i,j)`.  The resulting matrices `S_k`
are signed permutations and satisfy

```text
sum_k S_k=H.                                             (5.2)
```

This proves (1.8).  For `L=sqrt(r)e_1`, the vectors `S_kL` visit the `r`
coordinate axes once, with norm `sqrt(r)`.  Hence their average outer product
is `I`, proving (1.9).

The averaged frame has

```text
G_bar=[1  mu^*]
      [mu 37I],                ||mu||=1                 (5.3)
```

when `t=6`.  Its nontrivial eigenvalues are those of

```text
[1  1]
[1 37],                                                   (5.4)
```

and all other eigenvalues equal `37`.  The condition is less than `40`,
independent of `r`.

Since `M=H/r`,

```text
M^(-1)=H^*,                 ||M^(-1)||=sqrt(r).           (5.5)
```

If means are normalized first, averaging uses `1/r` and recovery (5.5) has
integral coefficients.  If the integral sum is retained, the reconstruction
is `(1/r)H^*` and the denominator reappears.  The location of the factor can
move; its support and operator cost cannot disappear.

This family is sharp for (1.1), but only for the selected orbit geometry.
It does not make `E(SLL^*S^*)` radial for every `L`.

## 6. Same-owner boundary

A signed permutation acts on an ordered Kummer tuple by

```text
(c_i) |-> (c_(pi(i))^epsilon_i).                         (6.1)
```

For generic distinct nodes with no reciprocal coincidences, the stabilizer
is the identity.  The checker verifies this explicitly for `(2,3,5,7)`.

Therefore:

```text
strict same labelled owner:
  only the identity distribution is allowed; no frame improvement;

orbit-stack owner:
  random/finite families are allowed, but target rank and channel metadata
  grow with support;

transport each orbit point back before measuring:
  coordinate changes cancel and the original Gram returns.
```

This owner obstruction precedes probability or concentration.  A random
analytic frame on the orbit stack is not automatically a same-object
arithmetic frame.

## 7. Finite-sample concentration

Assume the ideal distribution satisfies

```text
E XX^*=R^2/r I,              ||X||=R.                   (7.1)
```

For independent samples `X_1,...,X_N`, matrix Chernoff gives, for
`0<epsilon<1`,

```text
Pr[||(1/N)sum X_kX_k^*-(R^2/r)I||
      >epsilon R^2/r]
 <=2r exp(-N epsilon^2/(3r)).                            (7.2)
```

Thus (1.11) suffices.  Rank gives the deterministic necessity `N>=r` for a
positive-definite empirical covariance.

For the empirical mean operator

```text
M_N=(1/N)sum S_k,                                        (7.3)
```

matrix Bernstein gives operator error of order
`sqrt(log(r/delta)/N)`.  A recoverable mean at the optimal scale
`beta=1/sqrt(r)` can be distinguished only when

```text
N=Omega(r log(r/delta))                                  (7.4)
```

at operator-norm confidence.  Random subsampling therefore reduces the
universal exact `O(r^2)` Walsh design to approximate `O(r log r)`, not below
the rank scale.

The accidental nonzero mean of an unbiased sample is noise of size
approximately `N^(-1/2)`.  It is not a stable linear-label channel unless it
is calibrated and exceeds the concentration error; treating it as signal
would reverse the guarantee.

## 8. Exact derandomization boundary

For one fixed branch vector `L`, every empirical second moment is a sum of
`N` rank-one matrices.  Exact positive definiteness requires `N>=r`.
The Hadamard construction reaches this bound for (1.9).

For all `L` simultaneously, exact radialization is the operator identity

```text
(1/M)sum_u S_u X S_u^*=(tr X/r)I
```

on symmetric `X`.  The Walsh-sign/cyclic-permutation construction supplies
such a deterministic design with `M=O(r^2)` and zero mean.  Exact universal
radialization with invertible nonzero mean is incompatible with the full
signed symmetry and is not constructed here.

The hierarchy is therefore:

```text
fixed special L, exact:              r channels, Hadamard sharp;
arbitrary fixed L, approximate:       O(r log(r/delta)/epsilon^2) samples;
all L, exact radialization:           O(r^2) Walsh design;
strict generic same labelled owner:   no nontrivial family.
```

## 9. Nonuniform probabilities and height

Let the distribution have finite support `S_1,...,S_m` and rational weights

```text
p_u=a_u/D,                sum a_u=D.                    (9.1)
```

The normalized frame operator and mean have denominator dividing `D`.
Using `D` integral replicated channels moves `1/D` to synthesis.  Very small
weights create inverse recovery factors at least `1/p_min` in the
corresponding channel.

If the weights are optimized as real functions of the selected logarithms,
they are generally transcendental.  Such a probability measure is a valid
archimedean analytic choice, but has no declared integral local model or
Weil height.  Its specification precision and branch dependence must be
charged.

For equal-weight sampling, `D=N`.  The minimum arithmetic ledger contains

```text
log N                 family-index height;
primes dividing N     synthesis denominators;
N(r+1)                stacked target rank if channels are retained;
sqrt(r) or worse      linear recovery norm;
epsilon,delta         probabilistic accuracy/failure fields.
```

Randomness is not a source of p-adic divisibility.  It adds a confidence
parameter and denominator ledger.

## 10. F/V return

Weight-preserving signed permutations commute with the graded operators

```text
F_0=diag(1,pI_r),             V_0=diag(p,I_r).           (10.1)
```

On an extension lattice they conjugate/relabel the extension row.  For every
channel,

```text
F_S V_S=pI.                                               (10.2)
```

Hence the old middle-exterior return `p^(r+1)` remains.  Taking expectation
does not define a new integral Frobenius; it only averages real Gram
operators.  If one stacks channels, both forward and return ranks are
multiplied by support size.  If one averages them, the synthesis denominator
is added.

No random or nonuniform distribution changes the net F/V ledger.

## 11. Best surviving candidate and missing fields

The Hadamard family is a genuine improved analytic candidate for branch
vectors whose signed-permutation orbit has the geometry of (1.9):

```text
support:                  r signed-permutation channels;
frame condition:          O(1);
linear recovery:          sqrt(r);
average denominator:      r;
channel transformations:  integral and weight-preserving;
F/V return:               unchanged.
```

It still lacks:

```text
same_owner_descent:
  a return from the orbit stack to the fixed ordered Kummer owner;

general_branch_design:
  a construction for the actual nonsparse CommonRoy logarithm vector;

certificate_compatibility:
  proof that the actual returned certificate rows enter the mean channel;

integral_synthesis:
  control of denominator r (or D/N) at every finite place;

height_budget:
  family rank, recovery sqrt(r), branch-dependent probabilities, and
  concentration accuracy;

typed_return:
  the full p^(r+1), Vandermonde, and frame-synthesis return;

deterministic_nonvanishing:
  replacement of high-probability conditioning by a theorem on the actual
  selected arithmetic data.
```

Until these fields close, random analysis supplies a useful preconditioner
and a sharp obstruction theorem, not a Schanuel terminal.

## 12. Reproduction

Run

```text
python computations/check_t4_random_signed_permutation_frame.py
```

The low-memory checker verifies without Monte Carlo:

```text
the exact moment/Schur formulas;
Sylvester Hadamard identities;
decomposition into r signed cyclic matchings;
M^*M=I/r and recovery sqrt(r);
exact covariance I for L=sqrt(r)e_1;
uniform frame condition below 40;
support-rank and denominator boundaries;
trivial generic labelled stabilizer;
channelwise F/V return.
```
