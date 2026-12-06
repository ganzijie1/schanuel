# Note 2096. The fixed-density common two-jump packet rises at the second scale

## 1. Exact object

Put (S=e+\pi) and

\[
 \Lambda_S(R)=S A(R)-B(R),\qquad
 A(R)=e^{-1}\int_{-\infty}^1R(x)e^x\,dx,\quad
 B(R)=\int_{-\infty}^0R(x)e^x\,dx .                 \tag{1.1}
\]

At (S=e+\pi), this is the exact positive mixed measure

\[
 d\nu_S(x)={\pi\over e}1_{(-\infty,0]}e^x\,dx
 +\left(1+{\pi\over e}\right)1_{[0,1]}e^x\,dx .     \tag{1.2}
\]

For (0<M_1<M_2<L), the common two-jump phase is

\[
 \eta_m=\begin{cases}
 1,&m<M_1,\\
 -1,&M_1\le m<M_2,\\
 1,&M_2\le m<L,
 \end{cases}
\]

and its kernel identity is exact:

\[
 \sum_{m=0}^{L-1}\eta_m z^m
 ={1-2z^{M_1}+2z^{M_2}-z^L\over1-z}.                \tag{1.3}
\]

The same phase is used on every row of the two-full-functional Catalan
packet.  It therefore preserves the reflected-core coefficientwise divisor
(2^{g^2}).  Every endpoint moment and beta coefficient is constructed in
\(\mathbf Q\); only the final substitution (S=e+\pi) is evaluated by
Arb ball arithmetic.

The charged score is

\[
 \mathcal E_N(M_1,M_2)=\frac{1}{n^2}
 \left(\log|\det C_N(e+\pi)|+\log\mathscr D_N-g^2\log2\right), \tag{1.4}
\]

where

\[
 (n,g,L,b,q,h)=(48N,4N,59N,7N,4N,2N).              \tag{1.5}
\]

A negative limiting value would be sufficient for the real/content part of
MKAS.  A positive finite value is only reconnaissance.

## 2. Strict fixed-density experiment

For each (N\in\{1,2\}), take

\[
 (M_1,M_2)=\bigl(\operatorname{round}(aL/10),
                        \operatorname{round}(bL/10)\bigr),
 \qquad 1\le a<b\le9.                                \tag{2.1}
\]

This gives 36 common two-jump packets at each scale.  The computation uses
exact rational prefix sums.  At (N=2), 4096-bit balls certify every one of
the 36 determinants as nonzero; there are no unresolved intervals.

At (N=1), the minimum is

\[
 \boxed{
 (a,b)=(1,2),\quad(M_1,M_2)=(6,12),\quad
 \mathcal E_1=5.5889009254227825832\ldots>0 .}       \tag{2.2}
\]

The denominator contribution is

\[
 {\log\mathscr D_{48}\over48^2}
 =1.9511579305093498\ldots .                         \tag{2.3}
\]

At (N=2), the minimum is

\[
 \boxed{
 (a,b)=(2,3),\quad(M_1,M_2)=(24,35),\quad
 \mathcal E_2=6.6169930080197823494\ldots>0 .}       \tag{2.4}
\]

The denominator contribution has already stabilized slightly downward:

\[
 {\log\mathscr D_{96}\over96^2}
 =1.9452268502037258\ldots .                         \tag{2.5}
\]

For the same density pair ((a,b)=(2,3)), the score moves from

\[
 5.6224945908204338518\ldots
 \quad\hbox{to}\quad
 6.6169930080197823494\ldots .                       \tag{2.6}
\]

Thus the rise is not caused merely by the minimizing grid point changing.
It comes from the real determinant term: the small decrease in denominator
cost is far too weak to offset it.

## 3. Computational integrity

The original implementation cached all (L+1) exact cutoffs for every row.
For the fixed-density grid only 18 distinct cutoffs are used.  The new
selected-cut cache forms the same rational prefixes but retains only those
18 rows.  At (N=2), its 4096-bit outputs agree with the original full-cache
calculation in every displayed digit and differ only in the harmless radius
of the enclosing balls.  Memory use drops by roughly the unused-cutoff
factor.

This optimization changes no kernel, row, beta weight, denominator, or
content credit.

## 4. Consequence and surviving deformation

This is not an all-order theorem and does not rule out the Catalan route.
It is a strict two-scale no-go for the lowest-complexity positive-density
extension in which every row shares the same two interfaces.  The scale
trend is strongly in the wrong direction:

\[
 \min\mathcal E_2-\min\mathcal E_1
 =1.0280920825969997\ldots .                          \tag{4.1}
\]

The next packet should therefore change the row geometry, not refine the
same ((M_1,M_2))-grid.  The nearest unexcluded law is

\[
 \eta_{r,m}=\operatorname{sgn}
 \bigl((m-M_1(r))(m-M_2(r))\bigr),                  \tag{4.2}
\]

with a common phase on the reflected core (0\le r\le2g), but affine or
piecewise-algebraic interfaces (M_1(r),M_2(r)) on the tail.  This retains
the proved (2^{g^2}) core divisor while allowing the two zeros to track
both saddle variables of the signed Andreief integral.  Only if that family
produces negative charged energy should the already-developed (p^2)
finite-place lifting be resumed.

## 5. Reproducibility

Run

```text
python tools/explore-note2096-two-jump-scale-trend.py --scale 1 --bits 2048
python tools/explore-note2096-two-jump-scale-trend.py --scale 2 --bits 4096
python tools/check-note2096-two-jump-scale-trend.py
```

The explorer constructs the rational endpoint and beta data exactly and
uses ball arithmetic only for (e+\pi) and the determinant.  The checker
audits the normalized score ledger and the reported two-scale inequalities.
