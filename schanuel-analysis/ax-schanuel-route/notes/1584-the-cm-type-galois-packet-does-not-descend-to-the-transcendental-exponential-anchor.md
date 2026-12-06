# Note 1584. The CM-type Galois packet does not descend to the transcendental exponential anchor

## 1. Scope and reliability status

This note audits Shawn Krisman's Hexagon preprint
*De Rham--Betti groups of abelian varieties with abelian complex
multiplication*, hexagon:2611.01273v1 (29 November 2026), and asks whether
its proof engine can be transferred to the translate jet of Notes
1580--1583.

The manuscript labels itself as substantially AI-assisted, and Hexagon labels
it as having no human-understood part.  It is not peer reviewed.  Accordingly,
the statements below distinguish:

1. arguments checked directly from the source;
2. external theorems on which the argument is conditional;
3. conclusions that the manuscript states but that have not been independently
   verified here from all original proofs.

The exact TeX source is important.  PDF text extraction drops bars over
\(\overline{\mathbf Q}\).  In particular, Corollary B says
**\(\mathbf Q\)-de Rham--Betti**, not
\(\overline{\mathbf Q}\)-de Rham--Betti.  Thus Corollary B, Remark 4.2,
the introduction, and Remark 6.2 are consistent: the rational-coefficient
claim is asserted, while the algebraic-coefficient claim remains open.

Sources audited:

- <https://hexagonmath.org/2611.01273v1>;
- the exact `main.tex` exposed by the Hexagon source viewer;
- Kreutz--Shen--Vial, arXiv:2206.08618v3, especially Theorems 5.10 and
  5.12 and Remark 5.15.

## 2. The proof engine, separated into five inputs

Let \(E/\mathbf Q\) be an abelian CM field,
\(G=\operatorname {Gal}(E/\mathbf Q)\), and let \(c\in G\) be complex
conjugation.  Write \({\cal T}\) for the set of all CM types
\(S\subset G\), so \(G=S\sqcup cS\).  If \(|G|=2d\), then
\(|{\cal T}|=2^d\).

### 2.1 The all-CM-types packet

For every \(S\in{\cal T}\), CM theory supplies an abelian variety \(A_S\)
of type \((E,S)\).  The proof replaces the original variety by

\[
                         A_E=\prod_{S\in{\cal T}}A_S.          \tag{2.1}
\]

This enlargement is not cosmetic.  It ensures that every indicator
\(\mathbf 1_S\) occurs as an actual weight.  The original variety is later
recovered as a Hodge direct summand of a power of \(A_E\).  Full faithfulness
on \(H^1\) promotes the Hodge splitting to a de Rham--Betti splitting.

### 2.2 The finite Galois-stable character lattice

The centralizer of the \(E\)-action is a split torus after base change, with

\[
 X^*(T^*)=\bigoplus_{S\in{\cal T}}\mathbf Z[G].                \tag{2.2}
\]

The weight map

\[
 w:X^*(\operatorname {MT}(A_E))\longrightarrow
       \operatorname {Fun}(G,\mathbf Z),
 \qquad w(\chi)(s)=\langle\chi,s\mu\rangle                  \tag{2.3}
\]

is injective, and the elementary computation

\[
                     w([\tau]_S)=\mathbf 1_{\tau S^{-1}}      \tag{2.4}
\]

shows that all CM-type indicators occur.

Let \(H=G_{\rm dRB}(A_E)\subset\operatorname {MT}(A_E)\).  The hidden
relations form

\[
 \Lambda=\{\chi\in X^*(\operatorname {MT}(A_E)):
                         \chi|_H=1\}.                         \tag{2.5}
\]

Because \(H\) is a connected \(\mathbf Q\)-subtorus, \(\Lambda\) is a
saturated **Galois-stable integral lattice**.  These three adjectives are
all used: saturation returns a rationally detected weight to \(\Lambda\),
and Galois stability makes \(\Lambda_{\mathbf Q}\) a
\(\mathbf Q[G]\)-submodule.

### 2.3 Multiplicity-free odd group algebra

