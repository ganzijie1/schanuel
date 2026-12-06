# Note 2230. The graded Padé rank input is circular, but the Cartesian packet is not

## 1. What arXiv:2610.28079 actually supplies

The graded construction in Sections 15--18 of arXiv:2610.28079 is highly
relevant to APPA. It constructs adjacent-grade Padé packets for a rational
differential system and obtains uniform estimates for powers and bounded-
degree polynomial values of one sufficiently small logarithmic argument.

Its nonvanishing input, however, is Lemma 15.1. At the evaluation point
\(r\) that lemma assumes

\[
 1,f_1(r),\ldots,f_m(r)
 \quad\hbox{linearly independent over }\overline{\mathbf Q}. \tag{1.1}
\]

The paper explicitly records that Hermite--Lindemann verifies this for
distinct powers of one nonzero logarithm, while Baker handles the linear
two-logarithm cases used there; neither proves independence of arbitrary
products of several logarithms.

If \(f_j(r)\) are the nonconstant monomials in
\(u_1,\ldots,u_n\) of degree at most \(d\), (1.1) says exactly that no
nonzero algebraic polynomial relation of degree at most \(d\) exists.
Using this lemma to prove Schanuel would therefore be circular.

## 2. Why Note 2229 avoids that circle

The matrix of Note 2229 has columns

\[
 X^\gamma P(X),\qquad 0\le\gamma_i\le d,
\]

evaluated at algebraic truncated-log points. Its determinant factors as

\[
 \prod_NP(L_N)\prod_i\operatorname {VdM}(L_{i,N_i})^{(d+1)^{n-1}}.
\]

Nonvanishing follows from \(P\ne0\), injectivity of the coordinate
sequences, and the Cartesian avoidance lemma. It does not assume any
linear independence of the logarithmic monomials. This is precisely the
logical role that the graded rank theorem cannot play in a proof by
contradiction from an assumed relation \(P(u)=0\).

## 3. The source paper's exact conjugate-group loss

Section 9 of arXiv:2610.28079 audits the general algebraic argument. If
the ordinary collision layout has

\[
 R_H\asymp H^{m+n},\qquad G_H\asymp H^m,
\]

then the \(n\)-dimensional collision law gives

\[
 R_H^{1+1/n}G_H^{-1/n}\asymp H^{m+n+1}=R_HH.       \tag{3.1}
\]

Trying to assign analytic smallness separately to every conjugate adds a
Taylor index of length \(H\). The group count becomes \(H^{m+1}\), and
the same estimate falls to

\[
 R_H^{1+1/n}(H^{m+1})^{-1/n}
 \asymp R_HH^{1-1/n}=o(R_HH).                       \tag{3.2}
\]

This is a loss of leading order, not a constant that can be absorbed.
The paper also shows that a rational trace of a determinant is not small
merely because one embedding is small, and that its displayed norm
argument retains a leading field-degree loss.

## 4. Consequence for the Padé-chart idea

A diagonal Padé approximant to \(\log z\) may provide algebraic
approximants converging on a common slit domain containing finitely many
conjugate arguments. That analytic fact alone does not close the
all-place ledger. Its denominators and the sizes of all conjugates must be
included, and the preceding degree/group obstruction shows why mere
simultaneous convergence is insufficient.

The useful new target is therefore the **all-place Cartesian collision
inequality (ACCI)**: retain the exact nonzero factorization of Note 2229,
but reorganize the conjugate charts so that their labels have capacity
\(O(H^m)\), not \(O(H^{m+1})\), and prove that the resulting collision
constant exceeds the finite-place clearing cost.

Equivalently, an acceptable construction must satisfy

\[
 \sum_{v\mid\infty}\log|\det A_H|_v
 +\log D_H
 \le -\delta M_HH+o(M_HH)                          \tag{4.1}
\]

for some \(\delta>0\), where \(D_H\) is the exact algebraic-integer
clearing factor. Since the cleared determinant is nonzero, (4.1) would
contradict the product formula. Every embedding and every finite place is
visible in this statement.

The next constructive question is whether the tuple labels of
arXiv:2611.39117 can index Padé/truncated-log charts without adding the
extra length-\(H\) Taylor label. This is narrower than the earlier APPA
formulation and directly addresses the published obstruction.

## 5. Verification

Run

```text
python tools/check-note2230-group-loss.py
```

Primary sources:

* <https://arxiv.org/html/2610.28079>, Lemma 15.1 and the discussion
  immediately following it;
* the same paper, Section 9, especially its audit of the extra conjugate
  Taylor index;
* <https://arxiv.org/html/2611.39117>, Lemma 12.2 for the labelled
  collision exponent.
