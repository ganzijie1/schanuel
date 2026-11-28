# Target-coset Gaussian and character-filtered smoothing audit, 2023--2026

Date: 2026-11-28

## 0. Verdict

The 2023--2026 literature contains one exact interface that is useful for the
endpoint problem, but no theorem found in this audit supplies its missing
input.

For a fixed lattice `L`, fixed target `x`, Gaussian parameter `u`, and

```text
r=dist(x,L),
Theta_x(u)=rho_u(L+x)/rho_u(L),
tau=u sqrt(n/(2 pi)),
```

the shifted-mass distinguishing inequality gives, when `r>=tau`,

```text
exp(-pi r^2/u^2)
 <= Theta_x(u)
 <= (r/tau)^n exp(n/2-pi r^2/u^2).                 (0.1)
```

The right side is decreasing for `r>tau`.  Therefore a sufficiently strong
lower bound on the **particular** endpoint shifted theta ratio can be inverted
into an upper bound on its CVP distance.  This is the correct deterministic
target-coset interface.

None of the audited recent results derives such a lower bound from the
distribution of short-dual endpoint characters.  The available alternatives
control a random lattice, total variation averaged over the torus, the maximum
probability of a finite quotient coset, or an upper tail conditional on a
strong primal-minimum hypothesis.  In each case the missing step is exactly
the distinguished-character lower bound, or the hypotheses already exclude
the literal endpoint lattice.

```text
FIXED_TARGET_THETA_RATIO_TO_CVP_INTERFACE:          PROVED
SHORT_DUAL_PHASE_DISTRIBUTION_TO_THETA_LOWER_BOUND: NOT_FOUND_2023_TO_2026
RANDOM_LATTICE_SMOOTH_COVERING_APPLIES_TO_A_S:      FALSE
FINITE_QUOTIENT_MIN_ENTROPY_GIVES_ENDPOINT_MASS:    FALSE
ENDPOINT_PHASE_ANCHORED_CVP:                        OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Qu--Tian--Xu: a usable fixed-target inversion interface

Hongyuan Qu, Chengliang Tian and Guangwu Xu, *A Note on Banaszczyk's
Inequality*, arXiv:2605.10461 (2026),
<https://arxiv.org/abs/2605.10461>.

### Exact statement

Their Corollary 1, called the distinguishing inequality and attributed there
to an earlier Corollary 1, proves (0.1).  The proof uses the ratio
`rho_u(L+x)/rho_u(L)`.  The displayed statement in the current source has
`rho_u(x)` in the denominator, inconsistent with both the proof and the next
display; the proved and subsequently used formula is the ratio in (0.1).

This theorem is directly target-sensitive: Poisson summation retains

```text
sum_(w in L*) exp(2 pi i <x,w>) rho_(1/u)(w).        (1.1)
```

If a separate argument proves `Theta_x(u)>=a`, monotonicity of the right side
of (0.1) gives `r<=F_(n,u)^(-1)(a)`.  Thus it is an exact final conversion
lemma for the endpoint character.

### Improved result and its extra hypothesis

Lemma 3 and Corollaries 2--3 give a stronger shifted-tail/ratio bound when

```text
lambda_1(L) >= k c u sqrt(n/(2 pi)),
r             >= c u sqrt(n/(2 pi)),
k>1.                                                (1.2)
```

Writing `epsilon=(k sqrt(e) exp(-k^2/2))^n`, Corollary 2 bounds

```text
Theta_x(u) <= exp((1-c^2)n/2)/(1-epsilon).          (1.3)
```

Corollary 3 replaces the denominator by a factor `2` for `n>=500` and
`k>=1.04`.

### Why it is not enough

Equation (0.1) converts a lower bound for the endpoint theta ratio; it does
not prove that lower bound.  Taking absolute values in (1.1) returns to the
phase-blind dual mass obstruction.  The improved bound (1.3) additionally
requires the primal minimum to exceed the tested target radius by the factor
`k`; this is not available at the desired endpoint radius on the literal jet
kernel.  The paper therefore supplies a clean last-mile lemma, not the missing
character-filtered theorem.

## 2. Debris-Alazard--Ducas--Resch--Tillich: torus smoothing is `L1`, not pointwise

Thomas Debris-Alazard, Leo Ducas, Nicolas Resch and Jean-Pierre Tillich,
*Smoothing Codes and Lattices: Systematic Study and New Bounds*, IEEE
Transactions on Information Theory 69 (2023), 6006--6027,
<https://doi.org/10.1109/TIT.2023.3276921>;
preprint <https://arxiv.org/abs/2205.10552>.

### Exact theorem

Theorem 4.19 applies to an arbitrary fixed `n`-dimensional lattice `L`.  If
`U` is uniform on `R^n/L`, `D_u^L` is a continuous Gaussian reduced modulo
`L`, and

```text
u_0 = n C_KL^(1+o(1/n))/(2 pi e lambda_1(L*)),
u>u_0,  eta=1-u_0/u,
```

then

```text
Delta(U,D_u^L)
 <= exp(-eta^2 n/8)+O(1)(u_0/u)^(n/4).              (2.1)
