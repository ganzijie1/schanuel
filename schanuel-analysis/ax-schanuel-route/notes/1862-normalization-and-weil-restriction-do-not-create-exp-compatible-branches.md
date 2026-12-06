# Note 1862. Normalization and Weil restriction do not create exp-compatible branches

## 1. Verdict

Continue with the rank-two algebraic-direction residue

\[
 a=\lambda\alpha,\qquad
 b_i=e^{\alpha_i\lambda},\qquad
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,b_1,b_2)=1.              \tag{1.1}
\]

Put \(k=\overline{\mathbf Q}\) and \(K_0=k(\lambda)\).  The field
\(L=K_0(b_1,b_2)\) is finite over \(K_0\), so its normalization, Galois
closure, trace, norm, and Weil restriction are all available.  This note
checks whether those operations can construct the exp-compatible packet
required by Note 1851.

They cannot do so formally.  There are two exact obstructions.

1. An algebraic branch over the variable \(X\) cannot agree on a germ with
   \(\xi e^{\gamma X}\) for any \(\gamma\ne0\).  At a pole of \(X\), the
   differential \(\gamma\,dX\) has order at least two, whereas \(d\log u\)
   for an algebraic function has at most a simple pole.
2. At one selected value \(X=\lambda\), such an equality is possible, but
   finite descent lands in \(k(\lambda)\), not in \(k\).  A norm is constant
   exactly when a boundary-divisor pushforward vanishes; a branch
   cross-ratio is constant exactly when its \(M_{0,4}\)-moduli map is
   constant.  Neither condition follows from defect one, minimality, or
   normalization.

Thus there is a strict positive gate, but not a new construction of ESA:
one must supply both pointwise standard-exp orbit compatibility and a
constant-base collapse.  Once those are supplied, Note 1851 proves ESA.
Weil restriction supplies neither missing assertion.

## 2. What normalization actually produces

Let \(C\) be a smooth projective curve with function field \(L\), and let

\[
 x:C\longrightarrow\mathbf P^1_k                         \tag{2.1}
\]

be the nonconstant function corresponding to \(\lambda\).  It is a finite
morphism.  After passing to a Galois closure, an element \(u\in L^*\) has
algebraic branches

\[
 u_1,\ldots,u_d                                             \tag{2.2}
\]

over \(k(x)\).  These are genuine field conjugates.  Their elementary
symmetric functions, trace, and norm belong to \(k(x)\).

This statement contains no exponential compatibility.  At the selected
complex point over \(x=\lambda\), one distinguished branch can equal
\(e^{\gamma\lambda}\).  Field theory gives no identities

\[
 u_j(\lambda)=\xi_j e^{\gamma_j\lambda}                 \tag{2.3}
\]

for the other branches.  Conversely, the analytic list
\(e^{\gamma_j\lambda}\) is exp-compatible by definition but is not thereby
the field-conjugate list (2.2).  This is the orbit-typing obstruction of
Notes 1623, 1815, and 1851.

Weil restriction only repackages (2.2).  For example,

\[
 \operatorname {Res}_{L/k(x)}\mathbf G_m
   \xrightarrow{\operatorname {Norm}}\mathbf G_{m,k(x)} \tag{2.4}
\]

has value \(N_{L/k(x)}(u)\in k(x)^*\).  The base parameter \(x\) is still
present.

## 3. Algebraic branches cannot be exponential germs

### Theorem 3.1 -- logarithmic-pole obstruction

Let \(C\) be a smooth projective complex curve, let \(x\in\mathbf C(C)\)
be nonconstant, and let \(u\in\mathbf C(C)^*\).  If on a nonempty analytic
open set

\[
 u=\xi e^{\gamma x},\qquad \xi\in\mathbf C^*,          \tag{3.1}
\]

then \(\gamma=0\) and \(u\) is constant.

### Proof

Equality on an analytic open set gives the meromorphic-differential identity

\[
 \frac{du}{u}=\gamma\,dx                               \tag{3.2}
\]

on \(C\).  Choose a pole \(P\) of the nonconstant function \(x\), of order
\(e\ge1\), and a local parameter \(t\) there.  Then

\[
 x=c\,t^{-e}+O(t^{-e+1}),\qquad
 dx=-ec\,t^{-e-1}dt+O(t^{-e})dt,                      \tag{3.3}
\]

so \(dx\) has a pole of order \(e+1\ge2\).

