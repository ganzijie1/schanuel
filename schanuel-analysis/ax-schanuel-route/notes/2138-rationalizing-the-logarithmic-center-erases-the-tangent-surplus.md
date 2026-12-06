# Note 2138. Rationalizing the logarithmic center erases the tangent surplus

## 1. The tempting comparison

In the two-logarithm base case, let

\[
 P(L_x,L_y)=0,qquad d=\deg P\ge2,                            \tag{1.1}
\]

and let (r=p/q) be a convergent to the tangent slope.  Note 2133 gives

\[
 \varepsilon_L=D_rP(L)=O(q^{-2}).                            \tag{1.2}
\]

One might replace (L) by a rational center

\[
 \rho=(a/Q,b/Q)                                             \tag{1.3}
\]

so that the entire Ferrers block becomes rational, and then use the large
torus weight of the interpolation theorem to amortize (Q).

This does not work.

## 2. Exact local denominator lower bound

After clearing a fixed denominator of the coefficients of (P), assume
(P\in\mathbf Z[x,y]).  Since (P_x,P_y) have degree at most (d-1),

\[
 D_rP(\rho)=P_x(\rho)+{p\over q}P_y(\rho)
 \in {1\over qQ^{d-1}}\mathbf Z.                            \tag{2.1}
\]

Therefore, if the rational tangent defect is nonzero,

\[
 \boxed{|D_rP(\rho)|\ge {1\over qQ^{d-1}}.}                 \tag{2.2}
\]

For a Ferrers shape of size (k), Note 2134 gives the same lower bound to
the (k)-th power after its explicit factorial is removed.  This is a
local rational-number statement; no choice of global interpolation weights
can make it disappear.

## 3. Accuracy needed to preserve the true tangent defect

On a fixed neighborhood of (L), the gradient of (D_rP) is bounded
uniformly for convergents (r) near the fixed slope.  Hence

\[
 |D_rP(\rho)-D_rP(L)|\ll\|\rho-L\|.                         \tag{3.1}
\]

To retain the (q^{-2}) scale of (1.2), one needs

\[
 \|\rho-L\|=o(q^{-2}).                                      \tag{3.2}
\]

Simultaneous rational approximation of two real coordinates with common
denominator (Q) has the Dirichlet scale

\[
 \|\rho-L\|\ll Q^{-3/2}.                                   \tag{3.3}
\]

Thus even the optimistic balance requires

\[
 Q\gg q^{4/3}.                                               \tag{3.4}
\]

But (2.2) and the desired upper scale (q^{-2}) can be compatible only if

\[
 {1\over qQ^{d-1}}\lesssim q^{-2},
 \qquad\text{that is}\qquad Q^{d-1}\gtrsim q.               \tag{3.5}
\]

At the strict-contradiction level one would need the reverse inequality
(Q^{d-1}<q).  For (d\ge2), (3.4) makes that impossible already at
(d=2).

Equivalently,

\[
 qQ^{d-1}|D_rP(L)|\asymp {Q^{d-1}\over q}                   \tag{3.6}
\]

does not tend to zero under the center accuracy required by (3.2).

## 4. Consequence for the global determinant

The center denominator in arXiv:2611.39117 enters its normalized arithmetic
error divided by a torus weight.  That is enough for ordinary torus-center
heights, but it cannot overturn (2.2) once the global determinant has been
forced to factor through the local rational Ferrers block.  A nonzero
rational factor cannot be smaller than its own exact denominator.

Therefore the exact logarithmic gradient must appear only in the
*archimedean analytic rewrite* of a determinant whose original entries are
algebraic for another reason.  It cannot be inserted by first replacing
the logarithmic center with a rational point.

The remaining theorem is now very precise:

**Nonlinear translation identity (NTI).**  Construct an algebraic-entry
interpolation matrix, using torus characters and truncated logarithms, whose
analytic row expansion at (L) contains the exact operators
(D_1,D_2,\ldots) of Notes 2133--2134, without introducing rational
approximations to (L) or to (\nabla P(L)).

This is the nonlinear analogue of equation (7.4) in arXiv:2611.30820 and
Lemma 12.1 in arXiv:2611.39117.  All local Ferrers, sign, rank-completion and
kernel-height gates are ready once NTI is supplied.

Run: `python tools/check-note2138-rational-center-ledger.py`

