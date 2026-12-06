# Note 1598. The next log-product theorem is a pointed height-controlled Ferrers tail

## 1. Verdict

Put

\[
                         \alpha=(\log 2)(\log 3).
\]

The first presently unproved statement in the direct one-centre route
which is, by itself, sufficient to prove that \(\alpha\) is transcendental
is not a new period conjecture and not a formal-group algebraization
theorem.  It is the following pointed, quantitative completion of GLOBAL
TAIL INJECTIVITY.

> **POINTED HEIGHT-CONTROLLED FERRERS TAIL (PHFT).**  Fix
> \(0\ne\alpha\in\overline{\mathbf Q}\), put \(K=\mathbf Q(\alpha)\),
> and let
> \[
>  \mathcal C_L=\{X_1^iX_2^jY_1^uY_2^v:
>       0\le i,j\le L,\ -L\le u,v\le L\}.
> \]
> Let \(J_{L,T}(\alpha)\) be the complete one-centre radial-coefficient
> matrix obtained by restricting \(R^q\mathcal C_L\), \(0\le q<T\), to
> \[
>          X_1=s,\qquad X_2=\alpha/s,\qquad Y_1=2,\qquad Y_2=3,
> \tag{1.1}
> \]
> and taking every Laurent coefficient in \(s\).  Let \(A_0\) be
> evaluation at \((0,0,1,1)\).  For \(T_L=\lfloor L^2\rfloor\) and all
> sufficiently large \(L\), there is
> \(P_L\in K[\mathcal C_L]\) such that
> \[
>       J_{L,T_L}(\alpha)P_L=0,\qquad A_0P_L=1,
>       \qquad \log\|P_L\|_{1,\iota}\le C_\alpha L^2,        \tag{1.2}
> \]
> at the distinguished complex embedding \(\iota:K\hookrightarrow\mathbf C\).

Here the radial derivation is

\[
 R=X_1\partial_{X_1}+X_2\partial_{X_2}
   +X_1Y_1\partial_{Y_1}+X_2Y_2\partial_{Y_2}.              \tag{1.3}
\]

Equivalently, PHFT asks for the anchor coloop

\[
 \operatorname {rank}\binom{J_{L,T_L}}{A_0}
       =\operatorname {rank}J_{L,T_L}+1                     \tag{1.4}
\]

together with a predecessor-compatible, fraction-free inverse whose
distinguished-embedding norm is \(\exp(O_\alpha(L^2))\).  Rank alone is
not sufficient: the height clause is part of the theorem.

## 2. Why PHFT proves the product transcendental

Assume for contradiction that the actual value \(\alpha\) is algebraic
and apply PHFT in \(K=\mathbf Q(\alpha)\).  Define

\[
 f_L(t)=P_L(t\log2,t\log3,2^t,3^t).                         \tag{2.1}
\]

Since \(R\) differentiates (2.1), (1.1)--(1.2) imply

\[
                \operatorname {ord}_{t=1}f_L\ge T_L,
                \qquad f_L(0)=1.                            \tag{2.2}
\]

The frequency box has exponential type at most \(L\log6\), while the
additive degrees contribute only \(O(L\log R)\) on \(|t|=R\).  At
\(R=L\), Jensen therefore gives

\[
 \begin{aligned}
 0
 &\le \log\max_{|t|=L}|f_L(t)|-T_L\log L\\
 &\le C_\alpha L^2+O(L^2)-L^2\log L<0
 \end{aligned}                                               \tag{2.3}
\]

for large \(L\), a contradiction.  This is the valid conditional
calculation of Note 1327 with the missing global construction stated at
the correct quadratic order from Note 1328.

## 3. Exact dependency chain and the first open gate

The audited chain is

\[
 \begin{array}{c}
 \text{all-order local RGL/FACE blocks and clean separated tail}
 \\
 \Downarrow\\
 \text{all-period paired bivariate Ferrers--Hermite tail injectivity}
 \\
 \Downarrow\\
 \text{pointed anchor coloop under one global predecessor splitting}
 \\
 \Downarrow\\
 \text{fraction-free inverse of norm }\exp(O_\alpha(L^2))
 \\
 \Downarrow\\
 \text{PHFT}\ \Longrightarrow\ (\log2)(\log3)\text{ transcendental}.
 \end{array}                                                   \tag{3.1}
\]

The first open rank gate is the second line.  Notes 1333--1335 identify
it exactly as injectivity of the late central coefficient map on the
accumulated early kernel, or equivalently nonvanishing of a paired
bivariate Ferrers--Hermite determinant.  Notes 1336--1341 show that the
needed terminal minor is not uniformly a single top-face Newton prefix:
at \(L=5\) three cells must be exchanged with the adjacent amplitude
face.  Thus the current correct formulation is a **multilevel
amplitude-tower tail-injectivity/leading-staircase theorem**, followed by
pointed survival and a height-stable Bezout inverse.

