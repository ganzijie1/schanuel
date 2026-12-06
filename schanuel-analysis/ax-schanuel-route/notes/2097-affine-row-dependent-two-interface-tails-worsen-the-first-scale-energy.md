# Note 2097. Affine row-dependent two-interface tails worsen the first-scale energy

## 1. Surviving packet after Note 2096

Note 2096 excludes, at the first two scales, the simplest positive-density
packet in which every row uses the same two-jump phase.  The nearest
deformation that retains the proved reflected-core divisor is

\[
 \eta_{r,m}=\operatorname{sgn}
 \bigl((m-M_1(r))(m-M_2(r))\bigr),\qquad M_1(r)<M_2(r). \tag{1.1}
\]

On the reflection core (0\le r\le2g), both interfaces are held fixed.
On the remaining tail rows they are interpolated affinely.  The common core
therefore still contributes the coefficientwise (2^{g^2}) divisor, while
the tail is free to move with the row variable.

Every entry still uses the exact functional

\[
 \Lambda_{e+\pi}(R)
 ={\pi\over e}\int_{-\infty}^0R(x)e^x\,dx
 +\left(1+{\pi\over e}\right)\int_0^1R(x)e^x\,dx,    \tag{1.2}
\]

and the exact row kernel

\[
 \sum_{m=0}^{L-1}\eta_{r,m}z^m
 ={1-2z^{M_1(r)}+2z^{M_2(r)}-z^L\over1-z}.          \tag{1.3}
\]

No approximate moment or omitted endpoint is used.

## 2. Structured first-scale test

At

\[
 (n,g,L,b,q,h)=(48,4,59,7,4,2),                     \tag{2.1}
\]

four common-core pairs were used:

\[
 (0.1,0.2),\quad(0.2,0.3),\quad(0.3,0.5),\quad
 (0.4,0.6),                                           \tag{2.2}
\]

where densities are rounded to integer cutoffs.  For each core, the tail
was assigned eight laws:

1. constant baseline;
2. parallel translation to the right;
3. the reversed parallel translation;
4. symmetric widening;
5. symmetric narrowing;
6. widening with the left interface fixed;
7. widening with the right interface fixed;
8. an opposed right-moving pair.

This gives 32 packets, of which 28 have genuinely row-dependent tails.
Exact rational prefix sums were retained at 49 required cutoffs, followed by
1536-bit Arb determinant evaluation.  All 32 determinants are certified
nonzero; no ball contains zero.

## 3. Result

The global minimum is the unchanged constant baseline

\[
 \boxed{
 \mathcal E_{48}^{\rm base}
 =5.5889009254227825835\ldots>0 .}                   \tag{3.1}
\]

Among all genuinely moving tails, the best is the right-interface-fixed
widening law with core ((0.1,0.2)), tail start ((0.7,0.8)), and tail end
((0.1,0.8)):

\[
 \boxed{
 \mathcal E_{48}^{\rm moving}
 =7.3370690064059523680\ldots>0 .}                   \tag{3.2}
\]

Thus even the best tested moving law pays

\[
 \mathcal E_{48}^{\rm moving}-\mathcal E_{48}^{\rm base}
 =1.7481680809831697845\ldots .                      \tag{3.3}
\]

The raw determinant terms are respectively

\[
 3.64255651700065532498\ldots,qquad
 5.39072459798382510948\ldots,                       \tag{3.4}
\]

so the deterioration occurs at the real place.  Both packets have the same
beta-denominator charge and core-content credit.

## 4. Interpretation

This is a finite no-go, not an all-order theorem.  It does, however, remove
the immediate hypothesis that merely letting two interfaces drift affinely
with the tail row will unlock the signed Andreief cancellation.  Every
tested translation, reversal, widening, and narrowing law is substantially
worse than leaving the tail phase constant.

The next useful step is not a denser grid of affine endpoints.  One must
derive the interface law from the limiting logarithmic-energy problem.  In
scaled variables (u=(r-g)/n), (v=m/n), the desired phase boundary should
be a level set of the signed row potential,

\[
 \Phi(u,v)=0,                                          \tag{4.1}
\]

with the two branches (v=M_1(u)/n,M_2(u)/n) satisfying the Euler--Lagrange
stationarity equations of the two-sheet row determinant.  Such branches
will generally be nonlinear.  Only after obtaining them should another
large exact determinant be evaluated.

The alternative is an integer phase polynomial with coefficients beyond
(\{\pm1\}), but that path first requires a replacement for the universal
(2^{g^2}) content theorem.

## 5. Reproducibility

Run

```text
python tools/explore-note2097-row-dependent-two-interface-tail.py --bits 1536
python tools/check-note2097-row-dependent-two-interface-tail.py
```

The explorer builds all endpoint moments and beta weights in
(\mathbf Q), then evaluates only (e+\pi) and the determinant in ball
arithmetic.  The checker audits the charged-energy comparison.
