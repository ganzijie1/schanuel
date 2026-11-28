# Harmonic analysis and automorphic-form interfaces for the Schanuel packet

Date: 2026-11-28

## 0. Verdict

Harmonic analysis has an exact, immediate interface with the newly isolated
stationary mesoscopic window.  It is not merely an analogy.  For

```text
P(Z,W)=sum_(i,j) c_(i,j) Z^i/i! W^j,
C_i(theta)=sum_j c_(i,j) exp(i j theta),
f(x)=P(x,exp x),
```

the origin jets of `f` are coupled Fourier moments of the `C_i`, and Parseval
identifies the coefficient Euclidean metric with the vector-valued `L2`
metric on the circle.  This converts mesoscopic near-semistability into a
concrete Fourier--Toeplitz exterior-minimum problem.

Automorphic forms are potentially useful only after an exact arithmetic
realization is supplied.  The present coefficient window is a representation
of the circle/torus, but it is not yet a space of automorphic forms on an
arithmetic quotient.  Hecke operators, trace formulae, or theta lifts cannot
be imported without proving that they preserve the jet kernel, the adelic
norms, every HN quotient, and the mod-16 mark.

```text
FOURIER_MOMENT_JET_IDENTIFICATION:                  PROVED
PARSEVAL_COEFFICIENT_METRIC_IDENTIFICATION:         PROVED
SPECTRAL_WINDOW_TRANSLATION_IS_UNITARY_ON_CIRCLE:   PROVED
BLACKBOX_TURAN_NAZAROV_SUPPLIES_O_N_HN_DEFECT:      FALSE
HARMONIC_MESOSCOPIC_NEAR_SEMISTABILITY:             OPEN
AUTOMORPHIC_REALIZATION_OF_ACTUAL_JET_PACKET:       OPEN
HECKE_OPERATOR_PRESERVES_MOD16_MARKED_JET_KERNEL:   OPEN
AUTOMORPHIC_FORMS_CURRENTLY_PROVE_SCHANUEL_GATE:    FALSE
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact Fourier model

The `h`-th derivative of one basis function is

```text
(d/dx)^h [x^i/i! exp(jx)]_(x=0)=binom(h,i) j^(h-i)  (i<=h).
```

Since

```text
C_i^(k)(0)=i^k sum_j c_(i,j) j^k,
```

with the first `i` on the right denoting the imaginary unit, the jet equation
is exactly

```text
J_h(c)=sum_(i<=min(A,h)) binom(h,i) i^(-(h-i))
       C_i^(h-i)(0)=0.                              (1.1)
```

Parseval gives

```text
sum_(i,j) |c_(i,j)|^2
 = (1/(2 pi)) sum_i integral_0^(2 pi) |C_i(theta)|^2 dtheta.  (1.2)
```

For a window `j=s,...,s+W-1`, translation in `s` multiplies every `C_i` by
the unit-modulus character `exp(i s theta)`.  Thus all stationary windows are
isometric at the Archimedean coefficient place, matching the exact sliding-
window slope transfer already proved algebraically.

## 2. Precise harmonic target

Let `F_(A,W-1,T)` be the integral lattice of vector trigonometric polynomials
obeying (1.1) for `h<T`.  The remaining local theorem is

```text
HarmonicMesoscopicSemistability:
  for W=N^(beta+o(1)), 1/2<beta<3/5, every saturated quotient Q
  of F_(A,W-1,T) satisfies
  mu(Q) >= mu(F_(A,W-1,T))-o(N).                    (2.1)
