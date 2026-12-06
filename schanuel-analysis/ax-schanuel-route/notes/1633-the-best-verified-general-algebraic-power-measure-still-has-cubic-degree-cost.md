# Note 1633. The best verified general algebraic-power measure still has cubic degree cost

## 1. Scope and notation

Fix

\[
 \theta=\beta^\alpha=\exp(\alpha\log\beta),
 \qquad \beta\in\overline{\mathbf Q}^{\times}\setminus\{1\},
 \quad \alpha\in\overline{\mathbf Q}\setminus\mathbf Q,       \tag{1.1}
\]

with a fixed determination of the logarithm.  For

\[
 0\ne P\in\mathbf Z[Y],\qquad \deg P\le D,qquad
 \log H(P)\le B,                                             \tag{1.2}
\]

write \({\cal M}_\theta(D,B)\) for an upper bound on
\(-\log|P(\theta)|\).  Thus `height' below always means the
**logarithmic coefficient height** \(B\), not \(H(P)\) itself.

This audit is deliberately restricted to an algebraic power of an algebraic
number.  A measure for \(e^\gamma\) with algebraic \(\gamma\) is a different
theorem: in (1.1), the exponent \(\alpha\log\beta\) is transcendental, not
algebraic.  Recent improvements for values of the exponential function at
algebraic arguments therefore cannot be substituted here.

## 2. The strongest general bound that can be verified

Waldschmidt's Theorem 4.7 states that

\[
 \boxed{
 {\cal M}_\theta(D,B)
 \ll_\theta
 D^3(B+\log D)
 {\log(B+e)+\log D\over(1+\log D)^2}.}                       \tag{2.1}
\]

The source is M. Waldschmidt,
[*Transcendence measures for exponentials and logarithms*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C5635244FCFA72CC15E5DFA69FFB568E/S1446788700021431a.pdf/div-class-title-transcendence-measures-for-exponentials-and-logarithms-div.pdf),
J. Austral. Math. Soc. A **25** (1978), Theorem 4.7, pp. 459--460.
The displayed theorem combines Waldschmidt's logarithmic-form estimate in the
large-height range with G. V. Chudnovsky's Theorem 1.5 in the complementary
range.  Immediately before Theorem 4.7 the two inputs are written as

\[
 D^3 B\,{\log B\over(1+\log D)^2}
 \quad(B>D),                                                  \tag{2.2}
\]

and

\[
 D^3(B+\log D)
 {\bigl(\log(B+e)+\log D\bigr)^2\over(1+\log D)^3},           \tag{2.3}
\]

up to constants and harmless regularization.  Their envelope gives (2.1).

This is not merely an old estimate quoted from memory.  A 2025 peer-reviewed
algorithmic application, S. Gallego-Hernandez and A. Mansutti,
[*On the existential theory of the reals enriched with integer powers of a
computable number*](https://drops.dagstuhl.de/storage/00lipics/lipics-vol327-stacs2025/html/LIPIcs.STACS.2025.37/LIPIcs.STACS.2025.37.html),
STACS 2025, still uses exactly Waldschmidt's \(D^3\) algebraic-power row and
separates it from the \(D^2\) row for \(e^\gamma\).  The literature search
through 4 December 2026 found no later general theorem replacing (2.1) by a
quadratic-degree bound.  That is a report of the verified literature, not a
claim that an improvement is logically impossible.

## 3. What the earlier papers contribute

The historical estimates must be compared in the same two-parameter
normalization.

| source | verified role for general \(\beta^\alpha\) | degree/height verdict |
|---|---|---|
| Gel'fond (1935--49) | first effective measures; Brownawell quotes \(D^3s(\log s)^{2+\varepsilon}/(1+\log D)^3\), \(D+B\le s\) | cubic in \(D\), with worse coupled logarithmic scale |
| Cijsouw (1972 thesis; 1974 papers) | sharpened several classical measures and special ranges; Waldschmidt explicitly records these as predecessors | no verified uniform \(D^2B\) theorem for arbitrary algebraic base and irrational algebraic exponent |
| Chudnovsky (1974/75), Theorem 1.5 | supplies (2.3), the low-height half used by Waldschmidt | still has the factor \(D^3\) |
| Waldschmidt (1978), Theorem 4.7 | combines the best ranges into (2.1), with effective constant depending on the fixed algebraic data | best verified general separated bound; cubic degree cost |

The Gel'fond quotation is in W. D. Brownawell,
[*An ``ideal'' transcendence measure*](https://api.pageplace.de/preview/DT0400.9781107108073_A23760088/preview-9781107108073_A23760088.pdf),
in *Diophantine Analysis* (1986), pp. 1--2.  The original Cijsouw paper
[*Transcendence measures of certain numbers whose transcendency was proved by
A. Baker*](https://numdam.org/item/CM_1974__28_2_179_0.pdf) treats a broader
nested-exponential class; its displayed exponent is substantially larger and
does not furnish the missing quadratic algebraic-power row.  It must not be
silently identified with Cijsouw's special \(e^\pi\) estimate.

## 4. The exact exponent obstruction

For every polynomial-height regime \(B=D^\kappa\), \(\kappa>0\), (2.1) has
the core size

\[
 {\cal M}_\theta(D,D^\kappa)
 \asymp_{\rm logs} {D^3B\over\log D}.                        \tag{4.1}
\]

Against the desired Hermite--Pade scale \(D^2B\), the ratio is

\[
 { {\cal M}_\theta(D,B)\over D^2B}
 \asymp_{\rm logs}{D\over\log D}\longrightarrow\infty.      \tag{4.2}
\]

The negative powers of \(\log D\) do not change the polynomial exponent.
Nor does saying that \(\theta\) has transcendence type at most four: the type
packages \(D+B\) into one variable and is too coarse for the resultant ledger.

Consequently, no bound of the form

\[
 {\cal M}_\theta(D,B)\ll_\theta D^2B\,(\log(D+B))^C          \tag{4.3}
\]

is presently verified for arbitrary data (1.1).  Equation (4.3), or an
equivalent special theorem for the actual resultant family, would be a genuine
new input rather than a reparameterization of Gel'fond, Cijsouw, Chudnovsky,
or Waldschmidt.

## 5. The real special-parameter exceptions

There is a quadratic-degree phenomenon for

\[
 e^\pi=(-1)^{-i},                                            \tag{5.1}
\]

which is indeed an algebraic power with quadratic exponent and torsion base.
Waldschmidt's Figure 2 gives three range-dependent measures:

\[
\begin{array}{c|c}
 B\ge D(\log D)^3
   & D^2 B\,\log B\,(1+\log D),\\
 D(\log D)^{-1}\le B\le D(\log D)^3
   & D(B+D)^2/\log B,\\
 B\le D(\log D)^{-1}
   & D(B+\log D)^2\log D.
\end{array}                                                   \tag{5.2}
\]

Thus the high-height range really has polynomial degree exponent two (with
logarithmic losses).  This does **not** give (4.3) for arbitrary \(\beta,\alpha\):
the proof uses the torsion identity behind \((-1)^{-i}\), and the other ranges
are not a uniform \(D^2B\) estimate.  Moreover the corresponding anchored pair
\((i\pi,e^\pi)\) lies in Nesterenko's modular/CM algebraic-independence
subfamily already isolated in Note 1621; it does not address a general
\((\log\beta,\beta^\alpha)\).

Waldschmidt also records that Šidlovskii obtained a sharper large-\(D\) result
when the exponent is quadratic.  The accessible statement there supplies no
formula, and this audit does not promote that historical remark into a
uniform \(D^2B\) theorem.  What is fully explicit and reusable is (5.2) for
\(e^\pi\).  In particular, “quadratic exponent” alone is not a verified license
to replace (2.1) in Note 1620.

## 6. Consequence for the current route

Note 1622 used the correct general measure and its deficit survives this
modern audit.  The exact options remain:

1. prove a new general or relation-family-specific measure with degree cost
   at most \(D^2\) times the logarithmic height;
2. force the surviving minimal counterexample onto a special locus with an
   independently proved quadratic measure;
3. produce superquadratic anchored smallness without paying the same factor in
   degree or coefficient height.

The first option is itself a major transcendence-measure advance.  The known
\(e^\pi\) exception shows that special arithmetic can lower the degree cost,
but it does not supply that arithmetic for the generic algebraic-power anchor.

