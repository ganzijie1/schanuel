# Note 1997. The Catalan mixed kernel does not supply AJR, ESA, or ACE

## 1. Verdict

The exact identity

\[
 \Lambda_s(P)=sA(P)-Q_P(0),\qquad
 Q_P=\sum_{r\geq0}(-1)^rP^{(r)},\qquad A(P)=Q_P(1),       \tag{1.1}
\]

specializes at \(s=e+\pi\) to the mixed integral of Note 1888.  It is a
genuine arithmetic scalarization: for \(P\in\mathbf Z[x]\), both
\(A(P)\) and \(Q_P(0)\) are integers.  Nevertheless, neither this identity
nor the presently proved determinant nonvanishing supplies any of the three
missing Ax--Schanuel interfaces AJR, ESA, or ACE.

There is a strict reason.  For every real \(s>e\), including the rational
value \(s=3\), (1.1) is integration against a positive measure:

\[
 \Lambda_s(P)=\left({s\over e}-1\right)
       \int_{-\infty}^{0}P(x)e^x\,dx
       +{s\over e}\int_0^1P(x)e^x\,dx.                 \tag{1.2}
\]

Consequently every consecutive Hankel determinant

\[
 \Delta_N(s)=\det\bigl(\Lambda_s(x^{i+j})\bigr)_{0\leq i,j<N} \tag{1.3}
\]

is positive for every \(s>e\).  Thus all the nonvanishing facts in
Notes 1889--1890 are compatible with an algebraic, even rational, target.
They cannot by themselves detect the irrationality of \(e+\pi\), let alone
realize an arbitrary isolated Schanuel fibre.

The smallest honest positive interface furnished by this kernel is instead
an endpoint-specific **mixed-kernel all-place surplus** (MKAS): construct an
infinite sequence of integral mixed determinants which is nonzero and, after
the complete finite-place normalization, has absolute value less than the
reciprocal of the hypothetical denominator.  MKAS would prove only the
irrationality of \(e+\pi\).  The current program has substantial pieces of
its nonvanishing and finite-place determinant machinery, but it has not
proved the required normalized real-place surplus in all orders.

## 2. The strict target-blindness calculation

For a monomial one has

\[
 A(x^n)=(-1)^n!n,\qquad Q_{x^n}(0)=(-1)^n n!,
\]

where \(!n\) is the derangement number.  Hence

\[
 \mu_n(s):=\Lambda_s(x^n)=(-1)^n\bigl(!n\,s-n!\bigr).  \tag{2.1}
\]

The integral formulas

\[
 A(P)={1\over e}\int_{-\infty}^{1}P(x)e^x\,dx,
 \qquad Q_P(0)=\int_{-\infty}^{0}P(x)e^x\,dx
\]

give (1.2).  If \(s>e\), both masses are positive and the support contains
an interval.  Andreief therefore gives

\[
 \Delta_N(s)={1\over N!}\int_{\mathbf R^N}
 \prod_{a<b}(x_b-x_a)^2\prod_a d\nu_s(x_a)>0           \tag{2.2}
\]

for every \(N\).  Since \(e<3\), the rational specialization \(s=3\) is an
all-order countermodel to the implication

\[
 \text{exact integer moments + all-order Hankel nonvanishing}
 \Longrightarrow s\notin\mathbf Q.                    \tag{2.3}
\]

This does not refute the determinant route.  It locates its indispensable
extra input: smallness after all denominator and content costs, rather than
nonvanishing.

Indeed, if \(s=a/b\) in lowest terms and the entries are of the form
\(sA_{ij}-B_{ij}\) with \(A_{ij},B_{ij}\in\mathbf Z\), then

\[
 b^N\Delta_N(s)\in\mathbf Z.                           \tag{2.4}
\]

Thus nonvanishing together with
\(0<|\Delta_N(s)|<b^{-N}\) is contradictory.  A bound
\(\log|\Delta_N|\leq-cN^2+o(N^2)\), after complete all-place
normalization, beats every fixed hypothetical \(b\).  This is MKAS.  The
large positive Laguerre Gram determinant of the complete consecutive flag
shows why one must use a genuinely different Ferrers/signed packet; lower
triangular changes inside that flag cannot create the needed decay.

## 3. Why this is not AJR

AJR in Note 640 is a finite arithmetic **jet realization at the selected
minimal counterexample**.  Its data include a logarithm branch and deck
cocycle, integral horizontal Tate operators, comparison sections with jets
algebraic over one fixed number field, and a finite-grid interpolation map
faithful on the pointed residual symbol.

