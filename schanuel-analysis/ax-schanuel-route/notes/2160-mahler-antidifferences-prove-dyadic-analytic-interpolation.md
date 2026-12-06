# Note 2160. Mahler antidifferences prove dyadic analytic interpolation

## 1. Analytic summand

Let \(r\in\mathbf Z_2^\times\) be odd and put \(y=r^2\in1+8\mathbf Z_2\).
For \(z\in\mathbf Z_2\),
\[
g_y(z)={y^z\over2z+1}                                  \tag{1.1}
\]
is 2-adic analytic. Write its convergent Mahler expansion
\[
g_y(z)=\sum_{k\ge0}a_k{z\choose k}.                    \tag{1.2}
\]
Define
\[
F_y(z)=\sum_{k\ge0}a_k{z\choose k+1}.                  \tag{1.3}
\]
The series is analytic and Pascal's identity gives
\[
\boxed{F_y(z+1)-F_y(z)=g_y(z),\qquad F_y(0)=0.}        \tag{1.4}
\]

## 2. Exact interpolation

For every nonnegative integer \(n\), telescoping gives
\[
F_y(n)=\sum_{k=0}^{n-1}{y^k\over2k+1}.                 \tag{2.1}
\]
Taking \(n=2^{m-1}\),
\[
S_m(r)=rF_y(2^{m-1}).                                  \tag{2.2}
\]
Since \(F_y(0)=0\), locally \(F_y(z)=zH_y(z)\) with \(H_y\) analytic.
Therefore
\[
\boxed{U_m(r)=2^{-m}S_m(r)={r\over2}H_y(2^{m-1}).}    \tag{2.3}
\]
This proves DAI from Note 2159.

## 3. Linear valuation forces an analytic identity

After fixing Teichmuller classes, unit powers satisfy
\[
\lambda^{2^m-1}=\epsilon\lambda^{-1}
\exp\bigl(2^m\log\langle\lambda\rangle\bigr),         \tag{3.1}
\]
an analytic function of \(w=2^{m-1}\). Products of \(U_m(r)\) are
analytic by (2.3). Hence every homogeneous prime-two initial-form
expression is a restriction
\[
\mathcal F(2^{m-1})                                    \tag{3.2}
\]
of a 2-adic analytic function near zero.

If \(\mathcal F\not\equiv0\), write
\(\mathcal F(w)=w^sV(w)\) with \(V(0)\ne0\). Then
\[
v_2(\mathcal F(2^{m-1}))=s(m-1)+O(1)=O(m).            \tag{3.3}
\]
Consequently, valuation at least \(\kappa2^m\) infinitely often forces
\[
\boxed{\mathcal F\equiv0.}                            \tag{3.4}
\]

Thus TUNC is reduced from an estimate to a rigidity question: classify
analytic identities among the Mahler antidifferences \(H_{r^2}\) and the
unit exponentials in (3.1). The desired conclusion is a toric coincidence
or a smaller-support relation.

Run `python tools/check-note2160-mahler-antidifference.py`.

