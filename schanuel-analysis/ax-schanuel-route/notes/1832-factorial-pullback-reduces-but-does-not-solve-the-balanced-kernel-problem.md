# Note 1832. Factorial pullback reduces but does not solve the balanced-kernel problem

## 1. Verdict

Put

\[
 U=e^{2t}-1,\qquad V=-\log(1-t),
\]

and let \(J_{D,T}\) be the \(T\times D^2\) matrix of ordinary jets of
\(U^iV^j\), \(0\leq i,j<D\).  Write

\[
 K_{D,T}=\ker_{\mathbf Z}J_{D,T},\qquad q=D^2-T.
\tag{1.1}
\]

The desired theorem is a saturated basis of \(K_{D,T}\) whose largest
vector has logarithmic height \(o(T)\), or at least less than
\(2\log(1+\sqrt2)T\), in a range \(D\ll T\ll D^2\).

There is a useful exact reduction, but not yet that theorem.

1. Dividing the \((i,j)\)-column by \(i!j!\) gives an integral normalized
   matrix \(C_{D,T}\).  If the last successive minimum of
   \(\ker_{\mathbf Z}C_{D,T}\) is \(B\), then

   \[
   \lambda_q(K_{D,T})\le ((D-1)!)^2B.              \tag{1.2}
   \]

   Hence the factorial pullback costs only
   \(2D\log D+O(D)\), which is \(o(T)\) in the stricter mesoscopic range
   \(D\log D=o(T)\).

2. The vectors used to prove (1.2) generally do **not** generate the
   saturated raw kernel.  Exact indices are \(4\) at \((D,T)=(3,6)\)
   and \(104976\) at \((4,8)\).  This is precisely the distinction in
   Note 1710 between many independent short vectors and a primitive
   kernel basis.

3. Shifted Popov and partial linearization control degree and output size
   over a field.  They do not control integer coefficient height or the
   saturation index after denominator clearing.  This missing arithmetic
   assertion is substantial: at \((D,T)=(4,15)\), where \(q=1\), the
   normalized primitive kernel has exact height

   \[
   11442926560253586655955508398432,
   \qquad {\log H\over T}=4.76766\ldots,            \tag{1.3}
   \]

   already larger than \(2\log(1+\sqrt2)=1.76274\ldots\).

The last example is near the square endpoint, not in
\(D\ll T\ll D^2\).  It therefore does not disprove the desired
mesoscopic theorem.  It does disprove any unrestricted claim that
Popov degree balance, factorial normalization, or saturation alone
forces the required height bound.

## 2. Exact factorial transfer

By the Stirling exponential-generating functions,

\[
 j_T(U^iV^j)\in i!j!\,\mathbf Z^T.
\tag{2.1}
\]

Let

\[
 W=\operatorname{diag}(i!j!)_{0\le i,j<D},\qquad J=CW.
\tag{2.2}
\]

Both \(C\) and \(J\) are integral.  Put

\[
 K^\mathrm{nor}=\ker_{\mathbf Z}C,
 \qquad K^\mathrm{raw}=\ker_{\mathbf Z}(CW).
\]

Every diagonal entry of \(W\) divides

\[
 L_D=((D-1)!)^2.                                   \tag{2.3}
\]

If \(b\in K^\mathrm{nor}\), then

\[
 x=W^{-1}(L_Db)\in\mathbf Z^{D^2},\qquad
 CWx=L_DCb=0.                                      \tag{2.4}
\]

Moreover \(\|x\|_\infty\le L_D\|b\|_\infty\), and the diagonal map in
(2.4) is injective.  Taking \(q\) independent normalized-kernel vectors
at the last successive minimum proves (1.2).

There is also no logical gap between a last-minimum theorem and a
saturated-basis theorem.  A standard lattice basis lemma (proved by
successively replacing a finite-index span by primitive representatives
in its fundamental parallelepiped) gives a basis \(e_1,\ldots,e_q\) of
any rank-\(q\) lattice with

\[
 \max_i\|e_i\|_\infty\le q\lambda_q.               \tag{2.5}
\]

Thus the extra cost of enforcing saturation *after* a bound for
\(\lambda_q\) is only \(\log q\).  What fails is the stronger assertion
that the particular transferred family (2.4) is already saturated.