The mixed kernel has none of those branch-relative outputs.  It gives two
integer scalar functionals on \(\mathbf Z[x]\) and a fixed integral identity
for one named constant.  Its rows are not comparison sections on an arbitrary
isolated exponential fibre, and its Ferrers determinants act on an auxiliary
coefficient/moment space rather than the quotient carrying the pointed
residual.  In particular, (2.2) remains true at \(s=3\), where there is no
selected Schanuel branch to realize.

Therefore the current kernel supplies no item of AJR in the sense needed by
the conditional closure theorem.  At most its factorial-valuation technology
is a model for finite-place accounting that a future AJR construction would
also require.  Similarity of accounting is not a comparison map.

## 4. Why this is not ESA

ESA (Note 1848) starts with the scale \(\lambda\) of a hypothetical real
algebraic-direction defect and asks for

\[
 0\ne\gamma\in\overline{\mathbf Q}\cap\mathbf R,
 \qquad e^{\gamma\lambda}\in
 \overline{\mathbf Q}_{>0}\setminus\{1\}.             \tag{4.1}
\]

The mixed identity contains the already known special values \(e=e^1\) and
\(e^{i\pi}=-1\), but it does not produce an algebraic slope attached to the
unknown \(\lambda\).  The second anchor is nonreal and has value \(-1\), so
it is not the positive real anchor (4.1).  More basically, the pair
\((1,i\pi)\) underlying the Schanuel implication for \((e,\pi)\) is not an
algebraic-direction tuple \(\lambda(\alpha_1,\alpha_2)\) with algebraic
\(\alpha_i\).  Hence the ESA reduction is not the interface for the weak
endpoint \(e+\pi\).

Notes 1851 and 1855 show what would be sufficient: standard-exp-compatible
conjugate norm/cross-ratio branches, or a second actual zero aligned by an
algebraic dilation.  Moment positivity and Ferrers signs create neither.

## 5. Why this is not ACE

ACE (Note 1861) is the multiplicative-character conclusion

\[
 0\ne m\in\mathbf Z^n,\qquad b^m\in\overline{\mathbf Q}^{*},       \tag{5.1}
\]

for the toric point \(b=e^{\lambda\alpha}\) on an algebraic-direction
branch.  A mixed additive linear form in \(e+\pi\) is not a Laurent character
of such a toric point.  No exponent vector \(m\) is extracted by (1.1).

For the two weak endpoints, the character conclusion is already tautological
if one merely records their natural exponential tuples:

\[
 (1,i\pi)\mapsto(e,-1),\qquad
 (\log2,\log3)\mapsto(2,3).                            \tag{5.2}
\]

The witnesses \(m=(0,1)\) and \(m=(1,0)\) give respectively \(-1\) and
\(2\).  Yet neither \(e+\pi\notin\mathbf Q\) nor
\((\log2)(\log3)\notin\mathbf Q\) follows.  Moreover, neither additive
tuple in (5.2) is known to lie in the algebraic-direction case to which the
ACE reduction applies.  Thus ACE is both inapplicable as a reduction and,
at the level of its bare conclusion, already too weak for these endpoints.

The efficient Chow/global exactification packet of Note 1866 is likewise a
route to exact equations on all power images of an arbitrary toric locus.
The mixed determinant is one fixed scalar moment determinant and does not
provide ideal membership, a quotient-frame norm, or a proper intersection
of degree \(O(\deg B_r)\).

## 6. Exact implication ledger

| target | sufficient missing input | current mixed-kernel output | verdict |
|---|---|---|---|
| \(e+\pi\notin\mathbf Q\) | MKAS: normalized determinants with surplus beyond \(b^N\) | exact matching; broad nonvanishing; partial Ferrers/finite-place machinery | relevant, incomplete |
| \((\log2)(\log3)\notin\mathbf Q\) | reciprocal Kummer exclusion | no reciprocal logarithmic kernel | no contribution |
| rank-two algebraic-direction exit | ESA or ACE | no compatible anchor and no character | no contribution |
| full Schanuel via Note 640 | SYM + branch-uniform AJR + induction | fixed endpoint moment functionals | no AJR contribution |

Schanuel would imply both weak endpoints: apply it to \((1,i\pi)\) for
algebraic independence of \(e,\pi\), and to \((\log2,\log3)\) for algebraic
independence of the two logarithms.  The converses are not available.
Closing MKAS would be a major theorem and a useful test of the all-place
determinant machine, but it would not conditionally complete the
Ax--Schanuel route.

## 7. Reproducible audit

Run `python tools/check-note1997-mixed-kernel-interface.py`.  The checker
verifies the monomial endpoint formulas, affine moments, exact positivity at
the rational countermodel \(s=3\) through the audited finite ranks, the
denominator exponent \(b^N\), and the two tautological ACE witnesses.  The
all-order positivity assertion is the Andreief proof (2.2), not a finite
computation.