The manuscript computes

\[
 X^*(\operatorname {MT}(A_E))_{\mathbf Q}
 \simeq \mathbf Q\mathbf 1_G\oplus\mathbf Q[G]^-,
 \qquad
 \mathbf Q[G]^-:=\{x:cx=-x\}.                                \tag{2.6}
\]

Since \(G\) is finite abelian, \(\mathbf Q[G]\) is a product of number
fields.  Its simple rational modules occur once, so (2.6) is
multiplicity-free.  Surjectivity of the determinant on \(H\), ultimately
using the transcendence of \(\pi\), excludes the constant summand.  Hence
\(\Lambda\ne0\) would contain a complete odd simple summand \(C_O\).

### 2.4 Lemma C: every simple block meets an actual weight difference

For a character \(\chi\) in the orbit \(O\), put \(K=\ker\chi\).  The
quotient \(G/K\) is cyclic of even order \(n\).  If \(\bar c\) is its
element of order two and \(h_q\) has order \(q\) for every odd prime
\(q\mid n\), then

\[
 y=(1-\bar c)\prod_{q\mid n,\ q\text{ odd}}(1-h_q)          \tag{2.7}
\]

has coefficients in \(\{0,\pm1\}\), and its Fourier support consists
exactly of the faithful characters of \(G/K\).  Pulling it back to \(G\)
gives a nonzero element of \(C_O\).  Every odd vector with coefficients in
\(\{0,\pm1\}\) is

