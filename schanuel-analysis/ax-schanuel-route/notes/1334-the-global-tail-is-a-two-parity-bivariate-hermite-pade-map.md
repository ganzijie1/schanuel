# The global tail is a two-parity bivariate Hermite--Pade map

> **Relation to the earlier audit.**  The parity--Laurent identities below
> are equivalent, after an index shift, to the exact formulas in root Notes
> 1024--1025.  Their role here is not a new rank claim: they place the new
> pure-drain reduction of Note 1333 in that already verified coordinate
> system.

## 1. Exact bivariate parity split

Put

\[
                         X=xy,\qquad Y=x/y.
\]

For (e=i-j) and (epsilon\in\{0,1\}), define the Laurent polynomial

\[
 P^{(\epsilon)}_{ij}(X,Y)
 =\sum_{\substack{0\le k\le i+j\\k+e\equiv\epsilon\ (2)}}
 {i+j\choose k}
 X^{(k+e-\epsilon)/2}Y^{(k-e-\epsilon)/2}.       \tag{1.1}
\]

The exponents are integers, although either can be negative.  Term by term,

\[
 x^\epsilon
 X^{(k+e-\epsilon)/2}Y^{(k-e-\epsilon)/2}
 =x^k y^e.
\]

Consequently one has the exact identity

\[
 y^{i-j}(1+x)^{i+j}
 =P^{(0)}_{ij}(X,Y)+xP^{(1)}_{ij}(X,Y).            \tag{1.2}
\]

No asymptotic or leading-term passage is involved.

## 2. Exact row dictionary

The original node column is

\[
 f_{ijuv}(x,y)
 =y^{i-j}(1+x)^{i+j}\exp(x(uy+v/y)).              \tag{2.1}
\]

Since (x(uy+v/y)=uX+vY), (1.2) gives

\[
 f_{ijuv}
 =\left(P^{(0)}_{ij}(X,Y)+xP^{(1)}_{ij}(X,Y)\right)
   e^{uX+vY}.                                      \tag{2.2}
\]

For a row ((q,n)), let

\[
 \epsilon\equiv q+n\pmod2,
 \qquad p={q+n-\epsilon\over2},
 \qquad t={q-n-\epsilon\over2}.                   \tag{2.3}
\]

Then (x^\epsilon X^pY^t=x^qy^n), and therefore

\[
 [x^qy^n]f_{ijuv}
 =[X^pY^t]\,P^{(\epsilon)}_{ij}(X,Y)e^{uX+vY}.    \tag{2.4}
\]

Thus the even and odd angular rows are precisely the two components of one
bivariate exponential-polynomial coefficient map.

## 3. Reformulation of GLOBAL TAIL INJECTIVITY

For coefficients (c_{ijuv}), set

\[
 F_\epsilon(X,Y)=
 \sum_{i,j,u,v}c_{ijuv}P^{(\epsilon)}_{ij}(X,Y)e^{uX+vY}.
                                                               \tag{3.1}
\]

GTI from Note 1333 says that an element of the early boundary kernel cannot
have all selected late coefficients of both (F_0) and (F_1) equal to
zero.  The nodes are the rectangular integer grid

\[
                         (u,v)\in\{0,\ldots,2L\}^2,              \tag{3.2}
\]

while the multiplicity vectors are the explicit pairs
((P^{(0)}_{ij},P^{(1)}_{ij})), (0\le i,j\le L).

This identifies the appropriate determinant technology.  A tensor
confluent Vandermonde handles a rectangular coefficient set for monomial
multiplicities.  The remaining work is to prove that the central Ferrers
coefficient set and the paired Laurent multiplicities are connected to
that rectangle by unit triangular exchanges.  These exchanges are the
global counterparts of RGL, the filtered tail, and FACE.

## 4. Why this is stronger than a leading-term argument

The earlier leading-label map retained only the smallest (p+t) term and
had collisions.  Formula (2.4) retains the full two-variable coefficient
array.  Distinct grid nodes are separated by the ordinary bivariate
confluent Vandermonde; collisions can occur only in the finite
multiplicity/Ferrers exchange.  Hence the all-order target becomes:

> **PAIRED FERRERS--HERMITE NONVANISHING.**  The coefficient functionals
> selected by the global central staircase form a basis on the paired
> exponential-polynomial space (3.1), after quotienting by the terminal
> source surplus.

This statement is still unproved, but it is now an interpolation
determinant theorem over rational functions, with no hidden analytic
specialization.

## 5. Verification

`tools/check-bivariate-parity-decomposition.py` compares (2.4), after row
factorial clearing, with the original node-column coefficient formula for
every entry in the first degrees.  It uses (1.1) directly and does not call
the transformed-matrix entry routine.
