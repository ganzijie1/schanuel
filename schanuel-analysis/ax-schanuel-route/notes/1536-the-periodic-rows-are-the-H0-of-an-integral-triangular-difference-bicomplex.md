# The periodic rows are the \(H^0\) of an integral triangular-difference bicomplex

## 1. Jet data on the triangular grid

Put \(m_s=D-s+1\) and work over
\(R_D=\mathbf Z[1/D!]\).  Let
\[
 E_D^0=\bigoplus_{s=0}^D\ \bigoplus_{k=0}^s
       R_D^{\{0,\ldots,m_s-1\}}.
\]
The coordinate \(a_{s,k,j}\) is the ordinary order-\(j\) derivative at
the node \((K,S)=(k,s)\).  Define horizontal and vertical differences by
\[
 (d_Ka)_{s,k,j}=a_{s,k+1,j}-a_{s,k,j},                 \tag{1.1}
\]
for \(k<s\), and
\[
 (d_Sa)_{s,k,j}=a_{s+1,k,j}-a_{s,k,j},                 \tag{1.2}
\]
for \(s<D\), \(k\le s\), and \(j<m_{s+1}\).  Thus the vertical map
uses the natural truncation from an \(m_s\)-jet to an
\(m_{s+1}=m_s-1\)-jet.

On every elementary square the two differences commute:
\[
 d_Sd_K=d_Kd_S.                                        \tag{1.3}
\]
This is an integral bicomplex: all incidence coefficients are \(0,1,-1\).

## 2. Exact description of the common kernel

The horizontal equations first imply
\[
 a_{s,0,j}=a_{s,1,j}=\cdots=a_{s,s,j}=:A_{s,j}.
\]
The vertical equations then imply
\(A_{s+1,j}=A_{s,j}\) whenever \(j<m_{s+1}\).  Hence restriction from
the top jet gives an isomorphism
\[
 \boxed{
 \ker d_K\cap\ker d_S\simeq R_D[z]/(z^{D+1}).}         \tag{2.1}
\]
In derivative coordinates the basis vector \(e_r\), \(0\le r\le D\),
has value one in every existing coordinate with \(j=r\), and zero in
the other derivative coordinates.  Under Taylor normalization it is the
universal compatible jet \(z^r/r!\).

Consequently the rows \(U_1,\ldots,U_R\) of Note 1509 are not an
arbitrary collection of sums: they are the first positive-degree part of
the integral \(H^0\) in (2.1).

For each fixed derivative order \(j\), the existing vertices form an
ordinary finite triangle.  Its augmented cellular cochain complex is
contractible over \(\mathbf Z\).  Summing over \(j\) proves the full exact
sequence
\[
 0\longrightarrow H_D\longrightarrow E_D^0
 \xrightarrow{(d_K,d_S)}E_D^1
 \xrightarrow{d_S-d_K}E_D^2\longrightarrow0,          \tag{2.2}
\]
where \(H_D\simeq R_D[z]/z^{D+1}\).  After reindexing the horizontal
edges by \(s\mapsto s-1\), the two edge grids are both the triangular
jet grid for parameter \(D-1\), and the square grid is the one for
parameter \(D-2\).  Thus polynomial evaluation transports (2.2) to
\[
 \boxed{
 0\longrightarrow H_D\longrightarrow {\cal A}_D
 \longrightarrow {\cal A}_{D-1}^{\oplus2}
 \longrightarrow {\cal A}_{D-2}\longrightarrow0.}    \tag{2.3}
\]
This is an integral finite-difference/Koszul resolution before imposing
the total-degree filtration.

## 3. Polynomial realization

Let \({\cal A}_D\) be the Ferrers polynomial quotient used in Note 1509.
Its confluent evaluation map is
\[
 \operatorname{ev}:{\cal A}_D\longrightarrow E_D^0,
 \qquad
 P\longmapsto\bigl(\partial_K^jP(k,s)\bigr)_{s,k,j}.   \tag{3.1}
\]
The Ferrers alternant theorem says that (3.1) is an isomorphism over
\(R_D\).  Polynomial forward differences intertwine it with the data
differences:
\[
 d_K\operatorname{ev}(P)=\operatorname{ev}(P(K+1,S)-P(K,S)),
                                                                    \tag{3.2}
\]
\[
 d_S\operatorname{ev}(P)=\operatorname{ev}(P(K,S+1)-P(K,S)),       \tag{3.3}
\]
on the corresponding horizontal and vertically truncated grids.
Thus the periodic Hermite representatives \(P_r\) are exactly the
polynomial transports of the compatible classes \(e_r\).

