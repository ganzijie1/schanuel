# Note 1872. Free-line power images give a genuine no-ACE Hermite--Chow test

## 1. A toric prototype compatible with the no-ACE branch

Let

\[
 B:\quad Y_1+Y_2=1\subset\mathbf G_m^2.                       \tag{1.1}
\]

At its generic point \(b=(t,1-t)\), every nonzero character

\[
 b^m=t^{m_1}(1-t)^{m_2}\qquad(m\in\mathbf Z^2\setminus\{0\}) \tag{1.2}
\]

is nonconstant: its orders at \(0,1,\infty\) force
\(m_1=m_2=0\) if it is constant.  Hence its value at a
\(\overline{\mathbf Q}\)-generic point is transcendental.  Thus \(B\) is
transverse, has trivial toric stabilizer, and its generic point has no ACE.

This is genuinely compatible with the algebraic-direction branch of Note
1864 in the following conditional sense.  If

\[
 b=(e^\lambda,e^{\alpha\lambda})\in B,qquad
 \alpha\in\overline{\mathbf Q},                               \tag{1.3}
\]

is generic on \(B\), then (1.2) proves no ACE and all conclusions below
apply to the actual standard-exponential anchor.  Existence of such a generic
anchored point is not asserted; it is exactly the kind of hypothetical branch
the main proof must eliminate.  Unlike Note 1871, no coordinate of \(b\) is
assumed algebraic and ACE is not built into the model.

Put \(B_r=[r]B\).  It is parametrized by

\[
 U=t^r,\qquad V=(1-t)^r.                                     \tag{1.4}
\]

## 2. The exact equation and degree

Define the primitive resultant

\[
 F_r(U,V)=\operatorname {Res}_T(T^r-U,(1-T)^r-V)
 \in\mathbf Z[U,V],                                          \tag{2.1}
\]

up to its harmless sign.  Then \(I(B_r)=(F_r)\).

Indeed, if two generic parameters \(s,t\) have the same image, then
\(s=\zeta t\) and \(1-s=\eta(1-t)\) for roots of unity
\(\zeta^r=\eta^r=1\).  For \((\zeta,\eta)\ne(1,1)\), this determines at
most one exceptional \(t\).  Thus (1.4) is generically one-to-one.  A generic
line pulls back to a degree-\(r\) polynomial, so

\[
 F_r\text{ is irreducible},\qquad \deg F_r=\deg B_r=r.       \tag{2.2}
\]

This also recovers Note 1847 exactly: \(d=1\), \(s=0\), and
\(\deg([r]B)=r\).

## 3. Exact quotient dimension and dual frame

Let \(V_D=\mathbf Q[U,V]_{\le D}\) and

\[
 Q_{r,D}=V_D/(I(B_r)\cap V_D).                               \tag{3.1}
\]

Since \(I(B_r)\) is principal of degree \(r\), multiplication by \(F_r\)
identifies its degree-\(D\) part with
\(\mathbf Q[U,V]_{\le D-r}\).  Therefore

\[
 M_{r,D}:=\dim Q_{r,D}=
 \begin{cases}
 \binom{D+2}{2},&D<r,\\[1mm]
 \binom{D+2}{2}-\binom{D-r+2}{2},&D\ge r.
 \end{cases}                                                 \tag{3.2}
\]

Normalize the sign so that \(F_r\) is monic in \(U^r\), and use lexicographic
division with \(U>V\).  The standard monomials are

\[
 U^iV^j,\qquad 0\le i<r,\quad i+j\le D,                    \tag{3.3}
\]

with the evident truncation when \(D<r\).  Coefficient extraction in this
normal form supplies exactly \(M_{r,D}\) algebraic dual coordinates, hence a
minimal injective frame.

There is also an evaluation frame.  The restrictions of (3.3) under (1.4)
are linearly independent rational polynomials in \(t\).  Since \(\mathbf Q\)
is infinite, one can choose \(M_{r,D}\) rational parameters \(t_j\), avoiding
\(0,1\), for which

\[
 G\longmapsto
 \bigl(G(t_j^r,(1-t_j)^r)\bigr)_{j=1}^{M_{r,D}}              \tag{3.4}
\]

is injective on \(Q_{r,D}\).  Fewer scalar functionals cannot be injective.

## 4. Conjugates and places are completely explicit

