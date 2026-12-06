# Note 2014. A selected smooth branch has no period monodromy unless a deck-equivariant family is added

## 1. Verdict

Let \(B=Z(F)\subset\mathbf C^n\) be the additive hypersurface carrying a
selected logarithm \(a\), with \(F(a)=0\).  Singularity theory, the
logarithmic Gauss map, and atypical-intersection theory do not turn this one
equality into

\[
 F(a+2\pi i\ell)=0\qquad(\ell\in L),\qquad
 \operatorname {rank}L=n-1.                                  \tag{1.1}
\]

At a smooth selected point, the local equation is analytically just one
coordinate.  Its Milnor number is zero, its local fibration has trivial
monodromy, and the Gauss map supplies only one projective conormal value.
Weak CIT can classify the subgroup direction of an already-existing
positive-dimensional atypical component; it does not manufacture such a
component from an isolated point.

The exact extra input needed by a monodromy proof is not merely a
positive-dimensional zero locus.  It is a positive-dimensional
deck-equivariant zero family whose monodromy image in \(\mathbf Z^n\) has
rank \(n-1\).  Under that hypothesis (1.1) follows immediately.  The
hypothesis is therefore sufficient, but it is precisely the missing
propagation theorem rather than a consequence of ordinary local
singularity theory.

## 2. A finite-jet no-go model

Fix an arbitrary jet order \(M\geq 1\), and choose an even integer

\[
 d>M.
\]

In coordinates \(z=(z_1,\ldots,z_n)\), compare

\[
 f_0(z)=z_n,
 \qquad
 f_M(z)=z_n+\sum_{j=1}^{n-1}z_j^d.                            \tag{2.1}
\]

These two germs have all the local data normally proposed for the route:

1. they have the same selected zero \(z=0\);
2. their \(M\)-jets agree;
3. their gradients at zero both equal \(e_n\), so their selected Gauss
   values agree;
4. \(\partial f/\partial z_n=1\), hence both fibres are smooth, their
   Jacobian local algebra is zero, their local Milnor number is zero, and
   their local monodromy is trivial;
5. by the holomorphic constant-rank theorem both are analytically
   equivalent to a coordinate hyperplane.

Nevertheless their period behaviour is opposite.  Put \(p=2\pi i\).  The
flat germ vanishes on the full rank-\((n-1)\) lattice

\[
 L_0=\mathbf Ze_1+\cdots+\mathbf Ze_{n-1}.                    \tag{2.2}
\]

If a nonzero \(k\in\mathbf Z^n\) generated a period direction for \(f_M\),
then for every integer \(m\)

\[
 0=f_M(pmk)=pmk_n+p^dm^d\sum_{j<n}k_j^d.                     \tag{2.3}
\]

The coefficients of \(m\) and \(m^d\) must vanish.  Thus \(k_n=0\) and,
because \(d\) is even,

\[
                  \sum_{j<n}k_j^d=0\quad\Longrightarrow\quad k=0. \tag{2.4}
\]

So the curved model contains no nonzero integral period direction at all.
Since \(M\) was arbitrary, no finite jet, finite list of polar
multiplicities, selected Gauss value, or smooth local topological type can
force rank-\((n-1)\) propagation.

This model is a local analytic no-go statement.  It is not offered as a
second \(\overline{\mathbf Q}\)-hypersurface through the generic arithmetic
point.  Note 2010 supplies the complementary global
\(\overline{\mathbf Q}\)-polynomial example showing directly that
\(F(a)=0\) does not imply any translated equality.

## 3. Why Milnor monodromy has no period to move

For a regular value germ, the holomorphic submersion theorem writes

\[
                         f(z)=z_n.                             \tag{3.1}
\]

The nearby fibre is a ball, the vanishing homology is zero, and the
geometric monodromy is isotopic to the identity.  There is no discriminant
loop whose continuation could create another zero.  At a singular point,
Milnor monodromy acts on nearby fibres and vanishing cycles in one local
ball.  It still does not identify the remote points
\(a+2\pi i k\), which are related by the global deck group of
\(\exp:\mathbf C^n\to(\mathbf C^*)^n\), not by a local Milnor fibration.

The fixed exponential fibre is itself discrete:

\[
 \exp^{-1}(\exp a)=a+2\pi i\mathbf Z^n.                       \tag{3.2}
\]

Consequently a connected analytic germ mapping into that fibre is
constant.  A selected point, or any reduced zero-dimensional base, has
trivial fundamental group and cannot carry a free-abelian monodromy image
of positive rank.  Thus a monodromy mechanism necessarily needs a varying,
positive-dimensional base.  Positive dimension alone is not sufficient;
the lifted zero branch and its deck image must also be supplied.

This sharpens Notes 1578 and 1585: the finite coordinate-deletion covers
are etale at the selected generic point, and the leaf-space first integral
has a reduced length-one fibre there.  Their algebraic sheet monodromy is
not the deck monodromy of the exponential covering.

