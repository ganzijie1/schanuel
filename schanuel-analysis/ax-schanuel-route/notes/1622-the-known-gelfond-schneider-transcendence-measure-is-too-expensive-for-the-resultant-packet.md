# Note 1622. The known Gel'fond--Schneider transcendence measure is too expensive for the resultant packet

## 1. The quantitative theorem actually available

Fix

\[
 \theta=\beta^\alpha=\exp(\alpha\log\beta),
 \qquad \beta\in\overline{\mathbf Q}^{\times}\setminus\{1\},
 \quad \alpha\in\overline{\mathbf Q}\setminus\mathbf Q,       \tag{1.1}
\]

with one nonzero determination of $\log\beta$.  Waldschmidt's Theorem 4.7
gives a transcendence measure for exactly this number.  In his notation,
if $0\ne F\in\mathbf Z[Y]$ has degree at most $N$ and ordinary
multiplicative height at most $\mathcal H$, then

\[
 -\log|F(\theta)|\le
 C_\theta N^3(\log\mathcal H+\log N)
 {\log\log\mathcal H+\log N\over(1+\log N)^2}.              \tag{1.2}
\]

Here and below harmless regularizations by $N+1$, $e+\log\mathcal H$ are
understood for small parameters.  The constant is effective and depends
only on the fixed algebraic data and the chosen logarithm.  The exact
source is M. Waldschmidt,
[*Transcendence measures for exponentials and
logarithms*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C5635244FCFA72CC15E5DFA69FFB568E/S1446788700021431a.pdf/div-class-title-transcendence-measures-for-exponentials-and-logarithms-div.pdf),
J. Austral. Math. Soc. (Series A) 25 (1978), 445--465, Theorem 4.7.
The paper defines a transcendence measure on page 445 and records the
$N^3$, height, and logarithmic exponents explicitly on pages 459--460.