```

Here `Delta` is total variation/statistical distance.  Theorem 4.18 gives a
related direct Gaussian bound; Theorem 4.19 obtains the better constant by
decomposing a Gaussian into uniform balls.

### Why it is not enough

Total variation controls an integral over the torus.  It does not give a
pointwise lower bound for the periodic Gaussian at the single endpoint
target.  A small exceptional set may still contain that deterministic target.
Moreover `u_0` depends inversely on `lambda_1(L*)`; the literal jet lattice has
the exponentially short dual directions already identified by the minor-ratio
no-go.  The theorem is useful only after a new endpoint-specific
de-exceptionalization or character estimate, which is the missing result.

## 3. Ordentlich--Regev--Weiss and Lund: all translates, but only for random lattices

Or Ordentlich, Oded Regev and Barak Weiss, *Bounds on the density of smooth
lattice coverings*, Journal d'Analyse Mathematique 156 (2025), 301--319;
preprint arXiv:2311.04644 (2023),
<https://arxiv.org/abs/2311.04644>.

Their Theorem 1.2 is pointwise in every translate after the lattice is chosen.
For `n>25`, a convex body `K`, and `epsilon,delta in (0,1)`, if

```text
vol(K) >= 2^66 (epsilon delta)^(-6.5) n^3,           (3.1)
```

then a Haar--Siegel random unimodular lattice `L` satisfies

```text
Pr(eta(K,L)>=epsilon)<delta,                         (3.2)
```

where `eta(K,L)` is the supremum over all translates of the relative
lattice-point-count discrepancy.  In particular `eta<1` gives a lattice point
in every translate of `K`.

Ben Lund, *Two-sided linear hashing and quadratic density bounds for smooth
lattice coverings*, arXiv:2609.20351 (2026),
<https://arxiv.org/abs/2609.20351>, Theorem 1.7, improves the sufficient volume
to

```text
vol(K) >= C epsilon^(-4) delta^(-1) n^2             (3.3)
```

for `n>=n_0(epsilon,delta)`, with the same Haar--Siegel probability conclusion
and uniformity over every translate.

### Why they are not enough

These theorems really do imply a fixed-target CVP bound, and even a
simultaneous all-target bound, for a lattice drawn from the stated random
ensemble.  They do not apply to the deterministic confluent kernel `ker_Z A_s`
or preserve its endpoint character, integrality, and same-object structure.
Their probabilistic existence statement cannot be substituted for a
distributional theorem about the specific `A_s` lattice.

## 4. Jin--Liu--Wang--Gu: finite quotient entropy gives the wrong inequality direction

Haoxiang Jin, Feng-Hao Liu, Zhedong Wang and Dawu Gu, *Discrete Gaussians
Modulo Sub-Lattices: New Leftover Hash Lemmas for Discrete Gaussians*, PKC
2025, 301--330; ePrint 2024/1695,
<https://eprint.iacr.org/2024/1695>.

### Exact theorem

Theorem 4.5 takes full-rank lattices `L' subset L`, a shifted matrix Gaussian
`D_(L,Sigma,c)`, and assumes its parameter is above the smoothing parameter of
`L`.  It gives a lower bound on

```text
H_infinity(D_(L,Sigma,c) mod L').                   (4.1)
```

When the parameter is also above the smoothing parameter of `L'`, the leading
bound is the logarithm of `[L:L']`, up to
`log((1+epsilon)/(1-epsilon))`.  Below that second threshold it includes an
additional smoothing-parameter loss.  The theorem is uniform in the center
`c`.

### Why it is not enough

Min-entropy bounds the **largest** quotient-coset probability from above.  It
does not lower-bound the probability of one specified endpoint coset.  The
paper's smoothing lemma can make the whole finite quotient close to uniform
only after assuming smoothing at the relevant sublattice and sufficiently tiny
error.  The endpoint kernel is also lower rank in its ambient integer lattice,
whereas Theorem 4.5 assumes a full-rank finite-index inclusion.  Even after a
span reduction, quotient entropy does not provide a short representative in
the distinguished affine fiber without a shifted-tail and pointwise-mass
argument.

## 5. Exact research target left by the literature

The recent results isolate a precise missing theorem.  For the actual endpoint
shift `delta_s` and dual lattice `L_s*`, prove at a scale whose primal radius is
`exp(o(s^2))` that

```text
sum_(xi in L_s*) exp(-pi u^2||xi||^2)
                   exp(2 pi i<xi,delta_s>)
 >= exp(-o(s^2))
   sum_(xi in L_s*) exp(-pi u^2||xi||^2),           (5.1)
```

or prove an equivalent lower bound for the shifted ratio
`rho_u(L_s+delta_s)/rho_u(L_s)`.  Equation (0.1), with a compatible choice of
`u`, then converts (5.1) into the desired endpoint CVP bound.

What is new here is not another worst-case covering theorem.  It must be a
**deterministic, distinguished-character non-cancellation theorem** for the
confluent endpoint pair.  No audited 2023--2026 theorem proves (5.1), so the
authoritative endpoint-phase gate remains unchanged.

