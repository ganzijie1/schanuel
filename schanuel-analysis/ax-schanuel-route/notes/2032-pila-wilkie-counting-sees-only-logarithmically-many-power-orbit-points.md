# Note 2032. Pila--Wilkie counting sees only logarithmically many power-orbit points

## 1. The proposed unlikely-intersection move

Let

\[
 a=(a_1,\ldots,a_n),\qquad \beta=e^a\in(\overline{\mathbf Q}^{*})^n,
 \qquad \Lambda_\beta=\{u\in\mathbf Z^n:\beta^u=1\}.
\]

In the full-torus branch isolated in Notes 2023--2026 one has
\(\Lambda_\beta=0\).  A natural attempt is to combine the definable
exponential curve

\[
 \gamma(t)=(t,e^{t a_1},\ldots,e^{t a_n})
\]

with the algebraic points

\[
 \gamma(m)=(m,\beta_1^m,\ldots,\beta_n^m),\qquad m\in\mathbf Z,
                                                               \tag{1.1}
\]

and then use Pila--Wilkie counting to force a positive-dimensional
semialgebraic or weakly special block.  For positive real \(\beta_i\), the
curve is definable in \(\mathbf R_{\exp}\); for general complex branches one
must additionally control the unbounded trigonometric part.  This note shows
that even in the favourable positive-real case the height count is too small.

## 2. Exact height ledger

Write \(h\) for absolute logarithmic Weil height and \(H=e^h\) for its
multiplicative version.  For every algebraic number \(\alpha\),

\[
 h(\alpha^m)=|m|h(\alpha).                              \tag{2.1}
\]

If \(\alpha\) is non-torsion, then \(h(\alpha)>0\).  Consequently

\[
 H(\alpha^m)=H(\alpha)^{|m|}.                           \tag{2.2}
\]

Choose any nonzero character \(u\in\mathbf Z^n\).  Full toric rank implies
that \(\beta^u\) is non-torsion: if it were torsion, then
\((\beta^u)^N=1\) for some \(N>0\), so \(Nu\in\Lambda_\beta\), contrary to
\(\Lambda_\beta=0\).  Hence

\[
 h((\beta^u)^m)=|m|h(\beta^u),\qquad h(\beta^u)>0.       \tag{2.3}
\]

Suppose the height of (1.1) is at most \(X\).  Projection to the fixed
character \(u\) cannot increase height by more than a fixed power, and (2.3)
gives

\[
 |m|\le C_{\beta,u}\log X.                              \tag{2.4}
\]

Thus the number of integer orbit points of multiplicative height at most
\(X\) is \(O_{\beta}(\log X)\), not a positive power of \(X\).

This is fully compatible with the Pila--Wilkie upper bound \(O(X^\varepsilon)\)
on the transcendental part for every \(\varepsilon>0\).  The orbit therefore
does not force an algebraic block by point count.

## 3. Fixed toric quotients cannot compress the height

Every algebraic-group map from \(\mathbf G_m^n\) to \(\mathbf G_m\) is a
character \(x\mapsto x^u\).  Along the orbit it gives

\[
 \chi_u(\beta^m)=(\beta^u)^m.                            \tag{3.1}
\]

There are only two cases:

1. \(u=0\).  The quotient is constant and discards the toric data.
2. \(u\ne0\).  Equation (2.3) applies, so logarithmic height remains linear
   in \(|m|\), and multiplicative height remains exponential.

Therefore no nontrivial fixed monomial quotient converts the \(M\) points
with \(|m|\le M\) into bounded-degree algebraic points of height polynomial
in \(M\).  Rational character quotients and finite products have the same
problem: at least one surviving nonzero effective character has positive
height and supplies the lower bound (2.4).

This is the height counterpart of Note 2026's dimension statement.  There,
every fixed quotient retained one excess dimension; here, every fixed
nontrivial quotient retains exponential multiplicative-height growth.

## 4. Why the relation F(a)=0 does not improve the count

Assume a least-arity full-torus counterexample supplies

\[
 F(a)=0,\qquad F\in\overline{\mathbf Q}[X_1,\ldots,X_n]. \tag{4.1}
\]

The algebraic points (1.1) and their heights depend only on \(\beta\).  The
extra equality (4.1) concerns the chosen logarithmic lift.  It neither lowers
\(h(\beta^m)\) nor puts \(\beta^m\) on a fixed proper algebraic subvariety of
the torus.  The automatic memberships are instead

\[
 ma\in mB,\qquad B=Z(F),                                 \tag{4.2}
\]

with a moving hypersurface.  Packaging the family \(mB\) retains the scale
coordinate by Note 2026.  Forgetting that coordinate forgets the only place
where (4.1) entered.

Derivatives and Gauss data do not change the elementary count unless they
are themselves algebraic of controlled height.  At the marked point they
involve \(a\) and \(\nabla F(a)\), precisely the transcendental data whose
arithmetic control is missing.  Counting the algebraic base points alone
cannot certify those jet coordinates.

## 5. The exact positive gate for a counting proof

A Pila--Wilkie contradiction would need a new encoding \(\Phi_m\) satisfying
all of the following:

1. \(\Phi_m\) is an algebraic point of uniformly bounded degree;
2. \(F(a)=0\) forces at least \(M^c\) distinct such points for
   \(|m|\le M\), with some \(c>0\);
3. their multiplicative heights are at most \(M^C\), rather than
   \(\exp(CM)\);
4. the points lie in the transcendental part of one fixed definable family;
5. any algebraic block produced by counting yields a proper special
   subvariety, branch propagation, or an algebraic character relation.

The existing power orbit fails item 3.  Every fixed nontrivial toric quotient
also fails item 3, while the trivial quotient fails item 5.  Moving
Chow/Rees/Gauss packages fail the fixed-family or algebraic-height clauses as
recorded in Notes 2005--2006 and 2026.

The surviving research target is therefore **height compression with
branch retention**.  It must be genuinely arithmetic and cannot be a fixed
character quotient of the cyclic orbit.

## 6. Status

The proved implication ledger is

\[
 \Lambda_\beta=0
 \Longrightarrow
 h((\beta^u)^m)=|m|h(\beta^u)>0\quad(u\ne0)
 \Longrightarrow
 N(X)=O(\log X),                                       \tag{6.1}
\]

and

\[
 O(\log X)\subset O(X^\varepsilon)\quad(\varepsilon>0). \tag{6.2}
\]

Hence ordinary Pila--Wilkie counting of the power orbit supplies no
exceptional component.  This does not rule out an arithmetic counting
construction with a new height-compressing, branch-sensitive invariant; it
states exactly what that invariant must accomplish.

## 7. References

1. J. Pila and A. J. Wilkie, *The rational points of a definable set*, Duke
   Math. J. **133** (2006), 591--616.
2. J. Pila, *On the algebraic points of a definable set*, Selecta Math.
   **15** (2009), 151--170.
3. J. Pila, *O-minimality and the André--Oort conjecture for
   \(\mathbf C^n\)*, Ann. of Math. **173** (2011), for the standard
   height-counting architecture.

