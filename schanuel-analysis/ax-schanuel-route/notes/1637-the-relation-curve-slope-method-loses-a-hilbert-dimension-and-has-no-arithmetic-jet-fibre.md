# Note 1637. The relation-curve slope method loses a Hilbert dimension and has no arithmetic jet fibre

## 1. Question and verdict

Assume the surviving arity-two counterexample supplies

\[
 \lambda=\log\beta,\qquad \theta=\beta^\alpha,
 \qquad P(\lambda,\theta)=0,                              \tag{1.1}
\]

where \(\alpha,\beta\) and the coefficients of the irreducible polynomial
\(P\) lie in a number field \(K\).  Can an Arakelov slope argument, or a
Philippon--Nesterenko criterion applied after passing to the relation curve,
replace the general \(D^3\)-degree cost for \(\theta\) by \(D^2\)?

The answer for the standard quotient-and-jet construction is **no**.  There
are two independent obstructions.

1. Modding out by \(P\) changes the bivariate Hilbert function from
   quadratic to linear.  In the natural bidegree filtration its dimension is
   in fact the standard elimination-degree budget plus a constant.  Thus the quotient has
   only \(D+O_P(1)\), not \(D^2\), arithmetic columns.
2. The point \((\lambda,\theta)\) is the \(K\)-generic point of that curve.
   Evaluation of its coordinate ring at this chosen complex point is
   injective.  Consequently even the order-one exact-vanishing filtration
   is zero.  The exponential derivation is transverse to the curve and does
   not descend to its coordinate ring, so its ambient derivatives cannot be
   counted as intrinsic curve jets.

Even granting an optimally normalized collision determinant, the quotient
ledger supplies only \(O(DH)\) smallness at final height \(H\).  Against the
verified general algebraic-power measure \(D^3H/\log D\), its deficit is
\(D^2/\log D\), one degree exponent *worse* than the ambient bivariate
ledger.  A slope theorem does not change the one-variable transcendence
measure; to bypass it, one still needs new nonzero scalar small values with
an arithmetic target lattice.

## 2. Exact Hilbert function on the relation curve

Put

\[
 d=\deg_XP,\qquad e=\deg_YP,
\]

and let \(C\) be the closure of \(P=0\) in
\(\mathbf P^1\times\mathbf P^1\).  The bihomogenization of \(P\) is a
section of \(\mathcal O(d,e)\).  For \(a\ge d-1\) and \(b\ge e-1\), the
Cartier-divisor sequence

\[
0\longrightarrow \mathcal O(a-d,b-e)
 \xrightarrow{\,P\,}\mathcal O(a,b)
 \longrightarrow\mathcal O_C(a,b)\longrightarrow0          \tag{2.1}
\]

has no intervening \(H^1\).  Therefore

\[
\begin{aligned}
 N_C(a,b)
 &=h^0(C,\mathcal O_C(a,b))\\
 &=(a+1)(b+1)-(a-d+1)(b-e+1)\\
 &=ea+db+(d+e-de).                                      \tag{2.2}
\end{aligned}
\]

For an ambient auxiliary \(A\) of bidegree at most \((a,b)\), put

\[
 D_{\rm box}:=db+ea.
\]

Elimination of \(X\) against \(P\) has the familiar bound

\[
 \deg_Y\operatorname{Res}_X(P,A)\le D_{\rm box}.        \tag{2.3}
\]

Thus the two quantities have exactly the same leading term:

\[
 \boxed{N_C(a,b)=D_{\rm box}+O_P(1).}                   \tag{2.4}
\]

Here \(D_{\rm box}\) is the safe filtration/elimination budget, not a claim
that every resultant attains its upper bound.  A systematic sparse collapse
of the *actual* norm degree while preserving all \(N_C\) sections would be
new input of exactly the kind isolated in Section 7; it is not furnished by
the curve quotient itself.

This should be compared with the ambient box

\[
 N_{\rm amb}=(a+1)(b+1).
\]

Under \(ea+db\le D\), its balanced maximum is

\[
 N_{\rm amb}\sim {D^2\over4de},
 \qquad ea\sim db\sim D/2.                              \tag{2.5}
\]

Passing to the curve therefore removes precisely the second Hilbert
dimension which powered the optimistic \(O(D^2H)\) ambient count.  It does
not retain the quadratic condition count while charging a linear norm
degree.

The same conclusion holds for weighted triangles or another ample
filtration: Riemann--Roch on a fixed curve gives

