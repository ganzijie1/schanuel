# A congruence-avoidance grid keeps the high quotient section nonzero

## Status

- **THEOREM:** the bounded-conjugate Minkowski centre can be chosen in the
  pinned Airy congruence disk while avoiding the zero locus of the
  three-channel high-quotient packet.
- **THEOREM:** only `O(L)` adjacent candidates are required; after rescaling
  the common denominator, the extra height is `O(log L)` and the selected
  complex displacement remains `O(1/Q)`.
- **CONSEQUENCE:** evaluation at an algebraic centre produces a nonzero
  algebraic Fitting-quotient section to which the product formula applies.
- **OPEN:** write the complete adelic inequality for this section and prove
  compatibility of the sections as `L` tends to infinity.

## 1. Restriction to the common algebraic line

Use the cofactor-etale line of Note 846,

\[
 u=b+sc,
\]

on which both the cofactor ratio and the additive coordinate `x=x_j` are
nonconstant.  Let

\[
 \mathcal G_L=(G_{k,\ell})_{k\ne\ell}
\]

be the six-generator Pluecker packet of Note 842, after pullback to this
line and after clearing the fixed poles of the etale chart.  At least one
component, call it `g_L(s)`, is a nonzero rational function.  Its numerator
has degree

\[
 d_L\le c_mL+c_m.                                         \tag{1.1}
\]

Indeed each `G_(k,ell)` is a nonzero polynomial of degree `O(L)` in the
nonconstant function `x(s)`.  A nonzero polynomial in a nonconstant
characteristic-zero rational function cannot vanish identically.

The same component can be taken after the high-Fitting projection of Note
849: projection is implemented by minors, and the determinantal ideal
identity (2.3) there says that the complete projected packet is nonzero.

## 2. A finite avoidance lemma

### Lemma 2.1

Let `g(s)` be a nonzero rational function whose numerator has degree at most
`d`.  Let `s_0,h` lie in a characteristic-zero field with `h!=0`, and assume
none of the points below is a pole.  Among

\[
 s_j=s_0+jh,\qquad 0\le j\le d,                            \tag{2.1}
\]

at least one satisfies `g(s_j)!=0`.

### Proof

The points in (2.1) are distinct.  A nonzero polynomial of degree at most
`d` cannot have `d+1` distinct roots.  `square`

Fixed poles are avoided by deleting their finitely many indices or by
adding their fixed total degree to `d_L`; this changes only the constant in
(1.1).

## 3. Congruence-pinned candidates

Choose the Minkowski numerator `a_Q` in the fixed coset of Note 805.  Let
`eta` be a fixed element of exact valuation defining the normalized Airy
disk and put

\[
 b_{Q,j}=\frac{a_Q+j\eta c}{Q},
 \qquad 0\le j\le d_L.                                    \tag{3.1}
\]

All candidates belong to the same prescribed finite residue disk provided
`eta c` lies in the fixed congruence ideal.  They lie on the same algebraic
line, and their line parameters form the arithmetic progression required by
Lemma 2.1.  Hence some `j=j(L,Q)` gives

\[
 g_L(b_{Q,j})\ne0.                                        \tag{3.2}
\]

To retain the original approximation radius, start the construction with
denominator

\[
 Q'=Q(d_L+1).                                             \tag{3.3}
\]

Then every candidate has displacement `O(1/Q)` at every archimedean
embedding, while

\[
 h(b_{Q',j})=O(\log Q+log(d_L+1))
 =O(\log Q+log L).                                       \tag{3.4}
\]

The inverse branches of the fixed finite etale map remain in the same
compact sets, so all conjugates and all sheets retain the bounds of Note
773.

## 4. Compatibility with Padé smallness and the Airy metric

The Taylor-transfer choice in Note 774 requires only

\[
 \log Q\gg_m\log L                                      \tag{4.1}
\]

for the packet of Note 842.  Replacing `Q` by `Q'` changes the left side by
`O(log L)` and therefore preserves the estimate.  At the selected candidate
the projected section is simultaneously

1. algebraic and nonzero by (3.2);
2. Padé-small at the selected complex embedding;
3. bounded by its ordinary height at every other embedding; and
4. divisible by the high Airy Fitting ideal at the selected finite place,
   by Note 849.

The additional evaluation-height contribution is at most

\[
 O(\deg g_L\,\log L)=O_m(L\log L),                         \tag{4.2}
\]

which is already of the scale charged in Notes 842 and 849.  It has no term
linear in the independently chosen Frobenius depth `T`.

Thus choosing

\[
 T>C_mL\log L                                             \tag{4.3}

with `C_m` sufficiently large retains the strict `T/6` margin after centre
avoidance.