This improves the earlier Gel'fond estimate quoted in W. D. Brownawell,
[*An ``ideal'' transcendence
measure*](https://api.pageplace.de/preview/DT0400.9781107108073_A23760088/preview-9781107108073_A23760088.pdf),
in *Diophantine Analysis*, LMS Lecture Note Series 109 (1986), 1--20:

\[
 -\log|F(\theta)|
 <N^3s(\log s)^{2+\varepsilon}(1+\log N)^{-3},
 \qquad N+\log\mathcal H\le s.                              \tag{1.3}
\]

Thus the useful general measure has transcendence type at most four, but
its separated degree cost is cubic.  The special quadratic-exponent and
$e^\pi$ literature has range-dependent improvements; those do not give a
uniform better theorem for arbitrary algebraic irrational $\alpha$ in
(1.1).

## 2. Passing from integer coefficients to a fixed number field

Note 1620 uses $R\in K[Y]$ for a fixed number field $K$.  This causes no
change in the exponents, but it does require a coefficient norm ledger.
Let $k=[K:\mathbf Q]$, let $D=\deg R\ge1$, and choose
$\delta\in\mathcal O_K\setminus\{0\}$ with
$\delta R\in\mathcal O_K[Y]$.  Choose $B\ge\log16$ so that

\[
 \log\sum_j|\sigma(\delta c_j)|\le B
 \quad(\sigma:K\hookrightarrow\mathbf C),
 \qquad \log^+|\sigma(\delta)|\le B,                       \tag{2.1}
\]

where $R=\sum c_jY^j$.  The coefficient norm

\[
 F(Y)=\prod_{\sigma:K\hookrightarrow\mathbf C}
             \sigma(\delta R)(Y)\in\mathbf Z[Y]\setminus\{0\} \tag{2.2}
\]

satisfies

\[
 \deg F\le kD,qquad \log H(F)\le kB.                     \tag{2.3}
\]

At the selected embedding, one factor in (2.2) is
$\delta R(\theta)$.  Bounding the other $k-1$ factors by their coefficient
$L^1$ norms gives

\[
 -\log|R(\theta)|
 \le {\cal M}_{\theta,\mathbf Z}(kD,kB)
      +kB+(k-1)D\log^+|\theta|.                            \tag{2.4}
\]

Consequently, for a standard global logarithmic coefficient-height budget
$H$ (absorbing the denominator clearer), the fixed-field version of (1.2)
has the safe asymptotic form

\[
 \boxed{
 {\cal M}_{\theta,K}(D,H)
 \ll_{\theta,K}
 D^3(H+D+\log(D+2))
 {\log(H+D+e)+\log(D+2)\over(1+\log(D+2))^2}
 +H+D.}                                                    \tag{2.5}
\]

The $O(D)$ allowance covers the conversion between integral-basis,
projective, and $L^1$ coefficient heights.  It is important that taking a
coefficient norm does not reduce the cubic degree exponent.

## 3. Exact substitution into Note 1620

Use all notation of Note 1620.  For

\[
 R_A(Y)=\operatorname {Res}_X(P,A),qquad A={\cal D}^rQ,
\]

the proved ledgers are

\[
 D_R:=\deg R_A\le d b_A+e a_A,                              \tag{3.1}
\]

and

\[
 H_R:=a_Ah_1(P)+d\{h_1(Q)+r[h(\alpha)+
       \log(2(a+b+1))]\}+\log((d+a_A)!).                   \tag{3.2}
\]

After enlarging $H_R$ by a fixed $K$-dependent linear conversion term,
Theorem 4.7 turns criterion (TM) into the entirely explicit sufficient
condition

\[
\begin{split}
 S>{}&(d-1)U+a_AL\\
 &+C_{\theta,K}D_R^3(H_R+D_R+\log(D_R+2))
 {\log(H_R+D_R+e)+\log(D_R+2)
  \over(1+\log(D_R+2))^2}.
                                                               \tag{3.3}
\end{split}
\]

Lower-order $H_R+D_R$ terms have been absorbed into the constant.  Formula
(3.3), rather than qualitative Gel'fond--Schneider, is the priced target
for the current resultant route.

## 4. The Hermite--Pade dimension ledger

Suppose $Q$ has bidegree at most $(a,b)$.  It has

\[
                         m=(a+1)(b+1)                         \tag{4.1}
\]

coefficients.  Unless the interpolation equations are dependent for a new
structural reason, a nonzero polynomial can satisfy at most $m-1$
independent homogeneous jet conditions.  The resultant degree is linear:

\[
 D_R\le db+ea\ll_{P}a+b,                                    \tag{4.2}
\]

whereas the available contact count is at most quadratic:

\[
                         T\le(a+1)(b+1)-1=O((a+b)^2).         \tag{4.3}
\]

Give the interpolation method every favorable allowance: let $B$ be the
arithmetic/analytic scale paid per coefficient or jet and suppose its
small-value gain reaches

\[
                   S_{\rm HP}=O(TB)=O(D_R^2B),               \tag{4.4}
\]

while the same construction has resultant height budget only
$H_R+D_R=O(B)$ after all denominator and derivative costs.  This is already
more optimistic than (3.2) for a high derivative order.  The measure term
in (3.3) is then

\[
 {\cal M}_{\theta,K}(D_R,H_R)
 \gg_{\rm scale}{D_R^3B\over\log(D_R+2)},                  \tag{4.5}
\]

up to logarithms of $B$.  Therefore

\[
 {{\cal M}_{\theta,K}\over S_{\rm HP}}
 \asymp_{\rm scale}{D_R\over\log D_R}\longrightarrow\infty. \tag{4.6}
\]

There is no exponent space in this ordinary dimension/height regime.
Balanced bidegrees make the mismatch especially transparent: with
$a\asymp b\asymp n$, the best contact count is $O(n^2)$, but the known
measure charges essentially $n^3$ times the same height scale.

The actual derivative ledger is worse.  If one consumes
$r\asymp ab\asymp n^2$ consecutive radial jets, (3.2) alone contributes

\[
                         H_R\gg n^2\log n,                   \tag{4.7}
\]

so the measure is of order at least $n^5$ up to logarithms, while a
fixed-radius Taylor/Hermite gain from $r$ conditions is only of quadratic
order times its local contraction scale.

This comparison is not a universal impossibility theorem for every future
auxiliary construction.  It says precisely what a successful refinement
must add: a smallness source whose gain is superquadratic in $D_R$ without
charging the same factor to coefficient height, a resultant of degree
$o(a+b)$, or a special measure with degree exponent at most two.  Standard
Hermite--Pade dimension counting, Ferrers unisolvence, and more radial jets
provide none of these.

## 5. Interaction with the other losses

Even beating the transcendence-measure term would not by itself close
(3.3).  One must also control

\[
                         (d-1)U+a_AL.                        \tag{5.1}
\]

These are values on the unselected algebraic branches of $P(X,\theta)$ and
the leading $X$-coefficient.  The comparison above temporarily sets them
to zero, so its negative conclusion is conservative: the known measure
already dominates the optimistic interpolation gain before branch losses
are charged.

## 6. Conclusion

There is a genuine, effective, one-variable transcendence measure for every
Gel'fond--Schneider number $\beta^\alpha$, and it does fill the formal blank
in Note 1620(TM).  But the best uniform formula used here has cubic degree
cost.  A bivariate Hermite--Pade polynomial supplies only quadratically many
independent contacts relative to the linear resultant degree, and its
denominator/derivative costs enter the same logarithmic height appearing in
the measure.  Hence the substitution produces no positive exponent gap.

The checker `tools/check-gelfond-schneider-measure-gap.py` verifies the
coefficient-norm degree ledger, the resultant degree/contact comparison,
and the asymptotic $D/\log D$ deficit in the optimistic regime.
Note 1627 tests whether consecutive rational centers and a common Kummer
norm can amortize this deficit; the exact norm ledger shows that they
instead multiply it by a fourth power of the reduced denominator.