\[
 h^0(C,L^{\otimes n})=n\deg L+1-g
\]

for large \(n\).  Changing the Newton shape changes constants, not the
linear exponent.

## 3. The generic point has no exact evaluation kernel

Gel'fond--Schneider makes \(\theta\) transcendental.  Since \(P\) is the
irreducible relation of the algebraically dependent pair, the evaluation
map has kernel exactly \((P)\):

\[
 K[X,Y]/(P)\hookrightarrow\mathbf C,
 \qquad \bar A\longmapsto A(\lambda,\theta).             \tag{3.1}
\]

In particular,

\[
 A(\lambda,\theta)=0\quad\Longleftrightarrow\quad P\mid A.
                                                               \tag{3.2}
\]

Hence for every finite-dimensional quotient section space \(E\),

\[
 \ker(\operatorname{ev}_{(\lambda,\theta)}:E\to\mathbf C)=0. \tag{3.3}
\]

Any intrinsic jet map containing its zero-th component is already
injective:

\[
 J_T(s)=(s(p),\delta s(p),\ldots,\delta^{T-1}s(p)),
 \qquad \ker J_T=0.                                      \tag{3.4}
\]

This is the opposite of the usual slope-method situation at a closed
algebraic point, where one filters a large integral section lattice by
successive exact vanishing.  At the generic point there is no first
nontrivial exact-vanishing step.

One may choose coefficients in \(K(C)\) which depend on the generic point
and manufacture moving kernels.  Those are not sections of a fixed
\(\mathcal O_K\)-lattice.  Their evaluated coefficients are generally
transcendental and have neither number-field denominators nor Weil heights.

## 4. Exponential jets do not descend to the quotient

The analytically relevant operator is

\[
 \mathcal D=\partial_X+\alpha Y\partial_Y.               \tag{4.1}
\]

It induces a derivation of \(K[X,Y]/(P)\) only if
\(\mathcal DP\in(P)\).  Note 1625 proves that no surviving noncoordinate
relation curve is \(\mathcal D\)-invariant, so

\[
 \mathcal DP\notin(P).                                   \tag{4.2}
\]

The failure is not formal bookkeeping.  Two ambient representatives of
the same quotient section, \(A\) and \(A+PU\), satisfy

\[
 \mathcal D(A+PU)-\mathcal DA
 \equiv (\mathcal DP)U\pmod P.                           \tag{4.3}
\]

Thus their first exponential derivatives restrict to different functions
on \(C\).  The transverse residue in (4.3) is useful ambient intersection
data, but it is not a jet of the quotient section.  Multiples \(P^T U\)
give exact ambient contact only by paying the full degree of \(P^T\), as in
Note 1625; in the quotient they are simply the zero section.

Replacing \(\mathcal D\) by a genuine tangent derivation \(\delta\) does
make (3.4) intrinsic, but does not repair the exact filtration: its zero-th
component remains injective.  Nor does a tangent jet describe the
exponential germ, because the latter meets \(C\) transversely at the
selected point.

## 5. Arakelov target obstruction

Arithmetic slope inequalities apply to maps between Hermitian vector
bundles over \(\operatorname{Spec}\mathcal O_K\), with finite-place lattices
and archimedean norms.  A jet at a closed algebraic point has such a target.
The selected point in (1.1) is instead a transcendental generic complex
point of \(C\).

There are only two direct interpretations.

1. **Function-field target.**  Retain the jet as an element of \(K(C)\) or
   of a principal-parts bundle on \(C\).  Divisor degrees and pole orders
   are then defined, but the function-field product formula does not bound
   the ordinary complex absolute value at the chosen embedding
   \(K(C)\hookrightarrow\mathbf C\).
2. **Selected complex norm.**  Put the desired absolute value on the image
   at \((\lambda,\theta)\).  This supplies no canonical finite-place target
   lattice.  Counting source lattice points against that one complex norm
   is a Dirichlet--Minkowski construction, not an extra Arakelov slope
   inequality.

The relation polynomial has controlled algebraic coefficients, but this
does not make its generic point algebraic.  Quotient reduction can moreover
introduce powers of a leading coefficient of \(P\); clearing them costs
linearly in the filtration parameter.  This is a height cost, never a new
negative degree exponent.

Philippon's and Nesterenko's algebraic-independence criteria do allow one
to bypass a pre-existing one-variable measure when supplied with suitable
families of fixed \(K\)-polynomials.  Their input, however, is still a
strict scalar inequality