\[
                         \mathbf 1_S-\mathbf 1_{S'}            \tag{2.8}
\]

for two CM types.  The construction and its Fourier-support assertion are
elementary and check out directly.

### 2.5 Weight difference plus full faithfulness

If (2.8) lies in \(\Lambda\), choose the two corresponding eigenlines
\(\ell_1,\ell_2\) in different factors of \(H^1(A_E)\).  The line

\[
                  t=\operatorname {Hom}(\ell_2,\ell_1)         \tag{2.9}
\]

has character \(\mathbf 1_S-\mathbf 1_{S'}\), so it is fixed by \(H\).
Kreutz--Shen--Vial full faithfulness gives

\[
 \operatorname {End}_{H}(H^1_B(A_E))
                  =\operatorname {End}^0(A_E).                \tag{2.10}
\]

The right side consists of Hodge endomorphisms and is fixed by the
Mumford--Tate group.  Thus (2.9) would also have trivial Mumford--Tate
character, contradicting \(S\ne S'\).  Therefore \(\Lambda=0\).

The logical compression is

\[
 \begin{split}
 &\text{finite complete packet}+\text{rational descent}
   +\text{multiplicity one}\\
 &\qquad\Longrightarrow
   \text{hidden relation contains an actual two-weight difference}\\
 &\qquad\Longrightarrow
   \text{forbidden new }H^1\text{ morphism}.
 \end{split}                                                   \tag{2.11}
\]

## 3. Dependency audit and limits of the claimed theorem

The internal representation-theoretic chain in Sections 3--4 is coherent.
In particular:

1. Lemma C is valid; the distinct-support and Fourier-support steps in
   (2.7) use only the primary decomposition of a finite cyclic group.
2. The multiplicity-free assertion is valid specifically because \(G\) is
   abelian.  The manuscript correctly notes that repeated simple factors in
   the nonabelian case destroy the finite weight-difference trap.
3. The passage from \(\Lambda_{\mathbf Q}\) back to \(\Lambda\) uses the
   stated saturation and is legitimate.
4. Invariants commute with the scalar extension used in (2.9), and (2.10)
   does give the final contradiction.

The proof nevertheless depends essentially on external results:

- existence and algebraicity over \(\overline{\mathbf Q}\) of CM abelian
  varieties of every CM type;
- Andre's equality of the motivated and Mumford--Tate groups for abelian
  varieties;
- connectedness and reductivity of the de Rham--Betti group;
- full faithfulness on \(H^1\), quoted as Kreutz--Shen--Vial Theorems 5.10
  and 5.12;
- determinant surjectivity, whose final transcendence input is
  \(\pi\notin\overline{\mathbf Q}\).

Kreutz--Shen--Vial v3 does state precisely the three properties used as
(I1)--(I3), and its Remark 5.15 confirms that the
\(\overline{\mathbf Q}\)-coefficient problem is open when two
non-isogenous CM elliptic factors occur.  This audit checks compatibility
of the citations and the new finite-group argument; it is not an independent
reproof of Andre, Wustholz, or the full KSV paper.  The Hexagon theorem must
therefore still be treated as an unreviewed claimed result.

## 4. Why Remark 6.2 is a structural failure

For rational Betti coefficients, \(H\) is defined over \(\mathbf Q\), so
the kernel lattice (2.5) is stable under
\(\operatorname {Gal}(\overline{\mathbf Q}/\mathbf Q)\).  With
\(\overline{\mathbf Q}\)-coefficients, the corresponding group is only
defined over \(\overline{\mathbf Q}\); there is no reason for its kernel
lattice to be stable under the rational Galois action.

This is not repaired by multiplicity-freeness alone.  If \(E\) is the
compositum of two imaginary quadratic fields, then \(G\simeq C_2^2\) and
\(\mathbf Q[G]^-\) has dimension two.  The differences of CM-type
indicators determine only finitely many rational directions, whereas there
are infinitely many rational lines in this plane.  For example, after using
the two conjugate pairs as coordinates, the difference directions are

\[
              (1,0),\ (0,1),\ (1,1),\ (1,-1),                 \tag{4.1}
\]

while the rational line \(\mathbf Q(1,2)\) avoids all of them.  A hidden
kernel may therefore be nonzero without containing a two-weight difference.
Remark 6.2 says that the available inputs do not exclude such a line; it
does not claim to construct an actual counterexample.

Thus the decisive resource is not merely a finite group action.  It is a
**descent field smaller than the coefficient field of the relations**.
That descent forces a whole orbit of a relation to occur at once.

## 5. Comparison with the anchored translate jet

Let \(V/\overline{\mathbf Q}\) be the minimal locus and let

\[
                           p=(z,e^z)\in V(\mathbf C)\cap\Gamma \tag{5.1}
\]

be its \(\overline{\mathbf Q}\)-generic anchored point.  Notes 1581 and
1583 show that every graph-normalized finite jet lies in a localization of
\(\overline{\mathbf Q}(V)\), but its value at \(p\) is generally
transcendental.

There are four precise mismatches with (2.11).

### 5.1 No finite Galois-stable packet of generic anchors

If a finite subset of \(V(\mathbf C)\) is stable under
\(\operatorname {Aut}(\mathbf C/\overline{\mathbf Q})\), every coordinate
of each of its points has finite orbit and is therefore algebraic over
\(\overline{\mathbf Q}\); since \(\overline{\mathbf Q}\) is algebraically
closed, all those points are algebraic.  Consequently a positive-dimensional
\(\overline{\mathbf Q}\)-generic point such as \(p\) cannot belong to a
finite Galois-stable packet.

Worse, an arbitrary field automorphism \(\sigma\) does not commute with the
standard analytic exponential:

\[
               \sigma(e^z)\quad\hbox{need not equal}\quad e^{\sigma(z)}.
                                                                    \tag{5.2}
\]

Thus even the infinite field-theoretic orbit of \(p\) is not canonically an
orbit inside the standard exponential graph.  Taking finitely many Galois
conjugates of the algebraic equations of \(V\) moves the equations but does
not produce conjugate exponential anchors.

This failure is unconditional already at \(z=1\): an automorphism fixing
\(\overline{\mathbf Q}\) fixes \(1\), while, since \(e\) is transcendental,
some such automorphism moves \(e\).  Hence it cannot preserve
\(e^1=e\).

Complex conjugation does preserve (5.1), but its packet of at most two
anchors is not an all-types packet and supplies no analogue of the full
rational Galois descent used in (2.5).

### 5.2 Jet kernels are not character lattices

An interpolation kernel is ordinarily a complex linear subspace of a finite
jet matrix.  It is not a saturated subgroup of the character lattice of a
torus.  Passing to Laurent monomials along one fixed leaf supplies integral
weights, as in Note 1582, but transverse coefficients again lie in
\(\overline{\mathbf Q}(V)\) and their evaluated relations are complex, not
Galois-stable integral characters.

### 5.3 Function-field descent does not stabilize the anchored value

A relation among symbolic jets over \(\overline{\mathbf Q}(V)\) is stable
under operations on the generic family.  After evaluation at \(p\), applying
a field automorphism moves both the values and the point.  It gives a
relation at \(\sigma p\), not another relation in a finite packet at the
same standard exponential anchor.  This is the exact analogue of the loss
of Galois stability in Remark 6.2, strengthened by the infinite orbit and
the failure (5.2).

### 5.4 No full-faithfulness theorem for anchored jets

Even if a two-weight difference were found, there is currently no theorem
saying that a rank-one map fixed by the stabilizer of the anchored jet must
come from an algebraic endomorphism and hence be fixed by a larger geometric
torus.  Ax--Schanuel gives dimension inequalities; it is not the
endomorphism identity (2.10).

These failures give a no-go for a **direct** transplantation of the CM proof.
They do not prove that every possible finite packet strategy must fail.

## 6. A conditional packet theorem for a future anchored category

The reusable part of the preprint can be isolated abstractly.

**Conditional anchored-packet theorem.**  Suppose one constructs a finite
packet \(W=\bigoplus_{S\in{\cal T}}W_S\) from anchored exponential jets,
indexed by all CM types of a finite abelian group \((G,c)\), together with
connected subtori \(H\subset M\subset\operatorname {GL}(W)\), such that:

1. \(H\) and \(M\) descend to \(\mathbf Q\), and the kernel
   \(\Lambda=\ker(X^*(M)\to X^*(H))\) is saturated and Galois-stable;
2. the weight map identifies
   \(X^*(M)_{\mathbf Q}\) with
   \(\mathbf Q\mathbf1_G\oplus\mathbf Q[G]^-\), and every
   \(\mathbf1_S\) is realized by some \(W_S\);
3. a distinguished determinant character is nontrivial on \(H\), excluding
   the constant summand;
4. for every pair \(S,S'\), any line
   \(\operatorname {Hom}(\ell_{S'},\ell_S)\) fixed by \(H\) is fixed by
   \(M\).

Then \(H=M\), so there is no hidden character relation in the anchored
packet.

The proof is exactly Lemma C followed by the argument (2.6)--(2.10).  This
is a genuine conditional theorem, but conditions 1 and 4 are the missing
arithmetic and rigidity bridges, not consequences of the existing jet
construction.  At the actual generic point, Section 5 proves that condition
1 cannot be obtained by simply taking finitely many field conjugates of the
anchor.

## 7. Verdict for the Schanuel route

The useful lesson is an architecture, not a new transcendence estimate:

\[
 \boxed{\text{descent-stable complete packet}
 \;\longrightarrow\;\text{multiplicity-one relation trap}
 \;\longrightarrow\;\text{low-degree rigidity}.}             \tag{7.1}
\]

For the anchored jet, the middle combinatorics can be copied, but the two
outer arrows are absent.  A viable adaptation would first need either

1. a finite arithmetic category of exponential anchors whose comparison
   group is genuinely defined over \(\mathbf Q\); or
2. a trace/norm construction that turns the infinite function-field orbit
   into a finite rational object while preserving the equation \(b=e^a\);

and then a full-faithfulness analogue reducing a two-weight jet relation to
an algebraic symmetry.  Without both inputs, the CM-type mechanism does not
close the gap identified in Notes 1581--1583.

The checker `tools/check-cm-packet-and-anchor-no-go.py` verifies the cyclic
quotient construction to which Lemma C reduces through order 80, the four
exceptional weight-difference directions in the \(C_2^2\) model, and the
generic-line escape used in Remark 6.2.