The equation \(F_r\) is primitive, rational, and monic for the division in
Section 3.  For a candidate \(G\) over a number field \(K\), write

\[
 G\bmod F_r=\sum_{(i,j)\text{ in }(3.3)}\eta_{i,j}U^iV^j,
 \qquad \eta_{i,j}\in K.                                    \tag{4.1}
\]

For every embedding or finite place, division commutes with the place:

\[
 (G\bmod F_r)^\sigma=G^\sigma\bmod F_r.                     \tag{4.2}
\]

If \(G\in\mathcal O_K[U,V]\), monic integral division introduces no finite
denominators.  Thus the complete product-formula packet consists of the
ordinary archimedean conjugates \(\sigma(\eta_{i,j})\) and the finite-place
sizes of these same algebraic numbers.  There is no hidden function field in
the dual frame.

The rational nodes in (3.4) are different linear functionals, not Galois
conjugates.  More importantly, the selected generic value

\[
 G(b^r)=G(t^r,(1-t)^r)                                      \tag{4.3}
\]

belongs to \(\overline{\mathbf Q}(t)\), not to a number field unless it is
constant.  Smallness of (4.3) at one complex generic \(t\) is therefore not
smallness of any individual coefficient \(\eta_{i,j}\), and supplies none of
their other archimedean conjugates or finite places.  This is the exact
comparison map still absent from local Hermite residuals.

## 5. Optimal intersection and a strict height no-go

Here \(B_r\subset\mathbf G_m^2\) has codimension one.  The single equation
\(F_r\) is an optimal complete intersection:

\[
 c=1,qquad \delta_r=\Delta_r=r=\deg B_r.                    \tag{5.1}
\]

Because \(B\) is transverse and not a torsion coset, Note 1864 gives a
positive constant \(c_B\) such that

\[
 h(F_r)=h(B_r)+O(r\log(r+1))
       =(c_B+o(1))r\deg B_r=(c_B+o(1))r^2.                  \tag{5.2}
\]

Consequently

\[
 \frac{h(F_r)}{\deg F_r}=(c_B+o(1))r,                       \tag{5.3}
\]

which is the exact opposite of Note 1866's required \(o(r)\).

This is not an artefact of choosing the resultant.  Any equation
\(G_r\in I(B_r)\) has

\[
 G_r=F_rH_r.                                                 \tag{5.4}
\]

If it is an efficient codimension-one packet, then
\(\deg G_r=O(\deg B_r)=O(r)\).  The standard factor-height inequality gives

\[
 h(F_r)\le h(G_r)+O(\deg G_r),                               \tag{5.5}
\]

with an ambient-dependent constant.  Combining (5.2)--(5.5) yields

\[
 \boxed{\deg G_r=O(r)\quad\Longrightarrow\quad
        h(G_r)/\deg G_r=\Omega(r).}                          \tag{5.6}
\]

Thus no exact near-optimal-degree equation containing this genuine no-ACE
power image can already have the normalized \(o(r)\) height demanded by the
Global Hermite--Chow criterion.  If a standard-exponential Hermite argument
did construct one, it would contradict (5.2) and thereby eliminate the
hypothetical anchored branch; that contradiction cannot come from quotient
linear algebra alone.

## 6. Verdict

This prototype separates the three parts of Note 1866 sharply:

1. **quotient exactification is algebraically clean:** the minimal frame has
   the explicit size (3.2), and all conjugates and finite places lie in an
   ordinary number field;
2. **component isolation is optimal:** one degree-\(r\) equation has
   intersection degree exactly \(\deg B_r\);
3. **the height condition is genuinely contradictory under no ACE:** every
   efficient exact equation has normalized height \(\Omega(r)\).

The missing theorem must therefore convert standard-exponential analytic
information at the generic anchor into simultaneous product-formula bounds
for all \(M_{r,D}\) remainder coordinates.  Evaluations at one anchor, at
many rational nodes, or at many dilation centres do not provide those bounds.

Run

```text
python tools/check-note1872-free-line-power-chow.py
```

The checker verifies the resultant parametrization and degrees, quotient
dimensions and standard-monomial counts, integral monic division on exact
samples, trivial stabilizer divisor ledger, and the degree/height scaling.
It does not prove existence of the conditional anchored point, ACE, or
Schanuel's conjecture.
