# Note 1503. Restricted \(p\)-curvature is the fixed cofactor Gauss section of the excess line

## 1. Result and arithmetic meaning

Let
\[
 G=\mathbf G_a^n\times\mathbf G_m^n,
 \qquad \delta_i=\partial_{x_i}+y_i\partial_{y_i},
 \qquad \mathcal D=\langle\delta_1,\ldots,\delta_n\rangle.
\]
Let \(V\subset G\) be smooth of dimension \(n-1\), and assume
\(T_V\cap\mathcal D=0\).  Then
\[
              Q=T_G/(T_V+\mathcal D)
\]
is a line bundle.  In characteristic \(p\), the restricted curvature map is
the fixed, \(p\)-independent Gauss section
\[
 \kappa_p:\mathcal D\longrightarrow Q,
 \qquad \kappa_p(\delta_i)=q_i=[-\partial_{x_i}].              \tag{1.1}
\]

For the transverse curves \(V_g=(u,u,1,g(u))\), the two sections generate
the unit ideal.  In fact this is true for every transverse \(V\): the
\(q_i\) are intrinsically base-point-free.  This is geometrically favorable,
but it also means that the restricted curvature is maximal excess-normal
leakage, not that the raw \(p\)-th jet vanishes.

There is nevertheless a genuine divisibility statement after an integral
principal-parts lift.  If an integral auxiliary function \(F\) has
\(\mathcal D\)-contact \(T>p\), then
\[
       \partial_{x_i}F|_V\in p\,J_{T-p}^{\mathcal D}(V).       \tag{1.2}
\]
Thus the congruence can produce a \(p\)-divisible *corrected excess jet* with
contact loss \(p\).  Equation (1.2), however, uses the full integral operator
identity, not merely the characteristic-\(p\) tangent-space class (1.1).
To use it in the proof route one still needs a filtered, saturated,
degree-controlled principal-parts lift and a controlled integral Bezout
trivialization of the excess line.

## 2. The restricted derivation identity

In characteristic \(p\), \(\partial_{x_i}\) commutes with
\(E_i=y_i\partial_{y_i}\), and
\[
       \partial_{x_i}^{p}=0,\qquad E_i^p=E_i.
\]
The first identity follows on monomials from the product of \(p\) consecutive
integers; the second follows from \(E_i(y_i^a)=a y_i^a\).  Hence
\[
       \delta_i^p=(\partial_{x_i}+E_i)^p=E_i,
       \qquad \delta_i^p-\delta_i=-\partial_{x_i}.             \tag{2.1}
\]
Passing to \(Q\) proves (1.1).  Notice that no equation of \(V\), and no
choice depending on \(p\), occurs in the vector fields
\(-\partial_{x_i}\).  Only their classes in the varying quotient line are
geometric.

### Proposition 2.1 (intrinsic base-point-freeness)

At every point of \(V\), the sections \(q_1,\ldots,q_n\) span \(Q\).

### Proof

If all \(q_i\) vanished at a point, then every \(\partial_{x_i}\) would lie
in \(T_V+\mathcal D\).  Since
\[
             E_i=y_i\partial_{y_i}=\delta_i-\partial_{x_i},
\]
every \(E_i\) would lie there as well.  But the \(2n\) vectors
\(\partial_{x_i},E_i\) form a basis of \(T_G\), whereas
\[
 \dim(T_V+\mathcal D)=(n-1)+n=2n-1
\]
by transversality.  This is impossible. \(\square\)

Equivalently, \(\mathcal O_V^n\to Q\), \((c_i)\mapsto\sum c_iq_i\), is a
surjection.  This resolves the geometric base-locus question.  It does not
by itself bound the degree and height of integral local splittings of this
surjection.

## 3. Cofactor formula from local equations

