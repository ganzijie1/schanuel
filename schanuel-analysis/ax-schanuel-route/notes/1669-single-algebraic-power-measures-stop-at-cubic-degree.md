# Note 1669. Single algebraic-power measures stop at cubic degree and do not give the selected-place bound

## 1. Exact question and normalization

Fix

\[
 b\in\overline{\mathbf Q}^{\,*}\setminus\{1\},\qquad
 \alpha\in\overline{\mathbf Q}\setminus\mathbf Q,
 \qquad \lambda=\log b,\qquad
 \theta=b^\alpha=\exp(\alpha\lambda),
 \tag{1.1}
\]

where one determination of the logarithm is fixed.  Gel'fond--Schneider
proves that \(\theta\) is transcendental.  The numerator produced in Notes
1659 and 1663 is, after taking the relation-field norm, a polynomial value

\[
 0\ne G(\theta),\qquad
 \deg G\le q,\qquad \log H(G)\le B,
 \tag{1.2}
\]

with coefficients in a fixed number field.  In the economical packet,

\[
 q\ll_S T^{1/2},\qquad B\ll_S T\log T.
 \tag{1.3}
\]

The sufficient estimate, only for the actual primitive numerator family
produced by the orbit-Hermite construction, is

\[
 -\log|G(\theta)|
 \le C\bigl(B+q^2\log(q+2)\bigr).
 \tag{1.4}
\]

This note checks whether a published transcendence measure for one
logarithm or one algebraic power proves (1.4).  It cannot be requested for
all polynomials: Note 1670 gives an elementary Dirichlet obstruction with
\(-\log|G(\theta)|\ge qB-O_\theta(q)\).

## 2. The applicable published theorem is cubic in the polynomial degree

Waldschmidt's 1978 paper gives a particularly clean statement.  In his
Theorem 4.7, if \(a,\beta\) are algebraic, \(a\ne0\), \(\log a\ne0\), and
\(\beta\notin\mathbf Q\), then there is a constant
\(C(a,\beta,\log a)>0\) such that

\[
 C N^3(\log H+\log N)
 {\log\log H+\log N\over(1+\log N)^2}
 \tag{2.1}
\]

is a transcendence measure for \(a^\beta\).  Thus, for every nonzero
\(P\in\mathbf Z[X]\) of degree at most \(N\), height at most \(H\), and
\(H\ge16\),

\[
 -\log|P(a^\beta)|
 \le
 C N^3(\log H+\log N)
 {\log\log H+\log N\over(1+\log N)^2}.
 \tag{2.2}
\]

The theorem combines Waldschmidt's logarithmic-form estimate with
Chudnovsky's Theorem 1.5.  Its hypotheses apply exactly to \(a=b\),
\(\beta=\alpha\), and \(a^\beta=\theta\).  Waldschmidt's Theorem 4.6 gives
the preceding approximation measure and spells out the reduction

\[
 |a^\beta-\xi|\gg
 |\beta\log a-\log\xi|
 \tag{2.3}
\]

for an algebraic \(\xi\); the degree of \(\xi\) is the source of the cubic
degree dependence.  This is not a theorem about two algebraically
independent variables.

The statement is printed in M. Waldschmidt, *Transcendence measures for
exponentials and logarithms*, J. Austral. Math. Soc. Ser. A **25** (1978),
445--465, Theorems 4.6--4.7, pp. 459--460:

