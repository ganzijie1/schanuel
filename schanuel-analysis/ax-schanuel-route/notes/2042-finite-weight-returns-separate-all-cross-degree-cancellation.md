# Note 2042. Finite weight returns separate all cross-degree cancellation

## 1. Purpose

Put

\[
 \tau=2\pi i,\qquad b=\log\alpha,
 \qquad \alpha\in\overline{\mathbf Q}^{*}\text{ non-torsion}. \tag{1.1}
\]

Note 2041 reduces \(\mathrm {TLS}_1(\alpha)\) to separation of the
different homogeneous degrees in a polynomial relation at \((\tau,b)\).
This note gives an exact finite propagation target.  A relation of degree
\(D\) does not need a full motivic \(\mathbf G_m\)-orbit: the *same
polynomial* at \(D+1\) distinct scalar returns already forces every
homogeneous layer to vanish separately.

## 2. Finite weight-return lemma

Write a polynomial of total degree at most \(D\) uniquely as

\[
 F(X,Y)=\sum_{d=0}^{D}H_d(X,Y),                         \tag{2.1}
\]

where \(H_d\) is homogeneous of degree \(d\).  Let
\(\lambda_0,\ldots,\lambda_D\in\overline{\mathbf Q}\) be distinct.  If

\[
 F(\lambda_j\tau,\lambda_jb)=0
 \quad(0\leq j\leq D),                                 \tag{2.2}
\]

then

\[
 \sum_{d=0}^{D}\lambda_j^dH_d(\tau,b)=0
 \quad(0\leq j\leq D).                                 \tag{2.3}
\]

The coefficient matrix is the Vandermonde matrix

\[
 V=(\lambda_j^d)_{0\leq j,d\leq D},\qquad
 \det V=\prod_{0\leq i<j\leq D}(\lambda_j-\lambda_i)\ne0. \tag{2.4}
\]

Consequently every \(H_d(\tau,b)=0\).  Gel'fond--Schneider says that
\(b/\tau\) is transcendental, so Note 2041 gives

\[
 H_d(\tau,b)=0\quad\Longrightarrow\quad H_d=0.          \tag{2.5}
\]

Thus (2.2) implies \(F=0\).  Equivalently:

\[
 \boxed{F\ne0,\ \deg F\leq D
 \quad\Longrightarrow\quad
 F(\lambda\tau,\lambda b)=0
 \text{ for at most }D\text{ distinct algebraic }\lambda.} \tag{2.6}
\]

This is unconditional.  What is unknown is how to produce additional
zeros starting from the selected zero at \(\lambda=1\).

There is a sharper sparse form.  If exactly \(s\) homogeneous pieces
\(H_{d_1},\ldots,H_{d_s}\) are nonzero, then any \(s\) scalars for which
the generalized Vandermonde matrix \((\lambda_j^{d_k})\) is invertible
already suffice.  The consecutive positive integers
\(1,\ldots,D+1\) always give the safe ordinary-Vandermonde packet.

## 3. The first open quadratic packet

For

\[
 F=H_2+H_1+H_0,                                        \tag{3.1}
\]

three returns suffice.  For example, zeros at
\((\tau,b),(2\tau,2b),(3\tau,3b)\) give

\[
 \begin{pmatrix}1&1&1\\1&2&4\\1&3&9\end{pmatrix}
 \begin{pmatrix}H_0(\tau,b)\\H_1(\tau,b)\\H_2(\tau,b)\end{pmatrix}=0,
 \qquad \det=2,                                        \tag{3.2}
\]

and hence all three layers vanish.  Therefore the first genuinely open
case has a particularly concrete target:

> From one putative inhomogeneous quadratic relation at \((\tau,b)\),
> propagate the same polynomial to two further integer weight returns.

No limiting argument or infinite orbit is required once those two exact
returns are available.

## 4. Why multiplication maps do not yet supply the returns

For every positive integer \(m\),

\[
 (m\tau,mb)=(2m\pi i,\log(\alpha^m))                   \tag{4.1}
\]

is again made from periods of algebraic Kummer data.  On the Tate
uniformization the map \(u\mapsto u^m\) sends the endpoint \(\alpha\) to
\(\alpha^m\), and multiplication of a loop or path scales the relevant
integrals by \(m\).  Thus the candidate return points themselves are
arithmetically legitimate.

However, numerical equality is not functorial in the needed sense.  From

\[
 \sum_d H_d(\tau,b)=0                                  \tag{4.2}
\]

ordinary functoriality of periods does **not** imply

\[
 \sum_d m^dH_d(\tau,b)=0.                              \tag{4.3}
\]

Different tensor degrees acquire different powers of \(m\).  Equation
(4.3) follows only if the original numerical relation descends to a
tensor/motivic relation stable under the weight action.  That is precisely
the numerical-weight-descent gap of Note 2041.  Isogenies, Hecke
correspondences, theta multiplication formulae, and the Tate map
\(u\mapsto u^m\) provide the geometric scaling maps; none by itself
transports an arbitrary numerical cross-degree relation by the *same*
polynomial.

This also explains why the formal Tate family in Note 2039 does not close
the argument: it realizes all scaled period pairs, but supplies no theorem
that the selected relation vanishes at more than one of them.

## 5. Exact theorem target

For a fixed \(D\), define **finite weight propagation**
\(\mathrm {FWP}_D(\alpha)\) as follows:

> If \(F\in\overline{\mathbf Q}[X,Y]\), \(\deg F\le D\), and
> \(F(\tau,b)=0\), then
> \(F(m\tau,mb)=0\) for \(m=1,\ldots,D+1\).

The finite weight-return lemma gives

\[
 \boxed{\mathrm {FWP}_D(\alpha)\Longrightarrow
 \text{no nonzero relation of degree at most }D.}       \tag{5.1}
\]

Only relation-specific propagation is needed: for a putative minimal
counterexample \(F\), it is enough to prove its own \(D\) additional
returns.  Full invariance of the entire numerical period ideal is
stronger than necessary.

The implication ledger is therefore

\[
 \text{numerical weight descent}
 \Longrightarrow \mathrm {FWP}_D
 \Longrightarrow \mathrm {WDS}_D,                      \tag{5.2}
\]

where the second arrow is elementary Vandermonde separation.  Taking all
\(D\) proves \(\mathrm {TLS}_1\), and uniform TLS then gives the
algebraic-logarithm Schanuel statement by Note 2037.

The new target mentions less data than a full period conjecture, but it is
not currently a theorem.  Moreover, Note 2046 records an essential logical
qualification: because the complete return packet is unconditionally
impossible for a nonzero \(F\), \(\mathrm {FWP}_D\) is equivalent to
\(\mathrm {WDS}_D\), not a weaker bounded-degree conjecture.  Its value is
as an interface for a genuinely external arithmetic or geometric
construction.  Any modular, theta, Hecke, Catalan-determinant, or
interpolation construction should therefore be tested against one exact
question: does it propagate the **same inhomogeneous polynomial** to
enough integer-scaled Kummer period pairs by hypotheses which can be
verified without already assuming numerical-to-formal period descent?
