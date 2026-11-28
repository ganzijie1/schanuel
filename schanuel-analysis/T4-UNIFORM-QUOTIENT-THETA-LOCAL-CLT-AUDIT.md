# Uniform quotient theta and the jet local-CLT reduction

Date: 2026-11-28

## 0. Verdict

Let `L` be the saturated rank-`d` Euclidean jet-kernel lattice and put

```text
sigma=covol(L)^(1/d),
theta(M)=sum_(x in M) exp(-pi||x||^2).
```

The apparently necessary estimate for every primitive quotient is not a
separate all-quotient problem.  If `Q` is a metric quotient of `L`, then
`Q^dual` is an isometric sublattice of `L^dual`.  Positivity and Poisson
duality give, for every `s>0`,

```text
covol(Q) <= s^rank(Q) theta(s L^dual).                 (0.1)
```

Consequently

```text
log(s/sigma)=o(N),   log theta(s L^dual)=o(N)          (0.2)
```

imply the required primitive exterior inequality simultaneously for every
rank `1<=q<=d`, hence in particular for
`q<=N^(17/10+o(1))`.  There is no union bound over quotients.

There is a stronger collapse.  If

```text
lambda_1(L^dual) >= sigma^(-1) exp(-a_N),              (0.3)
```

then Minkowski's first theorem gives the exterior inequality in every rank
with defect

```text
a_N + (1/2)log d + O(1).                               (0.4)
```

Thus an `o(N)` rank-one bound already supplies every exterior rank because
`log d=o(N)` at the active scale.  Exact rank-one semistability is false, but
exact semistability is unnecessary; the remaining Archimedean theorem is
rank-one near-semistability.

For an integral full-row-rank jet matrix `J`, this rank-one/theta theorem has
an exact probabilistic form.  If `X` is an iid discrete Gaussian of width
`s`, then

```text
theta(s L^dual)
 =covol(L) s^T theta(s Z)^D Pr[JX=0].                 (0.5)
```

Hence (0.2) is precisely an upper local central limit theorem at zero, with
the correct image-lattice cell factor.  The double-displacement identity and
boundary blocks determine the central Gaussian Hessian, but do not yet prove
the required minor-arc estimate.  That is now the single analytic supplier.

```text
QUOTIENT_DUAL_EMBEDS_ISOMETRICALLY_IN_FULL_DUAL:       PROVED
FULL_DUAL_THETA_BOUND_IMPLIES_ALL_QUOTIENT_BOUNDS:      PROVED
RANK_ONE_NEAR_SEMISTABILITY_IMPLIES_ALL_EXTERIORS:      PROVED
STRONGEST_PROVED_RANK_INTERVAL_FROM_RANK_ONE:           1<=q<=d
ADDITIONAL_EXTERIOR_DEFECT_FROM_MINKOWSKI:              (1/2)log(d)+O(1)
DETERMINANT_ALONE_BOUNDS_NORMALIZED_THETA:               FALSE
GAUSSIAN_DETERMINANT_AVERAGE_IMPLIES_ALL_QUOTIENTS:     FALSE
EXTERIOR_FOCK_THETA_NEEDED_FOR_THE_QUANTIFIER:          FALSE
JET_THETA_TO_DISCRETE_GAUSSIAN_LOCAL_CLT:               EXACT
IMAGE_LATTICE_COVOLUME_CORRECTION:                      gcd(maximal minors)
JET_LOCAL_CLT_MINOR_ARC_BOUND:                          OPEN
PRIMITIVE_EXTERIOR_INEQUALITY_P:                        REDUCED_TO_RANK_ONE
SCHANUEL_PROVED:                                        FALSE
```

## 1. The exact quotient-theta lemma

Let `p:L_R -> Q_R` be a surjective map and give `Q_R` the quotient norm.
The transpose

```text
p^*:Q^dual -> L^dual                                  (1.1)
```

is an isometry.  If `Q` is a saturated integral quotient, its image is a
primitive sublattice; neither primitivity nor saturation is needed for the
theta comparison itself.  Termwise positivity gives

```text
theta(s Q^dual) <= theta(s L^dual).                    (1.2)
```

For a rank-`q` Euclidean lattice `Q`, Poisson summation in the convention of
this report is

```text
theta(s Q^dual)
 =covol(Q) s^(-q) theta(Q/s).                         (1.3)
```

The zero term in the final theta series is one, so (1.2)--(1.3) prove
(0.1).  If

```text
s=sigma exp(a_N),       log theta(sL^dual)=b_N,
```

then every rank-`q` quotient obeys

```text
log covol(Q)
 <=(q/d)log covol(L)+q a_N+b_N.                       (1.4)
```