This supplies a coordinate-free explanation for both Note 1534 and the
multi-level theta picture: the former solves the horizontal equation on
one row, while the Newton interpolation in \(S\) transports the vertical
compatibility.

## 4. Why only the horizontal direction has large-prime Bocksteins

Both polynomial differences lower total degree by one.  On monomials,
their leading symbols are
\[
 \Delta_K K^q=qK^{q-1},\qquad
 \Delta_S S^v=vS^{v-1}.                               \tag{4.1}
\]
For a prime \(p>D\), every nonzero vertical index \(v\le D\) is a unit
modulo \(p\).  The vertical/Newton direction therefore has no new
large-prime Bockstein.  In contrast, the horizontal index \(q\) reaches
order \(D^2/4\) and crosses multiples of \(p\).  Since
\(q<\tau_D<p^2\) for \(p>D\), every individual horizontal symbol has
\(p\)-adic valuation at most one.  Repeated crossings along a chain are
precisely the successive first-Bockstein/Krylov levels of Note 1514;
no separate \(p^2\)-symbol occurs.

This proves an arithmetic separation:
\[
 \boxed{
 \text{all primes }p>D\text{ enter through the horizontal filtered
 difference, not through vertical Newton transport}.}              \tag{4.2}
\]
It is compatible with Note 1535's independent proof that every
principal-part denominator is \(D\)-smooth.

## 5. Ordinary filtered strictness already fails in degree three

Let
\[
 h_D(z)=\sum_{K^qS^v\in\mathcal O_D}z^{q+v}
\]
be the total-degree Hilbert polynomial of the Ferrers quotient.  Since
both differences lower degree by one, strictness of (2.3) would force
\[
 h_{H_D}(z)=h_D(z)-2z h_{D-1}(z)+z^2h_{D-2}(z).        \tag{5.1}
\]
But for \(D=3\), the coefficient of \(z^4\) on the right side is
\[
 4-2\cdot3+1=-1.                                      \tag{5.2}
\]
Therefore (2.3) is not a strict filtered resolution, already over
\(\mathbf Q\).  No argument which merely invokes ordinary cellular
contractibility, a degree-one Koszul homotopy, or the unfiltered
Poincare lemma can prove the desired high-tail rank.

This negative coefficient is exactly where higher filtered connecting
maps must enter.  The role of a multi-level theta/Bockstein lift is now
precise: it must compute and cancel the associated-graded cohomology
created by the non-strict filtration, while preserving the separate
prime contents of the horizontal crossings.

## 6. The remaining filtered theorem

Unfiltered exactness of (2.1) is not enough.  Let \(F_{<T}{\cal A}_D\)
be the total-degree/Ferrers cutoff.  The desired primitive-rank statement
is equivalent to
\[
 \operatorname{span}_{R_D}\{e_1,\ldots,e_R\}
 \cap\operatorname{ev}(F_{<T}{\cal A}_D)=0             \tag{5.1}
\]
after the prescribed horizontal \(p\)-saturations at every \(p>D\).
Thus the missing result is a **filtered Poincare lemma with a minimum
degree bound** for the triangular bicomplex, not its ordinary exactness.

The useful reduction is that vertical transport is already unit and can
be eliminated by the monic \(G_v\) Newton recursion.  What remains is a
one-directional sequence of horizontal Bockstein crossings, coupled only
by the Ferrers boundary.  A successful multi-level theta lift must prove
that these crossings remain exact after the cutoff; equivalently, it must
construct a filtered contracting homotopy or the same arithmetic Bezout
identity among Note 1535's Andreief minors.  Equation (5.2) shows why that
lift must be genuinely derived rather than an ordinary strict Koszul
contraction.
