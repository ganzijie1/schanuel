# Note 1607. Rational-isogeny envelopes have polynomial complexity in the denominator but not in the sampling order

## 1. Verdict

Let $V\subset G_n=\mathbf G_a^n\times\mathbf G_m^n$ be an irreducible
$\overline{\mathbf Q}$-variety of dimension $r$, degree $\Delta$, and Chow
height $h(V)$ in the standard product compactification.  For a reduced
positive rational number $q=m/d$, the full algebraic correspondence
containing the selected analytic transform $[q]V$ is

\[
 T_{m,d}(V)=[d]^{-1}([m]V).                              \tag{1.1}
\]

The image--pullback factorization gives the effective, but nonoptimal, bounds

\[
 \deg T_{m,d}(V)\le \Delta m^r d^n,                     \tag{1.2}
\]

and, for a constant $C_n$ depending only on the fixed compactification,

\[
 h(T_{m,d}(V))
 \le C_n d^n m^{r+1}
 \bigl(h^+(V)+\Delta\log(2md)\bigr).                    \tag{1.3}
\]

Here $h^+(V)$ denotes $h(V)$ plus a fixed harmless multiple of $\Delta$ so
that it is positive.  The full cycle (1.1) is defined over the field of
definition of $V$.  A selected geometric component has field degree at most
$d^n$ over that field.

For the hypothetical minimal counterexample, $r=n-1$.  If
$|q-1|<1/2$, then $m<2d$, and hence

\[
 \deg T_{m,d}(V)\le 2^{n-1}\Delta d^{2n-1},             \tag{1.4}
\]

\[
 h(T_{m,d}(V))
 \le C'_n d^{2n}
 \bigl(h^+(V)+\Delta\log(2d)\bigr).                     \tag{1.5}
\]

Note 1613 improves these estimates by using the graph presentation of the
same correspondence: with $L=\max(m,d)$, one has the sharper safe bounds
$\deg T_{m,d}(V)\le C_n\Delta L^n$ and
$h(T_{m,d}(V))\le C_nL^n(h^+(V)+\Delta\log(2L))$.  Thus
(1.2)--(1.5) should be read only as a coarse factorized calculation, not as
the best universal estimate.

These are polynomial bounds in the **actual denominator**.  They do not
give polynomial bounds in the sampling order of Note 1605.  Indeed, its
$D$-th block lies within $2^{-D}$ of $1$, so every nontrivial reduced
$m/d$ in that block has $d>2^D$.  Moreover the analytic sampling lemma gives
no upper bound for these denominators.  Consequently (1.4)--(1.5) do not
contradict the degree lower bound $>D$; at present the two estimates point
in the wrong quantitative directions.

## 2. Compactification and the rational correspondence

Use

\[
 \overline G_n=(\mathbf P^1_x)^n\times(\mathbf P^1_y)^n,
 \qquad H=A+B,
\]

where $A$ and $B$ are the sums of the additive and multiplicative
hyperplane classes.  Multiplication by a positive integer $s$ extends to a
finite morphism

\[
 f_s:\overline G_n\longrightarrow\overline G_n,
 \qquad f_s^*A=A,\qquad f_s^*B=sB.                      \tag{2.1}
\]

For $q=m/d$, the equations

\[
 dx'_i=mx_i,\qquad (y'_i)^d=y_i^m                      \tag{2.2}
\]

define the rational-scalar correspondence.  Its target support is exactly
$T_{m,d}(V)$ from (1.1).  The analytic branch through
$(qa,e^{qa})$ is one of its components, so the full support is a
$\overline{\mathbf Q}$-defined envelope without making an algebraic choice
of a $d$-th root.

The morphism $f_d$ has degree $d^n$.  Hence the inverse image of an
irreducible variety has at most $d^n$ geometric components.  Galois permutes
these components, proving the field-degree assertion in Section 1.

## 3. Exact multidegree calculation

Let $e_m$ be the generic degree of $f_m|_V$ onto its image.  Define the
nonnegative mixed degrees

\[
 \delta_j={r\choose j}\int_V A^{r-j}B^j
 \qquad(0\le j\le r).                                  \tag{3.1}
\]

Projection gives the exact identity

\[
 e_m\deg_H([m]V)
 =\int_V(A+mB)^r
 =\sum_{j=0}^r\delta_jm^j.                              \tag{3.2}
\]

Since every $\delta_j\ge0$, $e_m\ge1$, and
$\sum_j\delta_j=\Delta$, one obtains

\[
 \deg_H([m]V)\le m^r\Delta.                            \tag{3.3}
\]

For an effective codimension-$c$ cycle $Z$, the multidegree expansion of
$f_d^*[Z]$ multiplies a term containing $j$ multiplicative hyperplane
classes by $d^j$.  There are only $n$ multiplicative factors, so $j\le n$.
Positivity of multidegrees therefore gives

\[
 \deg_H(f_d^{-1}Z)\le d^n\deg_H Z.                     \tag{3.4}
\]

Equations (3.3) and (3.4) prove (1.2).  This two-stage estimate intentionally
covers the whole correspondence but pays separately for the image and
pullback.  Note 1613 observes that their common graph has only $n$ nonlinear
binomial equations and proves the sharper $C_n\Delta L^n$ bound.  Individual
components, coincidences, and stabilizers can make the true degree smaller
still.

