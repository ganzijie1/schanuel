# Note 1819: No anisotropic weight removes the longitudinal factorial wall

## 1. Scope

Note 1814 leaves open whether an anisotropic weighted simplex can keep the
mixed-jet collision gain while reducing the factorial and denominator losses.
This note makes that optimization explicit.

The conclusion is a no-window theorem for the present determinant method:
arbitrary positive weights, even weights depending on \(H\), cannot turn the
collision ledger into a positive arithmetic slope under the standard integral
normalization and resultant estimate.  There is one precise conditional
window, but it requires a new primitive-kernel or congruence theorem that
removes the longitudinal factorial height.

This is a statement about the current construction and its guaranteed height
bounds.  It does not rule out exceptional primitive kernel vectors whose
height is much smaller for a new arithmetic reason.

## 2. Weighted simplex and exact fibre ledger

After clearing denominators, take positive integer weights
\(w_s,w_a,w_b\), allowed to depend arbitrarily on \(H\), and put

\[
 {\cal S}_H=\{(s,a,b)\in{\mathbb N}^3:
              w_s s+w_a a+w_b b\le H\}.
\]

Write

\[
 L=\left\lfloor {H\over w_s}\right\rfloor,\qquad
 A=\left\lfloor {H\over w_a}\right\rfloor,\qquad
 B=\left\lfloor {H\over w_b}\right\rfloor,\qquad Q=A+B.
\]

For each transverse pair \((a,b)\), define its longitudinal fibre length

\[
 n_{a,b}=
 \left\lfloor {H-w_a a-w_b b\over w_s}\right\rfloor+1.
\]

Then the exact column count and the two useful collision counts are

\[
 N_H=\sum_{a,b}n_{a,b},\qquad
 C_{2,H}=\sum_{a,b}{n_{a,b}\choose 2},\qquad
 C_{\square,H}=\sum_{a,b}n_{a,b}^2=2C_{2,H}+N_H.
\]

Here and below the sums range over \(w_a a+w_b b\le H\).
The quantity \(C_{2,H}\) counts unordered longitudinal collisions in each
transverse fibre; \(C_{\square,H}\) is the ordered-pair version naturally
appearing in quadratic determinant estimates.

When \(L,A,B\) all tend to infinity in a regular-volume regime,

\[
 N_H\sim {LAB\over6},\qquad
 C_{\square,H}\sim {L^2AB\over12},\qquad
 C_{2,H}\sim {L^2AB\over24}.
\]

Thus making the \(s\)-direction deep increases collision gain quadratically,
but it also activates the factorial wall below.

## 3. Uniform longitudinal factorial theorem

Integral mixed derivatives contribute the exact logarithmic factorial ledger

\[
 F_H=\sum_{(s,a,b)\in{\cal S}_H}\log(s!)
     =\sum_{a,b}\Phi(n_{a,b}),\qquad
 \Phi(n)=\sum_{s=0}^{n-1}\log(s!).
\]

Stirling summation gives

\[
 \Phi(n)={n^2\over2}\log n-{3n^2\over4}+O(n\log n).
\]

The following estimate is uniform in all positive weights, including weights
which change with \(H\).

**Theorem 1819.1.**  If \(L\to\infty\), then, with absolute implied constants,

\[
 F_H\asymp C_{\square,H}\log L.
\]

In the regular-volume regime this sharpens to

\[
 F_H\sim {L^2AB\log L\over24}
      \sim {1\over2}C_{\square,H}\log L.
\]

**Proof.**  The upper bound follows from
\(\Phi(n)\le \tfrac12 n^2\log n\) and \(n_{a,b}\le L+1\).

For the lower bound let

\[
 G(x)=\#\{(a,b)\in{\mathbb N}^2:w_a a+w_b b\le x\}.
\]

The map \((a,b)\mapsto(\lfloor a/2\rfloor,\lfloor b/2\rfloor)\)
has fibres of size at most four and maps the triangle at height \(H\) into
the triangle at height \(H/2\).  Hence

\[
 G(H)\le4G(H/2).
\]

Consequently at least \(G(H)/4\) transverse fibres have residual budget at
least \(H/2\), and each such fibre has
\(n_{a,b}\ge L/2+O(1)\).  Since
\(C_{\square,H}\le G(H)(L+1)^2\), summing
\(\Phi(n)\gg n^2\log n\) over those fibres proves the lower bound. \(\square\)

So the collision gain is \(O(C_{\square,H})\), whereas integral derivative
normalization costs
\(\asymp C_{\square,H}\log L\).  Anisotropy changes the number and size of
fibres but cannot remove the extra \(\log L\).