Combining (1.2) and (2.5), a bound

\[
 \log\lambda_q(K^\mathrm{nor})=o(T)                \tag{2.6}
\]

would give a saturated raw basis of height \(\exp(o(T))\) whenever
\(D\log D=o(T)\ll D^2\).  The balanced-kernel problem is therefore
reduced cleanly to (2.6); the factorial diagonal is not the remaining
asymptotic obstruction in that range.

## 3. Why the transferred family is not a saturation certificate

Let \(b_1,\ldots,b_q\) be a saturated basis of \(K^\mathrm{nor}\), and
let \(x_a=W^{-1}L_Db_a\).  Their span is a full-rank sublattice of
\(K^\mathrm{raw}\), but its index can be nontrivial.  Exact Gram
determinant ratios give

\[
\begin{array}{c|c|c|c}
D&T&q&[K^\mathrm{raw}:\sum_a\mathbf Zx_a]\\ \hline
3&4&5&32\\
3&6&3&4\\
4&8&8&104976.
\end{array}                                        \tag{3.1}
\]

Thus even starting with a saturated normalized basis and applying the
canonical common-multiple pullback does not preserve saturation.  The
family is sufficient for the successive-minimum inequality (1.2), but
not as the final primitive basis.  Formula (2.5), rather than an
unproved claim about the pullback index, is the legitimate route from
successive minima to a saturated basis.

## 4. What shifted Popov theory actually supplies

The relevant algorithmic results are valuable but live over a field.

* Jeannerod--Neiger--Schost--Villard construct minimal interpolation
  bases in shifted Popov form for arbitrary shifts and show that the
  normalized output has size \(O(m\sigma)\).
* Jeannerod--Neiger--Villard use partial linearization to balance degrees
  and dimensions in fast approximant-basis algorithms.
* Nielsen--Storjohann return reduced sub-bases generating all simultaneous
  Pade solutions satisfying prescribed degree constraints.

These results justify using shifted Popov form to organize all \(q\)
relations and prevent one relation from carrying all **degree**.  Their
base ring is a field.  Consequently, multiplying a row by a rational
number is harmless there, whereas it can change the index of the
integer row lattice.  Neither field-unimodularity nor an
\(O(m\sigma)\) coefficient count bounds:

\[
 \text{integer coefficient height},\qquad
 \text{denominator content},\qquad
 \text{or the Smith index after clearing denominators}.              \tag{4.1}
\]

Partial linearization may therefore be used as the *block architecture*
for a future proof of (2.6), but it is not itself that proof.

Primary references:

* https://arxiv.org/abs/1602.00651
* https://arxiv.org/abs/1801.04553
* https://arxiv.org/abs/1602.00836

## 5. Exact rank-one obstruction outside the mesoscopic window

When \(q=1\), the primitive kernel generator is the unique saturated
basis up to sign, so its sup height is the exact last successive
minimum.  Exact column-Hermite computation gives

\[
\begin{array}{c|c|c|c|c}
D&T&\lambda_1(K^\mathrm{raw})&
\lambda_1(K^\mathrm{nor})&\log\lambda_1(K^\mathrm{nor})/T\\ \hline
3&8&774828&531672&1.64797\ldots\\
4&15&78736357725993496293070977871200&
11442926560253586655955508398432&4.76766\ldots
\end{array}                                        \tag{5.1}
\]

The second row shows that factorial normalization removes only part of
the large last direction.  Since the kernel rank is one, this is an
exact lower bound and upper bound simultaneously, not an LLL artifact.

This is the requested explicit counterexample to a window-free balanced
kernel assertion.  It leaves the precise mesoscopic statement (2.6)
open.  A successful continuation must add an arithmetic theorem specific
to the normalized Stirling matrix, most plausibly a blockwise primitive
minor or local Smith bound compatible with partial linearization, rather
than only a field-valued Popov degree theorem.

## 6. Reproducibility

Run

```text
python tools/check-factorial-popov-kernel-transfer.py
```

The checker uses exact integer Hermite forms and Gram determinants.  It
verifies integrality of the factorial normalization, the transfer
identity, all three nonsaturation indices in (3.1), and both exact
rank-one heights in (5.1).  It makes no claim that finite data prove
(2.6).