Write \(u=t^m v\) with \(v\) a local unit.  Then

\[
 \frac{du}{u}=m\frac{dt}{t}+\frac{dv}{v},             \tag{3.4}
\]

which has at most a simple pole.  Hence (3.2) is impossible when
\(\gamma\ne0\).  If \(\gamma=0\), then \(du=0\), so \(u\) is constant in
characteristic zero.  \(\square\)

### Corollary 3.2

No nonzero-slope member of an exp-compatible packet can be obtained by
identifying a normalization branch with a standard exponential **as an
algebraic or analytic germ over the base variable**.  In particular,
analytic continuation, monodromy, and the normalization universal property
cannot prove (2.3) on a neighborhood.

This is stronger than a mere lack of a construction.  Germ-level
compatibility is impossible.  The compatibility hypothesis in Note 1851
must therefore be pointwise at the selected transcendental value.

## 4. Exact constant-norm gate

For \(u\in k(C)^*\), the divisor of the function-field norm satisfies

\[
 \operatorname {div}_{\mathbf P^1}N_{k(C)/k(x)}(u)
      =x_*\operatorname {div}_C(u).                    \tag{4.1}
\]

Consequently

\[
 N_{k(C)/k(x)}(u)\in k^*
 \quad\Longleftrightarrow\quad
 x_*\operatorname {div}_C(u)=0.                       \tag{4.2}
\]

The implication from right to left uses that a rational function on
\(\mathbf P^1\) with zero divisor is constant.

If \(u\) is a torus coordinate on an affine locus, then \(u\) and \(u^{-1}\)
are regular there, so its divisor is supported on the boundary of the
projective normalization.  This does **not** make the pushforward zero.
For example, with \(C=\mathbf P^1\), \(x\) the standard coordinate, and
\(u=x\),

\[
 \operatorname {div}(u)=[0]-[\infty],\qquad
 N_{k(x)/k(x)}(u)=x.                                   \tag{4.3}
\]

Thus the exact geometric half of the norm gate is boundary cancellation,
not merely invertibility on the torus chart.

Combine (4.2) with pointwise exp compatibility.  If the branches satisfy

\[
 u_j(\lambda)=\xi_j e^{\gamma_j\lambda},\qquad
 \Gamma=\sum_j\gamma_j\ne0,                           \tag{4.4}
\]

and \(x_*\operatorname {div}(u)=0\), then

\[
 e^{\Gamma\lambda}
 =N(u)\left(\prod_j\xi_j\right)^{-1}\in k^*,         \tag{4.5}
\]

which is ESA.  Formula (4.5) is a sharpened geometric version of Note
1851's norm criterion.  Its two hypotheses are independent: normalization
provides the conjugates, (4.2) tests constant norm, but neither provides
their pointwise exponential identification.

## 5. Exact cross-ratio gate

On a Galois closure, let four distinct branch functions be \(u_1,u_2,u_3,u_4\)
and put

\[
 \rho=\operatorname {CR}(u_1,u_2;u_3,u_4).            \tag{5.1}
\]

Even if Galois symmetry makes \(\rho\) invariant, the conclusion is only

\[
 \rho\in k(x).                                        \tag{5.2}
\]

It lies in \(k\) exactly when

\[
 d\rho=0,                                             \tag{5.3}
\]

equivalently when the induced map to the moduli curve \(M_{0,4}\) is
constant.  This is another independent geometric rigidity condition.

The distinction is visible before taking any cover.  With

\[
 (u_1,u_2,u_3,u_4)=(1,2,x,x+1),                       \tag{5.4}
\]

the cross-ratio is

\[
 \rho=-\frac{(x-1)^2}{x(2-x)},                        \tag{5.5}
\]

a perfectly legitimate \(k(x)\)-invariant which is not constant.

Suppose pointwise exp compatibility has the commensurable form

\[
 u_j(\lambda)=\xi_j
 e^{(\gamma_0+p_j\delta/N)\lambda}.                   \tag{5.6}
\]

Writing \(w=e^{\delta\lambda/N}\), the common factor cancels and

\[
 \rho(\lambda)=R(w),\qquad R\in k(Z).                 \tag{5.7}
\]

If (5.3) holds and \(R\) is nonconstant, then \(w\in k^{\rm alg}=k\), so
ESA follows exactly as in Note 1851.  If instead
\(\rho=f(x)\in k(x)\setminus k\), then (5.7) says only that \(w\) is
algebraic over \(k(\lambda)\).  That is already the defect-one field
statement and supplies no descent to \(k\).

