# Abelian-CM period proof needs a full Galois orbit

## Source and identifier

The requested identifier is not an arXiv identifier.  `arXiv:2611.01273`
is Yuxin Lin's paper on the Largest Intersection Problem.  The period paper
is Shawn Krisman, *De Rham--Betti groups of abelian varieties with abelian
complex multiplication*, `hexagon:2611.01273v1` (29 November 2026).

The Hexagon record labels the text as primarily AI-generated and reports
substantial use of Anthropic Claude.  It is a first preprint, not a refereed
paper, so all imported claims below remain conditional on verification of
the cited inputs and of the new representation-theoretic argument.

## Exact new result

**THEOREM (Krisman, Theorem A / Theorem 4.1).**  Let \(B/\overline{\mathbb
Q}\) be an abelian variety.  Suppose that \(\operatorname{End}^0(B)\)
contains a commutative algebra \(R\) of dimension \(2\dim B\), and that
\(R\) is a product of number fields abelian over \(\mathbb Q\).  Then, for
the de Rham--Betti category with rational Betti coefficients,

\[
G_{\mathrm{dRB}}(B)=\operatorname{MT}(B).
\]

Consequently every rational de Rham--Betti class on powers of \(B\) is a
Hodge class and hence an Andre motivated class.  This includes products of
CM abelian varieties whose CM fields are abelian over \(\mathbb Q\), and the
Jacobians of all Fermat curves \(x^N+y^N=z^N\).

This is a substantial extension of previously known low-dimensional and
product-of-elliptic-curve cases.  It is not the full Grothendieck period
conjecture, not the full CM case, and not the coefficient version over
\(\overline{\mathbb Q}\).

## Proof ledger

Let \(E/\mathbb Q\) be one abelian CM field containing all fields involved,
\(G=\operatorname{Gal}(E/\mathbb Q)\), and \(c\in G\) complex conjugation.

1. **Universal CM-type enlargement.**  Replace \(B\) by
   \(A_E=\prod_\Psi A_\Psi\), the product over every CM type \(\Psi\) of
   \(E\).  The original \(H^1(B)\) is a direct summand of copies of
   \(H^1(A_E)\), so equality of the two groups descends to \(B\).

2. **Character calculation.**  The Mumford--Tate group is a torus and its
   rational character module is

   \[
   X^*(\operatorname{MT}(A_E))\otimes\mathbb Q
   \simeq \mathbb Q\,1_G\oplus\mathbb Q[G]^-,
   \]

   where \(cx=-x\) on the odd part.  Because \(G\) is abelian, this
   \(\mathbb Q[G]\)-module is semisimple and multiplicity-free.

3. **Relation lattice.**  Let \(\Lambda\) be the characters of
   \(\operatorname{MT}(A_E)\) that vanish on \(G_{\mathrm{dRB}}(A_E)\).
   It is saturated and Galois-stable.  Surjectivity of the determinant
   excludes the scalar summand \(\mathbb Q1_G\).  Thus, if
   \(\Lambda\ne0\), it contains a whole simple odd summand \(C_O\).

