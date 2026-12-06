# Note 1915. The full-tail monomial block is STP but the Chebyshev interface has checkerboard cancellation

## 1. Extending the Laguerre bound through every one-sided tail row

For the Catalan packet

\[
 (n,b,q,g,h,L,C)=(48,7,4,4,2,59,63)N,
\]

the largest Chebyshev degree in the asymmetric row interval is

\[
 d_{\max}=n-1-g=44N-1.
\]

After replacing the Chebyshev rows by their monomial rows
\[
 R_d(t)=(1-t)^ht^{C-1-d},
\]
the smallest moment shift is therefore

\[
 a_*=C-1-d_{\max}=19N.                                \tag{1.1}
\]

Apply the Laguerre-kernel estimate of Note 1914 with

\[
 q\ge19N,\qquad G=44N-1,\qquad h=2N.
\]

At \(N=1\), use \(e<3\), \(e^{4.3}<74\), and the hockey-stick identity:

\[
\begin{aligned}
 \eta_{43,2}(19)
 &\le {3\cdot2!\cdot74\over22!}
       \sum_{k=0}^{43}\binom{19+k}{k}\\
 &= {444\binom{63}{20}\over22!}
 <0.00533<1.                                           \tag{1.2}
\end{aligned}
\]

For \(N\ge2\),

\[
\begin{aligned}
 \eta_{44N-1,2N}(19N)
 &\le {300\cdot44N\cdot2^{63N-1}\over(19N+1)!}\\
 &<5.6\cdot10^{-5}<1                                  \tag{1.3}
\end{aligned}
\]

at \(N=2\), and the displayed upper bound decreases thereafter.  Indeed,
its consecutive-scale ratio is

\[
 {N+1\over N}\,{2^{63}\over
  \prod_{j=2}^{20}(19N+j)}<1\qquad(N\ge2).             \tag{1.4}
\]

The even shifts are positive Gram forms and the odd shifts satisfy
(1.2)--(1.3).  The solid-minor criterion now gives

\[
 \boxed{
 \bigl(G_{2N}(19N+i+j)\bigr)_{
 0\le i\le44N-1,\ 0\le j\le59N-1}
 \text{ is strictly totally positive}.}               \tag{1.5}
\]

Thus the compact negative interval is no longer an obstruction anywhere
in the full asymmetric row packet.

## 2. Absolute Chebyshev coefficient arrays are totally nonnegative

Split degrees by parity.  For \(\epsilon\in\{0,1\}\), define

\[
 u^{(\epsilon)}_{r,k}
 =\left|[x^{2k+\epsilon}]U_{2r+\epsilon}(x)\right|
 =2^{2k+\epsilon}\binom{r+k+\epsilon}{r-k}.            \tag{2.1}
\]

Its \(k\)-th column has generating function

\[
 \sum_{r\ge k}u^{(\epsilon)}_{r,k}z^r
 ={2^\epsilon\over(1-z)^{\epsilon+1}}
  \left({4z\over(1-z)^2}\right)^k.                    \tag{2.2}
\]

The analogous absolute coefficient array for \(T_{2r+\epsilon}\) has

\[
 g_{T,\epsilon}(z)
 =2^{\epsilon-1}{1+z\over(1-z)^{\epsilon+1}},\qquad
 f(z)={4z\over(1-z)^2},                               \tag{2.3}
\]

apart from the correction \(+1/2\) to the \((0,0)\) entry in the even
\(T\)-block.

All the series in (2.2)--(2.3) are Pólya-frequency series by the
Schoenberg--Edrei product form.  The Chen--Wang criterion therefore makes
both parity blocks totally nonnegative; the positive corner correction
preserves that property.  Equivalently, after the checkerboard row and
column signs are removed, the \(T\)- and \(U\)-coefficient arrays are
planar-network matrices.

For the criterion, see Xi Chen and Yi Wang, *Notes on the total positivity
of Riordan arrays*, Linear Algebra Appl. 569 (2019), 156--161,
https://doi.org/10.1016/j.laa.2019.01.015.

## 3. Why this still does not close the asymmetric packet

For a nonzero Chebyshev coefficient,

\[
 \operatorname {sgn}[x^e]T_d(x)
 =\operatorname {sgn}[x^e]U_d(x)
 =(-1)^{(d-e)/2}.                                     \tag{3.1}
\]

Within a parity block this sign factors as a row sign times a column
sign.  But the intermediate-degree column sign depends on the
Cauchy--Binet set.  The monomial moment minor has its own endpoint and
row-reversal sign, and the two do not cancel uniformly.

The smallest exact witnesses already occur for two rows.  In the
\(T\)-channel take row degrees \(\{0,3\}\) and Taylor columns
\(\{0,1\}\); in the \(U\)-channel take degrees \(\{1,4\}\) and the same
Taylor columns.  In each case the nonzero Cauchy--Binet summands through
the monomial degrees occur with both signs.  Hence total nonnegativity of
the absolute Chebyshev array plus strict total positivity of (1.5) does
not by itself prevent cancellation.

The exact ledger for the full tail packet is therefore:

1. every monomial \(A\)-moment minor is strictly positive after its
   explicit endpoint sign;
2. every absolute Chebyshev connection minor is nonnegative;
3. the remaining obstruction is only the checkerboard sign interaction
   in their Cauchy--Binet convolution;
4. the reflection core avoids that interaction because its degree set is
   downward closed, which is why Note 1914 closes it.

The next lemma must control that signed convolution, or else the
parameter search should use a centred packet where no one-sided tail
exists.

Run

    python tools/check-note1915-full-tail-chebyshev-interface.py