If \(L\) is bounded, the factorial wall disappears only because the scalar
longitudinal zero order is itself bounded.  This is the other side of the
same dichotomy, not a positive-slope regime.

## 4. Mixed rows do not create scalar multiplicity

Take a homothetic row simplex with cutoff \(\theta H\), \(0<\theta<1\).
Mixed rows in the transverse variables certify multivariate jet vanishing,
but after restriction to the scalar exponential-logarithmic curve only rows
with transverse index \((a,b)=(0,0)\) contribute independent longitudinal
orders.  Therefore the scalar zero order furnished directly by this row
shape is only

\[
 T_H=\theta L+O(1).
\]

Its contour-growth scale is \(O(L+Q)\).  Hence the
\(C_{\square,H}\)-sized multivariate collision count cannot be booked a
second time as scalar smallness of order \(C_{\square,H}\).

## 5. Height and resultant ledger

For the standard integer matrix obtained by clearing derivative factorials
and coefficient denominators, a generic Siegel-lemma guarantee is

\[
 h_H=O\!\left(L\log(L+Q+2)+Q\right).
\]

This is an upper bound available uniformly from the construction; it is not
a lower bound on every possible primitive kernel vector.

At \(z=1\), the \(z\)-degree becomes coefficient data, while the degrees in
\(e\) and \(\log2\) are \(O(Q)\).  In the resultant/Nesterenko-Waldschmidt
ledger used in Note 1816, the smallness required to eliminate a polynomial
of height \(h_H\) and degree \(Q\) has scale

\[
 R_H\asymp_P
 Q^2\,{h_H+Q\log(Q+2)\over1+\log(Q+2)}.
\]

The available scalar exponent is only \(O(L)\).

If \(Q\to\infty\), the standard height bound gives

\[
 {L\over R_H}
 \ll {\,\log(Q+2)\over Q^2\log(L+Q+2)}
 \longrightarrow0.
\]

If \(Q\) remains bounded while \(L\to\infty\), the guaranteed height
\(O(L\log L)\) already exceeds the available exponent \(O(L)\).
If \(L\) remains bounded, there is no growing scalar smallness.  These three
cases exhaust all anisotropic choices.

## 6. Exponent optimization

For a compact parameterized ledger, suppose along a subsequence

\[
 L=H^{\lambda+o(1)},\qquad
 A=H^{\alpha+o(1)},\qquad
 B=H^{\beta+o(1)},\qquad q=\max(\alpha,\beta).
\]

Ignoring logarithmic factors, the exponents are

| quantity | exponent |
|---|---:|
| columns \(N_H\) | \(\lambda+\alpha+\beta\) |
| collision \(C_{\square,H}\) | \(2\lambda+\alpha+\beta\) |
| factorial ledger \(F_H\) | \(2\lambda+\alpha+\beta\), plus \(\lambda\log H\) |
| scalar zero order \(T_H\) | \(\lambda\) |
| generic height \(h_H\) | \(\max(\lambda,q)\) |
| resultant cost | \(2q+\max(\lambda,q)\) |

If \(q>0\) and \(\lambda\ge q\), the resultant exponent
\(2q+\lambda\) is strictly larger than the available exponent \(\lambda\).
If \(q>\lambda\), transverse contour growth and the resultant cost are larger
still.  If \(q=0\), the longitudinal \(L\log L\) height loss remains.
Thus no choice of fixed or moving anisotropic weights has a positive standard
slope.

## 7. The only visible conditional window

There is a clean target for genuinely new arithmetic input.  Suppose one
could prove all of the following simultaneously:

1. a primitive or congruence-selected kernel vector with
   \(h_H=O(Q\log(Q+2))\), independent of \(L\);
2. nondivisibility after specialization at \(z=1\);
3. scalar smallness of order \(cL\) survives for a fixed \(c>0\).

Then the resultant cost would be \(O_P(Q^3)\), and the strict window would be

\[
 {L\over Q^3}\longrightarrow\infty.
\]

In exponent language this is

\[
 \lambda>3q.
\]

The present collision determinant does not establish item 1: Theorem 1819.1
shows that its uniform integral normalization pays the longitudinal
factorial cost precisely in the regime \(L\gg Q^3\) where that conditional
window would otherwise open.

Therefore the useful research target is not a further optimization of
\((w_s,w_a,w_b)\).  It is a new arithmetic theorem producing a small
primitive kernel before, or compatibly with, factorial clearing.

## 8. Machine check

The checker enumerates the exact fibres, column count, collision counts and
factorial ledger for isotropic, longitudinal-deep and transverse-deep
families, and compares them with the formulas above:

    python tools/check-weighted-simplex-exp-log-ledger.py

It is an exact finite-combinatorial check of the bookkeeping, not a proof of
the transcendence conclusion.
