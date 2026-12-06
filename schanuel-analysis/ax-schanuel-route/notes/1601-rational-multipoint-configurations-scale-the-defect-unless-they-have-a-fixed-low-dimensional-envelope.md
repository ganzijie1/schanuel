# Note 1601. Rational multipoint configurations scale the defect unless they have a fixed low-dimensional envelope

## 1. Verdict

Note 1599 treats the one-point isogeny orbit and its moving Chow container.
The new issue here is whether simultaneous configurations, confluence, or
symmetric collisions recover a branch that no single orbit point sees.

Let

\[
 P=(a,e^a)\in\Gamma_n,
 \qquad V=\operatorname {Zcl}_{\overline{\mathbf Q}}(P),
 \qquad \dim V=n-1                                      \tag{1.1}
\]

come from a hypothetical minimal-arity counterexample, so the entries of
\(a\) are \(\mathbf Q\)-linearly independent.  Replacing \(P\) by any
finite configuration of rational multiples

\[
                   ([q_1]P,\ldots,[q_N]P),\qquad q_j\in\mathbf Q^\times,
                                                               \tag{1.2}
\]

does **not** turn the isolated exceptional point into a
positive-dimensional exceptional intersection.  The shared configuration
still has dimension \(n-1\), homogeneous rational rank \(n\), and defect
\(-1\).  Independent Cartesian powers remain locally zero-dimensional in
the exponential intersection; their naive rank scales exactly only after
one accounts for the affine-constant block shared by all factors.
Finite differences of transported equations cancel identically, and
diagonal collisions or symmetric powers preserve finite local length.

There is nevertheless an exact conditional bridge:

> If infinitely many rational multiples tending to one can be put in one
> fixed \(\overline{\mathbf Q}\)-algebraic envelope of dimension at most
> \(n\), then the envelope contains the radial exponential curve through
> \(P\), contradicting differential Ax--Schanuel.

Thus a multipoint proof must produce a **fixed low-dimensional envelope**.
Merely increasing \(N\), or allowing the equations to move with the
multipliers, cannot do so.

## 2. Rational multiplication is a finite correspondence

Write

\[
G_n=\mathbf G_a^n\times\mathbf G_m^n,
\qquad
\Gamma_n=\{(z,e^z):z\in\mathbf C^n\}.
\]

For \(q=m/d\ne0\), in lowest terms, use the algebraic correspondence

\[
 dX'_i=mX_i,\qquad (Y'_i)^d=Y_i^m.                    \tag{2.1}
\]

It is finite etale on the torus.  Near the selected point it has the
distinguished analytic branch

\[
              (z,e^z)\longmapsto(qz,e^{qz}).          \tag{2.2}
\]

All coordinates on either side of (2.1) are algebraic over those on the
other side.  Consequently, for a nonempty tuple
\(Q=(q_1,\ldots,q_N)\), the shared configuration closure

\[
 W_Q=\operatorname {Zcl}_{\overline{\mathbf Q}}
       ([q_1]P,\ldots,[q_N]P)                         \tag{2.3}
\]

is a finite-correspondence image of \(V\), and

\[
                         \dim W_Q=n-1.                \tag{2.4}
\]

The additive block is \((q_1a,\ldots,q_Na)\).  Its rational coefficient
matrix is \(Q\otimes I_n\), of rank \(n\), not \(nN\).  Therefore

\[
 \operatorname {trdeg}_{\mathbf Q}
 \mathbf Q(([q_j]P)_{j\le N})-
 \dim_{\mathbf Q}\langle q_ja_i\rangle_{i,j}
                         =(n-1)-n=-1.                 \tag{2.5}
\]

The construction has copied the same defect; it has not diluted it into a
family.

Locally the rational relations among the \(N\) blocks define the image of
one copy of \(G_n\).  Its intersection with \(\Gamma_{nN}\) is the image
of \(\Gamma_n\), up to the finitely many root choices in (2.1).  Hence the
germ

\[
                  W_Q\cap\Gamma_{nN}\quad\text{at }([q_j]P)_j 
                                                               \tag{2.6}
\]

is finite whenever \(V\cap\Gamma_n\) is finite at \(P\).  Note 1579
therefore survives every finite rational multipoint embedding.

## 3. Cartesian powers, diagonals, and symmetric collisions

Let

\[
 A=\mathcal O_{G_n,P}/(I_V+I_{\Gamma_n})              \tag{3.1}
\]

denote the analytic local intersection algebra.  Isolation says exactly
that \(A\) is Artinian.  For independent copies, the completed local
intersection algebra is

\[
                         A^{\widehat\otimes N}.        \tag{3.2}
\]

It is again Artinian, of length \(\operatorname {length}(A)^N\).  Passing
to the symmetric power takes a finite-group invariant subalgebra and hence
remains finite-dimensional.  If the original point is reduced, then
\(A=\mathbf C\) and neither operation produces even nilpotent collision
directions.

The shared diagonal has dimension \(n-1\) and rank \(n\), as in (2.5).
For completeness, let \(p\) be the rank of the additive coordinate
functions modulo constants and put \(k=n-p\).  In \(V^N\) the variable
blocks are independent but the constant block is shared, so the exact
homogeneous rank is

\[
                              Np+k.                    \tag{3.3}
\]

The naive product predimension is consequently

\[
                 N(n-1)-(Np+k)=N(k-1)-k.              \tag{3.4}
\]

It equals \(-N\) when \(k=0\), but need not do so when rational affine
constants occur.  This does not create a branch: the product local algebra
is still (3.2), and Note 1579 counts the constant block separately by
lower-arity Schanuel.  At the repeated point \(P^N\), the
\(\overline{\mathbf Q}\)-closure is the diagonal, not the full product, so
one must not combine the product dimension with the diagonal point's rank.