## 4. Chow-height bound

For comparison, the standard arithmetic image estimate for a degree-$m$ morphism on an
$r$-cycle, applied to (2.1), gives

\[
 h([m]V)
 \le C_n m^{r+1}
 \bigl(h^+(V)+\Delta\log(2m)\bigr).                    \tag{4.1}
\]

The only nonunit coefficient in the additive factor of $f_m$ has height
$\log m$; the toric power factors have coefficients of height zero.  The
arithmetic pullback estimate, or equivalently arithmetic Bezout applied to
the multiprojective Chow form, gives

\[
 h(f_d^{-1}Z)
 \le C_n d^n
 \bigl(h^+(Z)+\deg(Z)\log(2d)\bigr).                   \tag{4.2}
\]

Combining (4.1), (4.2), and (3.3), and enlarging $C_n$, proves (1.3).
The exponent $r+1$ in (4.1) is a safe factorized exponent, not an optimal
one.  Arithmetic Bezout on the graph directly yields the sharper bound in
Note 1613.

These estimates are invariant up to constants depending only on $n$ when
one replaces the product compactification by Note 1605's fixed affine
embedding with inverse torus coordinates.

## 5. Envelope for the first $M$ samples

For reduced $q_k=m_k/d_k>0$, set

\[
 W_M=\bigcup_{k=1}^M T_{m_k,d_k}(V).                   \tag{5.1}
\]

This is defined over the same number field as $V$, has dimension $r$, and
contains every selected $[q_k]V$.  Additivity of degrees gives

\[
 \deg W_M
 \le\Delta\sum_{k=1}^M m_k^r d_k^n.                   \tag{5.2}
\]

Using the $L^1$ Chow height, for which the Chow form of a union is a product,
or converting back to the usual projective Chow height with a fixed
dimension-dependent error, gives

\[
 h(W_M)\le
 C_n\sum_{k=1}^M d_k^n m_k^{r+1}
 \bigl(h^+(V)+\Delta\log(2m_kd_k)\bigr).               \tag{5.3}
\]

In the minimal case $r=n-1$, if all $|q_k-1|<1/2$ and
$B_M=\max_{k\le M}d_k$, then

\[
 \deg W_M\le2^{n-1}\Delta M B_M^{2n-1},               \tag{5.4}
\]

\[
 h(W_M)\le C'_n M B_M^{2n}
 \bigl(h^+(V)+\Delta\log(2B_M)\bigr).                 \tag{5.5}
\]

Thus the componentwise union is an explicit fixed-field envelope, but its
complexity pays separately for every sample and for every denominator.

## 6. Comparison with the sampling lower bound

If $q=m/d\ne1$ is reduced, then

\[
 |q-1|=\frac{|m-d|}{d}\ge\frac1d.                     \tag{6.1}
\]

The $D$-th block in Note 1605 satisfies $|q-1|<2^{-D}$, so

\[
 d>2^D                                                     \tag{6.2}
\]

for every nontrivial point in the block.  The block contains at most
$\binom{3n+D}{3n}$ samples, but that is a cardinality upper bound, not a
denominator upper bound.  The inductive holomorphic sampling proof chooses a
rational point outside a finite zero set and supplies no effective distance
from that zero set.  Its coefficients involve the transcendental anchor
$a,e^a$, so the degree and height of $V$ do not currently make this choice
effective.

The comparison is therefore

\[
 \text{sampling: every low-dimensional envelope has degree }>D,
\]

against the available construction

\[
 \deg W_M\ll_n\Delta M B_M^{2n-1},
 \qquad B_M>2^D\quad\text{on the new block}.            \tag{6.3}
\]

There is no contradiction.  Even after replacing (6.3) by Note 1613's
sharper $O_n(\Delta M B_M^n)$ degree bound, the unavoidable scale
$B_M>2^D$ makes the general-purpose upper expression exponential in $D$,
while the proven lower bound is only linear.  This does
not assert that the true degree is exponentially large: special varieties
can have massive cancellations, as the vertical degree-one family in Note
1599 shows.  It says that the universal isogeny estimate cannot detect such
cancellation.

## 7. Exact remaining quantitative theorem

To turn Note 1605 into a contradiction, one needs an input strictly stronger
than (1.2)--(1.3), for example:

1. a defect-one compression of the union whose degree is $o(D)$ despite the
   denominators;
2. a lower bound for envelope height growing faster than (5.5), together
   with an arithmetic height for the selected anchor;
3. a rigidity theorem forcing systematic cancellation in (5.2) to produce
   a fixed weakly-special envelope.

No such statement follows from degree and Chow height of $V$ alone.  The
precise obstruction is now visible: rational scalings preserve the anchor,
but algebraizing their denominators costs toric covering degree before the
analytic sampling lower bound becomes strong enough.

The checker `tools/check-rational-isogeny-envelope-complexity.py` verifies
the multidegree polynomial, the rational-correspondence elimination model,
the union bounds, and the denominator-versus-closeness ledger exactly.