By the exact dual-projection dictionary,

```text
covol(Q)=1/||wedge^q(Pi_FY)||.                        (1.5)
```

Thus (1.4) proves `(P)` with defect at most `a_N+b_N`, uniformly even at
`q=1`.  In particular, a bound on the one full-dual theta series removes the
exponentially large quotient-family quantifier.  An average over quotient
theta series is not being used.

## 2. All exterior ranks already follow from rank one

Put `Gamma=L^dual`, so

```text
covol(Gamma)=covol(L)^(-1)=sigma^(-d).
```

For a rank-`q` quotient `Q`, the lattice `A=Q^dual` is a rank-`q` sublattice
of `Gamma`, and

```text
lambda_1(A)>=lambda_1(Gamma).
```

Let `v_q=pi^(q/2)/Gamma(q/2+1)` be the volume of the Euclidean unit
`q`-ball.  Minkowski's first theorem says

```text
lambda_1(A) <= 2(covol(A)/v_q)^(1/q).
```

Combining this with (0.3) and `covol(Q)=covol(A)^(-1)` gives

```text
||wedge^q(Pi_FY)||=covol(A)
 >=sigma^(-q) exp(-q a_N) v_q/2^q.                   (2.1)
```

Stirling's bound yields

```text
log 2-(1/q)log v_q <= (1/2)log q+O(1).               (2.2)
```

Equations (2.1)--(2.2) prove `(P)` for all `q<=d` with (0.4).  This is a
deterministic theorem; no Gaussian determinant identity, exterior Fock
space, or quotient union bound is required.  At the active scales `d` is a
power of `N`, so `(1/2)log d+O(1)=o(N)`.

The same implication can be expressed in theta language.  A packing bound
for a lattice with shortest length `rho` is

```text
#{x:||x||<(k+1)rho} <= (2k+3)^d.
```

It follows that, when `s rho>=4 sqrt(d)`,

```text
theta(s Gamma)-1
 <=sum_(k>=1)(2k+3)^d exp(-pi(s rho)^2 k^2)
 <=exp(-c d).                                         (2.3)
```

Taking `rho=sigma^(-1)exp(-a_N)` uses

```text
s=4 sigma exp(a_N) sqrt(d),                           (2.4)
```

whose additional logarithmic cost is only `(1/2)log d+O(1)`.  Therefore the
full-dual theta route and the direct Minkowski route have the same useful
content up to harmless dimension constants.

This corrects a possible overstatement in earlier gate descriptions: a
rank-one lower bound does not give exact semistability in higher rank, but an
`o(N)` rank-one defect does give the required `o(N)` higher-rank defect.

## 3. What aggregate theta information does not prove

The determinant alone cannot supply (0.2).  For

```text
Gamma_R=diag(exp(-R),exp(R),1,...,1) Z^d,             (3.1)
```

one has `covol(Gamma_R)=1`, while the one-dimensional Poisson identity gives

```text
theta(s Gamma_R)>=theta(s exp(-R)Z)>=exp(R)/s.         (3.2)
```

Thus `log theta(sGamma_R)>=R-log s`.  Taking `R=N^2` defeats every scaling
with `log s=o(N)`, despite determinant one.  This is also a finite family of
counterexamples to any proposed deduction from covolume, the average slope,
or a determinant identity alone.

A bound for the correctly scaled **full dual** theta mass is sufficient by
Section 1.  A bound for a determinant, a normalized trace, an expected
Gaussian determinant, or almost all random exterior classes is not: each can
ignore the exceptional line in (3.1).  Stable-lattice transference becomes
effective only after a quantitative lower bound for the first minimum (or an
equivalent stability hypothesis) is supplied.  Under that hypothesis,
Section 2 already gives all ranks.

One could impose

```text
theta(e^(q epsilon) wedge^q(sigma Gamma))<1+exp(-pi)
```

to exclude every short exterior vector.  This exterior/Fock condition is
sufficient but much stronger than necessary: it includes nondecomposable
vectors, lives in dimension `binom(d,q)`, and does not improve the rank-one
reduction.  It is therefore not the preferred supplier.

## 4. Exact reduction to a discrete-Gaussian local CLT

Let `J` be an integral `T x D` matrix of row rank `T`, let

```text
L=ker(J) intersect Z^D,       d=D-T,
H=J Z^D subset Z^T,
g=[Z^T:H]=gcd(the T x T minors of J).                 (4.1)
```

The standard kernel/image covolume identity is

```text
covol(L)=sqrt(det(JJ^t))/g.                           (4.2)
```

For `s>0`, let the coordinates of `X` be independent with

