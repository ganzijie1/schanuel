# Note 1514. The Spencer-saturated rows are a restricted-curvature Krylov chain

## 1. Exact first-Bockstein formula

Work in one fixed commuting excess-normal direction and put

\[
 Q=\delta^p-\delta,
 \qquad
 C=C_p={Q+\partial\over p}.
\]

The operators \(\delta,\partial,Q,C\) commute, and

\[
                         \partial+Q=pC.                 \tag{1.1}
\]

For every \(r\geq1\), the difference-of-powers identity gives

\[
 \partial^r-(-Q)^r
 =pC\sum_{j=0}^{r-1}\partial^{r-1-j}(-Q)^j.             \tag{1.2}
\]

Now let \(F\in J_T\), the integral leaf-contact lattice, and assume
\(pr<T\).  The expansion

\[
 Q^r=(\delta^p-\delta)^r
 =\sum_{j=0}^r(-1)^{r-j}{r\choose j}
   \delta^{r+(p-1)j}                                    \tag{1.3}
\]

contains only leaf derivatives of orders between \(r\) and \(pr<T\).
Therefore \(Q^rF|_V=0\).  Restricting (1.2) to \(V\) yields the exact
integral formula

\[
 {\partial^rF\over p}\Big|_V
 =C\sum_{j=0}^{r-1}\partial^{r-1-j}(-Q)^jF\Big|_V.       \tag{1.4}
\]

This both reproves the single factor \(p\) and identifies its quotient.

## 2. The normalized row modulo p

Modulo \(p\), equation (1.1) says \(\partial\equiv-Q\).  Every summand
in (1.4) therefore becomes the same operator \((-Q)^{r-1}\), and

\[
 \boxed{
 {\partial^rF\over p}\Big|_V
 \equiv rC(-Q)^{r-1}F\Big|_V\pmod p.}                  \tag{2.1}
\]

In the intended range \(r\leq R\ll D<p\), the scalar \(r\) is a unit
modulo \(p\).  Thus the rowwise Spencer-saturated normal-symbol matrix is,
up to invertible row scalars, the observability/Krylov matrix

\[
                   C,\ CQ,\ CQ^2,\ldots,CQ^{R-1}.       \tag{2.2}
\]

This is stronger than merely knowing that the original rows vanish modulo
\(p\): it supplies the actual first Bockstein.

## 3. Correct all-degree rank target

For each prime \(D<p<T\), let \(K_{D,T,p}\) be the high Ferrers contact
quotient over \(\mathbf F_p\).  The new Bockstein block in Note 1512's
saturated Fitting theorem is

\[
 \operatorname {rank}
 \left(CQ^{r-1}:K_{D,T,p}\longrightarrow\mathbf F_p
 \right)_{1\leq r\leq m_p}=m_p,                         \tag{3.1}
\]

together with the unnormalised rows for \(r>m_p\), where

\[
                  m_p=\min\!\left(R,\left\lfloor{T-1\over p}\right\rfloor\right).
\]

Independence of this Bockstein block is equivalent to saying that no
nonzero polynomial \(A(Z)\) of degree \(<m_p\) may
satisfy

\[
                        C A(Q)=0                         \tag{3.2}
\]

on the relevant high Ferrers quotient.  Full rank additionally requires
this block to be transverse to the remaining unnormalised rows.  The former
inverse-minor problem has therefore become a cyclicity/observability plus
transversality statement for the concrete pair \((Q,C)\).

## 4. Relation to the Rees extension

The sequence (2.2) also explains the unit superdiagonal in Note 1508's
abstract Rees matrix.  Multiplication by \(Q\) advances one Krylov level;
if the induced maps between the successive saturated quotients are units,
the actual filtered Spencer complex has the required adjacent unit
extensions.  What remains is to prove this unit property after Ferrers
truncation and to identify the resulting determinant line primitively with
the first nonzero leaf jet.

Thus (2.1) does not finish the geometric transfer, but it replaces a
formal desired matrix by the exact operator whose cyclicity must be shown.
The checker `tools/check-first-bockstein-krylov-identity.py` verifies the
commutative operator identity, its reduction modulo \(p\), and the contact
order bound.
