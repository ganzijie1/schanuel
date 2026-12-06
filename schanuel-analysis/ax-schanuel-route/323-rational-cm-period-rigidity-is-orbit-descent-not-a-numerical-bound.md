# Rational CM-period rigidity is orbit descent, not a numerical bound

## Identifier correction and verification status

The identifier in the request is ambiguous.  `arXiv:2611.01273` is Yuxin
Lin's *Artinian reduction applied to the Largest Intersection Problem* and
has no direct connection with periods.  The relevant manuscript is Shawn
Krisman, *De Rham--Betti groups of abelian varieties with abelian complex
multiplication*, `hexagon:2611.01273v1`; aiXiv indexes it separately as
`2611.03309`.

The latter is a twelve-page first preprint.  Its record declares the text
AI-derived and says that no part has human understanding.  No independent
report or formalization is currently attached.  The result must therefore
be treated as a claimed theorem, even though the proof architecture below
survives the present audit.

## What is actually new

**CLAIMED THEOREM (Krisman).**  Let \(B/\overline{\mathbb Q}\) be an
abelian variety for which \(\operatorname{End}^0(B)\) contains a
commutative algebra of dimension \(2\dim B\), each field factor being
abelian over \(\mathbb Q\).  Then, with rational Betti coefficients,

\[
G_{\mathrm{dRB}}(B)=\operatorname{MT}(B).
\]

It follows that every rational de Rham--Betti class on every power of
\(B\) is a Hodge class and hence an Andre motivated class.  This includes
products of abelian varieties with CM by abelian CM fields and the
Jacobians of Fermat curves.

This is a substantial rational-coefficient result for an infinite CM
class.  It is not the unrestricted Grothendieck period conjecture, it does
not cover nonabelian CM fields, and it does not prove that all these Hodge
classes are algebraic cycles.  The last implication would additionally
need the relevant Hodge conjecture.

## The proof in one exact chain

Let \(E/\mathbb Q\) be one abelian CM field containing the CM fields in
question, put \(G=\operatorname{Gal}(E/\mathbb Q)\), and let \(c\) be
complex conjugation.

1. Enlarge to the product \(A_E\) of abelian varieties attached to every
   CM type of \(E\).  The original \(H^1(B)\) is recovered as a direct
   summand, so equality for \(A_E\) descends to \(B\).

2. Compute the rational character module of the Mumford--Tate torus:

   \[
   X^*(\operatorname{MT}(A_E))_{\mathbb Q}
   \simeq \mathbb Q1_G\oplus\mathbb Q[G]^-.
   \]

   Since \(G\) is abelian, the odd rational group algebra
   \(\mathbb Q[G]^-\) is semisimple and multiplicity-free.

3. Let \(\Lambda\) be the characters of \(\operatorname{MT}(A_E)\)
   trivial on \(G_{\mathrm{dRB}}(A_E)\).  The determinant character rules
   out the scalar summand.  If \(\Lambda\ne0\), Galois stability and
   multiplicity-freeness force \(\Lambda_{\mathbb Q}\) to contain a
   complete odd simple constituent \(C_O\).

