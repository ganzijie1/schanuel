# Note 1847. Degree growth has an exact coset dichotomy but no automatic height compression

## 1. Verdict

The integer semigroup identity

\[
                         [mn]V=[m]([n]V)               \tag{1.1}
\]

gives an exact geometric dichotomy. In a fixed product compactification,
every mixed multidegree of \([m]V\) is determined by the corresponding
multidegree of \(V\) and its vertical torus stabilizer. Put

\[
 t=\dim\overline{\pi_T(V)},\qquad
 s=\dim\operatorname {Stab}_T(V),\qquad
 \kappa=t-s.                                           \tag{1.2}
\]

Then

\[
                         \deg([m]V)=\Theta(m^\kappa).  \tag{1.3}
\]

The zero-growth case is rigid:

\[
                         \kappa=0\quad\Longrightarrow\quad
                         V=B\times wS.                 \tag{1.4}
\]

For a minimal defect-one Schanuel counterexample, lower-arity Schanuel
removes every positive-dimensional \(S\), leaving precisely Note 1844's
pure-logarithm residue

\[
                         V=B\times\{\beta\},
 \qquad \beta=e^a\in(\overline{\mathbf Q}^*)^n.        \tag{1.5}
\]

Thus the geometric half of the proposed dichotomy is proved without
assuming bounded degree.

This also settles the precise upstream question left by Note 1850. For
every infinite \(M\subset\mathbf N\),

\[
 \sup_{m\in M}\deg([m]V)<\infty
 \quad\Longleftrightarrow\quad \kappa=0.              \tag{1.6}
\]

Indeed an infinite set of positive integers is unbounded, while (1.3) is
uniform in \(m\). Hence the positive-growth branch cannot contain even a
sparse infinite bounded-degree subsequence. The Note 1850 Chow-curve
criterion can enter only after zero growth has already forced the product,
and minimality has reduced it to (1.5).

The arithmetic half does not follow formally. There is a two-dimensional
partial-exponential model which is essential minimal defect one and a
simple zero, but whose projected image equations have

\[
 d_m=m,\qquad h_m=m\log m,                             \tag{1.7}
\]

and satisfy

\[
 d_{mn}=d_md_n,\qquad
 h_{mn}=d_nh_m+d_mh_n.                                \tag{1.8}
\]

Chow height may therefore be a nontrivial multiplicative-semigroup
cocycle. The product formula balances this natural growth; it does not
compress it. A successful positive-growth argument needs an additional
classical-exponential height surplus or an algebraic anchored
specialization.

## 2. Exact multidegree transformation

Use the product compactification

\[
 \overline G=(\mathbf P^1)^n_X\times(\mathbf P^1)^n_Y
\]

and write

\[
 H_A=\sum_iH_{X_i},\qquad H_T=\sum_iH_{Y_i}.           \tag{2.1}
\]

Let \(V\subset G_n\) be irreducible of dimension \(d\), and define

\[
 \delta_j(V)=
 [\overline V]\cdot H_A^{d-j}H_T^j
 \qquad(0\le j\le d).                                  \tag{2.2}
\]

Let

\[
 F_m(x,y)=(mx,y^m),\qquad V_m=F_m(V).                  \tag{2.3}
\]

The additive map is projectively linear and the toric power map has

\[
 F_m^*H_A=H_A,\qquad F_m^*H_T=mH_T.                   \tag{2.4}
\]

### Theorem 2.1 (exact multidegree formula)

If \(e_m=\deg(F_m|_V)\), then

\[
 \boxed{e_m=|\operatorname {Stab}_T(V)\cap\mu_m^n|,\qquad
 e_m\delta_j(V_m)=m^j\delta_j(V).}                    \tag{2.5}
\]

### Proof

Two generic points of \(V\) have the same image exactly when they differ
by a toric deck transformation \(\zeta\in\mu_m^n\). If \(\zeta\) does not
stabilize \(V\), then \(V\cap\zeta^{-1}V\) is proper. A generic point
avoids all finitely many such intersections. This proves the first
formula.

