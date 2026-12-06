# The original Catalan ratios do not yet give a negative \(e+\pi\) energy

## 1. The exact ratio packet

The formal Catalan construction uses

\[
 (n,b,q,g,h,L,C,H)=(48,7,4,4,2,59,63,65)N.            \tag{1.1}
\]

These parameters satisfy \(L=n+b+q\) and \(C=L+g\), exactly as in the
finite mixed-kernel lift of Notes 1895--1909.  Since \(g/n=1/12\), the row
interval is highly asymmetric.  Reflection supplies \(g\) pairs and the
centre, so the crossed split determinant has

\[
 s^{g+1}\mid\Delta_N(s),\qquad
 \deg\Delta_N\le n-g.                                  \tag{1.2}
\]

At \(N=1\), exact interpolation gives equality in the degree bound:

\[
                         \deg\Delta_1=44.               \tag{1.3}
\]

## 2. Column-cleared numerical energy

For every beta column, clear the exact least common denominator of both
the \(V\)- and shifted \(W\)-features.  At \(s=e+\pi\), high-precision
determinants give

\[
\begin{array}{c|c|c|c}
N&n&n^{-2}\log|\Delta_N^{\rm raw}(s)|&
 n^{-2}\log|\Delta_N^{\rm column\text{-}cleared}(s)|\\ \hline
1&48&3.159456885930187&5.110614816439537\\
2&96&4.065743613434718&6.010970463638445.
\end{array}                                             \tag{2.1}
\]

Thus the original Catalan ratios do not automatically produce real-place
smallness for the endpoint \(e+\pi\) kernel.  The positive growth includes
large factorial content, so (2.1) alone is not an asymptotic no-go.

## 3. Exact primitive audit at the first scale

For \(N=1\), reconstruct the complete integer polynomial from its values
using exact FLINT determinants and Newton interpolation.  The content of
the column-cleared polynomial has \(6611\) bits.  After dividing by this
*actual complete content*, not merely a proved lower bound, one still gets

\[
 {1\over48^2}\log
 \left|{\Delta_1^{\rm column\text{-}cleared}(e+\pi)
             \over\operatorname {cont}\Delta_1}\right|
 =3.121962579157530\ldots>0.                            \tag{3.1}
\]

So the first scale remains far from a negative primitive window.  An exact
\(N=2\) interpolation by 89 determinants of size \(96\) did not finish in
the five-minute diagnostic limit; no conclusion is inferred from that
timeout.

## 4. Consequence for the route

The arithmetic mechanism remains nontrivial: Note 1909 kills the worst
beta allocation, and Note 1911 proves an all-order factorial--Vandermonde
divisor for the \(D\) channel.  But the real-place side cannot simply reuse
the Catalan parameter ratios.  The next search must vary the two feature
weights and the ratios \((b,q,g,h)/n\), while charging the exact paired-minor
content.  A candidate is viable only if its primitive energy becomes
strictly negative on increasing scales.

Run

    python tools/scan-catalan-e-pi-cleared-energy.py --max-scale 1 --exact-content
    python tools/scan-catalan-e-pi-cleared-energy.py --max-scale 2

to reproduce (2.1)--(3.1).
