# Note 1820. Small resultant width controls the divisor class, not the ambient collision space

## 1. Verdict

Fix an irreducible polynomial

\[
 P(X,Y)\in K[X,Y],\qquad r=\deg_XP>0,
\]

and let \(C\) be the normalization of its projective relation curve.  We
ask whether small normalized \(Y\)-support width of

\[
 R(Y)=\operatorname {Res}_X(P,A)
\]

forces \(A\bmod P\) to be an \(S\)-unit times a low-complexity residual,
and hence destroys the quadratic or cubic collision freedom.

The answer splits in two.

1. On \(C\), a precise divisor theorem is true.  Away from the fibres over
   \(0\) and \(\infty\), the zero divisor of \(A\bmod P\) has degree equal
   to the normalized resultant width \(w\).  Two functions with the same
   exterior zero divisor differ by an \(S\)-unit of fixed rank.
2. For ambient auxiliary polynomials the claimed rigidity is false:
   \(A=B(Y)+P(X,Y)H(X,Y)\) has the same restriction and resultant for every
   \(H\).  Even width zero therefore leaves \(\Theta(d^2)\) ambient
   coefficients.

Thus width controls the multiplicative divisor class seen by the
resultant, not the collision space unless the collision map descends to
\(K[X,Y]/(P)\).

## 2. Norm and divisor pushforward

Assume first that \(K\) is algebraically closed of characteristic zero and
\(P\) is monic in \(X\).  Let

\[
 \pi:C\longrightarrow\mathbf P^1_Y
\]

be induced by \(Y\).  For \(f=A|_C\),

\[
 R(Y)=\operatorname {N}_{K(C)/K(Y)}(f),               \tag{2.1}
\]

and the local valuation formula for a field norm gives

\[
 \operatorname {div}\operatorname {N}(f)
 =\pi_*\operatorname {div}(f).                       \tag{2.2}
\]

Over a nonclosed field, pushforward coefficients include residue degrees.
There is no additional ramification factor: ramification is already in
\(\operatorname {ord}_x(f)\).  For example,
\(\operatorname {N}(\pi^*(Y-a))=(Y-a)^r\), and the total order of
\(\pi^*(Y-a)\) above \(a\) is \(r\).

For nonmonic \(P\), the polynomial resultant contains the usual
leading-coefficient factor.  Its support is fixed by \(P\), but its
multiplicity can grow linearly with \(\deg_XA\), so it is not an
\(O_P(1)\) divisor.  After removing this explicit vertical factor, (2.2)
still gives the general intrinsic statement.  Ordinary polynomial width,
however, need not differ from intrinsic norm width by a constant.  Exact
width formulas below use the monic model.

## 3. Exact curve-level theorem

Write

\[
 R(Y)=cY^vQ(Y),\qquad c\ne0,\quad Q(0)\ne0,\quad
 \deg Q=w.                                            \tag{3.1}
\]

Put

\[
 S=\pi^{-1}\{0,\infty\},\qquad U=C\setminus S,
\]

and assume \(f=A|_C\) is regular over the finite \(Y\)-line.  This holds
for a polynomial \(A\) on a monic affine model.  Define

\[
 E_f=\left.\operatorname {div}(f)\right|_U.
\]

**Proposition 3.1.**  The divisor \(E_f\) is effective and

\[
 \pi_*E_f=\operatorname {div}_0(Q),\qquad \deg E_f=w. \tag{3.2}
\]

**Proof.**  Regularity excludes finite poles.  Away from the fibres over
\(0\) and \(\infty\), (2.2) identifies the pushforward of the zero divisor
with the zero divisor of \(Q\).  Degrees give (3.2), including at ramified
points. \(\square\)

Let

\[
 \mathcal O_S^*=\{u\in K(C)^*:
 \operatorname {supp}\operatorname {div}(u)\subseteq S\}.
\]

**Proposition 3.2.**  The map

\[
 f\pmod{\mathcal O_S^*}\longmapsto E_f               \tag{3.3}
\]

is injective, and

\[
 \operatorname {rank}(\mathcal O_S^*/K^*)\le |S|-1.  \tag{3.4}
\]

Indeed, \(E_f=E_g\) implies that \(\operatorname {div}(f/g)\) is supported
on \(S\).  The divisor map embeds \(\mathcal O_S^*/K^*\) in the
degree-zero divisor lattice on \(S\).

In particular, \(w=0\) makes \(f\) an \(S\)-unit.  For general \(w\), the
precise classification is

\[
 \{\text{possible }f\}/\mathcal O_S^*
 \hookrightarrow \operatorname {Sym}^w(U).           \tag{3.5}
\]

For each exterior divisor \(E\) that occurs, choosing one representative
\(f_E\) gives \(f=uf_E\).  This factorization is noncanonical.  The theorem
does not bound the height or pole order of \(f_E\) solely by \(w\), so it
does not prove a literal low-degree polynomial residual.

## 4. Graph curves

For \(P(X,Y)=X-F(Y)\), reduction is substitution:

\[
 f(Y)=A(F(Y),Y),\qquad
 \operatorname {Res}_X(P,A)=A(F(Y),Y).                \tag{4.1}
\]

Width \(w\) therefore gives the exact polynomial factorization

