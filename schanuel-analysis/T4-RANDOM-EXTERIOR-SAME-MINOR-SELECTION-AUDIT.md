# T4 random exterior same-minor selection audit

Date: 2026-11-27

## 0. Verdict

Random analysis gives a rigorous **conditional gluing lemma**, but none of
volume sampling, a determinantal point process, restricted invertibility, or
the ordinary Lorentzian basis polynomial currently supplies its two inputs.

For every invertible labelled row minor `I`, let

```text
C_I=im L_I,                  c_I=dim C_I,
Y_I^bd=Q^r/C_I,              d_I=r-c_I,
Z_I:Q^r -> Q^d_I,            ker Z_I=C_I,
Theta_I=Z_I Beta_I=Z_I R_I.
```

If `S` is the matrix of a fixed full-rank Roy-short source frame, define the
canonical squared boundary exterior size

```text
Q_I(S)=det((Z_I Z_I^T)^(-1))
       det((Z_I Beta_I S)(Z_I Beta_I S)^T).          (0.1)
```

It is independent of the chosen basis `Z_I` of the annihilator.  It is the
squared Hilbert--Schmidt norm of the top exterior map from the fixed source
frame to the fixed Euclidean quotient metric.  Thus it does not use a
post-selected weighted Gram and does not invoke the homogeneous metric
no-go.

Write the exact finite score as

```text
E_I=sum_p e_(I,p) log p,
```

where `e_(I,p)` is the tropical Pluecker length already proved in the
boundary adelic quotient-bundle audit.  For any probability measure `nu` on
the actual invertible labelled minors, if

```text
nu(E_I>=G)>=1-delta,          0<=delta<1,
sum_I nu(I) Q_I(S)<=M,                                (0.2)
```

then the **same** minor `I` satisfies

```text
E_I>=G,              Q_I(S)<=M/(1-delta).             (0.3)
```

This is an exact conditional averaging theorem.  The current packet has no
provider for either asymptotic estimate in (0.2).

There is also a sharp unconditional obstruction.  Keeping `L`, all labels,
`C_I`, `Z_I`, and every `e_(I,p)` fixed while replacing the actual boundary
map `R` by `lambda R` multiplies (0.1) by `lambda^(2d_I)`.  Therefore no
selection theorem based only on finite tropical data, ranks, negative
dependence, or matroid support can imply boundary exterior smallness.

An exact `3 x 2` rational example goes further: ordinary volume sampling is
uniform and its basis polynomial is Lorentzian, but every finite-good minor
has boundary exterior size tending to infinity like `H^2`, while the unique
uniformly small minor has zero finite score.  The example also proves that
the three `Z_I` are not restrictions of one fixed global covector.

```text
ADAPTIVE_QUOTIENT_EXTERIOR_FUNCTIONAL:          BASIS_INVARIANT
CONDITIONAL_SAME_MINOR_SELECTION:               PROVED
UNCONDITIONAL_VOLUME_DPP_BALANCE:               FALSE_IN_GENERAL
RESTRICTED_INVERTIBILITY_SUPPLIES_SMALLNESS:    FALSE
SINGLE_FIXED_Z_CONFIGURATION:                   FALSE_IN_GENERAL
LORENTZIAN_BASIS_POLYNOMIAL_CLOSES_JOINT_TAIL:  FALSE
HOMOGENEOUS_WEIGHTED_GRAM_USED:                 FALSE
ADAPTIVE_BOUNDARY_JOINT_MOMENT_PROVIDER:        OPEN
SCHANUEL_PROVED:                                FALSE
```

## 1. The canonical exterior random variable

Let

```text
G_I=(Z_I Z_I^T)^(-1),       A_I=Z_I Beta_I S.
```

The quotient metric is the one induced from the standard Euclidean metric
on the selected target coordinates.  Cauchy--Binet gives

```text
Q_I(S)=det(G_I) det(A_I A_I^T)
      =det(G_I) sum_(|J|=d_I) det((A_I)_J)^2.         (1.1)
```

Since `Theta_I` has rank `d_I` and `S` is invertible, (1.1) is positive.
Every summand is the squared norm of the boundary exterior on one labelled
`d_I`-tuple of Roy-short source vectors.  Consequently an upper bound for
`Q_I` controls every such tuple, while positivity supplies at least one
nonzero tuple.  The lexicographically first nonzero tuple can be used as the
deterministic product-formula witness.

If `Z'_I=U Z_I` with `U in GL_d(Q)`, then

```text
det((Z'_I Z'_I^T)^(-1))=det(U)^(-2) det(G_I),
det(A'_I A'_I^T)=det(U)^2 det(A_I A_I^T).
```

Hence (0.1) is intrinsic.  Notice that this invariance is a cancellation
under a change of quotient coordinates; it is not a gain.  The metric was
fixed before `Q_I` was evaluated.

## 2. Conditional same-minor selection theorem

Let `Omega` be any finite family of invertible labelled minors and let
`nu(I)>=0`, `sum nu(I)=1`.  Put

