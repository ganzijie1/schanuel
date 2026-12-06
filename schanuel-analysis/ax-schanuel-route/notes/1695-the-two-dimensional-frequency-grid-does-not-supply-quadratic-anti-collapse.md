# Note 1695. The two-dimensional frequency grid does not supply quadratic anti-collapse

## 1. Verdict

Let

\[
 \mathcal B_r=\{i+j\alpha:0\le i,j<r\},\qquad d=r^2,
\]

with fixed irrational $\alpha>0$.  The grid has useful anti-collapse
properties which the abstract window-and-gap assumptions do not record:

1. for badly approximable $\alpha$, every two frequencies are separated by
   $c_\alpha/r$;
2. every consecutive $k$-block then has span at least
   $c_\alpha k/r$;
3. near the lower edge, the $a$-th frequency is at least $c_\alpha\sqrt a$.

These statements exclude the much more collapsed progression with spacing
$o(1/r)$.  They do **not** exclude the shrinking-theta scale of Note 1693,
whose spacing is exactly $1/r$.  In fact, for badly approximable alpha a
positive proportion of the sorted gaps can equal a best-approximation gap of
order $1/r$ along an infinite sequence of boxes.

Most importantly, the lower-edge growth only gives an HCIZ transport energy
of order $d^{3/2}$ on the hard-edge depth profile isolated in Note 1692.  The
unfavourable cross free energy is of order $d^2$.  Thus the presently provable
arithmetic anti-collapse is quantitatively insufficient to repair the block
translation.

## 2. Separation: three distinct Diophantine regimes

After interchanging the two coordinates and scaling the whole frequency set,
one may assume $0<\alpha<1$.  A nonzero difference is

\[
 p+q\alpha,\qquad |p|,|q|<r.                                \tag{2.1}
\]

If $\alpha$ is badly approximable, then

\[
 |p+q\alpha|\ge \frac{c_\alpha}{|q|}
 \ge\frac{c_\alpha}{r}.                                    \tag{2.2}
\]

For an algebraic irrational, Roth gives, for every $\epsilon>0$,

\[
 |p+q\alpha|\ge c_{\alpha,\epsilon}r^{-1-\epsilon}.         \tag{2.3}
\]

The constant in (2.3) is ineffective.  The elementary effective Liouville
bound for algebraic degree $\nu$ is only

\[
 |p+q\alpha|\ge c_\alpha r^{-(\nu-1)}.                      \tag{2.4}
\]

These cases must not be merged.  Quadratic irrationals are badly
approximable, but a general algebraic irrational is not known to have bounded
continued-fraction coefficients.  Roth improves the exponent in (2.4), not
to an effective $c/r$ bound.

There is a further distinction for the logarithmic ratio occurring in the
motivating example.  The number $\log2/\log3$ is irrational and cannot be
algebraic irrational by Gelfond--Schneider, hence it is transcendental.  Roth
does not apply to it.  An effective Baker lower bound for
$p\log3+q\log2$ gives a power $r^{-C}$ separation, but not the badly
approximable exponent $1/r$.  Any use of the first line below for this ratio
would therefore be an additional unproved Diophantine hypothesis.

If the sorted frequencies are
$\gamma_1<\cdots<\gamma_d$, (2.2)--(2.4) immediately imply for every
consecutive $k$-block

\[
 \gamma_{a+k-1}-\gamma_a\ge
 \begin{cases}
  c_\alpha(k-1)/r,&\alpha\text{ badly approximable},\\
  c_{\alpha,\epsilon}(k-1)r^{-1-\epsilon},
       &\alpha\text{ algebraic, by Roth},\\
  c_\alpha(k-1)r^{-(\nu-1)},&\text{effective Liouville}.
 \end{cases}                                                 \tag{2.5}
\]

The first line has the same scale as a progression of step $1/r$.

## 3. No stronger uniform block span is possible

The total frequency range is

\[
 L_r=(1+\alpha)(r-1)=O_\alpha(r).                            \tag{3.1}
\]

For any increasing sequence in an interval of length $L_r$,

\[
 \sum_{a=1}^{d-k}(\gamma_{a+k}-\gamma_a)\le kL_r.           \tag{3.2}
\]

Consequently, for $k\le d/2$, some consecutive $k+1$-block has span

\[
 \gamma_{a+k}-\gamma_a\le C_\alpha\frac{k}{r}.              \tag{3.3}
\]

For badly approximable $\alpha$, (2.5) and (3.3) match up to constants.
Thus no theorem valid for **every** subblock can replace $k/r$ by a larger
power-scale lower bound.

There is stronger anti-collapse only at the extreme edge.  The number of grid
points in $[0,L]$ is at most

