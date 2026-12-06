# Note 1858. Endpoint Pade smallness does not bound cross-degree Chow height

## 1. Verdict

Let

\[
 Z_m=\overline{[m]\pi_T(V)},\qquad
 d_m=\deg Z_m\asymp m^\kappa.                         \tag{1.1}
\]

Target B from Note 1854 is

\[
                         h(Z_m)=o(m d_m).             \tag{1.2}
\]

The primitive endpoint/Hermite determinants of Notes 1846, 1849, and
1853 do not imply (1.2), even if the forthcoming balanced Pade step gives
the hoped-for coefficient bound and exponentially small residual.

Those determinants solve a different problem. They construct a primitive
integer coefficient vector for an auxiliary function

\[
 Q(U,V)=\sum_{0\le i,j<D}q_{ij}
        \frac{U^i}{i!}\frac{V^j}{j!}                 \tag{1.3}
\]

whose first \(T\) derivatives vanish on one analytic arc at one endpoint.
Primitive content controls \(\log\max|q_{ij}|\); it does not make
\(Q\) an equation in \(I(Z_m)\). A local inequality

\[
                         |Q(\gamma(t_0))|\le e^{-S}  \tag{1.4}
\]

at a transcendental complex point is neither exact algebraic incidence
nor a global height estimate for \(Z_m\).

The missing bridge can now be stated exactly. One needs either:

1. enough exact low-height equations cutting out \(Z_m\) as a controlled
   component; or
2. a rank-\(M_m-1\) integer system whose primitive kernel vector is the
   Chow coefficient vector of \(Z_m\).

The endpoint matrices provide neither. Their primitive-content progress
is valuable for auxiliary-function smallness, but its logical direction
is from low coefficients to one local small value, not from that value to
the global Chow height.

## 2. The Chow coefficient ledger

Let \(Z\subset\mathbf P^n\) have dimension \(t\) and degree \(d\). Its
Chow form is homogeneous of degree \(d\) in each of \(t+1\) hyperplane
blocks. Before imposing Pluecker relations, the number of coefficient
slots is

\[
 M(n,t,d)=
 \binom{n+d}{n}^{t+1}.                                \tag{2.1}
\]

For fixed \(n,t\),

\[
                         \log M=O(\log d),\qquad
 M\asymp d^{n(t+1)}.                                 \tag{2.2}
\]

Write the primitive Chow coefficient vector as
\(c_m\in\mathbf Z^{M_m}\), after passage to a number field and all
conjugates if necessary. Suppose an exact integer constraint matrix

\[
 A_m c_m=0,\qquad
 A_m\in\mathbf Z^{(M_m-1)\times M_m},\qquad
 \operatorname{rank}A_m=M_m-1                       \tag{2.3}
\]

has been constructed. Then Cramer's rule gives

\[
 (c_m)_j=
 \frac{(-1)^j\det(A_m^{\widehat j})}
      {\Delta_{M_m-1}(A_m)},                         \tag{2.4}
\]

up to a common sign, where \(\Delta\) is the gcd of maximal minors. If
\(|(A_m)_{rs}|\le E_m\), Hadamard gives

\[
 h(Z_m)
 \le (M_m-1)\left(\log E_m+\frac12\log(M_m-1)\right)
    -\log\Delta_{M_m-1}(A_m).                        \tag{2.5}
\]

Therefore this route needs the explicit surplus

\[
 (M_m-1)\left(\log E_m+\frac12\log M_m\right)
 -\log\Delta_{M_m-1}(A_m)
                         =o(m d_m).                  \tag{2.6}
\]

The endpoint matrix has \(D^2\) auxiliary columns and only \(T\) jet
constraints. Its primitive minors describe the row lattice of those jet
conditions. They are not the \(M_m\) Chow coefficients, and there is no
map currently identifying their primitive kernel with \(c_m\).
Comparing \(D^2\) and \(M_m\) numerically does not repair this missing
identification.

## 3. What one exact auxiliary polynomial would have to satisfy

Suppose instead one obtains

\[
 F_m\in\mathbf Z[Y_1^{\pm1},\ldots,Y_n^{\pm1}]
\]

