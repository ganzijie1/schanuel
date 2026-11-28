# Triangular near-square contact space: extension and inhomogeneous Siegel budget

Date: 2026-11-28

## 0. Verdict

Let

\[
 Q=\frac{s(s+1)}2,\qquad N=\lfloor s^2/2\rfloor,
 \qquad d=Q-N=\lceil s/2\rceil.                    \tag{0.1}
\]

The triangular correction space has only `d=Theta(s)` free directions.
This does not make a generic Siegel argument stronger: its codimension/root
exponent is

\[
 \frac Nd=\begin{cases}s,&s\text{ even},\\s-1,&s\text{ odd}.
 \end{cases}                                       \tag{0.2}
\]

For the node-adapted block-LU diagonal

\[
 \delta_{j,r}=r!\prod_{i<j}(j-i)^{s-i},
 \qquad 0\le r<s-j,                                \tag{0.3}
\]

even the maximally optimistic budget, in which every common bulk factor is
cancelled and only the final `d` omitted pivots are charged, is

\[
 \frac1d\log\prod_{(j,r)\in\mathcal E_s}\delta_{j,r}
 =\frac12s^2\log s-\frac14s^2+o(s^2).              \tag{0.4}
\]

Thus an inhomogeneous/homogeneous Siegel estimate followed by a `d`-th root
still gives `Theta(s^2 log s)`, not `o(s^2)`.  A marked affine vector is not
guaranteed to receive even this average bound.

Bost--Kunnemann's extension bound is more phase-faithful but does not take a
`d`-th root.  It requires a lower bound for the first dual minimum of the
primitive kernel lattice.  A selected block-LU minor and its diagonal do not
give such a bound.  Even granting the fictitious favorable estimate obtained
from the geometric mean of the tail pivots would reproduce (0.4), hence still
fail.

There is one genuine positive signal: for the particular anchor `e^{sz}`, the
tail ratios `p_h(s)/delta_h` have logarithm `O(s^(3/2) log s)=o(s^2)`.
But the ratios over all rows have a positive quadratic maximum, and in any
case they control a rational/continuous back-substitution, not the integral
extension phase or the dual minimum.