\[
 (\lfloor L\rfloor+1)
 (\lfloor L/\alpha\rfloor+1)\le C_\alpha(L+1)^2.            \tag{3.4}
\]

Hence

\[
 \boxed{\gamma_a\ge c_\alpha\sqrt a-C_\alpha.}             \tag{3.5}
\]

This square-root edge law, rather than the minimum gap, is the strongest
elementary distributional improvement supplied by the quadrant geometry.

## 4. Badly approximable grids have macroscopically repeated small gaps

The grid is not merely compatible with the $1/r$ scale on average.  Let
$p_n/q_n$ be convergents of a badly approximable $0<\alpha<1$.  Bounded
partial quotients give a constant $\kappa_\alpha>0$ such that one can choose

\[
 q_n<r_n<(1+\kappa_\alpha)q_n<q_{n+1}.                      \tag{4.1}
\]

The displacement $(-p_n,q_n)$ occurs inside the $r_n$-box

\[
 (r_n-p_n)(r_n-q_n)\gg_\alpha r_n^2                         \tag{4.2}
\]

times, and every such pair has gap

\[
 |q_n\alpha-p_n|\asymp_\alpha r_n^{-1}.                    \tag{4.3}
\]

Because $q_n$ is a best denominator below $q_{n+1}$, this is a minimum
positive grid difference in the box.  No third grid point can lie strictly
between either pair, so all pairs in (4.2) are adjacent in the sorted list.
Thus a positive proportion of all $d=r_n^2$ gaps are of order $1/r_n$ along
this subsequence.

This is a direct obstruction to any proposed gap-hierarchy theorem asserting
that only $o(d)$ adjacent gaps can live at the shrinking-theta scale.  For
general algebraic irrational alpha, Roth alone does not give the bounded
continued-fraction ratios needed for the positive-proportion statement.

## 5. The HCIZ energy supplied by the grid

Let $w_1\ge\cdots\ge w_k\ge0$ be the upward logarithmic displacements of a
hard-edge block.  The HCIZ logarithmic gradient belongs to the permutahedron
generated by $(\gamma_1,\ldots,\gamma_d)$.  Rearrangement therefore gives

\[
 \log H(\mathbf t+\mathbf w)-\log H(\mathbf t)
 \ge\sum_{a=1}^k\gamma_a w_a.                               \tag{5.1}
\]

Using (3.5), the universal grid penalty is at least

\[
 c_\alpha\sum_{a=1}^k\sqrt a\,w_a-C_\alpha\sum_{a=1}^kw_a. \tag{5.2}
\]

This looks stronger than a minimum-gap estimate, but its scale is still too
small.  The exact Gamma moments of Note 1692 have the characteristic ordered
depth profile

\[
 w_a\asymp\frac{q}{a},\qquad q=d-k.                          \tag{5.3}
\]

Substitution into the positive term of (5.2) gives

\[
 \sum_{a=1}^k\sqrt a\,\frac q a
 \asymp q\sqrt k.                                            \tag{5.4}
\]

For a balanced block $k\asymp q\asymp d=r^2$, this is only

\[
 \boxed{q\sqrt k=\Theta(d^{3/2})=\Theta(r^3),}              \tag{5.5}
\]

whereas the cross partition ratio in Note 1692 is $e^{\Theta(kq)}=
e^{\Theta(d^2)}$.  Even granting the sharp edge counting law, the gap between
the two exponents is a factor $\sqrt d$.

Equation (5.5) is a scale audit, not a proof that the HCIZ term always has
exactly this size.  It proves that the universal lower bound obtainable from
grid edge distribution and Schur--Horn rearrangement cannot furnish the
required $\Omega(d^2)$ penalty on the relevant depth profile.

## 6. Consequence for the shrinking-theta warning

The actual two-dimensional grid differs from a uniform progression at its
extreme edge, but not enough for the present transport argument:

* bulk $k$-block spans can be $O(k/r)$;
* badly approximable grids have a positive density of adjacent
  $\Theta(1/r)$ gaps along a subsequence;
* the square-root lower-edge law supplies only $O(d^{3/2})$ HCIZ energy on
  the Gamma depth profile.

Therefore the arithmetic grid does not presently exclude the mechanism
behind Note 1693.  A successful proof must exploit more than sorted-frequency
anti-collapse: for example the exact two-index labeling before sorting, a
global Pluecker/determinant identity, or a transport which does not pay the
quadratic cross partition ratio.

`tools/check-two-dimensional-frequency-anticollapse.py` verifies finite
sorted grids for a quadratic badly approximable alpha and a cubic algebraic
alpha, the block-span averaging identity, the repeated convergent gap
phenomenon for the golden-ratio conjugate, the square-root edge scale, and the
$d^{3/2}$ HCIZ proxy.
