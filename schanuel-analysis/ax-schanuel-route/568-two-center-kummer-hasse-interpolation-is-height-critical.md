# Two-center Kummer--Hasse interpolation is height-critical

## Status

`EXACT TWO-CENTER DETERMINANT / EXACT HEIGHT LEDGER / NO RESIDUAL-DEPENDENT
SURPLUS`.

Note 567 places the ternary wedge residual in a genuine arithmetic Kummer
G-connection. This note tests the smallest possible bridge between an
algebraic arithmetic center `z` and the selected transcendental zero `b_0`.
The complete Hasse determinant is exactly a power of the center distance.
If both centers are algebraic, the adelic height identity pays for that
power exactly. If the target remains `b_0`, there is no number-field fibre
on which to take a norm.

Kummer multiplication and an external multilevel theta block can multiply
this determinant by large scalars. After the full comparison factor is
removed, their net contribution is zero. Neither operation produces a
congruence on the simple wedge residual itself.

## 1. Exact two-center Hasse determinant

Choose an algebraic local coordinate `t` at an ordinary algebraic point of
the cofactor curve. For a center `c`, let

\[
 \mathcal H_c^{(j)}f=[T^j]f(c+T)                       \tag{1.1}
\]

be the `j`-th Hasse derivative. For positive integers `m,n`, put `N=m+n`
and form the complete evaluation matrix

\[
 E_{m,n}(z,w)=
 \left(
   \mathcal H_c^{(j)}t^k
 \right)_{\substack{(c,j)=(z,0),\ldots,(z,m-1),
                              (w,0),\ldots,(w,n-1)\\
                         0\le k<N}}.                    \tag{1.2}
\]

Since

\[
 \mathcal H_c^{(j)}t^k=\binom{k}{j}c^{k-j},             \tag{1.3}
\]

this matrix is integral in Hasse normalization.

### Proposition 1.1

\[
                         \boxed{
 \det E_{m,n}(z,w)=(w-z)^{mn}.}                         \tag{1.4}
\]

Proof. Both sides have total degree `mn`. When `w=z`, the two jet packets
overlap. Successively subtracting the `z`-Taylor rows from the `w`-Taylor
rows shows divisibility by `(w-z)^(mn)`. The coefficient is one by taking
the product of the diagonal pivots after changing from monomials to the
Newton--Hermite basis

\[
 1,(t-z),\ldots,(t-z)^{m-1},
 (t-z)^m,(t-z)^m(t-w),\ldots,(t-z)^m(t-w)^{n-1}.
\]

Hasse derivatives introduce no factorial. This proves (1.4). The exact
checker `check-note568-two-center-hasse.py` verifies (1.4) symbolically for
all `1<=m,n<=4`.

The minimal matrix is

\[
 E_{1,1}(z,w)=
 \begin{pmatrix}1&z\\1&w\end{pmatrix},
 \qquad \det E_{1,1}=w-z.                               \tag{1.5}
\]

Thus even the smallest two-center bridge already contains the entire
distance obstruction.

## 2. Exact denominator and height cost

Let `z=a/c` and `w=b/d` lie in a number field, with integral homogeneous
coordinates. Formula (1.4) becomes

\[
 \det E_{m,n}(z,w)
 =\frac{(bc-ad)^{mn}}{(cd)^{mn}}.                       \tag{2.1}
\]

Therefore denominator clearing charges exactly `mn` copies of the
denominators of both centers. In homogeneous metrics, (2.1) is the `mn`-th
power of the chordal distance. The product formula gives the exact identity

\[
 \sum_v n_v\log\delta_v(z,w)^{mn}
 =-mn[F:\mathbb Q]\bigl(h_2(z)+h_2(w)\bigr).           \tag{2.2}
\]

Consequently an order-`mn` small factor at one selected embedding is paid by
the same order-`mn` height and conjugate contribution. Increasing `m`, `n`,
or the number of complete Hasse rows multiplies both sides by the same
energy. There is no strict slope.

For the actual pair `(z,b_0)`, equation (1.4) is still a valid complex
identity,

\[
 \det E_{m,n}(z,b_0)=(b_0-z)^{mn},                      \tag{2.3}
\]

but `b_0` is transcendental and generic over `Qbar`. Equation (2.3) is not
an algebraic number and has no field norm or finite-place divisor. Replacing
`b_0` by an algebraic proxy `w` restores (2.2), and therefore restores the
full height cost at the same time.

This is the exact two-center form of the barrier in Notes 448 and 554. A
selected complex distance is not an adelic gain.

## 3. Inserting the simple Kummer residual

Let `R(t)` be one nonzero scalar coordinate of the ternary wedge residual.
Note 564 gives

\[
 R(b_0)=0,\qquad R'(b_0)\ne0.                            \tag{3.1}
\]

The smallest value determinant is

\[
 \det\begin{pmatrix}1&R(z)\\1&R(b_0)\end{pmatrix}
 =-R(z).                                                 \tag{3.2}
\]

It has only simple selected-center smallness:

\[
 R(z)=R'(b_0)(z-b_0)+O((z-b_0)^2).                      \tag{3.3}
\]

