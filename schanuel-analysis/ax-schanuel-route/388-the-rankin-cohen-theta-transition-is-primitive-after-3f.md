# The Rankin--Cohen theta transition is primitive after 3F

## An exact non-diagonal weight transition

Let (P(X,Y)) be homogeneous of degree (r), hence of modular weight
(k=2r).  Put

\[
F=XY(X-Y),\qquad
E_4=X^2-XY+Y^2,
\]

and

\[
Q=(2X-Y)(X+Y)(2Y-X)=-2E_6.
\]

On the level-two theta ring, six times the Serre derivative is

\[
\Theta P
=X(-X+2Y)\partial_XP+Y(2X-Y)\partial_YP.
\]

The first Rankin--Cohen bracket with (Q) is therefore

\[
[P,Q]_1=kP E_4^2-Q\Theta P.
\]

It is divisible in (\mathbf Z[X,Y]) by (3F).  Define

\[
\mathcal R_r(P)=\frac{[P,Q]_1}{3F}.
\]

This maps integral weight (2r) theta polynomials to integral weight
(2r+2) theta polynomials.  Unlike multiplication by a fixed theta form,
it mixes adjacent coefficient directions and differentiates the ordered
period carrier.

## Affine normal form

Write

\[
P=X^rp(\lambda),\qquad \lambda=Y/X,
\]

and set

\[
q(\lambda)=Q(1,\lambda)
=-2+3\lambda+3\lambda^2-2\lambda^3.
\]

Since

\[
\frac13q'(\lambda)=1+2\lambda-2\lambda^2,
\]

direct calculation gives

\[
\boxed{
\mathcal R_rp
=-q p'+\frac r3q'p.
}
\]

Equivalently,

\[
\mathcal R_rp
=-q^{1+r/3}\frac d{d\lambda}
\left(q^{-r/3}p\right).
\]

In the monomial bases (1,\lambda,\ldots,\lambda^r) and
(1,\lambda,\ldots,\lambda^{r+1}), the (j)-th column has only four
possibly nonzero entries:

\[
2j,\quad r-3j,\quad2r-3j,\quad2j-2r.
\]

Their total gcd is one.  Thus division by (3F) removes all universal
content: the resulting integral matrix is primitive.

## Exact rational kernel

The affine differential equation (\mathcal R_rp=0) has solutions

\[
p=Cq^{r/3}.
\]

It has a nonzero polynomial solution precisely when (3\mid r).  Hence

\[
\ker_{\mathbf Q}\mathcal R_r=
\begin{cases}
0,&3\nmid r,\\
\mathbf Q Q^{r/3},&3\mid r.
\end{cases}
\]

This kernel is geometrically forced: a Rankin--Cohen bracket of two powers
of the same (E_6) direction vanishes.  It must be removed before any
determinant gain is counted.

The affine formula, primitivity, ranks, and kernel generators through
(r=12) are checked in `check-rankin-cohen-theta-operator.py`; the
differential equation proves the kernel statement for every (r).

## Effect on the special Eisenstein tower

Apply (\mathcal R_{k/2}) to the globally integral special vector
(\widetilde G_k) of Notes 374 and 378.  For every even
(6\le k\le78), exact calculation gives

\[
\operatorname{content}
\left(\mathcal R_{k/2}\widetilde G_k\right)
=2^{v_2(k)-1}.
\]

This is a finite-range theorem from the explicit theta tower, not yet an
all-weight formula.  Two features are decisive:

1. the odd Bernoulli numerator (N_k) has disappeared;
2. the surviving gain is the 2-primary weight factor.

Over all even weights (k=2m\le2M), these observed factors would
accumulate as

\[
\prod_{m\le M}2^{v_2(m)}=2^{v_2(M!)}
=\exp(M\log2+O(\log M)).
\]

This is genuine multilevel divisibility, but only linear-exponential in
the number of stages.  It is much smaller than the discarded Bernoulli
numerator product and must still be compared with the archimedean norm of
the non-diagonal transition.

**THEOREM.** The first Rankin--Cohen bracket with the three-theta cubic,
after the exact universal divisor (3F), is a primitive integral
weight-raising operator with only the forced (Q^{r/3}) kernels.

**BARRIER.** The special Eisenstein line retains only a 2-primary content
in the verified range.  No odd Bernoulli amplification survives the
length-lowering bracket.

**LIVE TARGET.** Remove the forced kernels, compute the covolume and Gram
determinant of the iterated maps (\mathcal R_r), and compare their
2-primary saturation with the archimedean singular values on the ordered
(QH) sector.  A positive normalized defect would be the required
multilevel gain; equality or expansion would eliminate this first
Rankin--Cohen candidate.
