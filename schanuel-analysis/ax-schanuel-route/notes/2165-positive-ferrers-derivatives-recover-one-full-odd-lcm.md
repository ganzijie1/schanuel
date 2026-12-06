# Note 2165. Positive Ferrers derivatives recover one full odd lcm

## 1. Correction to the naive large-prime audit

The relevant relation block does not use only the zero-th Cayley value.
Its Ferrers rows are shifted derivative/commutator rows
(alpha+e_0), so every row differentiates the cleared Cayley polynomial
at least once.  This changes the moving-prime ledger completely: positive
derivatives recover a full odd lcm.

## 2. Exact one-variable divisor

For odd (M), put

\[
 L_M=\operatorname{lcm}(1,3,\ldots,M),\qquad
 U_M(X)=2\sum_{\substack{1\le j\le M\\j\ {m odd}}}
 {L_M\over j}X^j\in\mathbf Z[X].                           \tag{2.1}
\]

For every (k\ge1),

\[
 {d^kU_M\over dX^k}
 =2L_M\sum_{j\ge k,\ j\ {m odd}}
 (j-1)(j-2)\cdots(j-k+1)X^{j-k}.                           \tag{2.2}
\]

Therefore

\[
 \boxed{U_M^{(k)}(X)\in2L_M\mathbf Z[X]\qquad(k\ge1).}    \tag{2.3}
\]

The content of (U_M') is exactly (2L_M), because its constant
coefficient is (2L_M).  Thus one full (L_M) is the strongest universal
divisor already visible at first derivative order.

The same statement holds for the Weyl commutator derivation.  If
(delta=[\,cdot\,,M_h]), then (delta X) is an integral rational
function commuting with (X), and the chain rule writes every
(delta^kU_M(X)), (k\ge1), as an integral combination of positive
ordinary derivatives (2.2).  After the fixed resolvent denominator lattice
of Note 2152 is separated, every positive commutator still contains
(L_M).

## 3. Multivariate homogeneous relation

Let (P) have degree (d), and clear the common odd denominator by

\[
 \mathcal P_M
 =L_M^d P\left({U_{1,M}\over L_M},\ldots,
                    {U_{n,M}\over L_M}\right).             \tag{3.1}
\]

Every positive mixed derivative of (mathcal P_M) differentiates at
least one (U_{i,M}).  By (2.3) and the multivariate chain rule,

\[
 \boxed{delta^\alpha\mathcal P_M\in L_M\mathcal A
 \qquad(|\alpha|\ge1),}                                   \tag{3.2}
\]

where (mathcal A) is the integral Cayley-resolvent lattice after fixed
denominators are cleared.

All rows of the Ferrers block of Note 2134 have the form
(alpha+e_0), hence positive order.  For a block with (m) rows,

\[
 \boxed{L_M^m\mid\det B_M.}                               \tag{3.3}
\]

Note 2163 transports this divisor into the complete conjugate-tuple minor
without multiplying cofactor costs.

## 4. Exact recovery fraction

Before content, a degree-(d) relation row pays (L_M^d).  Equation
(3.3) universally recovers one (L_M) per Ferrers row.  Thus

\[
 \boxed{\chi_{\rm universal}={1\over d}.}                  \tag{4.1}
\]

For the direct worst radius (ho=1/2) and Dirichlet exponent (mu=2),
Note 2164 requires

\[
 \chi>1-{\log2\over2d}.                                   \tag{4.2}
\]

Comparison gives

\[
 {1\over d}>1-{\log2\over2d}
 \quad\Longleftrightarrow\quad
 1>d-{\log2\over2}.                                      \tag{4.3}
\]

This holds exactly for (d=1) and fails for every (d\ge2).  Hence:

1. the moving-prime lcm is completely controlled in the linear case;
2. the direct nonlinear Cayley packet still has a residual lcm entropy of
   (d-1) copies per Ferrers row;
3. higher Ferrers order does not improve the ratio, because every positive
   derivative has one universal (L_M), not one copy per polynomial
   degree.

## 5. The surviving nonlinear target

For (d\ge2), a successful construction must do one of the following:

1. prove an additional relation-specific divisor
   (L_M^{(d-1+\epsilon)m}) beyond (3.3);
2. linearize the relation in an arithmetic Veronese chart without paying
   (L_M^d) for each original monomial;
3. replace the Cayley power series by a resolvent quadrature whose common
   denominator entropy is at most one copy per positive Ferrers row.

The first option is constrained by the fixed-prime IDD of Notes
2154--2162.  The second and third are now the live Ax--Schanuel bridge
problems.

Run `python tools/check-note2165-ferrers-derivatives-recover-one-odd-lcm.py`.