The projection formula gives

\[
\begin{aligned}
 e_m\delta_j(V_m)
 &=F_{m*}[\overline V]\cdot H_A^{d-j}H_T^j\\
 &=[\overline V]\cdot F_m^*(H_A^{d-j}H_T^j)
 =m^j\delta_j(V).
\end{aligned}                                         \tag{2.6}
\]

One may resolve the rational extension of \(F_m\) to the compactification;
the pullback identities and intersection numbers are unchanged.
\(\square\)

Let \(S=\operatorname {Stab}_T(V)\), \(s=\dim S\), and
\(\Phi=S/S^0\). Multiplication by \(m\) is surjective on \(S^0\), hence

\[
                         e_m=m^s|\Phi[m]|.             \tag{2.7}
\]

The finite factor is bounded and depends only on the divisibility class
of \(m\) relative to the exponent of \(\Phi\). Moreover,

\[
 \max\{j:\delta_j(V)\ne0\}
              =\dim\overline{\pi_T(V)}=t.             \tag{2.8}
\]

This is the numerical-dimension characterization of the image: the
largest nonzero power of the pullback of an ample toric divisor equals
the dimension of the toric projection. Therefore

\[
 \deg(V_m)=
 \frac1{m^s|\Phi[m]|}
 \sum_{j=0}^d {d\choose j}m^j\delta_j(V),             \tag{2.9}
\]

and (1.3) follows. The degree sequence is a bounded periodic denominator
times one fixed polynomial.

## 3. Zero growth is the fixed-product branch

### Theorem 3.1 (zero-growth rigidity)

The following are equivalent:

1. \(t=s\);
2. the degrees of \(V_m\) are bounded;
3. the degrees of \(V_m\) are bounded for \(m\) in some infinite subset
   of \(\mathbf N\);
4. for the additive projection \(B\) there are a connected subtorus
   \(S^0\) and \(w\in(\overline{\mathbf Q}^*)^n\) such that
   \[
                              V=B\times wS^0.          \tag{3.1}
   \]

### Proof

The first two conditions are equivalent by (2.9), and the second implies
the third. Conversely, if \(t>s\), then (2.9) gives a uniform lower bound
\(\deg(V_m)\gg m^{t-s}\). Every infinite subset of \(\mathbf N\) is
unbounded, so the third condition is impossible. Suppose now \(t=s\).
The irreducible toric projection \(Z=\overline{\pi_T(V)}\) is stable under
\(S^0\) and has the same dimension as \(S^0\). It is therefore one closed
orbit \(wS^0\).

Every vertical \(S^0\)-orbit in \(V\) has dimension \(s\). Since the
whole toric projection has dimension \(s\), the generic fibre of the
additive projection has dimension exactly \(s\). Thus

\[
 \dim V=\dim B+s=\dim(B\times wS^0).
\]

The irreducible \(S^0\)-stable variety \(V\) is contained in this
irreducible product with the same dimension, so equality holds. The
converse is immediate. \(\square\)

This removes the geometric-generic-fibre hypothesis used in Note 1844.

For a minimal counterexample of dimension \(n-1\), put \(c=n-s\).
Genericity gives

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}a
 =\dim B=n-1-s=c-1.                                   \tag{3.2}
\]

The \(c\) independent characters annihilating \(S^0\) give rationally
independent linear forms \(z_1,\ldots,z_c\) in \(a\) with algebraic
exponentials. If \(s>0\), then \(c<n\), so lower-arity Schanuel requires
\(\operatorname {trdeg}(z_1,\ldots,z_c)\ge c\), contradicting (3.2).
Hence \(s=0\), proving (1.5).

## 4. Exact interface with the sparse-subsequence criterion

Note 1850 proves that if an infinite set \(M\subset\mathbf N\) has both