\[
 0<|Q_N(\lambda,\theta)|<e^{-S_N}                       \tag{5.1}
\]

with controlled degree and height, together with the relevant zero or
proper-intersection condition.  Equations (2.4), (3.3), and (4.3) show that
passing to \(K[C]\) neither constructs (5.1) nor supplies a larger fixed
coefficient lattice from which to construct it.

## 6. Exact exponent comparison

It is useful to grant the slope/collision proposal every standard favorable
normalization.  Let \(M\) be the size of a jet-evaluation minor and suppose
one unit of local contraction costs at most a constant multiple of one unit
of entry height.  The sum of the first \(M\) jet weights is

\[
 0+1+\cdots+(M-1)={M(M-1)\over2}.                       \tag{6.1}
\]

A determinant pays \(M\) entry heights.  After expressing its analytic
gain in terms of its final logarithmic height \(H_{\rm fin}\), the usual
fully charged ledger is therefore

\[
 S_{\rm slope}=O(MH_{\rm fin}).                         \tag{6.2}
\]

In the ambient box, \(M\le N_{\rm amb}=O(D^2)\), recovering the optimistic
ceiling

\[
 S_{\rm amb}=O(D^2H_{\rm fin}).                         \tag{6.3}
\]

On the relation curve, (2.4) instead gives

\[
 \boxed{S_C=O(DH_{\rm fin}).}                           \tag{6.4}
\]

This already grants a usable scalar determinant, perfect degree
cancellation, and a canonical target height, although Sections 3--5 show
that none is automatic.  It is consequently an upper-capacity audit of the
standard architecture, not a claim that (6.4) has actually been achieved.

Against Waldschmidt's verified general scale

\[
 {D^3H_{\rm fin}\over\log D},                            \tag{6.5}
\]

the normalized deficits are

\[
 {D^3H/\log D\over D^2H}\asymp {D\over\log D}
 \quad\hbox{(ambient)},                                  \tag{6.6}
\]

and

\[
 \boxed{
 {D^3H/\log D\over DH}\asymp {D^2\over\log D}}
 \quad\hbox{(curve quotient)}.                           \tag{6.7}
\]

Thus the linear Hilbert polynomial does not turn the cubic measure into a
quadratic one.  It deletes one power from the supply of independent
sections, while the final nonzero polynomial in \(\theta\) still has degree
\(D\).

## 7. What would genuinely change the conclusion

The quotient slope route could become useful only with an additional input
not implied by \(P(\lambda,\theta)=0\):

1. a canonical arithmetic jet fibre at the generic point whose finite-place
   degree gives a genuine extra negative slope;
2. an exterior invariant whose value descends to a number field and whose
   height is compressed by at least \(D^2/\log D\);
3. a family with more than linearly many independent arithmetic sections
   while its norm/elimination degree remains \(D\);
4. a conditional transcendence measure for \(\theta\), using the existence
   of \(P\), with degree exponent at most one for the quotient capacity (or
   at most two if one returns to the ambient bivariate capacity); or
5. a new Philippon--Nesterenko packet of nonzero small scalar values whose
   construction does not come from exact generic-point jets.

None of these is supplied by Riemann--Roch, the ordinary Arakelov slope
inequality, or the mere existence of the relation curve.

## 8. Scope and references

This note does not assert a universal impossibility theorem for every slope
or algebraic-independence method.  It gives the exact Hilbert, jet,
arithmetic-target, and degree-exponent audit for the natural strategy
"assume \(P\), pass to \(C\), then use its smaller section space."  The
smaller space works in the wrong direction.

Relevant primary formulations are:

- P. Philippon, [*Critères pour l'indépendance algébrique*](https://www.numdam.org/item/PMIHES_1986__64__5_0/), especially Theorem 2.11 and its small scalar-value hypotheses.
- J.-B. Bost, [*Evaluation maps, slopes, and algebraicity criteria*](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM2006.2/ICM2006.2.ocr.pdf), for arithmetic evaluation maps and jet slopes at arithmetic points.
- M. Herblot, [*Algebraic points on meromorphic curves*](https://webusers.imj-prg.fr/~mathilde.herblot/publi/SL.pdf), for integral jet-evaluation maps in a slope argument.

The checker `tools/check-relation-curve-slope-ledger.py` verifies the exact
Hilbert identity, the balanced ambient optimization, the jet-weight and
deficit exponents, and the failure of the exponential derivation to descend
in an explicit relation-curve model.