## 6. A standard-exp one-point counterexample to automatic base collapse

Choose any solution \(\lambda\) of

\[
 e^\lambda=\lambda.                                    \tag{6.1}
\]

Such solutions are given by \(-W_k(-1)\).  Every solution is transcendental:
it is nonzero, and if it were algebraic, Lindemann--Weierstrass would make
\(e^\lambda\) transcendental while the right side of (6.1) were algebraic.

Now take the degree-one normalization \(L=k(x)\) and \(u=x\).  At the
selected point,

\[
 u(\lambda)=e^\lambda,                                 \tag{6.2}
\]

so the sole branch is genuinely pointwise standard-exp compatible.  But

\[
 N_{L/k(x)}(u)=x,\qquad N(u)(\lambda)=\lambda          \tag{6.3}
\]

is transcendental.  Therefore even genuine pointwise standard-exp
compatibility plus normalization plus norm does not imply that the norm is
algebraic; the boundary cancellation (4.2) is essential.

This example is not a Schanuel counterexample and makes no assertion about
other algebraic directions at the chosen \(\lambda\).  It refutes only the
formal inference that a selected exp-compatible branch should force its
Weil norm to leave \(k(\lambda)\).

## 7. Why conjugating the algebraic direction does not repair the packet

Let \(E/\mathbf Q\) contain the coordinates of \(\alpha\).  The analytic
list

\[
 e^{\tau(\alpha_i)\lambda}\qquad
 (\tau:E\hookrightarrow\overline{\mathbf Q})          \tag{7.1}
\]

has the product identity

\[
 \prod_\tau e^{\tau(\alpha_i)\lambda}
   =e^{\operatorname {Tr}_{E/\mathbf Q}(\alpha_i)\lambda}. \tag{7.2}
\]

But (7.2) is an analytic product, not the field norm of \(b_i\).  Applying
\(\tau\) to the algebraic-direction locus produces a legitimate conjugate
point whose torus coordinate is an abstract field conjugate of \(b_i\);
it does not identify that coordinate with (7.1).  Theorem 3.1 shows that
this identification cannot be upgraded to a germ identity either.

If one separately assumes pointwise identification for every \(\tau\) and
also proves constant norm with nonzero trace slope, then (7.2) becomes
(4.5) and proves ESA.  This is a valid sufficient theorem, but the two
assumptions already are precisely the missing arithmetic content.  Calling
the construction a Weil restriction does not establish them.

## 8. Consequence for the Ax--Schanuel route

The proposed finite-packet route now has a four-way audit:

\[
\begin{array}{c|c|c}
\text{packet} & \text{what is automatic} & \text{what is missing}\\ \hline
\text{field conjugates} & \text{trace/norm in }k(\lambda)
  & \text{standard-exp compatibility}\\
\text{analytic slope conjugates} & \text{standard-exp compatibility}
  & \text{field-conjugate orbit}\\
\text{germ identification} & \text{would give both}
  & \text{impossible for nonzero slope}\\
\text{pointwise identification} & \text{possible at }\lambda
  & \text{constant-base collapse}
\end{array}                                             \tag{8.1}
\]

Accordingly, normalization, trace/norm, cross-ratios, and Weil restriction
do not bypass Note 1859's same-component dilation barrier.  They lead to a
different exact gate:

\[
 \boxed{
 \begin{array}{c}
 \text{pointwise identification of every algebraic branch with a}\\
 \text{standard exponential of controlled algebraic slope,}\\
 +\ \text{boundary-norm cancellation or constant }M_{0,4}\text{ modulus.}
 \end{array}}                                           \tag{8.2}
\]

The first line is external standard-exp arithmetic; the second is a
checkable divisor/moduli condition.  Minimal defect one and simple-zero
transversality do not currently imply either line.  Future uses of a norm
or cross-ratio packet should exhibit both explicitly; otherwise they have
only reconstructed algebraic dependence over \(k(\lambda)\).

## 9. Reproducibility

Run

```text
python tools/check-note1862-weil-exp-packet.py
```

The checker verifies the pole-order obstruction ledger, nonconstant norm
and cross-ratio examples, the distinction between \(k(x)\) and \(k\), and
the exact constant-base implication ledgers.  It does not formalize the
existence of Lambert \(W\) branches, Lindemann--Weierstrass, or divisor
pushforward on projective normalizations.
