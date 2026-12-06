# Projective Noetherianity unifies varying finite-order exponential directions

## 1. Fixed-ideal directional contact loci

Let \(G\) be a complex algebraic group and let
\(\mathfrak d\subset\operatorname {Lie}(G)_{\mathbf C}\) be a commuting
exponential distribution with invariant basis \(D_1,\ldots,D_q\).  Fix,
independently of \(T\), a subvariety \(V\subset G\), a point \(p\in V\),
and regular functions \(f_1,\ldots,f_m\) generating the analytic ideal of
\(V\) near \(p\).  For \(b=(b_1,\ldots,b_q)\), put

\[
                         D_b=\sum_{\nu=1}^q b_\nu D_\nu.             \tag{1.1}
\]

Define

\[
 Z_T=\{[b]\in\mathbf P(\mathfrak d):
 (D_b^j f_i)(p)=0\ (1\leq i\leq m,\ 0\leq j\leq T)\}.               \tag{1.2}
\]

The fixed ideal is essential.  It is exactly the compatibility absent
when the approximating variety is allowed to vary with \(T\).

## 2. Closedness, stabilization, and the analytic germ

Commutativity gives

\[
 (D_b^j f_i)(p)=
 \sum_{|\alpha|=j}{j\choose\alpha}b^\alpha(D^\alpha f_i)(p).        \tag{2.1}
\]

This is homogeneous of degree \(j\) in \(b\).  Hence \(Z_T\) is a
projective closed subscheme and

\[
                  Z_0\supseteq Z_1\supseteq Z_2\supseteq\cdots .    \tag{2.2}
\]

The corresponding homogeneous ideals form an ascending chain in the
Noetherian ring \(\mathbf C[b_1,\ldots,b_q]\), so for some \(T_0\)

\[
                         Z_T=Z_{T_0}\qquad(T\geq T_0).               \tag{2.3}
\]

### Theorem 2.1 (varying finite-order directions unify)

If \(Z_T\ne\varnothing\) for every \(T\), then one fixed
\([b]\in\mathbf P(\mathfrak d)\) satisfies

\[
                 (D_b^j f_i)(p)=0\qquad(i=1,\ldots,m,\ j\geq0).     \tag{2.4}
\]

Indeed, take any point of the nonempty stable scheme in (2.3).  Thus no
compactness limit, convergent subsequence, or height bound for the varying
directions is needed.

For \(\gamma_b(t)=p\exp_G(tb)\), invariant differentiation gives

\[
 {d^j\over dt^j}f_i(\gamma_b(t))\bigg|_{t=0}=(D_b^j f_i)(p).        \tag{2.5}
\]

Every convergent function \(f_i(\gamma_b(t))\) has zero Taylor series.
Analytic uniqueness and the fact that the \(f_i\) generate the local ideal
therefore give

\[
                  \boxed{\gamma_b((\mathbf C,0))\subset(V,p).}      \tag{2.6}
\]

This is stronger than the fixed-direction observation in Note 1457:
the direction may change at every finite order; projective Noetherianity
automatically makes it fixed.

## 3. Grassmannian version

Let \(1\leq r\leq q\), and let \(\mathcal S\) be the tautological bundle
on \(\operatorname {Gr}(r,\mathfrak d)\).  Define \(Z_T^{(r)}\) by

\[
 (D_{b_1}\cdots D_{b_j}f_i)(p)=0
 \quad(0\leq j\leq T,\ b_1,\ldots,b_j\in B).                         \tag{3.1}
\]

For fixed \(i,j\), the symmetric tensor

\[
 \theta_{i,j}(b_1,\ldots,b_j)
 =(D_{b_1}\cdots D_{b_j}f_i)(p)\in\operatorname {Sym}^j\mathfrak d^*
                                                                         \tag{3.2}
\]

restricts to a section of \(\operatorname {Sym}^j\mathcal S^*\).
Consequently \(Z_T^{(r)}\) is closed and the sequence is nested.
Noetherianity of the Grassmannian proves

\[
 \boxed{Z_T^{(r)}\ne\varnothing\ \text{for every }T
 \Longrightarrow\text{ one fixed }B\text{ belongs to every }Z_T^{(r)}.}
                                                                         \tag{3.3}
\]

All multivariable Taylor coefficients of

\[
 (t_1,\ldots,t_r)\longmapsto
 f_i\left(p\exp_G\left(\sum_{\nu=1}^r t_\nu b_\nu\right)\right)
\]

then vanish, so \(p\exp_G(B)\subset V\) as analytic germs.  This is
basis-free; in characteristic zero, vanishing of pure restrictions is
equivalent by polarization.

