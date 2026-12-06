# Two-point ramification only preserves polynomial logarithmic pullbacks

## Status

`EXACT TWO-POINT CLASSIFICATION / MONODROMY D-FINITENESS TEST / SHARPENED G-FUNCTION GATE`.

Note 597 left a possible Kummer exception to its singularity obstruction.
This note classifies that exception and shows that it is much narrower for
ordinary D-finite or G-functions.

Let the normalized cofactor curve carry a finite map to the `s`-line which
is ramified only over zero and infinity.  Then, after a coordinate `u` on
the source,

\[
                           s=\gamma u^d,
 \qquad \gamma\in\overline{\mathbf Q}^{*},\quad d\geq1.       \tag{0.1}
\]

Every coefficient regular away from the two boundary points is a Laurent
polynomial in `u`; every unit there is a constant times a monomial.  After
`z=e^s`, however,

\[
                           u^k=\gamma^{-k/d}(\log z)^{k/d}.    \tag{0.2}
\]

The right side is D-finite over `Qbar(z)` exactly when `k/d` is a
nonnegative integer.  Hence a Laurent polynomial `h(u)` has D-finite
logarithmic pullback exactly when

\[
                           h(u)\in\overline{\mathbf Q}[u^d]
                              =\overline{\mathbf Q}[s].        \tag{0.3}
\]

Thus two-point ramification by itself does not rescue the G-function
strategy.  Ordinary G-functions retain only the coefficients which descend
polynomially to the original `s`-line.

## 1. Classification of the two-point cover

Let `Bbar` be a smooth connected projective curve over `Qbar` and let

\[
                         s:Bbar\longrightarrow\mathbf P^1              \tag{1.1}
\]

be finite and ramified only above `{0,infinity}`.  Its restriction over
`G_m` is a connected finite etale cover of `G_m`.  In characteristic zero,
connected finite etale covers of `G_m` are the power maps.  Equivalently,
Riemann--Hurwitz shows that the source has genus zero and that the unique
points above zero and infinity are totally ramified.  Therefore there are a
coordinate `u` and a constant `gamma` for which (0.1) holds.

Put

\[
                         U=Bbar\setminus s^{-1}\{0,\infty\}
                           \simeq\mathbf G_{m,u}.                         \tag{1.2}
\]

Then

\[
 \mathcal O(U)=\overline{\mathbf Q}[u,u^{-1}],
 \qquad
 \mathcal O(U)^*=\overline{\mathbf Q}^{*}u^{\mathbf Z}.                 \tag{1.3}
\]

Consequently, if all additive coefficients in the ruled normal form are
regular on `U` and all multiplicative coordinates are units there, then

\[
 A_i(u)\in\overline{\mathbf Q}[u,u^{-1}],
 \qquad
 Y_i(u)=c_i u^{n_i}.                                      \tag{1.4}
\]

For the matched character of Note 594, `Y^m=q` gives

\[
                       m\cdot n=0,
 \qquad q=\prod_i c_i^{m_i},                              \tag{1.5}
\]

while the chosen coordinate can be normalized so that

\[
                       m\cdot A(u)=s=\gamma u^d.          \tag{1.6}
\]

At the selected point `u_0`,

\[
                       \gamma u_0^d=\log q.               \tag{1.7}
\]

Thus the special cover converts the relative logarithm defect into an
algebraic root of `log q`; it does not make that root algebraic.

## 2. The monodromy test for powers of a logarithm

### Proposition 2.1

For `alpha in Q`, the multivalued function

\[
                              F_\alpha(z)=(\log z)^\alpha                \tag{2.1}
\]

is D-finite over `C(z)` if and only if

\[
                              \alpha\in\mathbf Z_{\geq0}.                \tag{2.2}
\]

### Proof

If `alpha` is a nonnegative integer, (2.1) belongs to the finite-dimensional
space spanned by

\[
                              1,\log z,\ldots,(\log z)^\alpha,           \tag{2.3}
\]

which is stable under `d/dz`; hence it is D-finite.

Conversely, analytic continuations of a solution of an order-`r` linear
differential equation lie in its `r`-dimensional local solution space.  In
particular the orbit under monodromy around zero must span a finite-
dimensional vector space.  For (2.1) that orbit is

\[
                         (L+2\pi i k)^\alpha,
 \qquad L=\log z,\quad k\in\mathbf Z.                    \tag{2.4}
\]

If `alpha` is a negative integer, these rational functions of `L` have
distinct poles and are linearly independent in arbitrarily large finite
subsets.  If `alpha` is rational but not an integer, expansion at large `L`
gives an infinite binomial series.  A finite linear relation among distinct
translates would force all moments of its finitely many translation
parameters to vanish; the associated Vandermonde matrix then forces every
coefficient to vanish.  Thus (2.4) has infinite-dimensional span unless
`alpha` is a nonnegative integer.  This contradicts D-finiteness. `QED`