Locally write
\[
             V=\{f_0=\cdots=f_n=0\}.
\]
The \(n\times(n+1)\) conormal-to-distribution matrix is
\[
             A_{ia}=\delta_i f_a|_V.                          \tag{3.1}
\]
Transversality gives \(\operatorname{rank}A=n\).  Let
\[
       \lambda_a=(-1)^a\det A_{\widehat a};                   \tag{3.2}
\]
then \(A\lambda=0\), and
\[
       \omega=\sum_{a=0}^n\lambda_a,df_a                    \tag{3.3}
\]
annihilates both \(T_V\) and \(\mathcal D\).  It is a local generator of
\(Q^*\).  In this trivialization, (1.1) is
\[
       q_i=\omega(-\partial_{x_i})
          =-\sum_{a=0}^n\lambda_a\partial_{x_i}f_a.           \tag{3.4}
\]
Changing the equations or the orientation in (3.2) multiplies all \(q_i\)
by the same unit, so their common base locus is intrinsic.

Using (2.1) and \(A\lambda=0\), one obtains, with the sign fixed,
\[
 \sum_a\lambda_a\delta_i^p f_a
 =\sum_a\lambda_a(\delta_i f_a-\partial_{x_i}f_a)
 \equiv q_i\pmod p.                                          \tag{3.5}
\]
The derivation does not act on \(\lambda_a\) in this formula: it is the
contraction of the conormal covector with the already differentiated
equations.  Confusing (3.5) with
\(\delta_i^p(\sum_a\lambda_af_a)\) would introduce spurious derivative
terms.

### Degree and height

Suppose \(\deg f_a\leq d\) in the ordinary Laurent degree box and
\(\|f_a\|_1\leq M\).  Since \(\delta_i\) preserves degree,
\[
 \deg\lambda_a\leq nd,
 \qquad \deg q_i\leq(n+1)d-1.                                \tag{3.6}
\]
The elementary determinant bound gives
\[
 \|q_i\|_1\leq(n+1)!(2d)^n d\,M^{n+1},                       \tag{3.7}
\]
and therefore
\[
 h(q_i)\leq(n+1)h(f)+(n+1)\log d+n\log2+\log((n+1)!).        \tag{3.8}
\]
All these bounds are independent of \(p\).  Primitive cancellation can only
improve them.

## 4. The family \(V_g\) and the split model