4. The new finite-group lemma produces in every \(C_O\) a nonzero vector
   with coefficients in \(\{0,\pm1\}\).  Its oddness writes it as
   \(1_S-1_{S'}\) for two distinct CM types.  This is a weight of the
   one-dimensional line \(\operatorname{Hom}(\ell_{S'},\ell_S)\).

5. Triviality of that weight on \(G_{\mathrm{dRB}}\) makes the Hom line a
   de Rham--Betti morphism.  Existing full faithfulness on \(H^1\) makes it
   an algebraic endomorphism, hence already a Mumford--Tate morphism.  But
   distinct CM-type weights cannot be equal on the Mumford--Tate torus.
   This contradiction gives \(\Lambda=0\).

The transcendence input is therefore inherited from the known
full-faithfulness theorem and the determinant/Tate object.  There is no new
auxiliary function, zero estimate, period lower bound, or irrationality
measure.

## Audit of the two fragile steps

### Saturation is justified by connectedness

For an arbitrary closed subgroup \(H\) of a torus, the characters trivial
on \(H\) need not form a saturated lattice: \(H=\mu_n\subset\mathbb G_m\)
is the elementary counterexample.  Here the missing hypothesis is
available.  Kreutz--Shen--Vial prove that de Rham--Betti groups are
connected.  Consequently the quotient of the torus character lattice by
\(\Lambda\) is torsion-free, so \(\Lambda\) is saturated.  Thus the proof
may pass from a rational simple constituent back to the primitive
\(\{0,\pm1\}\) weight, rather than only to a positive multiple of it.

### The group-ring lemma really includes the 2-primary part

For a complex character \(\chi\) in an odd rational orbit, let
\(H=\ker\chi\).  Then \(G/H\) is cyclic.  In that quotient take

\[
y=(1-\bar c)\prod_{q\mid |G/H|,\ q\ {\rm odd}}(1-h_q),
\]

where \(h_q\) generates the unique subgroup of order \(q\).  At a
character \(\psi\), its Fourier value is

\[
(1-\psi(\bar c))\prod_q(1-\psi(h_q)).
\]

It is nonzero exactly for faithful characters.  The factor
\(1-\bar c\) handles the full 2-primary obstruction because an odd
character of a cyclic 2-power group is automatically faithful on its
2-primary part.  Distinct subsets of the odd primary factors, together
with the two choices of \(\bar c\), give distinct group elements; hence no
coefficient collision creates \(\pm2\).  Pullback from \(G/H\) gives the
required \(\{0,\pm1\}\) vector in \(C_O\).

These checks remove the two most plausible local gaps.  They do not replace
expert verification of the imported full-faithfulness and CM-type
identifications.

## Exact numerical-period consequence

For a Shimura-period monomial \(P_n\), the paper proves a converse only
under the orbit hypothesis

\[
P_{sn}\in\overline{\mathbb Q}^{\times}(2\pi i)^k
\qquad\text{for every }s\in G,
\]

with the same \(k\).  Then the relation is a Hodge relation.  A single
algebraic monomial relation is not promoted to its conjugates by the
proof; that is precisely the still-open
\(\overline{\mathbb Q}\)-coefficient version.

## Consequence for the Schanuel programme

**BARRIER.**  Assuming, for example, that
\((\log2)(\log3)\in\overline{\mathbb Q}\) produces a tensor-period
relation with an algebraic coefficient.  It is a
\(\overline{\mathbb Q}\)-coefficient relation on one selected logarithmic
branch, not a rational de Rham--Betti class stable under the complete
Galois orbit.  The CM argument therefore reaches exactly the boundary
already isolated in notes 298, 305, 310, and 322; it does not prove the
irrationality of \((\log2)(\log3)\).

Nor does it apply to \(e\): ordinary Grothendieck periods are generated by
algebraic varieties and algebraic differential forms, whereas \(e\) is an
exponential period in a larger irregular/exponential category.

**TRANSFERABLE TARGET.**  The useful lesson is categorical rather than
numerical.  A Schanuel proof along this model would require all three of:

1. a rational Tannakian object encoding the selected exponential relation;
2. automatic propagation of that relation through a complete rational
   Galois orbit;
3. a multiplicity-free weight module in which every nonzero simple
   constituent meets a degree-one Kummer Hom difference.

The paper supplies none of these for the rank-three exponential cylinder.
It shows, however, why orbit propagation would be decisive if it could be
constructed: it converts a high tensor relation into a degree-one relation
where existing logarithmic full faithfulness could act.

## Bottom line

The proof is structurally credible after the present local audit and the
new result is genuinely interesting, but its public status is still a
non-refereed, AI-derived claim.  For our programme it reinforces rather
than removes the main obstruction: the missing theorem is arithmetic
propagation of one selected algebraic-coefficient exponential relation to
all inequivalent conjugate places.