\[
 A(F(Y),Y)=cY^vQ(Y),\qquad \deg Q=w.                  \tag{4.2}
\]

For fixed \(v\), this quotient family has \(w+1\) linear coefficients.
Every ambient representative, however, has the form

\[
 A(X,Y)=cY^vQ(Y)+(X-F(Y))H(X,Y),                      \tag{4.3}
\]

and the last summand is invisible in (4.1).

## 5. Monic quadratics and Pell units

For

\[
 P(X,Y)=X^2-b(Y)X+c(Y),
\]

write \(f=U(Y)X+V(Y)\).  The quadratic involution gives

\[
 \operatorname {N}(f)=V^2+bUV+cU^2.                  \tag{5.1}
\]

Small norm width need not bound polynomial degree.  On the irreducible
curve

\[
 P=X^2-Y^2+1,                                        \tag{5.2}
\]

the function \(u=Y+X\) satisfies

\[
 u\sigma(u)=(Y+X)(Y-X)=1.                            \tag{5.3}
\]

For every \(n\ge0\),

\[
 u^n=U_n(Y)X+V_n(Y)\pmod P                           \tag{5.4}
\]

has degree growing linearly in \(n\) and norm of width zero.  This agrees
with Proposition 3.2: the growth is one \(S\)-unit exponent, not a
quadratic coefficient family.  Thus low width does not mean bounded
degree.

## 6. Ambient counterexample

**Proposition 6.1.**  For arbitrary \(B(Y)\) and \(H(X,Y)\), put

\[
 A(X,Y)=B(Y)+P(X,Y)H(X,Y).                            \tag{6.1}
\]

If \(P\) is monic of \(X\)-degree \(r\), then

\[
 A|_C=B(Y),\qquad
 \operatorname {Res}_X(P,A)=B(Y)^r.                  \tag{6.2}
\]

Taking \(B(Y)=Y^v\) gives normalized width zero for every \(H\).  If \(P\)
has fixed bidegree and \(A,H\) lie in a bidegree box of scale \(d\), the
allowed \(H\)'s have dimension

\[
 (d-\deg_XP+1)(d-\deg_YP+1)=d^2+O_P(d).              \tag{6.3}
\]

Thus width zero coexists with \(\Theta(d^2)\) ambient linear freedom.

There is a jet version.  At an analytic parameter point \(z_0\) where
\(P(X(z_0),Y(z_0))\ne0\), multiplication by \(P(X(z),Y(z))\) is an
automorphism of every finite local jet algebra.  Hence \(PH\) carries the
same local jet freedom as \(H\), subject to the polynomial cutoff.  At the
target \(P(e,\log2)=0\), in contrast,

\[
 A(e,\log2)=B(\log2),                                 \tag{6.4}
\]

so all those directions vanish from the arithmetic endpoint.

## 7. Exact boundary for collision claims

Let \(\mathcal A_d\) be the auxiliary coefficient space,
\(\rho_P:\mathcal A_d\to K[C]\) restriction, and
\(J_d:\mathcal A_d\to W_d\) the collision map.

* If \(J_d\) factors through \(\rho_P\), the \(PH\) directions are useless.
  For the fixed curve and fixed set \(S\), the family of realizable
  exterior divisors lies in \(\operatorname {Sym}^w(U)\), a nonlinear
  variety of dimension \(w\).  After adjoining one scalar, this gives at
  most \(w+1\) continuous parameters modulo the discrete fixed-rank
  \(S\)-unit lattice.  This is a parameter-space dimension statement, not
  a claim that the functions form a linear space with \(w+1\) coefficients.
* If \(J_d\) does not factor through \(\rho_P\), Proposition 6.1 prevents
  any conclusion from width alone.  Its rank on
  \((P)\cap\mathcal A_d\) can be \(\Theta(d^2)\), even at width zero.

Unit exponents may grow with \(d\), and (3.5) gives no height bound.
Dimension alone also does not rule out high-order one-parameter Padé
approximation.  Excluding \(d^3\) analytic smallness still requires a
jet-order or height inequality for the descended family.

The collisions in Notes 1808--1817 are built before the hypothetical \(P\)
is known and have not been shown to descend to its curve.  The proposed
unconditional no-go is therefore false.

## 8. Corrected target

For a monic model, width means exactly

\[
 \boxed{
 w=\deg\left(
 \left.\operatorname {div}_0(A|_C)\right|_{
 C\setminus\pi^{-1}\{0,\infty\}}\right).
 }                                                     \tag{8.1}
\]

Turning this into a collision obstruction requires an additional theorem:

1. the collision functional descends to \(K[X,Y]/(P)\);
2. its rank on the \(P\)-multiple subspace is controlled and those
   directions cannot contribute to the selected value; or
3. a quotient jet bound controls order by \(w\), unit-exponent height, and
   the pole divisor.

Without such a bridge, small width does not destroy the ambient
quadratic/cubic packet.

## 9. Finite audit

Run the following command:

    python tools/check-resultant-width-divisor-and-invisible-kernel.py

The checker verifies graph substitution, the quadratic norm formula, Pell
unit powers, (6.2), the bidegree kernel count, and width normalization.  It
checks the algebraic ledger; Proposition 3.1 is the valuation theorem
(2.2), not a finite computation.