Adding the target first jet produces the minimal Hermite remainder

\[
 \mathcal D_2(z,b_0;R)=
 \det\begin{pmatrix}
 1&z&R(z)\\
 1&b_0&0\\
 0&1&R'(b_0)
 \end{pmatrix}
 =R(z)+(b_0-z)R'(b_0),                                  \tag{3.4}
\]

which is `O((z-b_0)^2)`. Higher target jets similarly cancel more Taylor
terms.

These extra orders are not arithmetic gains. Every target row in (3.4)
contains `b_0` or a target period jet `R^(j)(b_0)`, so the determinant has
no number-field lattice. At the algebraic center `z`, the value `R(z)` is an
algebraic linear form in `1,log Y_1(z),log Y_2(z),log Y_3(z)`, not an
algebraic number in general. Thus neither (3.2) nor (3.4) is eligible for a
number-field product formula.

Replacing all target data by data at an algebraic proxy gives a genuine
G-function Hermite matrix, but then the exact zero (3.1) has been replaced by
selected-sheet smallness. Its complete coordinate part contains the factor
(1.4), and its other conjugates are not small. The selected collision has
not become norm smallness.

## 4. Kummer multiplication does not leave a residual slope

On the logarithm extension, multiplication by an integer `M` acts by

\[
 (1,\ell_1,\ell_2,\ell_3)
 \longmapsto(1,M\ell_1,M\ell_2,M\ell_3).                \tag{4.1}
\]

Its determinant on the rank-four Kummer frame is `M^3`. Symmetric powers
and multilevel Kummer packets produce corresponding powers of `M`. These are
scalars determined by the chosen level, not by the wedge residual.

There are only two ways to apply (4.1) to

\[
 R=V\wedge(\ell-A).                                     \tag{4.2}
\]

1. Scale `A` with `ell`, preserving the selected zero. Then `R` is replaced
   by `MR`; every power of `M` is the comparison coefficient.
2. Keep `A` fixed. Then
   \[
   V\wedge(M\ell-A)=MR+(M-1)V\wedge A,                 \tag{4.3}
   \]
   so the residual and its zero have changed.

At a good prime, the congruence

\[
 [p^k](T)\equiv uT^{p^k}\pmod p                        \tag{4.4}
\]

is centered at the algebraic Kummer identity `T=0`. At the algebraic center
`z`, that identity normalizes `log(Y/Y(z))`; it does not center the wedge
zero at `b_0`. Centering (4.4) at `b_0` would require the missing arithmetic
fibre. Approximating `b_0` by `z` exposes the distance factor of Section 2,
while the derivative `p^k` is again a comparison scalar.

Hence Kummer multiplication gives either the same residual times a paid
scalar, or a different residual. It gives no residual-dependent surplus.

## 5. A multilevel theta block also factors externally

Let `A_k` be an integral theta-level block of rank `r`, and tensor it with
the `N`-dimensional two-center Hasse matrix. Then

\[
 \det(A_k\otimes E_{m,n})
 =\det(A_k)^N(w-z)^{mnr}.                               \tag{5.1}
\]

The theta determinant and the center-distance determinant are separate
principal factors. A positive valuation of `det(A_k)` is part of the
comparison coefficient, while the distance factor is height-critical by
(2.2). Neither factor depends on `R`.

Bordering the tensor product by one residual column changes the determinant
to

\[
 \Delta_k=u_kR                                           \tag{5.2}
\]

when the same-minor identity is exact. By Note 556, every theta, Kummer, and
center-transport factor in `u_k` must be subtracted from the valuation and
global height ledger. Multi-path cancellation can increase `v(u_k)` but
cannot change (5.2) into divisibility of `R`.

A genuine gain would require an integral relation of the form

\[
 q_k(R)\in p^k\mathcal O,
 \qquad q_k(R)=\varepsilon_kR+O(R^2),
 \qquad \varepsilon_k\in\mathcal O^\times,              \tag{5.3}
\]

in one arithmetic fibre containing the selected zero. Standard Kummer
multiplication gives a nonunit derivative `p^k`; an external theta block
changes only `u_k`; and the transcendental center supplies no such fibre.

## 6. Verdict

`PROVED`: the complete two-center Hasse determinant is exactly
`(w-z)^(mn)`. For two algebraic centers its selected distance gain is paid
exactly by denominator, height, and conjugate terms. For the actual
transcendental center `b_0`, it has no arithmetic norm.

`PROVED`: target Hermite rows can raise the analytic vanishing order, but
they insert the nonarithmetic target coordinate and period jets. Algebraic
proxy rows restore the height-critical distance factor and lose exact
vanishing.

`PROVED`: Kummer multiplication and an external multilevel theta block
either change the residual or occur entirely in the comparison scalar.
After that scalar is removed, their effective residual-dependent surplus is
zero.

`OPEN`: a congruence of type (5.3) on a common arithmetic fibre. This is a
new residual-incidence theorem, not a consequence of two-center
Hermite/Hasse interpolation or of the standard Kummer multiplication tower.

