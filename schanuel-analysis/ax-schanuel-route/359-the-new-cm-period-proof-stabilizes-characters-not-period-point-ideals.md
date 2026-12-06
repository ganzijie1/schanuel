# The new CM-period proof stabilizes characters, not period-point ideals

## Identifier and status

The relevant manuscript is Shawn Krisman, *De Rham--Betti groups of
abelian varieties with abelian complex multiplication*,
`hexagon:2611.01273v1` (28 November 2026).  The same string on arXiv is
Yuxin Lin's unrelated paper on the Largest Intersection Problem.  aiXiv
indexes Krisman's manuscript separately as `2611.03309`.

The manuscript is a twelve-page first preprint and declares substantial
use of Claude.  No referee report, reproduction, or formal verification is
currently attached.  The proof below is locally coherent, but its status is
therefore **CLAIMED THEOREM**, not established literature.

Primary records:

- <https://hexagonmath.org/2611.01273v1>
- <https://hexagonmath.org/pdf/2611.01273v1>
- <https://arxiv.org/abs/2611.01273> (the unrelated arXiv paper)

## Claimed new theorem

Let (B/\overline{\mathbb Q}) be an abelian variety such that
(\operatorname{End}^0(B)) contains a commutative algebra of dimension
(2\dim B), all of whose field factors are abelian over (\mathbb Q).
Then, with rational Betti coefficients,

\[
G_{\mathrm{dRB}}(B)=\operatorname{MT}(B).
\]

Consequently every rational de Rham--Betti class on every power of (B)
is a Hodge class and hence an Andre motivated class.  This includes all
products of CM abelian varieties whose CM fields are abelian over
(\mathbb Q), and all Jacobians of Fermat curves.

This does **not** prove the unrestricted Grothendieck period conjecture.
It does not cover nonabelian CM fields, the stronger
(\overline{\mathbb Q})-coefficient statement, or algebraicity of all the
resulting Hodge classes.  The last step would require the relevant Hodge
conjecture.

## Proof mechanism

Choose one abelian CM field (E/\mathbb Q) containing the fields involved,
write (G=\operatorname{Gal}(E/\mathbb Q)), and let (c\in G) be complex
conjugation.

1. Form (A_E), the product of abelian varieties belonging to all CM types
   of (E).  The original (H^1(B)) is a direct summand of copies of
   (H^1(A_E)), so equality for (A_E) descends to (B).

2. The rational character module of the Mumford--Tate torus is

   \[
   X^*(\operatorname{MT}(A_E))_{\mathbb Q}
   \simeq \mathbb Q1_G\oplus\mathbb Q[G]^-.
   \]

   Since (G) is abelian, the odd part is semisimple and
   multiplicity-free.

3. Let (\Lambda) be the characters trivial on
   (G_{\mathrm{dRB}}(A_E)).  Connectedness makes (\Lambda) saturated;
   definition over (\mathbb Q) makes it Galois-stable.  Determinant
   surjectivity excludes the scalar constituent.  Thus a nonzero
   (\Lambda) contains a complete odd simple constituent.

4. In every odd simple constituent, the paper constructs a nonzero
   ({0,\mathord\pm1})-coefficient vector.  On the cyclic quotient
   (G/\ker\chi), it is

   \[
   (1-c)\prod_{q\mid |G/\ker\chi|,\ q\text{ odd}}(1-h_q).
   \]

   Its Fourier support is exactly the faithful-character orbit.  Oddness
   writes the resulting vector as (1_S-1_{S'}) for distinct CM types.

5. This difference is the character of a line
   (\operatorname{Hom}(\ell_{S'},\ell_S)).  If it is trivial on
   (G_{\mathrm{dRB}}), full faithfulness on (H^1) makes the line an
   algebraic endomorphism.  It must then also be fixed by the
   Mumford--Tate group, contradicting (S\ne S').  Hence
   (\Lambda=0).

The only transcendence inputs are existing full faithfulness, ultimately
from Wustholz's analytic subgroup theorem or Schneider--Lang methods, and
the transcendence of (\pi) in the determinant step.  The novelty is an
orbit-descent and representation-theoretic compression argument, not a new
period estimate.

## Exact period consequence

For a Shimura-period monomial (P_n), the paper proves that

\[
P_{sn}\in\overline{\mathbb Q}^{\times}(2\pi i)^k
\quad\text{for every }s\in G
\]

with the same (k) forces a Hodge relation.  The full-orbit quantifier is
essential.  One isolated relation
(P_n\in\overline{\mathbb Q}^{\times}(2\pi i)^k) remains open, even in
basic products of non-isogenous CM elliptic curves.

## Why this does not prove the logarithm product

Krisman's (\Lambda) is a subgroup of the character lattice of a torus.
Its Galois stability is automatic because it is the annihilator of a
(\mathbb Q)-defined algebraic subgroup.  This is **not** stability of the
full polynomial ideal of one comparison point.

For the double Kummer period point, hypothetical

\[
X_1X_2-q=0,
\qquad X_1=\log2,\quad X_2=\log3,
\]

does not define a character vanishing on the de Rham--Betti group.  It is a
quadratic equation at one torsor point.  Under a Betti translation,

\[
X_1X_2-q\longmapsto
X_1X_2-q+sZX_2+tZX_1+stZ^2,
\qquad Z=2\pi i.
\]

Thus the first derivative (ZX_2) is not automatically another period
relation.  Krisman's proof begins only after the analogous orbit stability
has already been supplied by the rational Tannakian group.

**BARRIER.**  The paper stabilizes a lattice of torus characters.  Our
Notes 350 and 357 require finite translation stability, or first-order
coideal stability, of a period-point ideal.  The former does not imply the
latter.

**TRANSFERABLE TARGET.**  Construct a rational mixed-Tate or Kummer tensor
object for which (X_1X_2-q) becomes an invariant character-like tensor,
or prove directly that its period ideal is stable under one branch
derivation (Z\partial_{X_i}).  Either result would supply the orbit input
that the CM proof uses but does not create.

## Audit result

No local contradiction was found in the new finite-group argument.  The
two obvious fragilities are addressed: connectedness supplies saturation,
and the factor (1-c) handles the full 2-primary part.  Remark 6.3 appears
to contain a harmless repeated-symbol typo in one ratio.  Independent
expert verification of the imported full-faithfulness and CM-type
identifications is still required before treating the claimed theorem as
settled.