For \(n=2\), take
\[
 V_g:(x_1,x_2,y_1,y_2)=(u,u,1,g(u)),\qquad g(u)\ne0,
\]
with equations
\[
 f_0=x_2-x_1,\qquad f_1=y_1-1,\qquad f_2=y_2-g(x_1).
\]
On \(V_g\),
\[
 A=\begin{pmatrix}-1&1&-g'\\1&0&g\end{pmatrix}.
\]
Choose the kernel generator
\[
                  \lambda=(-g,g'-g,1).                       \tag{4.1}
\]
Then (3.4) gives
\[
                  (q_1,q_2)=(g'-g,g).                        \tag{4.2}
\]
Since \(y_2=g(u)\) is invertible on \(V_g\subset\mathbf G_m^2\), \(q_2=g\)
is a unit.  Thus
\[
                  (q_1,q_2)=\mathcal O_{V_g};                 \tag{4.3}
\]
the restricted curvature map has no base locus.  In the split case \(g=1\),
\[
                  (q_1,q_2)=(-1,1),                           \tag{4.4}
\]
so the same conclusion is completely constant.

Proposition 2.1 shows that (4.3) is not an accident of this family.  For
every transverse \(V\), the \(q_i\) generate the excess quotient line
fiberwise.  What is special about \(V_g\) is the explicit integral unit
\(q_2=g\), which gives a degree-zero Bezout trivialization in the localized
coordinate ring.  In general one still needs controlled affine
trivializations; geometric base-point-freeness does not automatically give
terminal-uniform arithmetic height bounds.

## 5. Integral divided correction

Work over an integral model localized at a good prime \(p\).  On
\(\mathbb Z_{(p)}[x,y^{\pm1}]\), define
\[
 C_{i,p}=\frac{\delta_i^p-\delta_i+\partial_{x_i}}p.           \tag{5.1}
\]
This is an integral differential operator.  Indeed, after expanding the
commuting sum \(\partial_{x_i}+E_i\):

* every mixed binomial coefficient \(\binom pr\), \(0<r<p\), is divisible
  by \(p\);
* \(E_i^p-E_i\) acts on \(y_i^a\) by \(a^p-a\), divisible by \(p\);
* \(\partial_{x_i}^p\) acts on \(x_i^a\) by a product of \(p\) consecutive
  integers, divisible by \(p\).

Thus the characteristic-\(p\) congruence lifts to the exact identity
\[
            \delta_i^p=\delta_i-\partial_{x_i}+pC_{i,p}.      \tag{5.2}
\]
For the conormal equations this refines (3.5) to
\[
 \sum_a\lambda_a\delta_i^p f_a
 =q_i+p\sum_a\lambda_a C_{i,p}f_a.                            \tag{5.3}
\]

Now let \(F\in J_T^{\mathcal D}(V)\), meaning
\(\delta^\alpha F|_V=0\) for \(|\alpha|<T\).  All \(\delta_j\) commute with
\(\partial_{x_i}\) and \(C_{i,p}\).  Applying \(\delta^\beta\) to (5.2),
for \(|\beta|<T-p\), kills both
\(\delta^{\beta+e_i}F|_V\) and
\(\delta^{\beta+pe_i}F|_V\).  Hence
\[
 \delta^\beta\partial_{x_i}F|_V
       =p\,\delta^\beta C_{i,p}F|_V,\qquad |\beta|<T-p.       \tag{5.4}
\]
This proves (1.2), with guaranteed residual contact \(T-p\) (it may be
higher for a special \(F\)).

Equation (5.4) is stronger than a high-versus-low congruence, but only after
the contact hypotheses are imposed.  Without them, (5.2) merely says that a
high \(p\)-jet and a low excess jet have the same residue; the low term
\(-\partial_{x_i}F\) is generally nonzero, and on \(V_g\) its excess class is
even base-point-free.

## 6. What a usable principal-parts lift must prove

Suppose on a chart there are integral functions \(b_i\) with controlled
degree and height such that
\[
                         \sum_i b_iq_i=1.                     \tag{6.1}
\]
Then a chosen generator of the excess normal line is represented, modulo
\(T_V+\mathcal D\), by \(-\sum_i b_i\partial_{x_i}\).  Formula (5.4) makes
its action on a contact-\(T\) function divisible by \(p\), with residual
contact \(T-p\).  Derivatives of the \(b_i\) do not destroy divisibility,
but they do enter the degree and height ledger.

To turn this observation into the missing arithmetic jet packet, one needs
all of the following.

1. **Integral filtered lift.**  Construct (5.1) on the actual divided-power
   principal-parts lattice and prove that it maps the saturated contact
   filtration to the claimed integral excess-normal quotient.
2. **Controlled trivialization.**  Produce (6.1), or a chartwise replacement,
   with degree, height, and denominator bounds uniform in the terminal
   parameter.  Base-point-freeness over a field alone is insufficient.
3. **Gluing and equation independence.**  Show that changing
   \((f_a,\lambda)\) changes the divided correction by an integral filtered
   homotopy, rather than by an uncontrolled rational unit.
4. **Iteration ledger.**  Prove that repeated corrected normal derivatives
   retain enough contact after the loss \(p\) per use and that the resulting
   Smith gain exceeds the coefficient and Bezout heights.
5. **Degree-box compatibility.**  Although the Gauss sections (3.4) have
   degree independent of \(p\), \(C_{i,p}\) has differential order \(p\).
   A principal-parts construction must show how this order is represented
   without leaving the allowed polynomial degree/contact box.

Thus restricted \(p\)-curvature supplies a genuine, intrinsically
base-point-free candidate on every transverse \(V\), with especially cheap
trivializations on the split and \(V_g\) models.  The unresolved step is an
integral filtered principal-parts lift with controlled arithmetic
trivializations; the bare cofactor congruence is not by itself the desired
slope theorem.

The checker `tools/check-restricted-p-curvature-excess-line.py` verifies the
restricted derivation identity on Laurent monomials, the cofactor signs,
the \(V_g\) and split computations, the integral divided correction, and the
degree/height bounds on exact sample systems.
