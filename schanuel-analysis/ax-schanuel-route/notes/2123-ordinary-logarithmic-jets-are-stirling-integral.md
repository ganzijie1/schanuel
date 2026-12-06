# Note 2123. Ordinary logarithmic jets are Stirling-integral

## 1. Exact coefficient formula

For the logarithmic G-functions

\[
 L_i(z)=\log(1+c_i z)                                \tag{1.1}
\]

and a multiindex \(\nu\), put

\[
 M_\nu(z)=\prod_{i=1}^nL_i(z)^{\nu_i}.              \tag{1.2}
\]

The signed Stirling numbers of the first kind satisfy

\[
 (\log(1+x))^r
 =r!\sum_{m\ge r}s(m,r){x^m\over m!}.               \tag{1.3}
\]

Consequently

\[
\boxed{
 M_\nu^{(k)}(0)=
 \sum_{\substack{k_1+\cdots+k_n=k\\k_i\ge\nu_i}}
 {k!\over k_1!\cdots k_n!}
 \prod_{i=1}^n
 \bigl(\nu_i!\,s(k_i,\nu_i)c_i^{k_i}\bigr).}         \tag{1.4}
\]

Every factor in (1.4) is integral except for the algebraic parameters
\(c_i\).  In particular,

\[
 M_\nu^{(k)}(0)\in\mathbf Z[c_1,\ldots,c_n].         \tag{1.5}
\]

The factorial denominators visible in Taylor coefficients are exactly
cancelled by ordinary differentiation.

## 2. Algebraic-integral normalization

Let \(K\) contain the \(c_i\), and choose an integer \(q\ge1\) such that

\[
 q c_i\in\mathcal O_K\quad\text{for every }i.        \tag{2.1}
\]

Every monomial in (1.4) has total \(c\)-degree \(k\), hence

\[
\boxed{q^kM_\nu^{(k)}(0)\in\mathcal O_K.}            \tag{2.2}
\]

For any derivative set \(K_d=\{k_1,\ldots,k_N\}\), define

\[
 J_{K_d}=\det\bigl(M_\nu^{(k)}(0)\bigr)_{
 k\in K_d,\ |\nu|\le d}.                             \tag{2.3}
\]

Then

\[
\boxed{
 q^{\,\sum_{k\in K_d}k}J_{K_d}\in\mathcal O_K.}      \tag{2.4}
\]

If the adaptive minor from Note 2122 is nonzero, its field norm is a
nonzero rational integer.  Thus the selected archimedean value obeys the
exact product-formula threshold

\[
 |J_{K_d}|
 \ge q^{-\sum k}
 \prod_{\sigma\ne\mathrm{id}}
 \left|
 \sigma\!\left(q^{\sum k}J_{K_d}\right)
 \right|^{-1}.                                      \tag{2.5}
\]

No lcm or factorial denominator is missing from this ledger.

## 3. The first repaired resonance becomes an integer

For Note 2122's example

\[
 (c_1,c_2)=(2,1),\quad d=2,\quad
 K_d=\{0,1,2,3,4,6\},                               \tag{3.1}
\]

the Taylor-coefficient determinant is \(1/90\).  Passing to ordinary
derivatives multiplies row \(k\) by \(k!\), so

\[
\det\bigl(M_\nu^{(k)}(0)\bigr)
 ={0!1!2!3!4!6!\over90}
 =\boxed{2304=2^8\,3^2}.                            \tag{3.2}
\]

The adaptive Ferrers repair is therefore arithmetically stronger, not
weaker, than the singular consecutive packet.

## 4. Size bound

Formula (1.4) also gives a direct conjugate estimate.  If

\[
 C_\sigma=\max(1,|\sigma(c_1)|,\ldots,|\sigma(c_n)|),
\]

then the elementary bound
\(|s(m,r)|\le m!\) yields, for \(|\nu|\le d\),

\[
 |\sigma(M_\nu^{(k)}(0))|
 \le n^k\,(k!)^2 C_\sigma^k,                         \tag{4.1}
\]

a deliberately coarse but explicit estimate; here
\(\prod_i\nu_i!\le|\nu|!\le k!\) whenever the derivative is nonzero.
Hadamard then bounds every
conjugate determinant in (2.5).  Combining this with
\(k\le C_\beta d^n\) gives a completely explicit, though not yet
competitive, algebraic lower bound for a nonzero adaptive jet minor.

Improving (4.1) with exact Stirling entropy and selecting low-sum
derivative rows is the correct finite-place optimization problem.

## 5. Remaining gap

Notes 2122--2123 now provide:

1. an adaptive nonzero jet minor in \(O(d^n)\) derivative range;
2. exact algebraic integrality after the minimal parameter clearing;
3. a product-formula lower bound.

These facts control the functional packet at \(z=0\).  They still do not
use the hypothetical exact zero

\[
 F(L_1(1),\ldots,L_n(1))=0.                          \tag{5.1}
\]

The next determinant must couple the integral jets at \(0\) to evaluation
at \(1\).  Its real-place decay must beat the conjugate growth in (2.5).
This is now a concrete two-point Hermite interpolation problem.

Run: python tools/check-note2123-stirling-integral-jets.py
