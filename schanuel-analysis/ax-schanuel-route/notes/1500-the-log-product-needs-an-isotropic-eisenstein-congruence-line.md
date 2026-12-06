# The log-product needs an isotropic Eisenstein congruence line

## 1. The apparent factor-two escape

The ordered logarithm-product coordinate is
\[
                 Q=4ff-fg-gf.                         \tag{1.1}
\]
Notes 1493 and 1497 considered a saturated depth-one congruence
\(g=f+Mh\).  The full modulus then lies in the alternating commutator,
whereas the symmetric target retains only \(\gcd(2,M)\).

There is an apparent way around that conclusion.  Suppose more generally
that
\[
                 g=\alpha f+Mh,
                 \qquad \alpha,M\in\mathbf Z, M>0,    \tag{1.2}
\]
in the saturated lattice \(L=\mathbf Zf\oplus\mathbf Zh\).  Then
\[
 Q=2(2-\alpha)ff-M(fh+hf).                            \tag{1.3}
\]
For \(\alpha=2\), the complete modulus is born directly in the symmetric
sector.  This does not contradict Note 1497: it changes the residual
congruence line itself.

The escape is nevertheless unavailable for the normalized Eisenstein
series used in Note 1493.  Their first positive Fourier coefficient is one,
so every congruence (1.2) forces \(\alpha\equiv1\pmod M\).  The target line
is then non-isotropic by the fixed residue two.  This note states the exact
coordinate-free criterion and shows why rescaling a normalized form cannot
alter it for free.

## 2. Exact content theorem

In the ordered saturated basis \((ff,fh,hf,hh)\), equation (1.3) has
coordinate vector
\[
                    (2(2-\alpha),-M,-M,0).             \tag{2.1}
\]
Hence its primitive content is exactly
\[
             c(\alpha,M)=\gcd\bigl(M,2(2-\alpha)\bigr),              \tag{2.2}
\]
and the primitive target height is
\[
 H(\alpha,M)=
 \max\left\{{|2(2-\alpha)|\over c(\alpha,M)},
             {M\over c(\alpha,M)}\right\}.             \tag{2.3}
\]

In particular, the target has full \(M\)-content if and only if
\[
                         M\mid2(2-\alpha).              \tag{2.4}
\]
For an unbounded odd part of \(M\), this requires
\(\alpha\equiv2\pmod M\).

## 3. The residual-line formulation

Let
\[
                         q(x,y)=4x^2-2xy.               \tag{3.1}
\]
The congruence (1.2) reduces the source modulo \(M\) to the line
\[
                         \ell_\alpha=(1,\alpha).
\]
Its restriction is
\[
                         q(\ell_\alpha)=2(2-\alpha).    \tag{3.2}
\]
Thus (2.4) says precisely that the residual Eisenstein congruence line is
isotropic for the logarithm-product quadratic form modulo \(M\).

This formulation is invariant under every unimodular change of the
depth-one lattice.  If \(B\in\operatorname {GL}_2(\mathbf Z)\), the line
becomes \(B^{-1}\ell_\alpha\) and the quadratic form becomes
\(q\circ B\); their evaluation is still (3.2).  A non-unimodular change can
alter the displayed content only through its own determinant, which must be
charged as a lattice index or trace discriminant.

## 4. Normalized Fourier coefficients forbid the isotropic line

Let
\[
 f(q)=\sum_{n\ge1}a_nq^n,
 \qquad g(q)=\sum_{n\ge1}b_nq^n
\]
have integral coefficients and suppose
\(b_n\equiv\alpha a_n\pmod M\) for every \(n\).  If
\[
                             a_1=b_1=1,                 \tag{4.1}
\]
then the \(n=1\) congruence gives
\[
                             \alpha\equiv1\pmod M.      \tag{4.2}
\]
Substitution in (3.2) yields
\[
                         q(\ell_\alpha)\equiv2\pmod M,
\]
and therefore
\[
                         c(\alpha,M)=\gcd(M,2).         \tag{4.3}
\]

The level-two regulated Eisenstein coefficients in Note 1493 are
\[
 a_k(n)=\sigma_{k-1}(n)
 -\mathbf1_{2\mid n}2^k\sigma_{k-1}(n/2),
\]
so \(a_k(1)=1\) in every weight.  All of the congruence pairs there are
therefore forced onto the non-isotropic line \(\ell_1\).  This explains the
fixed content two without referring to the particular tested weights.

## 5. Why scaling does not create a new target

Replacing \(g\) by \(g'=ug\) changes its first coefficient and can make a
displayed relation resemble \(g'\equiv2f\).  But the numerical period
coordinate (1.1) must then be written
\[
 Q=4ff-u^{-1}(fg'+g'f).                                \tag{5.1}
\]
Clearing the denominator multiplies the entire target and introduces the
same index \(|u|\).  If instead one keeps the integral expression
\(4ff-fg'-g'f\), one has changed the period being studied.  The invariant
evaluation (3.2), not the apparent scalar in a nonsaturated presentation,
is the correct ledger.

## 6. Consequence and positive criterion

Standard normalized Eisenstein congruences cannot put the complete modulus
into the symmetric \(\log2\log3\) coordinate.  The obstruction is already
visible in the first Fourier coefficient and persists under every
unimodular realization change.

This leaves a sharper positive target than the generic phrase “a symmetric
connecting morphism.”  A successful arithmetic construction must provide
one of the following:

1. an integral extension whose residual line is genuinely isotropic for
   \(q\), without obtaining it by a non-unimodular rescaling; or
2. a higher-rank symmetric class whose restriction to the ordered path
   target has growing content although every normalized depth-one line is
   non-isotropic.

Ordinary pairs of normalized Eisenstein eigenforms satisfy neither
condition.  Symmetric-square, Rankin--Selberg, or polylogarithmic candidates
should henceforth be tested first by their residual-line restriction before
their regulator formulas are used.

## 7. Reproducibility

`tools/check-isotropic-eisenstein-line.py` verifies (2.1)--(2.4), the
normalized-line consequence (4.3), invariance of the quadratic evaluation
under representative unimodular changes, and the exact level-two first
coefficient.
