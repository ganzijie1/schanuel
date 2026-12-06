# A rational Padé ideal globalizes the local question, but Taylor scale fails

## 1. A concrete auxiliary-ideal template

Let

\[
 \theta=(c,e^c)\in\mathbf C^{2m},
 \qquad W=\operatorname{Spec}\mathbf Q[X,Y^{\pm1}]/I_\theta,
\]

where `I_theta` is the prime ideal of all rational polynomial relations of
`theta`.  Under a hypothetical counterexample, `dim W=k<m`.

Choose rational polynomial approximants to the exponential residuals,

\[
 E_{i,N}(X,Y)\approx Y_i-e^{X_i},                  \tag{1.1}
\]

or, more generally, a coupled Hermite--Padé packet
`E_(1,N),...,E_(r_N,N)`.  Define

\[
 J_N=I_\theta+(E_{1,N},...,E_{r_N,N}).             \tag{1.2}
\]

The fixed generators of `I_theta` vanish exactly at `theta`, while the
Padé generators have small, preferably nonzero, values there.  Thus

\[
 0<\max_j|E_{j,N}(\theta)|<e^{-S(N)}               \tag{1.3}
\]

is exactly Philippon's value condition for the combined ideal.

This construction uses rational polynomials in the ambient coordinates.
It does not specialize `theta`, and it does not require inverse-branch
coefficients to lie in a number field.

## 2. The local-finiteness clause

Let `O_(W,theta)` be the analytic local ring of `W` at `theta`.  Philippon's
local zero-set condition follows if the images of the Padé generators form
an `m_theta`-primary ideal in this local ring.  Equivalently, their common
zero germ on `W` is zero-dimensional.

Note 1283 proves a simpler route.  Select `k=dim W` rational linear
combinations of the exact exponential residuals which have an isolated
common zero on `W`.  Uniform rational Padé approximation preserves finiteness
of the zero set in a sufficiently small Stein neighbourhood.  Thus RGL is
not needed to prove qualitative local primaryness.

Its correct role is to prove normality and noncancellation for a coupled
Padé construction strong enough to satisfy the value and height estimates
below.  Identifying the corrected packet with those actual rational Padé
coefficients remains open.

## 3. Why ordinary Taylor polynomials do not suffice

Take the one-variable truncation

\[
 T_D(X)=\sum_{j=0}^D\frac{X^j}{j!}.                \tag{3.1}
\]

At a fixed complex `c`, Cauchy's remainder estimate gives, on the
logarithmic scale,

\[
 -\log|e^c-T_D(c)|=D\log D+O_c(D).                 \tag{3.2}
\]

The rational coefficient height of `T_D` is also

\[
 \sigma(D)=D\log D+O(D),                           \tag{3.3}
\]

and its degree is `delta(D)=D`.  Hence

\[
 S(D)\asymp\tau(D)\asymp D\log D.                 \tag{3.4}
\]

Philippon's defect-`k` threshold from Note 1279 is

\[
 S(D)>C\tau(D)\delta(D)^k.                         \tag{3.5}
\]

For every `k>=1`, the right side exceeds the Taylor gain by a factor of
order `D^k`.  Thus coordinatewise Taylor approximation cannot prove even
the first positive-dimensional defect case.

This failure is invariant under clearing factorial denominators: the
archimedean value changes by the same scaling whose finite-place size is
charged to the global height.

## 4. The required Padé surplus

A viable packet must achieve

\[
 \boxed{
 S(D)\gg(\sigma(D)+\delta(D))\delta(D)^k.}          \tag{4.1}
\]

For the first defect dimension `k=1`, this is a quadratic-scale demand.  A
Ferrers board with `Theta(D^2)` controlled cells is therefore of the right
geometric size, but cell count alone is not an analytic estimate.  One must
show that the same corrected packet gives:

1. rational generators of degree `O(D)`;
2. total logarithmic height `sigma(D)`;
3. nonzero values with `-log|E_(j,D)(theta)|=S(D)`; and
4. a strict constant surplus in (4.1).

For general `k`, the target is of order `delta^k` times the height scale.
The presently proved RGL is a one-board local theorem.  A claim for all
Schanuel arities must either tensor/iterate the packet through `k`
independent defect directions with controlled height, or use Philippon's
elimination induction to recover the higher-dimensional power.  No such
global tensorization has yet been proved.

## 5. Relation to the earlier radial construction

The radial-jet method of Notes 43, 45, and 51 constructs individual
polynomials with many exact zeros and an excellent Jensen surplus,
conditional on anchor separation.  That is a different completion:

* an anchor-normalized polynomial would yield a direct analytic
  contradiction and would not need Philippon's ideal criterion;
* the Padé-ideal route replaces the anchor by a locally zero-dimensional
  family of nonzero small values and must pay (4.1).

The two routes should not be mixed.  In particular, a kernel dimension
estimate from the radial construction is not automatically a family of
nonzero Padé values satisfying (1.3).

## 6. Current sharp target

The global task after all-height RGL is now:

> Construct rational Hermite--Padé generators `E_(j,D)` for which the
> corrected RGL packet is the leading-remainder normality certificate, and whose degree, height, and
> values satisfy the strict Philippon surplus (4.1).

This target is strong enough to finish the specified-embedding arithmetic
step and weak enough not to require a number-field specialization of the
exponential point.
