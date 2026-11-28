# Multipoint product-formula phases do not control Wronskian contact

Date: 2026-11-28

## 0. Verdict

Several arithmetic evaluation points and their product-formula phases do not,
by themselves, supply the missing determinant-native zero estimate.

For distinct nonnegative integers \(a_1,\ldots,a_L\) and an arbitrary common
shift \(T\), put

\[
 f_j(z)=z^{T+a_j},\qquad
 R=\binom L2,\qquad M=\sum_j(T+a_j).                 \tag{0.1}
\]

Their Wronskian is

\[
 W_T(z)=V(\boldsymbol a)z^{M-R},\qquad
 V(\boldsymbol a)=\prod_{i<j}(a_j-a_i)\ne0.         \tag{0.2}
\]

Thus its zero order at 0 grows as \(LT\). At every nonzero algebraic point
\(\alpha\), however, the anchor-normalized phase is

\[
 \Phi_\alpha(T)
 ={W_T(\alpha)\over\prod_jf_j(\alpha)}
 =V(\boldsymbol a)\alpha^{-R},                      \tag{0.3}
\]

which is completely independent of \(T\). This remains true for any finite
collection of arithmetic points.

If one does not normalize, \(p\)-adic divisibility can grow linearly with
\(T\), but the product of anchor values and the Archimedean evaluation height
grow by exactly the same amount. If one does normalize, both the height cost
and the growing divisibility disappear. Therefore there is no parameter
window in which an evaluation-only product formula simultaneously supplies
\(\Theta(LT)\) finite-place gain and \(o(LT)\) total height.

```text
MULTIPOINT_ANCHORED_PHASE_DETECTS_COMMON_SHIFT:     FALSE
UNNORMALIZED_PADIC_GAIN:                            PAID_BY_ANCHOR_HEIGHT
NORMALIZED_PADIC_GAIN_LINEAR_IN_CONTACT:            FALSE
PRODUCT_FORMULA_ONLY_ZERO_ESTIMATE:                 NO_GO
PROPER_SUBGROUP_EXCLUSION:                          NECESSARY
SCHANUEL_PROVED:                                    FALSE
```

This is a no-go for a zero estimate using only Wronskian nonvanishing,
arithmetic point evaluations, anchor normalization and the product formula.
It does not exclude a multiplicity theorem that also proves the auxiliary
objects avoid every proper algebraic subgroup or common-composition family.

## 1. Wronskian and contact at zero

For \(n_j=T+a_j\), differentiating the monomials gives

\[
 D^{i-1}z^{n_j}=(n_j)_{i-1}z^{n_j-i+1}.             \tag{1.1}
\]

Factoring the powers of \(z\) from the determinant yields

\[
 W_T(z)=det((n_j)_{i-1})z^{\sum n_j-R}.             \tag{1.2}
\]

The falling-factorial determinant is the Vandermonde determinant. Since a
common translation does not change differences,

\[
 \det((T+a_j)_{i-1})=\prod_{i<j}(a_j-a_i).          \tag{1.3}
\]

Equations (1.2)--(1.3) prove (0.2), including Wronskian nonvanishing.

The point \(z=1\) gives a common literal anchor:

\[
 f_j(1)=1\quad\text{for every }j,T,\qquad
 W_T(1)=V(\boldsymbol a).                            \tag{1.4}
\]

Hence even the marked normalization at one nonzero algebraic point leaves
the arbitrarily large zero order intact.

## 2. Local phase at an arbitrary algebraic point

Let \(K\) contain a nonzero algebraic point \(\alpha\). The raw evaluation
and anchor product are

\[
 W_T(\alpha)=V(\boldsymbol a)\alpha^{M-R},
 \qquad A_\alpha(T)=\prod_jf_j(\alpha)=\alpha^M.     \tag{2.1}
\]

Their quotient is (0.3). At every place \(v\) of \(K\),

\[
 \log|W_T(\alpha)|_v
 =\log|V(\boldsymbol a)|_v+(M-R)\log|\alpha|_v,     \tag{2.2}
\]

\[
 \log|A_\alpha(T)|_v=M\log|\alpha|_v,              \tag{2.3}
\]

and therefore

\[
 \log|\Phi_\alpha(T)|_v
 =\log|V(\boldsymbol a)|_v-R\log|\alpha|_v.        \tag{2.4}
\]

Summing (2.2), (2.3), or (2.4) over all places gives zero separately by the
product formula. The entire \(M\)-dependent contribution is the principal
idele of the anchor \(\alpha^M\); it cannot become a net negative term.

For arithmetic points \(\alpha_1,\ldots,\alpha_m\),

\[
 \prod_{k=1}^m\Phi_{\alpha_k}(T)
 =V(\boldsymbol a)^m\prod_{k=1}^m\alpha_k^{-R},     \tag{2.5}
\]

again independent of \(T\). More points only repeat the same cancellation.

## 3. Exact two-prime model

Take \(L=2\), \((a_1,a_2)=(0,6)\). Then

