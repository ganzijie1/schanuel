# The old Padé residual stops sharply, and the three-layer window is conditional

## 1. Verdict

Keep the notation of Note 1856:

\[
 b_{i,j}={f^i\over i!}{V^j\over j!},\qquad
 c_{i,j}=2^i b_{i,j},\qquad
 R_D=P_D+fQ_D,
\]

where \(\deg P_D,\deg Q_D<D\), \(\operatorname {ord}R_D=2D-1\), and
the top divided-power coefficient of \(Q_D\) is a two-adic unit.

There are two separate conclusions.

1. The family \(f^sR_D\) stops **sharply** at \(s=D-2\).  At
   \(s=D-1\) it has a nonzero component in the forbidden layer \(f^D\),
   and no scalar normalization or lower-layer recombination removes it.
   Thus Note 1856 cannot cross \(T=3D-2\) by taking one more shift.
2. A genuine three-layer Padé window gives a conditional exact construction
   through \(T=4D-3\).  Exact calculations strongly suggest that its base
   determinant has valuation \(D(D-1)\), but this valuation formula is not
   proved here.  It is recorded as an experiment, not as a theorem.

This note therefore closes one tempting continuation and isolates the exact
new lemma required by the three-layer replacement.

## 2. The sharp stopping theorem

Let

\[
 \mathcal M_D=\bigoplus_{0\le i<D}\mathbf C[V]_{<D}f^i.
\]

The sum is direct.  Indeed, \(f\) is transcendental over \(\mathbf C(V)\).
To see this, note that

\[
 f(V)={\exp(2(1-e^{-V}))-1\over2}
\]

is entire.  An entire function algebraic over \(\mathbf C(V)\) is a
polynomial.  But \(f(V)\) tends to \((e^2-1)/2\) on the positive real axis
and is nonconstant, so it is not a polynomial.

Note 1856 proves

\[
 Q_{D,D-1}\equiv1\pmod2.                                  \tag{2.1}
\]

Consequently

\[
 f^{D-1}R_D=f^{D-1}P_D+f^D Q_D                            \tag{2.2}
\]

has a nonzero \(f^D\)-coefficient.  Directness over \(\mathbf C(V)\)
shows that (2.2) does not lie in \(\mathcal M_D\).  Multiplication by a
nonzero scalar does not change this conclusion.  More generally,
\(f^sR_D\notin\mathcal M_D\) for every \(s\ge D-1\), because its highest
term is the nonzero \(f^{s+1}Q_D\).

Hence

\[
 \boxed{f^sR_D\in\mathcal M_D\quad\Longleftrightarrow\quad
        0\le s\le D-2.}                                   \tag{2.3}
\]

The forward direction in (2.3) is the new obstruction; the reverse direction
is the two-layer support calculation of Note 1856.  This proves that the old
shift family ends exactly at order

\[
 (2D-1)+(D-2)=3D-3,
\]

which supplies rows only through \(T=3D-2\).

## 3. The exact conditional three-layer construction

Let \(K_D^{(3)}\) be the first \(3D\) jets of

\[
 b_{0,0},\ldots,b_{0,D-1},
 b_{1,0},\ldots,b_{1,D-1},
 b_{2,0},\ldots,b_{2,D-1},
\]

and put \(\kappa_D^{(3)}=\det K_D^{(3)}\).  Assume only
\(\kappa_D^{(3)}\ne0\).  There is then a unique residual

\[
 R_D^{(3)}=\sum_{i=0}^2\sum_{j<D}a_{i,j}b_{i,j},\qquad
 (R_D^{(3)})^{(n)}(0)=0\ (n<3D-1),\quad
 (R_D^{(3)})^{(3D-1)}(0)=1.                               \tag{3.1}
\]

The adjugate identity gives \(\kappa_D^{(3)}a_{i,j}\in\mathbf Z\).  For
\(1\le s\le D-3\), define

\[
 H_s=2^{s+2}\kappa_D^{(3)}f^sR_D^{(3)}.                   \tag{3.2}
\]