The later high-Ferrers tail-injectivity statement of Note 1542 is useful
evidence for the same kind of leading-staircase mechanism, but it is not
already PHFT.  Its matrix is a later restricted compatible-jet packet;
one still needs packet identification with the direct log-product radial
matrix, preservation of the anchor quotient, and the quadratic height
bound.  Notes 1557--1577 explicitly retain these comparison and height
gaps.

## 4. What has actually been verified

The finite evidence must be kept in separate columns.

1. The centre-Krylov/anchor checker verifies the single-centre cases
   \((L,T)=(1,5),(2,14),(3,27)\) and several multi-centre dependent-row
   and saturated cases at two primes.  The anchor gains one rank in every
   tested case whose row space has not saturated the source.
2. Terminal anchor gain and top-face support were checked through
   \(L=3\), with the non-top defect profile \((2,1,0,0)\) through
   \(L=4\).
3. Fixed characteristic-zero terminal minors are certified for
   \(L=3,4\), for the repaired two-level profile at \(L=5\), and for the
   returned single-top profile at \(L=6\).  These prove nonvanishing of
   those displayed minors, not a uniform recurrence and not the pointed
   height estimate.
4. The lexicographic tensor-Newton vanishing and unit diagonal are proved
   in Lean.  The coefficient-rank assertion called NPQ is deliberately
   absent from that formalization.
5. Note 1332 proves the clean separated-transition induction for every
   admissible width.  It does not reach the \(\Theta(L^2)\) terminal drain.

Consequently there is no honest statement of the form “verified through
\(L=6\)” for PHFT as a whole.  Different rank pieces reach different
ranges, and the required \(\exp(O(L^2))\) pointed inverse has not been
verified uniformly even on that finite list.

## 5. Why Notes 1591 and 1595 do not refute PHFT

The two Kummer 1-motives

\[
                         [\mathbf Z\xrightarrow{1\mapsto2}\mathbf G_m],
 \qquad [\mathbf Z\xrightarrow{1\mapsto3}\mathbf G_m]       \tag{5.1}
\]

are defined over \(\mathbf Q\).  Their mixed tensor contains the period
\((\log2)(\log3)\).  Under the contradiction hypothesis, the extra scalar
\(\alpha\) also lies in one fixed number field.  Therefore the direct
PHFT construction has neither the generic-endpoint field-of-definition
problem of Notes 1581--1584 nor any need to compare the ordinary
exponential formal germ with Artin--Hasse coordinates at every prime.

Notes 1591 and 1595 rule out a different proof architecture: an integral
full-rank formal chart for the ordinary exponential obtained from standard
Artin--Hasse/Dwork splittings.  PHFT asks only for one scalar auxiliary
section in a mixed two-Kummer coefficient packet and uses exact complex
zeros plus Jensen.  It does not ask for an integral primitive copy of the
whole exponential formal germ.  Note 1595 explicitly leaves open a
faithfully anchored determinant-line theorem; PHFT is of that type.

The no-go results are still a real warning.  If one attempts to prove the
height clause of PHFT by replacing every exponential coordinate with a
standard Artin--Hasse chart, then the \(U^p/p\) transition, hidden Smith
slopes, and nonprimitive tangent return immediately.  A valid proof must
instead obtain its height from the algebraic radial matrix itself:
fraction-free Ferrers elimination, a height-controlled multiminor Bezout
certificate, or a genuinely mixed Frobenius-equivariant determinant line.

## 6. Risk ledger

The three live risks, in logical order, are:

1. **rank:** no all-\(L\) multilevel amplitude-tower recurrence is known;
   the \(L=5\) exchange shows that a single-face prefix theorem is false as
   a uniform template;
2. **pointing:** unpointed tail injectivity does not imply that \(A_0\)
   remains a coloop after all global pages;
3. **height:** Fitting primitivity or existence of some nonzero maximal
   minor does not give an \(\exp(O(L^2))\) normalized vector.  The selected
   predecessor splitting must control denominators and the distinguished
   complex norm simultaneously.

Thus PHFT is substantially narrower than Schanuel, is not contradicted by
the latest p-adic no-go theorems, and is the cleanest current “next
theorem” for the algebraic-endpoint test case.

The checker `tools/check-logproduct-next-theorem-ledger.py` verifies the
source dimensions, the unsaturated quadratic margin, the radial identity,
the Jensen asymptotic, the finite-range ledger, and the scope distinction
from Notes 1591 and 1595.