## 4. Audit of the present Hasse/theta/principal-parts output

The theorem requires the following exact input:

\[
 \boxed{\text{for every }T,\text{ a direction }[b_T]\text{ annihilating
 every ideal jet of every order }0,\ldots,T.}                         \tag{4.1}
\]

The current objects have the opposite variance or weaker arithmetic
content:

| current object | proved output | does it give \(Z_T\ne\varnothing\)? |
|---|---|---|
| complete Hasse frame, Notes 1437--1443 | a unimodular principal-parts frame; standard Fitting layers are units | no common kernel is produced |
| factorial-Schur/coefficient minor | a nonzero scalar Pluecker coordinate | nonzero rank is not an annihilating direction |
| \(\xi_T\in\operatorname {Sym}^T N^*\) | one nonzero, or conjecturally small, normal-symbol vector | \(Z_T\) is the common zero locus of all restricted ideal tensors through order \(T\) |
| exceptional-divisor packet, Note 1454 | \(\xi_T\ne0\) iff some integral \(b\) has \(\langle\xi_T,b^T\rangle\ne0\) | it detects a nonzero contraction, the opposite incidence from (4.1) |
| theta/Kummer/Smith data, Notes 1444--1450 | finite-place divisibility or lattice length, conditional on a missing chain map | divisibility or small norm is not exact complex vanishing |
| Gauss/cofactor nullity, Note 1457 | at most a first-order moving ruling after a rank drop | it can give \(Z_1\), but not the higher tower |

Smallness cannot replace (4.1): arbitrarily small nonzero homogeneous
forms may still have empty simultaneous projective zero locus.

There is a sharper obstruction at the present smooth minimal point.  The
exact sequence in Note 1453 contains the surjection

\[
                    N^*_{V/G,p}\longrightarrow\mathfrak d^*.        \tag{4.2}
\]

Thus the first ideal differentials restricted to \(\mathfrak d\) span all
of \(\mathfrak d^*\).  Their common annihilator is zero:

\[
                              \boxed{Z_1=\varnothing.}               \tag{4.3}
\]

This agrees with the isolated-intersection reduction.  A positive-
dimensional exponential germ would already give a forbidden tangent
direction.  Hence none of the current Hasse, theta, or principal-parts
outputs supplies even the first nonempty member required by Theorem 2.1.

## 5. Explicit counterexample and a stabilizing chain

Take \(G=\mathbf G_a^2\), \(p=(0,0)\),
\(\mathfrak d=\langle\partial_x,\partial_y\rangle\), and \(I_V=(x,y)\).
The conormal fibre has basis \(dx,dy\), so it is nonzero and
\(dx^{\,T}\ne0\) in \(\operatorname {Sym}^T N^*\) for every \(T\).
Nevertheless

\[
                         D_bx=b_x,\qquad D_by=b_y,                   \tag{5.1}
\]

and \(Z_1\subset\mathbf P^1\) would require \(b_x=b_y=0\).  Therefore

\[
             \boxed{N^*_{V/G,p}\ne0\quad\text{but}\quad Z_1=\varnothing.}
                                                                         \tag{5.2}
\]

A nonzero conormal class is a covector; \(Z_T\) asks for a nonzero vector
in the simultaneous kernel of the whole ideal-jet system.

For a visible nonempty chain, take instead \(I=(xy,x^3)\).  At the origin,

\[
 Z_1=\mathbf P^1,\qquad
 Z_2=V(b_xb_y),\qquad
 Z_T=\{[0:1]\}\quad(T\geq3).                           \tag{5.3}
\]

Indeed \(D_b^2(xy)=2b_xb_y\) and \(D_b^3(x^3)=6b_x^3\).
The stable direction is the \(y\)-axis, and that entire additive germ is
contained in the fixed subscheme.  This illustrates stabilization without
changing the ideal with \(T\).

## 6. Exact remaining bridge

Projective/Grassmannian Noetherianity removes the apparent need to choose
compatible directions by hand:

\[
 \text{directions may vary with }T
 \Longrightarrow
 \text{one fixed all-order direction, provided every }Z_T\ne\varnothing.
                                                                         \tag{6.1}
\]

The remaining gap is the nonemptiness of the finite-order annihilating
loci, not passage from finite to infinite order.  A future use of this
lemma must prove a new rank-drop theorem that first defeats (4.2), and then
forces all higher restricted ideal tensors to have a common projective
zero.  The normed-conormal/Arakelov branch does not presently do this.

The checker tools/check-projective-noetherian-direction-tower.py verifies
homogeneity, both explicit contact chains, polarization, the Taylor
identity, and the conormal/kernel counterexample.