```text
NEAR_SQUARE_FREE_RANK:                              d=ceil(s/2)
SIEGEL_CODIMENSION_EXPONENT:                        s+O(1)
TAIL_PIVOT_LOG_PRODUCT:                             (1/4)s^3 log s+O(s^3)
TAIL_PIVOT_GEOMETRIC_MEAN_LOG:                      (1/2)s^2 log s+O(s^2)
GENERIC_INHOMOGENEOUS_SIEGEL_GIVES_LITTLE_O_S2:     FALSE
BLOCK_LU_DIAGONAL_CONTROLS_DUAL_MINIMUM:             FALSE
BOST_KUNNEMANN_PLUS_DIAGONAL_GIVES_LITTLE_O_S2:      FALSE
TAIL_ANCHOR_RATIO_IS_SUBQUADRATIC:                   TRUE
ALL_ROW_ANCHOR_RATIO_IS_LITTLE_O_S2:                 FALSE
MARKED_INTEGER_HEIGHT_GATE:                          OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact near-square dimensions

The correction columns are indexed lexicographically by

\[
 (j,r),\qquad 0\le j<s,\quad 0\le r<s-j.
\]

There are `Q` columns and `N` contact equations.  If `s=2m`, then

\[
 (Q,N,d)=(2m^2+m,2m^2,m),\qquad N/d=s.             \tag{1.1}
\]

If `s=2m+1`, then

\[
 (Q,N,d)=(2m^2+3m+1,2m^2+2m,m+1),
 \qquad N/d=s-1.                                   \tag{1.2}
\]

For the augmented homogeneous matrix `[A_s|b_s]`, the kernel rank is `d+1`
and `N/(d+1)=s+O(1)`.  Hence adjoining the marked column does not change the
scale of the Siegel exponent.

## 2. Tail geometry of the LU diagonal

Let `E_s` be the last `d` labels in lexicographic order.  Write

\[
 j=s-a.
\]

The last complete node blocks have sizes `1,2,...,A`, where

\[
 A(A+1)/2\le d<(A+1)(A+2)/2,
 \qquad A=\sqrt{s}+O(1).                            \tag{2.1}
\]

Thus every tail label has `a=O(sqrt(s))`.  Formula (0.3) becomes

\[
 \log\delta_{s-a,r}
 =\log(r!)+\sum_{v=1}^{s-a}(v+a)\log v.             \tag{2.2}
\]

Euler--Maclaurin/Stirling estimates, uniformly for `a=O(sqrt(s))` and
`0<=r<a`, give

\[
 \sum_{v\le L}v\log v
 =\frac12L^2\log L-\frac14L^2+O(L\log L),          \tag{2.3}
\]

and therefore

\[
 \log\delta_{s-a,r}
 =\frac12s^2\log s-\frac14s^2
   +O(s^{3/2}\log s).                               \tag{2.4}
\]

Summing (2.4) over `d=s/2+O(1)` labels proves

\[
 \log D_{\rm tail}(s)
 :=\log\prod_{(j,r)\in\mathcal E_s}\delta_{j,r}
 =\frac14s^3\log s-\frac18s^3
  +O(s^{5/2}\log s).                               \tag{2.5}
\]

Dividing by `d` proves (0.4).  This calculation is deliberately favorable:
the full determinant has a leading `Theta(s^4 log s)` bulk, while (2.5)
pretends that all of that common bulk has already been cancelled by the
determinantal divisor.

## 3. Inhomogeneous Siegel budget

### 3.1 Raw matrix

The entries of the derivative matrix satisfy

\[
 A_{h;(j,r)}=(h)_rj^{h-r},\qquad h<N.
\]

Their logarithmic height is `O(s^2 log s)`.  A box-principle or ordinary
Siegel estimate with `N` equations and `Q+1` augmented unknowns has exponent
`N/(d+1)=Theta(s)`, hence only

\[
 \log H=O(s^3\log s).                               \tag{3.1}
\]

### 3.2 Determinant-divisor best case

Bombieri--Vaaler can replace raw row height by a primitive Pluecker quotient.
The block-LU supplies one nonzero triangular minor, but not the gcd of all
maximal minors.  Nevertheless, grant the strongest plausible cancellation:
all first-`N` bulk cancels and the entire remaining quotient is only
`D_tail(s)`.  Distributing its logarithm evenly among the `d` free directions
gives exactly (0.4):

\[
 \log H_{\rm optimistic}
 \leq\frac1d\log D_{\rm tail}(s)
 =\frac12s^2\log s-\frac14s^2+o(s^2).              \tag{3.2}
\]

This is supercritical.  Moreover, a product bound for `d+1` homogeneous
kernel vectors does not say that a vector with marked coordinate `+/-1`
receives the average share.  The marked vector may be the exceptional long
direction.  Thus (3.2) is not an available affine theorem; it is an
optimistic lower benchmark for the method's loss.

### 3.3 Why row division is not a repair

Dividing the transformed row `h` by `delta_h` makes the diagonal one over
`Q`, but is not an integral unimodular operation.  Its denominators reappear
at finite places and in the adelic height by the product formula.  Applying
an absolute/inhomogeneous Siegel lemma to the divided matrix therefore pays
the same pivot height.  The normalization cannot be counted as free.

## 4. Bost--Kunnemann extension budget

For the exact sequence

\[
 0\to K_s\to E_s\to\mathbf Z\to0,
 \qquad \operatorname{rk}K_s=d,                    \tag{4.1}
\]

Bost--Kunnemann identifies the extension size with the distance of the
specific affine phase from the kernel lattice.  The uniform theorem reduces
to the covering-radius inequality

\[
 \rho(K_s)\lambda_1(K_s^*)\le d/2.                 \tag{4.2}
\]

The block-LU statements prove rational full rank and give a selected minor.
They do not determine:

1. the primitive row lattice or the gcd of all `N`-minors;
2. the first minimum `lambda_1(K_s^*)`;
3. the pairing of the distinguished extension phase with a short dual
   direction.

Consequently (4.2) cannot use (0.3) directly.  Determinant/covolume data alone
also cannot lower-bound a first minimum in growing rank; a lattice may have
one arbitrarily short dual direction while preserving its determinant.

Even if one inserts the unjustified favorable surrogate

\[
 -\log\lambda_1(K_s^*)
 \le \frac1d\log D_{\rm tail}(s),                  \tag{4.3}
\]

(4.2) yields (0.4) plus `O(log s)`, still not `o(s^2)`.  Without the
`d`-th root fiction, charging `D_tail` gives `Theta(s^3 log s)`.

Thus the extension formalism is the correct owner of the marked coordinate,
but the explicit diagonal is not the missing phase estimate.

## 5. The anchor-specific cancellation and its limit

Let

\[
 p_h(X)=\prod_{t<h}(X-\lambda_t).
\]

For the row labelled `(j,r)`, the transformed anchor is `p_h(s)`.  The
diagonal ratio is

\[
 R_{j,r}:=\frac{|p_h(s)|}{\delta_{j,r}}
 =\frac{(s-j)^r}{r!}
  \prod_{i<j}\left(\frac{s-i}{j-i}\right)^{s-i}.    \tag{5.1}
\]

For a tail label `j=s-a`, `a=O(sqrt(s))`, expansion of
`log(1+a/v)` gives

\[
 \log R_{s-a,r}=O(as+a^2\log s)
 =O(s^{3/2}\log s)=o(s^2).                         \tag{5.2}
\]

This is a real structural gain and should be retained in any future
endpoint-specific construction.

It does not close the current route.  For `j=alpha s+O(1)` and bounded
`r/s`, the product part of (5.1) satisfies

\[
 \log R_{j,r}=s^2 I(\alpha)+O(s\log s),             \tag{5.3}
\]

where

\[
 I(\alpha)=\int_0^\alpha(1-x)
 \log\frac{1-x}{\alpha-x}\,dx
\]

\[
 =\frac12\left[
 \alpha(1-\alpha)
 -(1-\alpha)^2\log(1-\alpha)
 -\alpha(2-\alpha)\log\alpha\right].              \tag{5.4}
\]

Its maximum on `(0,1)` is approximately

\[
 \max I=0.508198846\ldots
 \quad\text{at}\quad\alpha=0.361896257\ldots .    \tag{5.5}
\]

Hence the direct diagonal anchor ledger is critical `exp(c s^2)`, not
`exp(o(s^2))`.  Off-diagonal back-substitution and the `d` free tail columns
may create additional cancellation, but neither an inhomogeneous Siegel
lemma nor the uniform extension theorem proves such cancellation.

Most importantly, (5.1) depends on the particular right-hand side `b_s`,
whereas `lambda_1(K_s^*)` and the uniform covering radius depend only on the
homogeneous kernel.  Subquadratic tail ratios cannot be substituted for a
dual-minimum theorem.

## 6. Conclusion

The near-square triangular restriction is useful for rational structure but
does not close the integral height gate through generic geometry of numbers.
The exact failure is quantitative:

```text
raw Siegel:                         O(s^3 log s)
optimistic tail-pivot d-th root:    (1/2)s^2 log s+O(s^2)
uniform extension with same fiction:(1/2)s^2 log s+O(s^2)
direct anchor diagonal ratio:       (0.508198846...+o(1))s^2
required:                           o(s^2)
```

A viable next theorem must use the distinguished anchor phase and prove
global cancellation between the early critical rows and the `Theta(s)` tail
degrees of freedom.  It cannot follow from the LU diagonal, determinant,
ordinary inhomogeneous Siegel lemma, or uniform Bost--Kunnemann covering
radius alone.

## 7. Reproduction

Run

```powershell
python computations/check_t4_h3_triangular_nearsquare_extension_budget.py
```

The checker verifies the exact dimension ratios, tail-label scale, numerical
convergence in (0.4), the anchor-ratio formulas, and the critical constant in
(5.5), using only logarithmic sums and bounded memory.