- [journal PDF, Theorems 4.6--4.7](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C5635244FCFA72CC15E5DFA69FFB568E/S1446788700021431a.pdf/div-class-title-transcendence-measures-for-exponentials-and-logarithms-div.pdf#page=15);
- the cited input is G. V. Chudnovsky, *The Gelfond--Baker method in
  problems of Diophantine approximation*, Colloq. Math. Soc. Janos Bolyai
  **13** (1975), 19--30, Theorem 1.5.

For coefficients in a fixed number field \(K\), take the product of the
coefficient-conjugate polynomials.  It has degree at most \([K:\mathbf
Q]q\) and logarithmic height \(O_K(B+q)\).  The other conjugate factors
have the elementary upper bound \(\exp(O_K(B+q))\).  Consequently (2.2)
retains the same cubic degree scale for (1.2), with a constant depending
on \(K,b,\alpha\).

At the packet scale \(B\asymp q^2\log q\), formula (2.2) is

\[
 -\log|G(\theta)|
 \ll {q^3B\over\log q}
 \asymp q^5,
 \tag{2.4}
\]

up to harmless changes of logarithms.  In the \(T\)-parameter this is
\(O_S(T^{5/2})\), whereas (1.4) is \(O_S(T\log T)\).  Even retaining the
favourable logarithmic quotient in Waldschmidt's exact theorem leaves a
power gap of essentially \(T^{3/2}\).

Brownawell's later summary records the same barrier in Gel'fond's older
notation: for \(\deg P<d\) and \(d+\log H(P)\le s\), the exponent is of
the form

\[
 d^3s(\log s)^{2+\varepsilon}(1+\log d)^{-3}.
 \tag{2.5}
\]

See W. D. Brownawell, *An "ideal" transcendence measure*, in
*Diophantine Analysis* (LMS Lecture Note Series 109, 1986), pp. 11--25,
[statement on pp. 11--12](https://api.pageplace.de/preview/DT0400.9781107108073_A23760088/preview-9781107108073_A23760088.pdf#page=13).
This confirms that (2.2) is not a notational accident.

## 3. A measure for \(\log b\) cannot be substituted

There are stronger-looking measures for a single logarithm.  Waldschmidt's
Corollary 3.7 says that, for fixed algebraic \(b\ne0,1\),

\[
 C_b N^2{\log H+N\log N\over1+\log N}
 \tag{3.1}
\]

is a transcendence measure for \(\lambda=\log b\).  Cijsouw's earlier
Theorem 2 gives the coarser but explicit

\[
 C_bN^2(N+\log H)(1+\log N)^2.
 \tag{3.2}
\]

Sources:

- M. Waldschmidt, loc. cit., Corollary 3.7, p. 453
  ([journal PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C5635244FCFA72CC15E5DFA69FFB568E/S1446788700021431a.pdf/div-class-title-transcendence-measures-for-exponentials-and-logarithms-div.pdf#page=9));
- P. L. Cijsouw, *Transcendence measures of exponentials and logarithms
  of algebraic numbers*, Compositio Math. **28** (1974), 163--178,
  Theorem 2, p. 164
  ([NUMDAM PDF](https://www.numdam.org/item/CM_1974__28_2_163_0.pdf#page=2)).

These estimates apply to \(P(\lambda)\), with one polynomial variable.
They do **not** apply to \(G(\theta)=G(e^{\alpha\lambda})\).  Replacing the
indeterminate in (3.1) by \(e^{\alpha X}\) does not produce an integral
polynomial in \(X\), and the exponents \(m\alpha\lambda\) are not algebraic
arguments to which effective Lindemann--Weierstrass estimates apply.
Therefore the quadratic exponent in (3.1) cannot be imported into (1.2).

Likewise, the recent improvements for \(e^\gamma\) with algebraic
\(\gamma\) concern an E-function at an algebraic argument.  Here
\(\gamma=\alpha\log b\) is transcendental.  The hypothesis fails before
any exponent comparison is made.

This includes the 2026 result of Fischler--Rivoal.  Their Theorem 1 assumes
explicitly that the exponent \(\gamma\in\overline{\mathbf Q}^{*}\) and
proves, for fixed polynomial degree \(\delta\),

\[
 |P(e^\gamma)|>cH^{-\psi(d,\delta,\ell)-\varepsilon},
 \qquad d=[K(\gamma):\mathbf Q].
 \tag{3.3}
\]

It improves the height exponent for exponential values at algebraic
arguments, but \([K(\alpha\log b):\mathbf Q]\) is not finite.  Therefore it
does not apply to \(b^\alpha\).  See S. Fischler and T. Rivoal,
*A new transcendence measure for the values of the exponential function at
algebraic arguments*, Publications mathematiques de Besancon (2026),
Theorem 1 ([journal page and full text](https://pmb.centre-mersenne.org/articles/10.5802/pmb.67/)).
As a separate current cross-check, the 2025 STACS survey table still lists
Waldschmidt's cubic-degree bound for algebraic powers
([Table 1, row \(\alpha^\eta\)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol327-stacs2025/html/LIPIcs.STACS.2025.37/LIPIcs.STACS.2025.37.html#L459)).

## 4. Why \(P(\log b,b^\alpha)\) is a different and stronger problem

An unconditional estimate

\[
 -\log|P(\lambda,\theta)|\le\Phi(\deg P,h(P))
 \tag{4.1}
\]

for every nonzero \(P\in\overline{\mathbf Q}[X,Y]\) would in particular
prove that \(\lambda\) and \(\theta\) are algebraically independent.  That
is precisely the two-dimensional Gel'fond--Schneider/Schanuel anchor under
investigation; it is not a consequence of the one-number measures above.

Now assume for contradiction that there is a fixed irreducible relation

\[
 R(\lambda,\theta)=0.
 \tag{4.2}
\]

Then (4.1) is literally false for every nonzero multiple of \(R\).  A
meaningful statement must be *relative*: it must measure the residue class
of \(P\) in

\[
 \overline{\mathbf Q}[X,Y]/(R)
 \tag{4.3}
\]

and exclude the zero class.  If one eliminates \(X\) using the fixed
relation and takes the norm to \(\overline{\mathbf Q}(\theta)\), the result
is a one-variable polynomial \(G(\theta)\).  For a fixed curve, its degree
and logarithmic height are at most linear in the input degree and height,
up to constants depending on \(R\).  Applying the published theorem then
returns the cubic scale (2.2), not an additive selected-place estimate.

Philippon--Nesterenko ideal measures do not change this conclusion.  They
give lower bounds for ideals at points already known to have sufficient
transcendence degree, or algebraic-independence criteria from families of
auxiliary polynomials.  They do not furnish the missing relative local
inequality on an *assumed unknown relation curve*.  Brownawell's ideal
measure, for example, concerns ideals at
\((1,e^z,e^{\beta z})\) and gives

\[
 \log|I(1,e^z,e^{\beta z})|
 >-c_\beta N^2t^2/(1+\log t)-cN;
 \tag{4.4}
\]

its corollary for two relatively prime polynomials costs
\(N^6t^2/(1+\log t)\).  These are simultaneous-approximation/ideal
magnitudes, not a selected-place bound for a single residue class modulo
\(R\).  See Brownawell, loc. cit., theorem and Corollaries 1--2,
[pp. 14--15](https://api.pageplace.de/preview/DT0400.9781107108073_A23760088/preview-9781107108073_A23760088.pdf#page=16).

## 5. Exact tier audit

For arbitrary nonzero \(G\) with the same degree and height bounds, the
verified state is:

| proposed cost | published for \(G(b^\alpha)\)? | consequence |
|---|---:|---|
| \(B+q^2\log q\) | impossible uniformly | viable only as a family-specific orbit-Hermite theorem |
| \(qB\), up to logs | no | still too large at (1.3) |
| \(q^2B\), up to logs | no | still too large at (1.3) |
| \(q^3B\), with favourable logarithmic quotients | yes | Waldschmidt--Chudnovsky, Theorem 4.7 |

The answer remains negative even if the hypothetical \(qB\) or \(q^2B\)
tiers were granted.  At (1.3),

\[
 qB\asymp T^{3/2}\log T,qquad
 q^2B\asymp T^2\log T,qquad
 B+q^2\log q\asymp T\log T.
 \tag{5.1}
\]

Thus neither multiplicative tier closes the analytic ledger.

There are genuine special subclasses.  A binomial
\(G(X)=X^m-\gamma\), with controlled algebraic \(\gamma\), reduces to one
linear form in logarithms and can have a much stronger estimate.  The
consecutive-centre Vandermonde minors of Note 1663 factor into such
binomials.  General mixed Hermite minors have a Schur-type residual with
many terms, so this exception does not cover the auxiliary numerator.

## 6. Conclusion

The existing single-logarithm literature proves a quadratic-degree measure
for \(\log b\), but it is the wrong variable.  The applicable algebraic-
power theorem for \(b^\alpha\) is cubic in the polynomial degree.  Passing
to a fixed assumed relation curve merely reduces the relative problem back
to that cubic one-variable theorem.  No checked theorem of Cijsouw,
Feldman, Chudnovsky, Waldschmidt, Philippon, or Nesterenko yields any of
the three requested lower tiers for the general mixed numerator.

Accordingly, (1.4) is not a restatement of a known transcendence measure.
It must be a new relation-sensitive, family-specific selected-complex-place
estimate.  The only currently justified shortcuts are the factored
binomial extreme minors of Note 1663 and the first divided-difference
residual of Note 1668; Note 1670 proves that the special family cannot be
discarded from the statement.