\[
 \sup_{m\in M}\deg(V_m)<\infty
 \quad\text{and}\quad
 \dim\overline{\{\operatorname{Chow}(V_m):m\in M\}}\le1,              \tag{4.1}
\]

then the projective direction of \(a\) is algebraic (the G4 conclusion).
Theorem 3.1 now gives the exact status of the first hypothesis:

\[
 \exists\text{ infinite bounded-degree }M
 \quad\Longleftrightarrow\quad
 \kappa=0
 \quad\Longleftrightarrow\quad
 V=B\times wS^0.                                      \tag{4.2}
\]

Thus there is no theorem left to seek that extracts a sparse
bounded-degree subsequence from positive degree growth: (2.9) proves that
such a subsequence does not exist. In the minimal defect-one setting,
(4.2) first reduces to the pure-log variety
\(B\times\{\beta\}\). What is still missing there is the second part of
(4.1): a one-dimensional Chow-orbit closure (or a stronger height theorem
implying it). Once that is supplied, Note 1850 gives G4 and the existing
Gelfond--Schneider step closes the pure-log branch.

When \(\kappa>0\), the Chow points have unbounded degree and therefore lie
in infinitely many degree components of the ordinary Chow parameter
spaces. Calling their discrete union a 'Chow curve' does not put it in
one finite-type Chow variety. Any compactification joining different
degrees would be a new invariant and would need its own height control.

## 5. Why positive growth is not yet compression

When \(\kappa>0\), Theorem 2.1 proves
\(\deg V_m\gg m^\kappa\). This is degree escape, not a fixed envelope.
To get a contradiction one would need an independent upper bound for an
arithmetic height or a small-value estimate at the selected exponential
point.

The Chow point of \(V_m\) is algebraic, but the anchor
\(P=(a,e^a)\) is generally transcendental. Exact membership
\(P_m\in V_m\) supplies no number field of \(P_m\), no finite set of its
places, no norm of a Chow-equation evaluation at \(P_m\), and no product
formula for that evaluation. The algebraic Chow height of \(V_m\) can grow
naturally with \(m\) without contradiction.

The semigroup identity is consistent with the standard functorial pattern:
degrees multiply and heights form a weighted additive cocycle. The next
section realizes this exactly in the defect-one ledger.

## 6. Minimal exact semigroup countermodel

Let \(\theta=\sqrt2\), choose a positive real transcendental \(u>1\), and
put

\[
 a=(u,\theta u),\qquad b=(u,u+1).                     \tag{5.1}
\]

On

\[
 D=\mathbf Qu+\mathbf Q\theta u
\]

define a partial exponential homomorphism, using coherent positive real
rational powers, by

\[
 E((r+s\theta)u)=u^r(u+1)^s
 \qquad(r,s\in\mathbf Q).                              \tag{5.2}
\]

Then \(E(a_i)=b_i\). The Zariski closure of the full point is the
\(\overline{\mathbf Q}\)-curve

\[
 V:\quad X_2=\theta X_1,\qquad
 Y_1=X_1,\qquad Y_2=X_1+1.                            \tag{5.3}
\]

It has transcendence degree one, so the full predimension is \(1-2=-1\).
Every nonzero rank-one rational frame generates \(u\), and its
predimension is zero. This is an essential minimal defect-one
partial-exponential model.

It is a simple zero of

\[
 P_1=Y_1-X_1,\qquad P_2=Y_2-X_1-1.                   \tag{5.4}
\]

The exponential Jacobian is

\[
 J=
 \begin{pmatrix}u-1&0\\-1&u+1\end{pmatrix},
 \qquad \det J=u^2-1\ne0.                             \tag{5.5}
\]

The vertical torus stabilizer is trivial, whereas the toric projection is
the non-coset curve \((u,u+1)\). Thus \(s=0\), \(t=1\), and \(\kappa=1\).

The \(m\)-th image is parametrized by

\[
 (X_1,X_2,Y_1,Y_2)
 =(mu,m\theta u,u^m,(u+1)^m).                         \tag{5.6}
\]