```text
Omega_good={I:E_I>=G}.
```

Under (0.2),

```text
min_(I in Omega_good) Q_I
 <= [sum_(I in Omega_good) nu(I)Q_I]/nu(Omega_good)
 <= M/(1-delta).
```

This proves (0.3) without independence and without requiring `Z_I` to be
constant.  The theorem therefore handles the logical "same labelled minor"
problem exactly: both inequalities are evaluated after the same `I` and its
own quotient have been chosen.

If all input matrices and probabilities are rational, probability need not
remain in the final proof.  Compare the finite score through the integer
product

```text
D_I=product_p p^e_(I,p)
```

and compare `Q_I` by clearing rational denominators.  The lexicographically
first minor satisfying (0.3), together with the first nonzero exterior
coordinate from (1.1), is an exact deterministic certificate.

For the product formula the sufficient strict budget is

```text
(1/2)log(M/(1-delta)) + all once-paid losses < G.    (2.1)
```

The theorem is useful only after both the finite tail and the boundary
moment in (0.2) have been proved on the actual Roy-short family.

## 3. Scaling separation theorem

Fix `I`, `L_I`, its quotient map `Z_I`, the local labels and the source frame
`S`.  Replace

```text
Beta_I=L_I+R_I
```

by

```text
Beta_I(lambda)=L_I+lambda R_I.
```

For all but finitely many rational `lambda`, the latter remains invertible.
Since `Z_I L_I=0`,

```text
Z_I Beta_I(lambda)S=lambda Z_I R_I S,
Q_I(lambda;S)=lambda^(2d_I) Q_I(1;S).                (3.1)
```

On the other hand, the local formula

```text
e_(I,p)=min_J v_p(Delta_J(Z_I))
       -min_J(v_p(Delta_J(Z_I))-a_(p,J))             (3.2)
```

does not contain `R_I` at all.  Thus every local score stays fixed in (3.1).
This proves:

> Any theorem whose hypotheses contain only the labels, the clean quotient,
> its matroid/valuated-matroid data, ranks, and the local lengths cannot give
> a uniform upper bound for the actual boundary exterior.

This does not rule out an exponential/Hermite--Pade theorem about the actual
`R_I`.  It proves that such analytic information is indispensable.

## 4. Exact volume-sampling and Lorentzian counterexample

Take

```text
Beta = [1 0]
       [0 1]
       [1 1],

L    = [1 0]
       [2 0]
       [4 0],                 R=Beta-L.               (4.1)
```

Every two-row minor of `Beta` has determinant `+-1`.  Ordinary size-two
volume sampling is therefore uniform, and its basis polynomial is

```text
f(x)=det(Beta^T diag(x_1,x_2,x_3) Beta)
    =x_1 x_2+x_1 x_3+x_2 x_3.                        (4.2)
```

The Hessian of (4.2) has eigenvalues `2,-1,-1`; in particular (4.2) is a
Lorentzian (indeed real-stable) basis polynomial.

Give row 1 local exponent `K` at `p=5` and rows 2,3 exponent zero.  Use the
fixed full-rank source frame

```text
S_H=[H  1]
    [H -1].                                          (4.3)
```

The three clean quotient covectors and exact outputs are

| `I` | `Z_I` | `e_(I,5)` | `Q_I(S_H)` |
|---|---|---:|---:|
| `12` | `(-2,1)` | `K` | `(H^2+9)/5` |
| `13` | `(-4,1)` | `K` | `4(H^2+4)/17` |
| `23` | `(-4,2)` | `0` | `4/5` |

For any proposed constant `M`, taking `H` sufficiently large makes both
finite-good minors violate `Q_I<=M`; the only bounded minor has no local
gain.  Negative association, uniform volume sampling, or Lorentzian
log-concavity cannot change this deterministic fact.

The parameter `H` changes the actual source sections in (4.3).  It does not
change the quotient metric.  Therefore this counterexample is outside the
homogeneous weighted-Gram cancellation: it demonstrates missing analytic
control rather than manufacturing a metric gain.

The example is an abstract packet satisfying the same clean/boundary rank,
finite-lattice and fixed-quotient axioms.  It refutes a black-box selection
theorem from those axioms.  It does not assert that the concrete exponential
packet has this exact worst-case behavior.

## 5. Why `Z_I` is genuinely adaptive

For the clean profile `u=(1,2,4)` in (4.1), the annihilators are

```text
Z_12=(-2,1),       Z_13=(-4,1),       Z_23=(-4,2).   (5.1)
```

Suppose one global covector `z=(z_1,z_2,z_3)` restricted to each pair were
parallel to (5.1).  It would satisfy

```text
z_1+2z_2=0,
z_1+4z_3=0,
2z_2+4z_3=0.                                       (5.2)
```

The coefficient matrix in (5.2) has nonzero determinant, so `z=0`.  There
is no nonzero fixed covector configuration whose coordinate restrictions
are the three `Z_I`.