```text
Pr[X_i=n]=exp(-pi n^2/s^2)/theta(Z/s).
```

Then directly

```text
Pr[JX=0]=theta(L/s)/theta(Z/s)^D.                     (4.3)
```

Poisson summation for `L` and for `Z` gives the exact identity

```text
theta(sL^dual)
 =covol(L)s^(-d)theta(L/s)
 =covol(L)s^T theta(sZ)^D Pr[JX=0].                  (4.4)
```

When `D exp(-pi s^2)=o(1)`, the ambient factor satisfies
`D log theta(sZ)=o(1)`.  Hence the sufficient full-dual theta estimate is
equivalent, up to this explicit error, to

```text
Pr[JX=0]
 <= exp(o(N))/(covol(L)s^T).                         (4.5)
```

The normalization in (4.5) includes the image lattice.  The continuous
Gaussian image has density at zero

```text
1/(s^T sqrt(det(JJ^t))).
```

Multiplying by the cell volume `covol(H)=g` and using (4.2) gives exactly
`1/(covol(L)s^T)`.  Omitting `g` gives the wrong main term whenever the jet
image is nonsaturated.

There is also an exact Fourier formulation.  If `F` is a fundamental domain
for the dual image lattice

```text
H^dual={t in R^T:J^t t in Z^D},
```

then, with Lebesgue measure,

```text
Pr[JX=0]
 =g integral_F product_(k=1)^D
    [sum_n exp(-pi n^2/s^2) exp(2pi i n(J^t t)_k)
     /theta(Z/s)] dt.                                (4.6)
```

Near zero, the integrand has Gaussian Hessian `s^2 JJ^t`, and its integral
is the main term in (4.5).  The exact rank-at-most-four double-displacement
formula for `JJ^t` and the boundary-block recurrences therefore control the
central arc and its determinant.  They do **not** by themselves prove that
the rest of `F` is negligible.  The missing statement is the wrapped-energy
minor-arc estimate

```text
integral_(F minus central arc)
 product_k |phi_s((J^t t)_k)| dt
 <=exp(o(N))/(covol(L)s^T),                          (4.7)
```

where `phi_s` is the scalar discrete-Gaussian characteristic function.  The
only exact periods are already quotiented by `H^dual`; what remains is to
exclude structured approximate periods created by the confluent boundary.

This is where the existing structure should be used:

1. the rank-four displacement identity controls the bulk Hessian and permits
   a finite-state description of its inverse;
2. the exact boundary blocks isolate the nonstationary endpoint modes;
3. the residue lattice and the Smith image factor `g` identify genuine
   rational periods, preventing them from being misclassified as minor arcs;
4. a quantitative lower bound for the wrapped energy of every other `t`
   proves (4.7), hence (4.5), hence `(P)` in all ranks.

No such wrapped-energy estimate is proved here.  The advance is the exact
reduction and the removal of the all-quotient and all-exterior quantifiers.

## 5. Strongest justified conclusion

The sought `UniformQuotientTheta` should be replaced by the weaker and more
direct supplier

```text
FullDualJetTheta:
  there is s_N with log(s_N/sigma_N)=o(N) such that
  log theta(s_N L_N^dual)=o(N).                      (5.1)
```

Equivalently, it is enough to prove either the rank-one estimate (0.3) with
`a_N=o(N)`, or the local-CLT upper bound (4.5).  Any of these proves the
primitive exterior inequality for the complete interval `1<=q<=d`, not just
`q<=N^(17/10+o(1))`.

The current finite counterexample to exact rank-one semistability does not
contradict (5.1): it has a fixed positive defect, whereas the allowed defect
is any `o(N)`.  Conversely, determinant asymptotics and central-arc analysis
without (4.7) do not prove (5.1).

## 6. Machine-checkable audit

Run:

```powershell
python computations/check_t4_uniform_quotient_theta_local_clt.py
```

The checker verifies the report markers, the quotient-theta inequality in
finite lattices, the Minkowski exterior constant, the determinant-one theta
counterfamily, both nonsaturated and saturated image-covolume identities,
and the exact theta/local-CLT identity numerically with controlled tails.

## 7. References

* J.-B. Bost, *Theta invariants of Euclidean lattices*, especially Poisson
  duality and theta estimates for exact sequences:
  <https://arxiv.org/abs/1512.08946>.
* J.-B. Bost, *Euclidean lattices, theta invariants, and thermodynamic
  formalism*: <https://arxiv.org/abs/1909.04992>.
* The geometry-of-numbers input is only Minkowski's first theorem and the
  elementary disjoint-ball lattice-point bound; no unproved stability or
  random-exterior theorem is invoked.