with exponent radius \(E_m\), at most \(L_m\le(2E_m+1)^n\) monomials,
and primitive coefficient height \(b_m\). To say anything about
\(h(Z_m)\), the first indispensable condition is

\[
                         F_m\in I(Z_m),               \tag{3.1}
\]

an exact identity, not a small evaluation.

Even (3.1) is insufficient in codimension greater than one. A fixed
low-height hypersurface contains subvarieties of arbitrarily large Chow
height. One needs \(n-t\) or more equations meeting properly, an isolated
component certificate for \(Z_m\), and degree/height bounds for the
resultants. In a schematic arithmetic Bezout ledger, equations
\(F_{m,1},\ldots,F_{m,n-t}\) of degrees \(E_{m,r}\) and heights
\(b_{m,r}\) can only yield the desired scale if

\[
 \prod_r E_{m,r}=O(d_m)                               \tag{3.2}
\]

and

\[
 d_m\left(
   \sum_r\frac{b_{m,r}+O(E_{m,r}+\log L_{m,r})}{E_{m,r}}
      \right)
                         =o(m d_m),                  \tag{3.3}
\]

after controlling multiplicities and every other component. The endpoint
construction supplies one auxiliary relation on an analytic arc, not
this global complete-intersection package.

There is one exceptional easy case. If \(Z_m\) is an irreducible
hypersurface, \(F_m\in I(Z_m)\), and
\(\deg F_m=\deg Z_m\), then the primitive irreducible factor defining
\(Z_m\) is \(F_m\) up to a scalar. A factor-height estimate would give

\[
                         h(Z_m)\le b_m+O(d_m).         \tag{3.4}
\]

Thus \(b_m=o(m d_m)\) would prove Target B. But the endpoint residual is
not known to vanish at the generic point of \(Z_m\), so even this
hypersurface bridge does not start.

## 4. The all-conjugate inequality required to turn smallness into zero

Let \(x=(x_1,\ldots,x_n)\in(\overline{\mathbf Q}^*)^n\),
\(K=\mathbf Q(x)\), and \(\delta=[K:\mathbf Q]\). Let \(F\) be a
primitive Laurent polynomial with at most \(L\) terms, coefficient height
\(b\), and exponent radius \(E\). Put \(\alpha=F(x)\).

For every embedding \(\sigma:K\hookrightarrow\mathbf C\),

\[
 \log|\sigma(\alpha)|
 \le b+\log L+
 E\sum_{i=1}^n
   \left(\log^+|\sigma x_i|+\log^+|\sigma x_i^{-1}|\right).       \tag{4.1}
\]

After including finite-place denominators, the product formula implies
that \(\alpha\ne0\) satisfies, at a selected archimedean embedding
\(\sigma_0\),

\[
 -\log|\sigma_0(\alpha)|
 \le \delta\left(
 b+\log L+E\sum_i(h(x_i)+h(x_i^{-1}))
 \right)+O(\delta E).                                \tag{4.2}
\]

Consequently a local estimate forces \(F(x)=0\) only if its smallness
exponent \(S\) strictly exceeds the entire right-hand side of (4.2).
This requires:

1. an algebraic evaluation point of controlled degree \(\delta\);
2. bounds at every conjugate embedding;
3. all finite-place denominator bounds;
4. smallness exceeding coefficient, monomial-count, and point-height
   costs simultaneously.

In the positive-growth Schanuel branch, the selected toric point
\(e^{ma}\) is generally transcendental. There is no \(K\), no
\(\delta\), and no product formula for \(Q(\gamma(t_0))\). At algebraic
specializations of the auxiliary endpoint arc, (4.2) may prove an exact
identity at that specialized point, but it does not make that point a
generic algebraic point of \(Z_m\).

Even if \(F(e^{ma})=0\) were obtained analytically, membership in
\(I(Z_m)\) follows only when \(e^{ma}\) is a generic point of \(Z_m\)
over the coefficient field and \(F\) is algebraic. The current endpoint
arc has not been identified with such a generic toric point.

## 5. Exact role of primitive content