```

Together with the proved sliding-window Bost inequality, (2.1) would transfer
the `19/20` average exponent (at `beta=11/20`) to the global last minimum.
Promising analytic forms of (2.1) are:

* exterior-power lower bounds for the coupled moment/trace operator;
* a block Toeplitz symbol whose finite sections have uniformly distributed
  singular values after removal of the `T` jet directions;
* a vector-valued uncertainty inequality depending on the number `T` of
  coupled traces rather than the ambient number `(A+1)W` of Fourier modes;
* a theta-partition estimate for every quotient, followed by Bost's
  theta-invariant/slope comparison.

The last item is the cleanest meeting point of harmonic analysis and Bost's
Arakelov method: Poisson summation sees the whole lattice and its dual, while
the required conclusion is still an all-quotient slope bound.

## 3. Why black-box uncertainty bounds are insufficient

Classical Turan--Nazarov/Remez bounds for an exponential polynomial charge an
exponent proportional to the number of exponential terms (and, after
confluence, their total multiplicity).  Here that ambient count is

```text
(A+1)W=N^(6/5+beta+o(1)),                           (3.1)
```

which is superlinear throughout `1/2<beta<3/5`.  With a fixed sampling ratio,
the resulting logarithmic loss is therefore not `o(N)`.  These inequalities
remain useful for excluding concentration and for choosing sampling sets, but
they do not by themselves prove (2.1).  A successful theorem must exploit the
coupled jet structure, stationary Toeplitz form, or exterior-rank averaging.

## 4. Automorphic forms: admissible and inadmissible uses

There are two honest entry points.

First, the Fourier model can be adelized.  The integer spectrum `j` is the
character lattice of a torus, and finite-place Fourier/Mellin transforms may
package the Smith transfer group together with the Archimedean circle norm.
This would be useful if one constructs a single adelic representation in which
the same operator realizes both the local slope estimate and the mod-16 mark.

Second, an actual arithmetic quotient could supply Hecke correspondences or a
theta kernel.  To contribute to the proof, such a realization must satisfy:

```text
(a) exact embedding of the jet lattice, not only matching dimensions;
(b) equality/comparison of its natural adelic norm with the Roy/Bost norm;
(c) detection of every HN quotient or every exterior power;
(d) integral control of the Smith cokernel and preservation of the mod-16 mark;
(e) a strict height or divisibility gain absent from ordinary torus isogenies.
```

No such realization is currently known here.  In particular, an ordinary
Hecke/isogeny action on `G_a x G_m` does not imitate Frobenius: as proved in
the theta-prefix audit, a graph-preserving characteristic-zero endomorphism
has nonzero tangent and does not amplify local order.

Automorphic periods are relevant to special algebraic groups and motives,
whereas Schanuel concerns arbitrary tuples of complex numbers.  Therefore a
special-period theorem cannot replace the uniform auxiliary-polynomial gate;
it can serve as a model or a supplier only after the arbitrary tuple is
functorially represented.

## 5. Sources and machine audit

Primary references used to set the interfaces are:

* F. Nazarov, *Local estimates for exponential polynomials and their
  applications to inequalities of the uncertainty principle type*:
  https://www.mathnet.ru/eng/aa397
* J.-B. Bost, *Theta invariants of euclidean lattices and infinite-dimensional
  hermitian vector bundles over arithmetic curves*:
  https://arxiv.org/abs/1512.08946
* E. Gaudron, *Pentes des fibres vectoriels adeliques sur un corps global*:
  https://arxiv.org/abs/math/0605408
* A. Huber and G. Wustholz, *Transcendence and linear relations of
  1-periods*:
  https://arxiv.org/abs/1805.10104
* A. Little, *A Riemann--Hilbert representation for Sobolev orthogonal
  polynomials*:
  https://arxiv.org/abs/2608.08397
  This supplies an RH/CD mechanism for a continuous first-derivative Sobolev
  inner product, but not the present discrete grid with derivative order
  `m->infinity`.
* G. Filipuk, J. F. Manas-Manas and J. J. Moreno-Balcazar, *Ladder operators
  and a second-order difference equation for general discrete Sobolev
  orthogonal polynomials*:
  https://arxiv.org/abs/2006.14391
  Its fixed discrete-Sobolev framework does not provide the simultaneous
  `m,W,T` asymptotics or primitive exterior arithmetic bounds required here.

Run:

```powershell
python computations/check_harmonic_automorphic_schanuel_audit.py
```

The checker verifies (1.1), Parseval on finite Fourier coefficients, spectral
translation isometry, and all active exponent comparisons.