Hilbert schemes and divided-power collision coordinates can resolve or
record the finite scheme (3.2), but a proper resolution of a
zero-dimensional support cannot manufacture a nonconstant analytic arc in
the original intersection.

## 4. Why finite differences of moving equations cancel

Use local logarithmic coordinates \((X,Z)=(X,\log Y)\), in which rational
multiplication is scalar multiplication.  If \(f(X,Z)=0\) is a local
equation of \(V\), its equation transported to \([q]V\) is

\[
                         f_q(X,Z)=f(X/q,Z/q).          \tag{4.1}
\]

At the transported point,

\[
                         f_q(qa,q\log b)=f(a,\log b)=0. \tag{4.2}
\]

Every finite difference in \(q\), and every confluence limit of those
differences, is therefore zero for the tautological reason that both the
equation and the point moved.  Differentiating (4.2) gives

\[
 (\partial_q f_q)(qP)+df_q|_{qP}(P)=0.                \tag{4.3}
\]

It does **not** give \(df_P(P)=0\), the tangency of the fixed variety
\(V\) to the radial exponential vector field.

By contrast, if the same fixed equation satisfies

\[
                             f([q]P)=0                 \tag{4.4}
\]

for rational \(q\) accumulating at one, then the one-variable identity
theorem gives

\[
                             f([t]P)=0                 \tag{4.5}
\]

for all complex \(t\) near one.  Fixed equations, not transported
equations, are the missing content.

## 5. Infinite rational orbits do create a curve, but in a large closure

Let \(S\subset\mathbf Q^\times\) have an accumulation point in
\(\mathbf C^\times\), and set

\[
 Z_S=\operatorname {Zcl}_{\overline{\mathbf Q}}
                         \{[q]P:q\in S\}\subset G_n.  \tag{5.1}
\]

Every polynomial over \(\overline{\mathbf Q}\) vanishing on the sampled
points restricts to an entire function

\[
                 t\longmapsto F(ta,e^{ta})             \tag{5.2}
\]

with accumulating zeros.  Thus \(Z_S\) contains the analytic radial curve

\[
                         C_P:t\longmapsto(ta,e^{ta}).  \tag{5.3}

\]

Along this curve the \(n\) additive coordinate functions \(ta_i\) have
homogeneous rational rank \(n\) and rank \(n\) modulo constants.  Differential
Ax--Schanuel therefore gives

\[
                  \dim Z_S\ge n+1.                    \tag{5.4}

\]

This is fully compatible with Schanuel and explains why the orbit closure
does not contradict (1.1): the passage from \(V\) to \(Z_S\) has paid at
least two dimensions.  Configurations for different \(N\) live in different
ambient powers, so Noetherianity supplies no contrary dimension bound.

## 6. The exact conditional envelope theorem

### Theorem 6.1 (fixed-envelope bridge)

Suppose that a \(\overline{\mathbf Q}\)-algebraic subvariety
\(Z\subset G_n\) contains \([q]P\) for infinitely many rational \(q\)
having a nonzero complex accumulation point.  Then

\[
                             \dim Z\ge n+1.             \tag{6.1}

\]

In particular, no such set is contained in \(V\), or in any fixed
algebraic envelope of dimension at most \(n\).

### Proof

Apply the identity-theorem argument of Section 5 to every equation of
\(Z\).  It puts \(C_P\) in \(Z\).  The rank calculation and differential
Ax--Schanuel give (6.1).  \(\square\)

This is the sharp usable output of the multipoint idea.  A proposed
configuration construction closes the isolated-point gap if it proves all
three items:

1. its equations descend to one fixed variety over
   \(\overline{\mathbf Q}\), rather than varying with \(q\) or \(N\);
2. the fixed envelope has dimension at most \(n\);
3. it contains infinitely many distinct scalar samples with a finite
   nonzero accumulation point.

There is also an arithmetic compactness version.  Suppose candidate
envelopes contain expanding finite subsets of the scalar samples, lie in
one fixed projective ambient space, have dimension at most \(n\) and bounded
geometric degree, and their normalized Chow points have bounded field degree
over \(\mathbf Q\) and bounded Weil height.  Northcott finiteness makes one
envelope recur for unboundedly
large subsets, hence contain infinitely many samples.  Theorem 6.1 then
applies.  Uniform
geometric degree alone is insufficient: a positive-dimensional Chow
variety still allows the coefficients to move, and a complex Chow limit
need not descend to \(\overline{\mathbf Q}\) with controlled height.

## 7. Consequence for the Ax--Schanuel route

Finite rational multipoints, finite differences, diagonal collisions,
Cartesian powers, and symmetric powers are bookkeeping devices for the
same isolated incidence.  They do not by themselves create the branch
excluded by Note 1579.  Infinite scalar sampling does create the correct
branch, but its natural \(\overline{\mathbf Q}\)-closure has the Ax-required
dimension \(n+1\) or larger and is no longer exceptional.

The remaining geometric target is therefore precise: construct a
height-bounded, fixed-field, dimension-\(\le n\) algebraic envelope for
infinitely many rational scalar samples.  Such an envelope would finish the
minimal-counterexample argument immediately by Theorem 6.1.  Without this
compression theorem, multipoint lifting simply scales or transports the
original defect.

The checker `tools/check-rational-multipoint-configuration.py` verifies the
rational-rank matrices, defect ledgers, transported-equation cancellation,
collision lengths, and the fixed-envelope Ax threshold exactly.
