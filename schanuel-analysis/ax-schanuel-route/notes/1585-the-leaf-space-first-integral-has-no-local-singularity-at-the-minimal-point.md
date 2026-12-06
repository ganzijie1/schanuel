# Note 1585. The leaf-space first integral has no local singularity at the minimal point

## 1. Verdict

Let

\[
 G_n=\mathbb G_a^n\times\mathbb G_m^n,
 \qquad I_j(a,b)=b_j\exp(-a_j).
\]

The map \(I:G_n(\mathbb C)\to(\mathbb C^*)^n\) is the analytic leaf-space
map for the exponential distribution \(\mathcal D\).  At a smooth point
\(p\in V\) of an \((n-1)\)-dimensional algebraic variety, the minimal-point
transversality condition

\[
                 T_pV\cap\mathcal D_p=0                         \tag{1.1}
\]

has a stronger local consequence than merely isolated intersection:
\(I|_V\) is an immersion at \(p\).  Its fibre through \(p\) is a reduced
point of multiplicity one.  Consequently all classical local singularity
invariants at the minimal point are trivial: there is no critical-value
germ, the image germ is smooth, a generic square projection has Milnor
number zero, and there are no vanishing cycles.

Thus singularity theory cannot extract a positive local multiplicity from
the hypothetical minimal defect-one point.  Nontrivial indices can occur
only on the global tangency locus or at a compactification boundary.  The
former can be empty, while the first integral generally has essential
singularities at the latter and does not define a proper algebraic or
meromorphic map.  A global total-Milnor-number argument therefore has no
canonical arithmetic input.

## 2. Exact differential and immersion theorem

Put

\[
 \omega_j=d\log I_j={db_j\over b_j}-da_j.
\]

The \(n\) forms \(\omega_j\) are independent everywhere and

\[
 \ker(dI)=\ker(\omega_1,\ldots,\omega_n)
 =\mathcal D,
 \qquad
 \mathcal D=\left\langle
 {\partial\over\partial a_j}+b_j{\partial\over\partial b_j}
 \right\rangle_{j=1}^n.                                      \tag{2.1}
\]

Restricting (2.1) to \(T_pV\), condition (1.1) says exactly that
\(d(I|_V)_p\) is injective.  Since \(\dim V=n-1\), its rank is \(n-1\).
Rank is locally constant after shrinking around \(p\), and the holomorphic
constant-rank theorem gives source and target coordinates in which

\[
                    I|_V(s_1,\ldots,s_{n-1})
                    =(s_1,\ldots,s_{n-1},0).                  \tag{2.2}
\]

It follows at once that

\[
 \mathcal O_{V,p}/(I-I(p))\simeq\mathbb C,
 \qquad \operatorname {length}_p=1.                           \tag{2.3}
\]

In particular the fibre is reduced.  Any choice of \(n-1\) independent
target coordinates in (2.2) is a local biholomorphism.  Its Jacobian never
vanishes locally, so its Milnor number is zero and its Milnor fibre is a
ball.  Equivalently, the codimension-one image germ is smooth and has no
vanishing cycles.

There is one harmless derived remnant.  The \(n\) centred components in
(2.2) generate the maximal ideal by \(n-1\) parameters plus one redundant
zero.  Over the local ring their Koszul complex has
\(H_1\simeq\mathcal O_{V,p}/\mathfrak m_p\simeq\mathbb C\), while all
higher positive homology vanishes.  This is the excess/conormal line seen in
the translate construction; it is not a nonreduced fibre, a positive
Milnor number, or a singular discriminant.

## 3. The global critical locus is algebraic but can be empty

On the smooth locus of \(V\),

\[
 \operatorname {Crit}(I|_V)
 =\{q:T_qV\cap\mathcal D_q\ne0\}.                              \tag{3.1}
\]

Although \(I\) contains exponentials, (3.1) is algebraic: it is the
determinantal rank-drop locus of the algebraic logarithmic forms
\(db_j/b_j-da_j\) restricted to \(TV\).  If \(V\) is defined over
\(\overline{\mathbb Q}\), so is this locus.  Since the generic minimal
point is transverse, it is a proper closed subset and cannot contain that
point.

Even the total affine critical number need not be positive.  In \(G_2\),
on the open part where the multiplicative coordinates do not vanish,
consider

\[
 (X_1,Y_1,X_2,Y_2)
 =(t^2,t^2+1,(t-1)^3,(t-1)^3+1).                              \tag{3.2}
\]

Along this curve, rank drops precisely when both logarithmic derivatives
vanish.  After clearing the invertible \(Y_j\), their numerators, up to
sign, are

\[
             2t^3,\qquad 3(t-1)^5.                            \tag{3.3}
\]

They are coprime.  Hence \(I|_V\) is an immersion at every affine point of
(3.2), and its total affine critical/Milnor count is zero.  This example is
only a no-go model for the proposed singularity-theoretic mechanism; it is
not asserted to satisfy the exponential anchor.

## 4. Why compactification does not restore an arithmetic total index

At additive infinity the first integral is usually not meromorphic.  For
the first component of (3.2), with \(w=1/t\),

\[
 I_1=(w^{-2}+1)\exp(-w^{-2}).                                 \tag{4.1}
\]

Its Laurent expansion has nonzero terms of arbitrarily negative degree,
so \(w=0\) is an essential singularity, not a pole.  Thus \(I|_V\) does
not extend to a proper algebraic or meromorphic map on the ordinary
projective compactification.  Standard conservation of number, polar
multiplicity, and total Milnor-number formulas for proper/tame maps do not
apply directly.

One may instead compactify the algebraic distribution and count tangencies
of a logarithmic foliation.  Such a count is controlled by Chern or polar
classes after choosing a compactification and boundary divisor.  But it
has three limitations here:

1. boundary contributions depend on that logarithmic compactification;
2. they count tangency of the distribution, not critical values of a
   globally meromorphic first integral;
3. neither the tangency cycle nor its degree records the transcendental
   anchored value \(I(p)=(1,\ldots,1)\) with a number-field height.

Critical values \(I(q)\) at algebraic tangency points are themselves
generally exponential values.  A finite global index therefore supplies
no Liouville or product-formula inequality at the generic anchor.

## 5. Precise no-go and the only viable singularity-theoretic upgrade

**Local no-go theorem.**  Under minimal-point transversality, every
classical local invariant of the map germ \(I|_V\) at \(p\) is trivial.
No argument based only on fibre multiplicity, Milnor number, discriminant
multiplicity, or vanishing cycles can contradict the defect-one point.

**Global no-go.**  Algebraicity of \(V\) and \(\mathcal D\) alone does not
force a nonempty affine critical locus, and the analytic first integral has
no canonical proper extension across additive infinity.  Hence there is
no unconditional finite total Milnor number whose positivity and height
could be fed into the Schanuel argument.

Singularity theory would become useful only after an additional theorem
constructing a canonical algebraic/logarithmic compactification together
with an arithmetic cycle that simultaneously:

- forces a nonzero global tangency or polar class;
- isolates the anchored leaf \(I=1\), rather than all leaves symmetrically;
- carries controlled number-field degree and height; and
- has no uncontrolled essential boundary contribution.

This is essentially an arithmetic foliation/zero-estimate theorem, not a
consequence of classical Milnor theory.  The checker
tools/check-leaf-first-integral-singularity.py verifies (2.1), the coprime
global no-go example, the reduced length-one normal form, its single
redundant Koszul class, and the unbounded negative Laurent tail in (4.1).