For the endpoint matrix \(C_{D,T}\), Notes 1846 and 1849 study

\[
 \Delta_T(C)=\gcd_{|S|=T}\det C_S,qquad
 p_S=\frac{\det C_S}{\Delta_T(C)}.                   \tag{5.1}
\]

This is exactly the right normalization for the coefficient lattice:
raw minors can have a huge common divisor, and only the primitive
coordinates \(p_S\) govern a balanced integer kernel. The established
unconditional scale is

\[
                         \log\max_S|p_S|=O(T^2\log D).             \tag{5.2}
\]

The hoped-for multilevel Smith result would replace the unresolved
content ledger by a sharper balanced coefficient bound. Note 1853 proves
the first two-layer local estimates, including exact two-adic content.

Assume optimistically that the completed argument gives a residual with

\[
                         b_Q:=\log\max|q_{ij}|=o(T)   \tag{5.3}
\]

and local smallness \(S\gg T\). This would be precisely what is needed
for an auxiliary-function zero estimate *if* the evaluation were
algebraic and (4.2) had smaller total cost. It still does not imply any
of (2.3), (3.1), or the component conditions (3.2)--(3.3).

Thus primitive content is not the failed part of the bridge. It solves
the coefficient-height side of the auxiliary relation. The missing map
is from that relation to exact global equations of \(Z_m\).

## 6. Two strict no-go examples

### 6.1 Pointwise vanishing does not bound the containing variety

In \(\mathbf P^2\), the fixed height-zero polynomial \(F=X\) vanishes at
\(p=[0:0:1]\). For every positive integer \(N\), the line

\[
                         Z_N:\ X+NY=0                \tag{6.1}
\]

also contains \(p\), but

\[
                         h(Z_N)=\log N\longrightarrow\infty.      \tag{6.2}
\]

So even exact evaluation \(F(p)=0\), much stronger than local smallness,
gives no upper bound on the height of a variety through \(p\).

### 6.2 One containing equation does not bound a higher-codimension cycle

In \(\mathbf P^3\), the fixed plane \(X=0\) contains the lines

\[
                         L_N:\ X=0,\quad Y-NZ=0.      \tag{6.3}
\]

Their Chow heights grow like \(\log N\). Thus exact membership
\(X\in I(L_N)\) with a fixed degree-one, height-zero equation still does
not bound \(h(L_N)\). This is the codimension obstruction behind
(3.2)--(3.3).

These examples do not model a Schanuel counterexample. They prove the
logical no-go needed here: local smallness or one low-height containing
equation cannot, by itself, imply a Chow-height upper bound.

## 7. Consequence for the balanced Pade residual

The forthcoming balanced residual remains useful for classical
transcendence estimates. Its audited output should be recorded as a
triple

\[
                         (E_Q,b_Q,S_Q),               \tag{7.1}
\]

where \(E_Q\) is degree/support, \(b_Q\) is primitive coefficient height,
and \(S_Q\) is local smallness. To feed Target B it needs two additional
certificates:

\[
 \boxed{Q_m\in I(Z_m)}
 \qquad\text{and}\qquad
 \boxed{\text{enough independent equations to isolate }Z_m}.     \tag{7.2}
\]

Alternatively it needs algebraic generic specializations satisfying the
full inequality (4.2), followed by interpolation dense enough to prove
(7.2). Neither certificate is present in Notes 1846, 1849, or 1853.

Therefore the concrete endpoint-to-canonical-height bridge is excluded
in its present form. Improving primitive content or balancing alone
cannot establish

\[
                         h([m]Z)=o(m\deg([m]Z)).      \tag{7.3}
\]

The next viable question is narrower: can the standard exponential
produce controlled algebraic generic specializations of \(Z_m\), or can
the auxiliary residual be converted into exact ideal membership? Without
one of those, the direction remains local-small-value rather than
global-Chow-height.

## 8. Reproducibility

Run

    python tools/check-note1858-endpoint-to-chow-no-go.py

The checker audits the Chow coefficient count, primitive-kernel
Hadamard bound, norm-threshold ledger, all three endpoint normalizations,
and the two unbounded-height counterfamilies.
