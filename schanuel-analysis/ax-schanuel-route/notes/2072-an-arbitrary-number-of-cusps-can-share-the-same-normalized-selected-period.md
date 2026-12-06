# Note 2072. An arbitrary number of cusps can share the same normalized selected period

## 1. A positive multi-cusp construction

Let

\[
 F(a)=0,qquad e^a=\beta\in(\overline{\mathbf Q}^*)^n \tag{1.1}
\]

be the selected least-counterexample data.  Fix distinct algebraic points

\[
 \lambda_1,\ldots,\lambda_M\in\mathbf A^1(\overline{\mathbf Q}) \tag{1.2}
\]

and arbitrary integral monodromy labels

\[
 k_1,\ldots,k_M\in\mathbf Z^n.                       \tag{1.3}
\]

There are polynomials `f_j in Qbar[t]` satisfying

\[
 f_j(\lambda_j)=0,qquad f_j'(\lambda_j)=1,qquad
 f_j(\lambda_\ell)=1\quad(\ell\ne j).               \tag{1.4}
\]

Indeed these are `M+1` Hermite interpolation conditions and have a unique
solution of degree at most `M`.

On the complement of all zeros and poles, define the algebraic torus
section

\[
 y_i(t)=\beta_i\prod_{j=1}^M f_j(t)^{k_{j,i}}        \tag{1.5}
\]

and on the universal cover choose logarithms

\[
 x(t)=a+\sum_{j=1}^M k_j\log f_j(t).                 \tag{1.6}
\]

Then `exp x(t)=y(t)`.  Around `lambda_j`, monodromy is

\[
 x\longmapsto x+2\pi i k_j.                          \tag{1.7}
\]

After removing the singular logarithm at that cusp,

\[
 x_j^{\rm nor}(t)=x(t)-k_j\log f_j(t),               \tag{1.8}
\]

we obtain

\[
 \lim_{t\to\lambda_j}x_j^{\rm nor}(t)=a,            \tag{1.9}
\]

because every other `f_l(lambda_j)=1` and its local logarithm is chosen to
vanish there.  Hence the same marked period `(a,beta)` occurs at all `M`
normalized boundary fibres, with independently prescribed labels `k_j`.

## 2. The associated regular-singular connection

The differential equation is

\[
 dx=\sum_{j=1}^M k_j{df_j\over f_j}.                 \tag{2.1}
\]

It is an algebraic logarithmic connection.  At the designated simple zero
`lambda_j`, its residue is exactly `k_j`; additional zeros of the
interpolation polynomials merely create additional regular-singular points.
Thus (1.6) is one algebraic Kummer variation, not a disjoint collection of
split one-parameter suspensions.

Differential Ax--Schanuel still gives the expected dimension for its
interior leaf.  The new datum is instead at the boundary: arbitrarily many
distinct residue directions meet the same normalized selected period.

## 3. A bounded-degree flat-carrier lemma

The construction becomes decisive if exceptional-intersection geometry
produces a flat marked divisor of complexity independent of `M`.

> **Lemma 3.1.**  Let
> \[
> H(X,t)\in\overline{\mathbf Q}[X_1,\ldots,X_n,t],
> \qquad\deg_tH\le D.                                \tag{3.1}
> \]
> If `D+1` distinct values `lambda_j` satisfy
> \[
> F(X)\mid H(X,\lambda_j),                           \tag{3.2}
> \]
> then
> \[
> F(X)\mid H(X,t).                                   \tag{3.3}
> \]

Reduce `H` modulo the prime ideal `(F)`.  Its image is a polynomial of
degree at most `D` in `t` over the domain
`Qbar[X]/(F)`.  It has `D+1` distinct roots, hence is zero.  This proves
(3.3).

Suppose in addition that `H=0` is a connection-stable Cartier divisor and
contains `F` with order one.  Taking the logarithmic residue at a marked
cusp gives

\[
 D_{k_j}F\in(F).                                     \tag{3.4}
\]

Since the derivative has smaller degree, `D_(k_j)F=0`.  Any nonzero
rational `k_j` then contradicts least arity.

Thus the following uniform statement would close the route:

> **Uniform multi-cusp flat carrier (UMCFC).**  For the multi-cusp Kummer
> variations (1.5), the selected boundary incidences lie on a
> connection-stable marked Cartier divisor whose degree in the base is
> bounded independently of `M` and which contains the selected factor with
> order one.

Given UMCFC, choose `M>D`, apply Lemma 3.1, and use a nonzero label.

## 4. What is proved and what is not

The multi-cusp construction and Lemma 3.1 are unconditional.  UMCFC is not.
Current geometric Zilber--Pink provides finite algebraic families for the
atypical loci of a **fixed** flat connection.  Here the connection and its
number of singularities change with `M`; its complexity grows with the
interpolation polynomials.  Existing finiteness does not give a degree
bound uniform in `M`.

Likewise, merely taking the constant divisor `F=0` in each normalized
boundary chart does not give a global flat divisor.  On overlaps the chart
changes of Note 2071 shift its normal class by directional derivatives.
UMCFC must solve exactly that gluing problem rather than assume it.

Nevertheless (1.5)--(1.9) improve the geometric input in one precise way:
no branch return of the original polynomial is assumed, yet one algebraic
regular-singular variation presents the same selected period at as many
boundary components and with as many rational directions as desired.  The
remaining issue is uniform algebraic complexity of the marked flat carrier,
not production of multiple monodromy labels.

## 5. Relation to PNRC

If one fixed multi-cusp carrier identifies the marked normal generator at
two cusps, Deligne residue functoriality gives PNRC directly.  UMCFC is a
stronger, interpolation-based alternative: instead of identifying one pair
of residues, it forces a vertical factor from sufficiently many fibres.
The two possible closures are therefore

\[
 \begin{array}{rcl}
 \text{two marked cusp identifications}&\Rightarrow&\mathrm{PNRC},\\
 \text{uniform bounded-degree carrier}&\Rightarrow&F\mid H
   \Rightarrow D_{k_j}F=0.
 \end{array}                                          \tag{5.1}
\]

Both use the same unconditional multi-cusp Kummer variation.