This is an integral combination of the original \(c\)-columns.  Indeed, the
coefficient converting its \(i\)-th summand to \(c_{s+i,j}\) is

\[
 (\kappa_D^{(3)}a_{i,j})
 {2^{s+2}(s+i)!\over i!2^{s+i}},\qquad i=0,1,2,            \tag{3.3}
\]

and the three remaining factors are respectively
\(4s!\), \(2(s+1)!\), and \((s+2)!/2\), all integers.  The support condition
\(s+2<D\) is exactly \(s\le D-3\).

Writing \(N_s=3D-1+s\), triangularity gives

\[
 \operatorname {ord}H_s=N_s,\qquad
 H_s^{(N_s)}(0)=2^{s+2}\kappa_D^{(3)}
 {N_s!\over(3D-1)!}.                                     \tag{3.4}
\]

Thus, conditional only on \(\kappa_D^{(3)}\ne0\), the base three-layer
minor followed by \(H_1,\ldots,H_S\) is a nonzero adapted determinant for

\[
 3D\le T=3D+S\le4D-3.                                    \tag{3.5}
\]

Its two-adic valuation is exactly

\[
 3D+v_2(\kappa_D^{(3)})+
 \sum_{s=1}^S\left(s+2+v_2(\kappa_D^{(3)})+
 v_2{(3D-1+s)!\over(3D-1)!}\right).                      \tag{3.6}
\]

Formula (3.6) is a proved implication, not an assertion that this minor is
Smith-optimal.

## 4. What is experimental

Exact arithmetic for \(3\le D\le10\) gives

\[
 \boxed{v_2(\kappa_D^{(3)})=D(D-1)}                       \tag{4.1}
\]

and, after omitting the top \(b_{2,D-1}\) column,

\[
 v_2\det K_{D,\mathrm{boundary}}^{(3)}=(D-1)^2.           \tag{4.2}
\]

The same values hold for the degeneration \(f\rightsquigarrow1-e^{-V}\).
In that degeneration (4.1) follows from the confluent exponential basis;
what is missing is a uniform filtered argument showing that the deformation
back to the actual \(f\) preserves the leading two-adic determinant class.
Finite agreement does not supply that argument.

The global Smith data also show that the displayed boundary minor is not
optimal.  At \(T=3D-1\), for \(D=3,\ldots,10\), the exact values of
\(\mu_2(D,T)\) are

\[
 10,17,19,27,38,52,52,63,
\]

whereas the named three-layer boundary determinant is larger.  Therefore the
next useful proof should be a filtered multi-minor/Fitting argument, not a
claim that the first three-layer window is canonical.

There is also a sharp asymptotic warning.  Even if (4.1) is granted, using
the full adjugate normalization in (3.2) contributes

\[
 (S+1)v_2(\kappa_D^{(3)})=\Theta(D^3)
 \quad\hbox{when }S\asymp D.                               \tag{4.3}
\]

At \(T\asymp D\), the target scale is only \(T^2\log D\asymp D^2\log D\),
so this crude conditional certificate is not asymptotically small.  Repeating
it cannot reach the mesoscopic target \(T=D\lceil\log^2D\rceil\).

The finite Smith forms explain what a useful replacement would have to use.
For \(3\le D\le10\), the largest two-adic Smith exponent of
\(K_D^{(3)}\) is

\[
 D-1+v_2((D-1)!).                                         \tag{4.4}
\]

Thus primitive kernel clearing appears to cost only \(O(D)\), rather than
the full \(D(D-1)\) determinant.  Formula (4.4) is again finite evidence,
not a uniform theorem.  A proof of (4.4), or an equivalent balanced kernel
basis, would reduce one \(D\)-row window to \(O(D^2)\); only then would
iteration over \(O(\log^2D)\) windows have the plausible
\(O(D^2\log^2D)=o(D^2\log^5D)\) cost required at the final target.

## 5. Reproducibility

Run

```text
python tools/check-note1860-next-pade-wall.py
```

The checker verifies the top-coefficient obstruction, the finite three-layer
determinants and Smith data, and the exact integrality and triangular-pivot
identities in the conditional construction.
