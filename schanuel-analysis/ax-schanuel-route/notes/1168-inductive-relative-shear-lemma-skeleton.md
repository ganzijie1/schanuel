# Inductive skeleton for the relative-shear packet lemma

The (s=5) packet audit makes the remaining local statement precise.  The
intrinsic active chart splits into packets

\[
Q_0,Q_1,\ldots,Q_{s-1},\ A, B, E_1,\ldots,E_{s-1},
\]

with sizes (2j+1,2s,3s,2(s-j)), respectively.  The cumulative sizes are
the exact square/transition sequence printed by
`tools/check-active-transition-packets.py`.

## 1. Proposed induction

Filter columns by the packet order above and rows by the corresponding
deficit order.  Assume that the first (N-1) packet blocks have already been
lifted to exact Toeplitz columns.  For the (N)-th block, perform the
relative Bernoulli shear

\[
R_{w,v}(J)=\left(\frac{e^J-1}{J}\right)^{w-v}.
\]

The support law

\[
\ell-k=\left\lfloor\frac{\varepsilon+j}{2}\right\rfloor,
\qquad
\varepsilon'\equiv\varepsilon+j\pmod2
\]

places every positive excess in a later Ferrers block, except for the single
within-block (j=1,\varepsilon=0) shear.  Therefore the associated-graded
diagonal of the new block is

\[
U_{v,m}(I_2\otimes G_{q,m}),
\qquad m=\min(k,2q+1),
\]

where (U_{v,m}) is unipotent and the local blocks of (G_{q,m}) have
determinant (\pm1).  This proves the new block is an isomorphism in the
associated graded category.

## 2. Exact lifting issue

Associated-graded invertibility alone does not imply that the specialized
finite Toeplitz minor is nonzero: higher convolution terms can change its
value, as demonstrated by the non-model page-two factor in Note 1135.  The
induction therefore needs one additional scalar lemma for each packet:

> **Packet lifting lemma.** After the prescribed lower pivot chart is fixed,
> the exact packet border has a nonzero coefficient at its least filtration
> degree, and all terms of that degree come from the displayed
> (U_{v,m}(I_2\otimes G_{q,m})) block.

If this holds, the exact determinant is nonzero by filtration separation, and
the relative-shear packet lemma follows by induction.  If distinct terms of
the same least degree can occur, one must instead prove their signed sum is
nonzero; the page-two computation shows that the sum need not equal the
reciprocal-factorial model value.

## 3. Current evidence

The support and unipotent-block part has been checked symbolically through
all (s=5) levels and selected (s=6,7) levels.  The full local obstruction
recursion passes through (s=5) over finite fields.  What remains is exactly
the packet lifting lemma, not another dimension count.