The same proof works over `Qbar(z)`.  It is a monodromy obstruction, not
merely a failure of one guessed differential operator.

## 3. Laurent-polynomial pullbacks

Let

\[
                              h(u)=\sum_{k=p}^{q}a_k u^k                 \tag{3.1}
\]

be a nonzero Laurent polynomial.  On a branch of (0.1),

\[
                 h\left((\log z/\gamma)^{1/d}\right)
                   =\sum_{k=p}^{q}a_k\gamma^{-k/d}(\log z)^{k/d}.       \tag{3.2}
\]

The translate argument of Proposition 2.1, grouped by exponents modulo
integers and then ordered by the largest exponent in each group, shows that
(3.2) has finite-dimensional monodromy orbit exactly when every occurring
`k/d` is a nonnegative integer.  Therefore

\[
 \boxed{
 h\left((\log z/\gamma)^{1/d}\right)\text{ is D-finite}
 \iff h(u)\in\overline{\mathbf Q}[u^d].}                 \tag{3.3}
\]

The right side is precisely polynomial descent to `s=gamma u^d`.  Negative
powers, fractional powers, and a genuine Kummer sheet all fail the ordinary
D-finite test.

## 4. Consequences for the ruled circuit

Under (1.4),

\[
                 Y_i\left((\log z/\gamma)^{1/d}\right)
                   =c_i\gamma^{-n_i/d}(\log z)^{n_i/d}.                 \tag{4.1}
\]

This is D-finite only if `n_i` is a nonnegative multiple of `d`.  If an
arithmetic construction requires both `Y_i` and `Y_i^{-1}` to belong to the
same ordinary G-function system, (3.3) forces `n_i=0`.  Thus every such unit
must be constant.  A determinant which uses only one orientation of the
units may allow nonconstant `Y_i`, but only after they descend to monomials
`s^{r_i}` with `r_i>=0`.

Similarly every additive coefficient actually used in an ordinary
G-function interpolation matrix must lie in `Qbar[s]`, not merely in the
Kummer function field `Qbar(u)`.  The geometric statement "branched only at
zero and infinity" is therefore insufficient.  The exact arithmetic gate
is

\[
 \boxed{
   \text{all coefficients entering the determinant descend to}
   \ \overline{\mathbf Q}[s],
   \text{ with no negative powers}.}                    \tag{4.2}
\]

Proper-rank rotundity does not presently imply (4.2).  Nor does the
irrational constant ruling: a ruled surface

\[
                         x=A(u)+t v,
 \qquad y_i=c_i u^{n_i}                                  \tag{4.3}
\]

can have `v` algebraic irrational, `m dot v=0`, and `m dot n=0` without any
formal conflict.  Producing the selected generic exponential point on such
a surface is exactly the still-open arithmetic specialization problem, so
(4.3) is a geometric compatibility model rather than a counterexample to
Schanuel.

## 5. Effect on multilevel theta and interpolation determinants

An interpolation determinant over `Qbar(z)` can exploit the algebraic
endpoint `z=q` only when its entries have finite-dimensional arithmetic
monodromy.  A genuine Kummer exponent in (3.2) already gives an infinite-
dimensional continuation orbit before theta lifting or jet amplification is
applied.  Taking more jets, exterior powers, or finite theta levels cannot
turn that infinite orbit into a fixed finite-rank G-connection.

Therefore the two mechanisms have a strict order of operation:

```text
first prove polynomial descent (4.2);
then build theta/jet levels and the interpolation determinant;
finally test whether the selected multiplicity survives invariant completion.
```

Without the first step, the height and denominator estimates required by a
G-function determinant are unavailable.  With it, Notes 589 and 593 still
apply: invariant completion can erase the doubled contact at `R=0`.  Thus
polynomial descent is necessary but not sufficient.

## 6. Verdict

`PROVED`: a connected algebraic cover ramified only over zero and infinity
is a power map `s=gamma u^d`.

`PROVED`: `(log z)^alpha` with rational `alpha` is D-finite exactly for
nonnegative integral `alpha`.

`PROVED`: a Laurent coefficient on the Kummer cover has an ordinary
D-finite logarithmic pullback exactly when it descends to a polynomial in
`s`.

`SHARPENED`: the Kummer exception of Note 597 is not an ordinary G-function
exception unless every coefficient used by the determinant satisfies this
polynomial descent.

`OPEN`: derive polynomial descent from the minimal circuit, or replace the
finite-rank G-function determinant by an arithmetic theory capable of
controlling the infinite logarithmic monodromy orbit.