4. **New combinatorial lemma.**  Every simple odd summand \(C_O\) contains
   a nonzero vector with coefficients in \(\{0,\pm1\}\), necessarily
   \(1_S-1_{S'}\) for two distinct CM types.  The construction passes to
   the cyclic quotient \(G/\ker\chi\) and uses

   \[
   (1-c)\prod_{q\mid |G/\ker\chi|,\ q\text{ odd}}(1-h_q).
   \]

   Its Fourier transform is supported exactly on the faithful characters,
   which form one rational Galois orbit.

5. **Reduction to degree \((1,1)\).**  The weight difference
   \(1_S-1_{S'}\) gives a line
   \(\operatorname{Hom}(\ell_{S'},\ell_S)\) fixed by
   \(G_{\mathrm{dRB}}\).  Full faithfulness on \(H^1\), equivalently
   \(\operatorname{End}_{G_{\mathrm{dRB}}}H^1=\operatorname{End}^0(A_E)\),
   makes it an algebraic endomorphism.  Every such endomorphism is already
   fixed by the Mumford--Tate group, contradicting \(S\ne S'\).  Hence
   \(\Lambda=0\).

The only transcendence inputs are existing ones: full faithfulness from
Wustholz's analytic subgroup theorem (or Schneider--Lang-type results in
the rational-coefficient setting), plus transcendence of \(\pi\) for the
determinant.  The new content is the universal CM-type enlargement,
multiplicity-freeness, and the \(\{0,\pm1\}\) Fourier-support lemma.

## The numerical period statement and its boundary

For Shimura periods \(p(\Psi,\tau)\), write a monomial as \(P_n\).  The
paper proves:

**THEOREM (Proposition 5.2).**  If

\[
P_{sn}\in\overline{\mathbb Q}^{\times}(2\pi i)^k
\quad\text{for every }s\in G
\]

with the same \(k\), then the relation is a Hodge relation.

The quantifier "for every \(s\)" is essential.  A single relation
\(P_n\in\overline{\mathbb Q}^{\times}(2\pi i)^k\) is precisely the still-open
\(\overline{\mathbb Q}\)-coefficient problem.  It is open even for the
product of two non-isogenous CM elliptic curves.

## Relevance to the Schanuel route

**TRANSFERABLE PRINCIPLE.**  A relation that is difficult at one complex
embedding can become rigid after it is promoted to a complete rational
Galois orbit.  If the resulting relation module is multiplicity-free and
every simple summand meets a finite set of elementary weight differences,
a high tensor relation can be forced down to a degree-((1,1)) Hom line,
where an existing full-faithfulness theorem applies.

**BARRIER.**  Our rank-three Schanuel cylinder and the proposed statements
about \(\pi+e\) or \((\log 2)(\log 3)\) give one selected complex numerical
relation.  They do not supply the same relation on every coefficient
conjugate while keeping the chosen transcendental logarithmic branch.  This
is exactly the conjugate-matching loss isolated in notes 298 and 310.
Krisman's argument assumes the missing orbit rather than manufacturing it.

There is also a category mismatch.  CM abelian periods are pure motivic
periods controlled by a Mumford--Tate torus.  The number \(e\) is not a
Kontsevich--Zagier period, and logarithms live naturally in mixed
Tate/1-motive extensions.  Therefore the theorem does not directly contain
\(\pi+e\), nor does it settle a tensor product such as
\((\log 2)(\log 3)\).

## Concrete research target extracted from the proof

**TARGET (orbit-propagation lemma).**  Starting from one algebraic relation
on the selected Schanuel cylinder, construct a rational tensor object whose
weight support is the full Galois orbit and whose every orbit component
retains the same analytic smallness or vanishing.

If such a lemma existed, the CM proof suggests a second target: find a
multiplicity-free relation module in the mixed toric category and prove
that every nonzero simple summand meets a degree-one Kummer Hom difference.
Notes 298 and 305 show that neither property is currently available.

Thus this paper sharpens, but does not cross, our main boundary: the missing
input is not another functional Ax--Schanuel theorem; it is arithmetic
propagation of one numerical relation across its full rational orbit.

## Audit notes

- Remark 6.3 displays
  \(p(S^{-1},1)/p(S^{-1},1)\), which is identically one.  From Step 3 and
  the surrounding sentence, the intended denominator is almost certainly
  \(p(S'^{-1},1)\).  This is a typographical error, not a proof step.
- The paper itself explains that nonabelian CM fields can introduce
  multiplicities in the odd group-algebra module; a generic copy of a
  repeated simple module may avoid all elementary weight differences.
- The Hexagon metadata says "primarily AI-generated text" and "human
  understanding: no parts".  Until independent expert checking or
  refereeing, the result should be treated as a promising claimed theorem,
  not established literature.