Projection to \((X_1,Y_2)\) gives

\[
                         m^mY_2-(X_1+m)^m=0.          \tag{5.7}
\]

After bihomogenization in \(\mathbf P^1_X\times\mathbf P^1_Y\),

\[
 m^mY_1X_0^m-Y_0(X_1+mX_0)^m=0.                      \tag{5.8}
\]

This has bidegree \((m,1)\). Its primitive coefficient vector has maximum
absolute value \(m^m\): the coefficient of \(X_1^mY_0\) is \(-1\), and
all other binomial coefficients in (5.8) are at most \(m^m\).
Consequently its exact projective coefficient height is

\[
                         h_m=m\log m.                 \tag{5.9}
\]

Writing \(d_m=m\) for its \(X\)-degree gives

\[
 d_{mn}=d_md_n,\qquad
 h_{mn}=d_nh_m+d_mh_n,                                \tag{5.10}
\]

because

\[
 mn\log(mn)=n(m\log m)+m(n\log n).                    \tag{5.11}
\]

Thus polynomial degree growth, exact algebraic incidence, simplicity,
essential defect one, and full semigroup compatibility coexist with a
nontrivial height cocycle. There is no Northcott recurrence and no fixed
support.

This is not a counterexample for the classical complex exponential. It is
a strict counterexample to deriving height compression from the listed
algebraic-geometric and semigroup data alone.

## 7. The missing invariant

The rigorous dichotomy is

\[
\begin{array}{c|c|c}
\kappa=0&
V=B\times wS&
\text{minimality reduces to the pure-log residue}\\
\hline
\kappa>0&
\deg([m]V)=\Theta(m^\kappa)&
\text{no automatic height compression}.
\end{array}                                           \tag{6.1}
\]

To make the second row useful, one needs at least one additional theorem:

1. **Strict height surplus:** a projected Chow-height upper bound strictly
   below its natural functorial scale, for example
   \(o(m^\kappa\log m)\) in the first-growth case.
2. **Anchored algebraic specialization:** algebraic points approximating
   \(P_m\), with controlled degree and height, so evaluations have norms
   and a product formula.
3. **Canonical-height vanishing:** a theorem using the selected classical
   exponential anchor to force the toric projection's dynamical canonical
   height to vanish, hence force a torsion-coset structure.
4. **Sparse Chow recurrence in the zero-growth residue:** an independent
   theorem putting the pure-log Chow orbit in dimension at most one, so
   that Note 1850 applies. Positive growth cannot supply the required
   bounded-degree subsequence.

None follows from defect one, simplicity, the multidegree formula, or the
semigroup law. Merely observing degree and height growth does not create
the codimension-one arithmetic envelope required by G3.

## 8. Relation to the audited chain

* Note 1599 showed that integer images move their containers. Theorem 2.1
  now computes every mixed multidegree of those containers.
* Note 1609 compared coarse polynomial upper and lower bounds. Equation
  (2.9) gives the exact growth exponent of a single isogeny orbit.
* Note 1797 obtained a generic coset when toric image degrees are bounded.
  Theorem 3.1 identifies the global zero-growth branch directly and proves
  it is a product.
* Note 1844 assumed bounded degree for its product reduction. Here
  boundedness is exactly \(\kappa=0\), while the complementary branch is
  audited by an exact height cocycle.
* Note 1850 allows an arbitrary infinite subsequence in its Chow criterion.
  Equation (4.2) shows that even this sparse bounded-degree hypothesis is
  equivalent to the zero-growth product branch; it is impossible in the
  positive-growth branch.

## 9. Reproducibility

Run

    python tools/check-note1847-degree-height-semigroup.py

The checker verifies the multidegree/stabilizer ledger, finite component
torsion factors, the simple defect-one model, trivial vertical stabilizer,
exact projected bidegrees and primitive heights, the height cocycle, and
the lower-arity pure-log threshold.
