# Endpoint phase layers and the exact finite Fourier reduction

Date: 2026-11-28

## 0. Verdict

Let `L=Lambda^*`, let the endpoint character `alpha:L->(1/q)Z/Z` have
exact order `q`, and put `L_0=ker alpha`.  For `r in Z/qZ`, define the
Gaussian mass in phase layer `r` by

```text
W_r(t)=sum_(xi in L, alpha(xi)=r/q) exp(-pi t^2||xi||^2).
```

For every endpoint grade `d`, the phased dual theta sum is exactly

```text
Phi_d(t)=sum_(xi in L) exp(-pi t^2||xi||^2)
                         exp(2pi i d alpha(xi))
         =sum_(r mod q) W_r(t) exp(2pi i d r/q).     (0.1)
```

Thus the multilevel endpoint theta lift is the discrete Fourier transform of
the phase-layer mass vector.  Fourier inversion and Parseval give

```text
W_r(t)=(1/q)sum_(d mod q) Phi_d(t)exp(-2pi i d r/q), (0.2)
sum_d |Phi_d(t)|^2=q sum_r W_r(t)^2.                 (0.3)
```

Poisson summation identifies `Phi_d` with the primal shifted theta mass of
the grade-`d` endpoint coset.  These identities prove that multilevel theta
contains all phase information, but Parseval alone only makes some grade
large.  It does not transfer mass to the required primitive grade `d=1`.

```text
PHASE_LAYER_DFT_IDENTITY:                            PROVED
PHASE_LAYER_FOURIER_INVERSION:                       PROVED
MULTILEVEL_THETA_PARSEVAL:                           PROVED
SOME_GRADE_GAUSSIAN_MASS_FROM_PARSEVAL:              PROVED
GRADE_ONE_MASS_FROM_PARSEVAL_ALONE:                  FALSE
PRIMITIVE_GRADE_TRANSFER_INEQUALITY:                 OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact derivation

The fibers of `alpha` are the cosets of `L_0` in `L`.  Splitting the dual
theta sum by those fibers proves (0.1).  Equations (0.2) and (0.3) are the
standard inversion and Parseval identities on the cyclic quotient
`L/L_0 isomorphic to Z/qZ`.

With the normalization

```text
Theta_(d delta)(u)
 =sum_(lambda in Lambda) exp(-pi u||lambda+d delta||^2),
```

Poisson summation gives

```text
Theta_(d delta)(u)
 =u^(-k/2)/det(Lambda) Phi_d(u^(-1/2)).              (1.1)
```

Therefore `d=1` is exactly the endpoint-one theta coefficient already
isolated in the augmented Jacobi lattice.  The other `d` are the multilevel
theta lifts suggested by endpoint multiplicity.

## 2. What Parseval gives and what it does not

From (0.3),

```text
max_d |Phi_d| >= (sum_r W_r^2)^(1/2)
                >= q^(-1/2)sum_r W_r.               (2.1)
```

This lower-bounds at least one shifted coset.  The maximizing `d` can be
zero or nonprimitive, while the proof consumer requires `d=1` without
division.  The loss is structural, not merely a missing constant.

For example, take any nonnegative symmetric layer vector concentrated at
`r=0`.  Then every `Phi_d` is equally large.  By contrast, a nearly uniform
layer vector has a very large `Phi_0` and very small nonzero Fourier
coefficients.  Both patterns obey the same total-mass and Parseval bounds.
Hence no inequality depending only on `sum W_r` and `sum W_r^2` can force
the grade-one coefficient.

## 3. The precise new inequality

The live target is a primitive-grade transfer statement using the special
confluent endpoint character, for example one of the following forms:

```text
|Phi_1(t)| >= exp(-o(s^2)) max_(gcd(d,q)=1)|Phi_d(t)|,             (3.1)
```

or directly

```text
Theta_delta(u)>Tail_k(u,R_s),       log R_s=o(s^2).                (3.2)
```

A possible source of (3.1) is Galois control of primitive components in a
vector-valued theta/Weil representation.  However, absolute values of
Galois-conjugate Fourier coefficients need not agree automatically, because
the Gaussian weights are transcendental real numbers rather than rational
coefficients.  Such a step must be proved, not inferred from cyclotomic
symmetry.

Another possible source is a multiplicative relation between grades, such as
a positive convolution inequality connecting `d=1` to several grades.  The
ordinary theta product mixes both lattice points and norms, so it does not
give this relation for free.

## 4. Consequence for multilevel theta lifting

Multilevel theta lifting is useful because it exposes the entire finite
Fourier vector rather than a single signed sum.  Its exact role is now:

1. obtain modular/Weil transformation laws for the vector `(Phi_d)`;
2. prove a primitive-component transfer or noncancellation theorem specific
   to the endpoint character;
3. apply the packing-tail criterion to `d=1`.

Merely increasing multiplicity, summing all grades, or applying Parseval
does not complete step 2.  This is the exact boundary between the existing
multilevel theta formalism and the missing integer-height inequality.

## 5. Reproduction

Run

```powershell
python computations/check_t4_h3_endpoint_phase_layer_dft.py
```

The checker verifies the cyclic DFT, inversion, Parseval, and shifted-theta
Poisson identity numerically in a one-dimensional exact phase model.
