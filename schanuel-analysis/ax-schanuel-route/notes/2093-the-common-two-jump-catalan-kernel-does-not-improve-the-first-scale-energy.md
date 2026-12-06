# Note 2093. The common two-jump Catalan kernel does not improve the first-scale energy

## 1. Exact two-jump kernel

Let (z=xy), (0<M_1<M_2<L), and put

\[
 \eta_m=\begin{cases}
 +1,&m<M_1,\\
 -1,&M_1\le m<M_2,\\
 +1,&M_2\le m<L.
 \end{cases}
\]

Then the signed geometric kernel is exactly

\[
 \boxed{
 \sum_{m=0}^{L-1}\eta_mz^m
 ={1-2z^{M_1}+2z^{M_2}-z^L\over1-z}.}              \tag{1.1}
\]

Thus this is the smallest extension of Note 2075 having two genuine
interior interfaces.  It preserves the common reflected-core mask and hence
the proved (2^{g^2}) content credit.  No asymptotic or discarded endpoint
is used in (1.1).

## 2. The exact first Catalan ratio

At

\[
 (n,g,L,b,q,h,C)=(48,4,59,7,4,2,63),                \tag{2.1}
\]

use the same two-full-functional packet and exact mixed functional as in
Note 2086,

\[
 \Lambda_S(R)=SA(R)-B(R),\qquad S=e+\pi.             \tag{2.2}
\]

The two-jump sign is applied commonly to every row.  Every endpoint moment
and beta weight is formed in (mathbf Q).  Only the substitution (S=e+\pi)
and the final determinant use Arb ball arithmetic.  The normalized score is

\[
 \mathcal E_{48}^{(2)}={1\over48^2}
 \left(\log|\det C_{48}(e+\pi)|+
       \log\mathscr D_{48}-4^2\log2\right).          \tag{2.3}
\]

An exhaustive 1536-bit scan of all (1653) pairs finds (1590) whose
determinants are certified nonzero.  Every one of these has positive score.
The minimum is

\[
 \boxed{(M_1,M_2)=(1,3),\qquad
 \mathcal E_{48}^{(2)}=
 5.2975978474052563002149383119\ldots>0.}            \tag{2.4}
\]

This is slightly worse than the best one-jump score from Note 2086,
(5.29357202623209\ldots).  The complete denominator contribution remains

\[
 {\log\mathscr D_{48}\over48^2}
 =1.9511579305093491007\ldots.                       \tag{2.5}
\]

## 3. Why all width-one packets are exactly singular

The constant-sign adjacent packet has rank at most

\[
 n-g+2                                                        \tag{3.1}
\]

by Note 2063.  Reversing the sign at one Taylor feature changes the matrix by
one outer product, hence raises rank by at most one.  Therefore a two-jump
packet with (M_2=M_1+1) satisfies

\[
 \operatorname {rank}C\le n-g+3.                    \tag{3.2}
\]

For (n=48,g=4), this is at most (47), so all 57 width-one candidates
are identically singular, independently of the value of (S).  This
explains most of the 63 candidates not separated from zero by the ball scan.
The other six are the near-complement boundary pairs

\[
 (1,56),(1,57),(1,58),(2,57),(2,58),(3,58),          \tag{3.3}
\]

and are recorded only as unresolved by this real-place computation; no
nonvanishing claim is made for them.

More generally, changing signs on a set of (w) features is a rank at most
(w) update.  Consequently a phase packet cannot repair a constant-mask
defect until it pays for enough independent feature positions.  The first
full-rank width in this family is two, but that width does not create small
archimedean value.

## 4. Consequence

The exact mixed-kernel route is not disproved.  What is excluded is the
literal common two-jump realization at the first Catalan scale: its second
interface does not improve the already positive one-jump ledger.  The next
useful experiment must change a structural parameter, not add more searches
over the same box.  The nearest remaining choices are:

1. fixed-positive-density two-jump packets at (N=2,3), testing scale
   trend rather than endpoint optimization;
2. a row-dependent two-interface tail coupled to the common reflected core;
3. a short phase polynomial whose coefficients are not restricted to
   ({\pm1}), together with a new content theorem.

Only after a negative real/content score appears is it efficient to return
to the open same-prime (p^2) block-companion lifting theorem.

## 5. Reproducibility

Run

```text
python tools/explore-note2093-two-jump-actual-ratios.py --bits 1536
python tools/check-note2093-two-jump-actual-ratios.py
```

The exhaustive program reports every certified candidate and every
unresolved pair.  The checker verifies (1.1), the rank-one defect bound, and
the best score independently at high precision.