## 4. The logarithmic Gauss map does not create an integral lattice

At a smooth point of \(B\), the additive Gauss map is

\[
              \gamma_B(z)=[\partial_1F(z):\cdots:\partial_nF(z)]. \tag{4.1}
\]

A single value \(\gamma_B(a)\) is just a complex hyperplane in
\(T_a\mathbf C^n\).  It neither says that the conormal is
\(\overline{\mathbf Q}\)-rational nor that its kernel contains a rank
\(n-1\) integer lattice.  Formula (2.1) is stronger: the selected Gauss
values agree exactly, while the period ranks are \(n-1\) and zero.

A positive-dimensional Gauss fibre only makes the tangent hyperplane
constant along an already-existing subvariety.  Even a globally constant
conormal can have irrational slope and no rank-\((n-1)\) integral kernel.
To reach Note 2010's threshold one must additionally prove that the
constant tangent directions are the complexification of a rank-\((n-1)\)
subgroup of \(\mathbf Z^n\), and that the corresponding affine translates
remain in \(B\).  Those are exactly the rationality and propagation steps
that the selected Gauss value lacks.

## 5. Exceptional intersections require the component first

Weak CIT and BMZ-type anomalous-intersection statements have the logical
form

\[
 \text{given an atypical positive-dimensional component}
 \Longrightarrow
 \text{its direction belongs to a controlled subgroup list}. \tag{5.1}
\]

They do not reverse this implication.  The selected equality \(F(a)=0\)
is a point condition, and the minimal exponential intersection is
transverse and isolated.  No excess-dimensional component is therefore
available for (5.1) to classify.  Calling the isolated point atypical does
not produce an analytic curve, a Gauss fibre, or a period orbit.  This is
the same quantifier obstruction recorded in Notes 1614 and 1759.

## 6. The exact sufficient monodromy hypothesis

The clean replacement is the following deck-branch propagation condition.

**DBP\(_{n-1}\).**  There exist a connected complex manifold \(S\), a
basepoint \(s_0\), its universal cover \(\pi:\widetilde S\to S\), a
holomorphic map \(y:S\to(\mathbf C^*)^n\), and a holomorphic lift
\(z:\widetilde S\to\mathbf C^n\) such that

\[
 \exp z=y\circ\pi,\qquad F(z)=0,\qquad z(\widetilde s_0)=a,    \tag{6.1}
\]

and the monodromy homomorphism

\[
 \ell:\pi_1(S,s_0)\longrightarrow\mathbf Z^n,
 \qquad
 z(\gamma\widetilde s)=z(\widetilde s)+2\pi i\ell(\gamma),   \tag{6.2}
\]

has image of rank \(n-1\).

**Proposition 6.1.**  DBP\(_{n-1}\) implies RBP of Note 2010.

**Proof.**  Analytic continuation of the identity \(F(z)=0\) around a loop
\(\gamma\) and evaluation over \(s_0\) give

\[
                F(a+2\pi i\ell(\gamma))=0.                   \tag{6.3}
\]

The image \(L=\ell(\pi_1(S,s_0))\) is a subgroup of \(\mathbf Z^n\) of
rank \(n-1\), so (6.3) is exactly (1.1).  QED.

If \(y\) were constant, then the connected image of \(z\) would lie in the
discrete fibre (3.2), forcing \(z\) and \(\ell\) to be constant and zero.
Thus any DBP family with positive monodromy rank is automatically genuinely
positive-dimensional and varying.

The rank threshold is exact.  Rank below \(n-1\) leaves a positive family
of possible conormals.  Rank \(n-1\) gives the rational tangent plane used
in Note 2010, hence the affine-linear relation required by DLL.  Rank \(n\)
would force a polynomial vanishing on the full integer grid to vanish
identically.

## 7. Updated frontier

The proposed geometric tools divide cleanly:

\[
\begin{array}{c}
\text{selected smooth zero}
\Longrightarrow \mu=0\text{ and trivial local monodromy},\\
\text{one Gauss value}
\Longrightarrow \text{one complex conormal only},\\
\text{weak CIT/BMZ}
\Longrightarrow \text{classification only after a component exists},\\
\text{DBP}_{n-1}
\Longrightarrow \text{RBP}_{n-1}
\Longrightarrow \text{DLL}.
\end{array}                                                    \tag{7.1}
\]

Therefore singularity theory and exceptional-intersection geometry are
useful only after one constructs a deck-equivariant positive-dimensional
zero family.  The remaining theorem is precisely the construction of that
family, or an alternative direct proof of RBP; none of the local theories
creates it from the selected branch.

The checker tools/check-note2014-selected-branch-dbp.py verifies the
arbitrary finite-jet countermodel, zero Jacobian algebra, equality of the
selected Gauss values, absence of every nonzero integral period direction,
and the rank ledger in DBP.