\[
 f_1=z^T,\qquad f_2=z^{T+6},\qquad
 W_T(z)=6z^{2T+5}.                                  \tag{3.1}
\]

Write \(K_T=2T+5\). At the points 2 and 3,

\[
 W_T(2)=6\,2^{K_T},\qquad W_T(3)=6\,3^{K_T}.       \tag{3.2}
\]

The product has the exact ledger

\[
 W_T(2)W_T(3)=6^{K_T+2},                            \tag{3.3}
\]

so

\[
 v_2=K_T+2,\qquad v_3=K_T+2,
 \qquad \log|\cdot|_\infty=(K_T+2)\log6.           \tag{3.4}
\]

The finite contributions
\(-(K_T+2)\log2-(K_T+2)\log3\) cancel (3.4) exactly.

The two anchor products are

\[
 A_2(T)=2^{2T+6}=2^{K_T+1},\qquad
 A_3(T)=3^{2T+6}=3^{K_T+1}.                         \tag{3.5}
\]

After division,

\[
 \Phi_2=3,\qquad \Phi_3=2.                         \tag{3.6}
\]

The growing \(2\)-adic exponent at the point 2 is exactly removed by
\(A_2(T)\), and the growing \(3\)-adic exponent at the point 3 is exactly
removed by \(A_3(T)\). The remaining cross-prime gains are only
\(v_3(\Phi_2)=1\) and \(v_2(\Phi_3)=1\), whose sum is paid by
\(\log|\Phi_2\Phi_3|_\infty=\log6\).

This model contains all requested pieces: contact at 0, the common anchor at
1, two additional arithmetic points, explicit 2-adic and 3-adic valuations,
a nonzero Wronskian, and one exact global height ledger.

## 4. Height dichotomy

For a rational number \(x\), write

\[
 h(x)=\log\max(|\operatorname{num}x|,\operatorname{den}x). \tag{4.1}
\]

The unnormalized evaluations in (3.2) satisfy

\[
 h(W_T(p))=K_T\log p+O(1),\qquad p=2,3.             \tag{4.2}
\]

This is the same linear scale as the finite-place valuation. The normalized
phases satisfy

\[
 h(\Phi_2)+h(\Phi_3)=\log3+\log2=O(1),              \tag{4.3}
\]

but their finite-place valuations are also \(O(1)\). Thus the two possible
ledgers are

| normalization | finite gain | Archimedean/anchor cost | net scale |
|---|---:|---:|---:|
| raw Wronskian | \(\Theta(T)\) | \(\Theta(T)\) | 0 |
| anchor-normalized | \(O(1)\) | \(O(1)\) | 0 |

There is no third ledger obtained by retaining the raw finite exponent while
charging only the normalized height: those quantities belong to different
ideles.

## 5. Growing-rank counterexample to a sublinear structural charge

Take

\[
 L=t,\qquad a_j=j\ (0\le j<t),\qquad T=t^3.         \tag{5.1}
\]

Then \(\sum a_j=R\), so

\[
 \operatorname{ord}_0W_T=tT=t^4.                   \tag{5.2}
\]

Meanwhile

\[
 V(0,1,\ldots,t-1)=\prod_{j=1}^{t-1}j!,
 \qquad \log V=O(t^2\log t).                       \tag{5.3}
\]

At the fixed points 2 and 3, (0.3) gives

\[
 \Phi_2=V/2^R,\qquad \Phi_3=V/3^R,                 \tag{5.4}
\]

and hence

\[
 h(\Phi_2)+h(\Phi_3)=O(t^2\log t)=o(t^4).          \tag{5.5}
\]

The checker verifies the exact formulas and decreasing normalized budget for
\(t=4,8,16,32\). Therefore adding finitely many product-formula phases does
not repair a rank/exterior zero estimate with structural charge
\(O(L^2\operatorname{polylog}T)\): the shifted-power family still violates
it.

## 6. Consequence for the Schanuel route

The multipoint idea is not discarded, but its role is narrower than hoped.
Arithmetic points and product-formula phases can close a zero estimate only
after a separate theorem rules out the family

\[
 f_j=P(z)^{T+a_j}                                   \tag{6.1}
\]

and its algebraic-group analogues. Formula (0.3) is the visible signature of
that proper one-dimensional multiplicative subgroup.

Thus the literature-routing condition “absence of a proper algebraic
subgroup compatible with every anchor” is not optional. It is the first new
hypothesis capable of excluding the counterexample. A viable theorem must
combine:

1. a Philippon/Wustholz-style subgroup alternative or a Nesterenko
   D-property;
2. the arithmetic-point phases only on the nonexceptional branch;
3. an exact same-idele height ledger;
4. a residual degree/Hilbert-function charge that is \(o(\sum N_l)\) for the
   intended low-contact family.

Product formula without item 1 cannot provide the desired zero estimate.

## 7. Reproduction

Run

```powershell
python computations/check_t4_h3_multipoint_product_formula_wronskian.py
```

The checker verifies the Wronskian formula, the exact 2/3-adic ledger, anchor
normalization, and the growing-rank counterexample using only small exact
integer and rational computations.