There is of course a global quotient `Q^3/im L`, but its dimension is two,
whereas every selected quotient `Q^I/im L_I` has dimension one.  Passing to
selected coordinates and then quotienting does not identify these three
one-dimensional fibres with restrictions of one fixed row vector.

This matters because standard DPP and volume-sampling identities start with
one fixed vector configuration.  For example,

```text
f_B(x)=det(B^T diag(x)B)=sum_I det(B_I)^2 x^I       (5.3)
```

is a single determinant polynomial.  In contrast, `Q_I` and (3.2) use a
new projected clean space and a new valuated quotient matroid after every
`I`.  Applying a theorem for (5.3) as if all `Z_I` were one fixed matrix is
therefore a type error.

## 6. Tool-by-tool audit

### 6.1 Random analysis and determinant point processes

They are valid for proving the two estimates in (0.2), if those estimates
can actually be established for the adaptive random variable (0.1).  Once
that is done, Section 2 removes probability and selects one exact minor.

Ordinary volume sampling uses weights `det(Beta_I)^2`.  Its expectation and
inverse-Gram identities concern `Beta_I` in a fixed source/target geometry.
They do not imply an upper bound for `Q_I`, whose projector is built from
`L_I` after selection.  Weighting a distribution by `1/Q_I` merely assumes
knowledge of the desired analytic quantity; without a partition-function
bound and a finite-score tail it is tautological.

### 6.2 Restricted invertibility

Restricted invertibility selects a submatrix with a **lower** singular-value
bound.  If a `d`-dimensional boundary restriction has

```text
sigma_min >= sigma,
```

then its squared exterior norm is at least `sigma^(2d)`.  This is the
opposite direction from the required Archimedean upper bound.  Restricted
invertibility may certify nonvanishing or coercivity after analytic
smallness has been proved, but it cannot supply that smallness.

### 6.3 Lorentzian and valuated-matroid polynomials

Lorentzian theory gives powerful log-concavity and negative-dependence
statements for a fixed basis polynomial.  Tropicalized Lorentzian
polynomials also encode M-convex functions.  The present finite score is,
for each already selected `I`, the difference of two minima in the valuated
matroid of `Z_I`.  It is not the additive label statistic generated by
substituting weights in (5.3), and the underlying `Z_I` changes with `I`.

The closest plausible refinement is a flagged incidence polynomial coupling
the selected basis `I` to a basis `J` of its projected clean quotient.  No
current project theorem proves that this adaptive polynomial is Lorentzian
or real stable, and even such a finite-tail theorem would not overcome the
scaling separation (3.1); it would still need an independent analytic
moment estimate for `Q_I`.

## 7. Exact remaining interface

The useful stochastic target is now the following record.

```text
AdaptiveBoundaryJointMomentProvider(N):
  actual_frame:
    one full-rank Roy-short rational frame S_N on Lambda_T,N;

  sample_space:
    Omega_N={I: det Beta_I != 0}, with all row labels retained;
    a rational probability nu_N on Omega_N;

  adaptive_objects:
    C_I, Z_I, d_I and the fixed quotient metric for every I;
    E_I=sum_p e_(I,p)log p from the exact local lattices;
    Q_I(S_N) from (0.1), with no post-selected reweighting;

  finite_tail:
    nu_N(E_I>=G_N)>=1-delta_N,       delta_N<1;

  analytic_boundary_moment:
    sum_I nu_N(I)Q_I(S_N)<=M_N;

  strict_budget:
    (1/2)log(M_N/(1-delta_N))+all once-paid losses < G_N;

  deterministic_extraction:
    an exact labelled I and a nonzero d_I-source exterior coordinate;
    rational/integer certificates for the tail, moment and witness;
    probability and sampling randomness absent from the final proof.
```

The first genuinely new mathematical arrow is the
`analytic_boundary_moment`.  A finite-tail theorem from a new
flagged/valuated Lorentzian construction would be useful, but by itself it
cannot close the Schanuel product formula.

## 8. Sources

- J. Borcea, P. Branden and T. Liggett, *Negative dependence and the
  geometry of polynomials*: https://arxiv.org/abs/0707.2340
- P. Branden and J. Huh, *Lorentzian Polynomials*, Annals of Mathematics
  192 (2020), 821--891:
  https://annals.math.princeton.edu/2020/192-3/p04
- M. Derezinski, M. Warmuth and D. Hsu, *Leveraged volume sampling for
  linear regression*: https://arxiv.org/abs/1802.06749
- D. Spielman and N. Srivastava, *An Elementary Proof of the Restricted
  Invertibility Theorem*: https://arxiv.org/abs/0911.1114
- J. Wang, *Lorentzian polynomials and the incidence geometry of tropical
  linear spaces*: https://arxiv.org/abs/2412.12059

## 9. Reproduction

Run:

```powershell
python computations/check_t4_random_exterior_same_minor_selection.py
```

The checker verifies quotient-basis invariance, the exact scaling
separation, the `3 x 2` Lorentzian volume-sampling counterexample, failure of
a global restricted `Z`, the conditional same-minor lemma, and the direction
of the restricted-invertibility exterior bound.
