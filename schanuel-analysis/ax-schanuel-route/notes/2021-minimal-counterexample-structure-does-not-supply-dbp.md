# Note 2021. Minimal-counterexample structure does not supply DBP

## 1. Question and exact verdict

Let

\[
 a=(a_1,\ldots,a_n),\qquad e^{a_i}=\beta_i\in\overline{\mathbf Q}^{*}
                                                               \tag{1.1}
\]

be a counterexample of smallest arity to Schanuel restricted to logarithms
of algebraic numbers, with the \(a_i\) linearly independent over
\(\mathbf Q\).  Notes 2008--2020 reduce it to defect one:

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(a)=n-1.                              \tag{1.2}
\]

Let \(B=Z(F)\subset\mathbf A^n\) be its irreducible
\(\overline{\mathbf Q}\)-locus.  This note asks whether minimality,
irreducibility, the Gauss map, ordinary logarithm branches, or the equality
case of Ax--Schanuel supplies DBP\(_{n-1}\).

The answer is:

1. minimality gives a strong **projection circuit**, described in Section 2;
2. that circuit actually excludes fixed rational cylinder directions, rather
   than producing period directions;
3. all of its algebraic-geometric consequences coexist with a maximal Gauss
   map and with no nonzero translation preserving \(B\);
4. deck transformations move logarithm branches but do not preserve the
   selected equation \(F\);
5. radial Ax--Schanuel equality is the full torus cylinder and has deck rank
   zero;
6. a universal theorem saying that every minimal counterexample has
   DBP\(_{n-1}\) is, using the already proved terminal chain, logically
   equivalent to the algebraic-logarithm Schanuel statement itself.

Thus no strictly weaker rank-\((n-1)\) propagation theorem follows from the
listed structural inputs.  Any successful theorem must use new arithmetic
information specific to the normalized classical exponential value in
(1.1).

## 2. Everything that minimal arity really proves

### Proposition 2.1 -- defect-one rational projection circuit

For every rational matrix \(M\in\operatorname {Mat}_{r\times n}(\mathbf Q)\)
of rank \(r<n\),

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(Ma)=r.                              \tag{2.1}
\]

In particular:

- every proper coordinate subtuple is algebraically independent;
- \(B\) is an irreducible hypersurface and every coordinate occurs in \(F\);
- every proper rational linear projection \(B\to\mathbf A^r\) is dominant;
- the generic point \(a\) is smooth on \(B\).

**Proof.**  The rows of \(M\) are rationally independent, so the coordinates
of \(Ma\) are \(\mathbf Q\)-linearly independent.  Moreover
\(e^{Ma}=\beta^M\) is algebraic.  Since \(r<n\), minimality of the arity
applies and gives (2.1).  Taking coordinate matrices gives the first two
claims.  Equation (2.1) is exactly dominance of every proper rational
projection.  Finally the generic point of an integral characteristic-zero
variety lies in its smooth locus. \(\square\)

The same argument first proves (1.2): if the full tuple had transcendence
degree \(r<n-1\), choose \(r\) coordinate generators forming a
transcendence basis and add one coordinate.  This would give a smaller
counterexample.

### Corollary 2.2 -- no rational additive cylinder

The additive translation stabilizer

\[
 \operatorname {Stab}_{+}(B)=\{v\in\mathbf A^n:B+v=B\}    \tag{2.2}
\]

contains no nonzero \(\mathbf Q\)-rational direction.

Indeed, if \(0\ne v\in\mathbf Q^n\) stabilized \(B\), primality gives
\(F(X+v)=cF(X)\).  Comparing the top homogeneous part gives \(c=1\), and
the polynomial \(F(X+tv)\) is periodic under \(t\mapsto t+1\), hence is
constant in \(t\).  Extend \(v\) to a rational coordinate frame.  In that
frame \(F\) is independent of the coordinate in direction \(v\), so the
complementary rank-\((n-1)\) projection of \(B\) is a proper hypersurface.
This contradicts (2.1).

This conclusion points in the opposite direction from DBP: minimality rules
out a fixed rational translation stabilizer.  It does not manufacture a
rank-\((n-1)\) lattice of selected returns.

### Proposition 2.3 -- the Gauss map cannot be constant

At the generic point, the conormal is

\[
 \gamma_B(a)=[F_1(a):\cdots:F_n(a)]\in\mathbf P^{n-1}.     \tag{2.3}
\]

If \(\gamma_B\) were constant, the irreducible hypersurface \(B\) would be
an affine hyperplane.  Its generic point would satisfy a nonzero algebraic
affine-linear relation.  Inhomogeneous Baker excludes this for the tuple
(1.1).  Hence the Gauss map is nonconstant.

Likewise, if its generic value were a
\(\overline{\mathbf Q}\)-point, then a morphism defined over
\(\overline{\mathbf Q}\) would send the generic point to a closed point, so
its image closure would be that point and the map would be constant.  Thus
minimality does not produce a rational normal; it leaves a genuinely moving
conormal.

No lower bound such as \(\operatorname {rank}\gamma_B=n-1\) follows.  Even if
it did, a maximal moving Gauss map would still supply no integral deck
lattice.

## 3. A sharp geometric countermodel to the desired inference

For every \(n\ge2\), put

\[
 F(X)=X_n-\sum_{j=1}^{n-1}X_j^2,qquad B=Z(F).             \tag{3.1}
\]

Choose \(t_1,\ldots,t_{n-1}\) algebraically independent over
\(\overline{\mathbf Q}(\pi)\) (hence also over
\(\overline{\mathbf Q}\)) and set

\[
 a=(t_1,\ldots,t_{n-1},\sum_{j<n}t_j^2).                  \tag{3.2}
\]

Then:

1. \(B\) is irreducible and smooth, and \(a\) is its generic point;
2. the coordinates of \(a\) are \(\mathbf Q\)-linearly independent;
3. every proper linear projection of \(B\), even one defined over
   \(\mathbf C\), is dominant;
4. the Gauss map

   \[
    (x_1,\ldots,x_{n-1})\longmapsto
    [-2x_1:\cdots:-2x_{n-1}:1]                            \tag{3.3}
   \]

   has maximal rank \(n-1\);
5. \(B\) has no nonzero additive translation stabilizer;
6. for every \(0\ne c\in\mathbf C^n\), \(B+c\ne B\).

For (2), a rational affine-linear identity in the variables \(t_j\) and
\(\sum t_j^2\) has all coefficients zero.  For (5), compare

\[
 F(X+c)-F(X)=c_n-2\sum_{j<n}c_jX_j-\sum_{j<n}c_j^2.       \tag{3.4}
\]

It vanishes identically only when \(c=0\).

For (3), use the following general lemma.  If an irreducible hypersurface
\(H\subset\mathbf A^n\) has trivial additive stabilizer, every linear map
\(L:\mathbf A^n\to\mathbf A^r\), \(0<r<n\), restricts dominantly to
\(H\).  Otherwise the inverse image of the proper closure of \(L(H)\) has
dimension at most \(n-1\) and contains \(H\) as an irreducible component.
The connected group \(\ker L\) permutes the finitely many components and
therefore fixes \(H\), contradicting trivial stabilizer.

Consequently (3.1) realizes the entire projection-circuit, irreducibility,
smoothness, genericity, and Gauss-map ledger forced in Section 2, but has not
even one nonzero same-locus translation.  In particular,

\[
 F(a+2\pi i k)\ne0\quad\text{for generic }a
 \quad(0\ne k\in\mathbf Z^n),                             \tag{3.5}
\]

because \(a\) is generic on the base change of \(B\) to
\(\overline{\mathbf Q}(\pi)\), equality there would imply that
\(F(X+2\pi i k)\) vanishes identically on \(B\), hence \(B+2\pi i k=B\),
contrary to (3.4).

This is not an ALS counterexample: it does not assert that the numbers
\(e^{a_i}\) are algebraic.  Its exact force is that every proposed deduction
using only the automatic algebraic-geometric ledger of Section 2 is invalid.
The missing input must genuinely use algebraicity of the normalized
classical exponential values.

## 4. Why ordinary logarithm branches do not help

Algebraicity of \(\beta\) gives all logarithm branches

\[
 a+2\pi i k,qquad k\in\mathbf Z^n.                       \tag{4.1}
\]

It gives no identity

\[
 F(a+2\pi i k)=0.                                        \tag{4.2}
\]

There are three separate obstructions:

1. the deck group preserves the fibre of \(\exp\), not the
   \(\overline{\mathbf Q}\)-hypersurface \(B\);
2. translating \(B\) by \(2\pi i k\) normally produces a variety whose
   defining coefficients are not algebraic;
3. a new branch may become \(\mathbf Q\)-linearly dependent, or may have
   full transcendence degree \(n\); minimality does not say it remains on the
   original defect-one locus.

The selected smooth germ of \(B\) is simply connected after shrinking, so
it has no local deck monodromy.  To obtain nonzero monodromy one must first
construct a positive-dimensional family downstairs in \((\mathbf C^*)^n\)
whose lifted zero identity is globally continued.  That construction is
DBP, not a consequence of the existence of the discrete set (4.1).

There is a sharp algebraic threshold.  If a rank-\(r\) lattice
\(L\subset\mathbf Z^n\) does satisfy (4.2) for every \(k\in L\), polynomial
grid density gives

\[
 a+2\pi i\operatorname {Span}_{\mathbf C}L\subset B.      \tag{4.3}
\]

For \(r=n-1\), this is already RBP and forces the affine-linear DLL
relation.  Thus (4.2) at the required rank is the missing theorem itself;
it cannot be inserted as a consequence of ordinary branch existence.

## 5. Ax--Schanuel equality gives a cylinder, not DBP

Consider the radial differential family

\[
 x_i(t)=a_it,qquad y_i(t)=e^{a_it}.                       \tag{5.1}
\]

Over the differential constant field \(C\), which contains all \(a_i\),
Ax's bound is

\[
 \operatorname {trdeg}_C C(x,y)\ge n+1.                  \tag{5.2}
\]

The bound is sharp, and the closure is

\[
 L_a\times\mathbf G_m^n,                                 \tag{5.3}
\]

with full torus fibre.  Equality supplies no proper character and no
rank-\((n-1)\) period group.  On the simply connected \(t\)-line, the lift
\(t\mapsto ta\) has deck-monodromy rank zero.

The specialization issue can be seen even while prescribing algebraic
values at \(t=1\).  For arbitrary
\(\beta_i\in\overline{\mathbf Q}^{*}\), set

\[
 \widetilde y_i(t)=\beta_i e^{a_i(t-1)}.                  \tag{5.4}
\]

Then \(D\widetilde y_i=\widetilde y_iDx_i\), the same equality ledger and
full cylinder hold, and \(\widetilde y_i(1)=\beta_i\).  But
\(\widetilde y_i(t)=e^{x_i(t)}\) with the normalized classical exponential
holds exactly when \(\beta_i=e^{a_i}\).  Differential Ax--Schanuel absorbs
the discrepancy \(\beta_i/e^{a_i}\) into its constant field.  It therefore
cannot prove the arithmetic normalization required by (1.1).

Homogenizing \(F(a)=0\) does not alter this conclusion: Note 2019 computes
the resulting dimension as exact Ax--Schanuel equality, not a deficit.

## 6. There is no strictly weaker universal minimal-DBP statement

Let **MDBP** be the assertion:

> every smallest-arity defect-one ALS counterexample satisfies
> DBP\(_{n-1}\).

Then, using only already proved implications,

\[
 \mathrm {MDBP}
 \Longrightarrow\mathrm {DBP}_{n-1}
 \Longrightarrow\mathrm {RBP}_{n-1}
 \Longrightarrow\mathrm {DLL}
 \Longrightarrow\text{Baker contradiction}.             \tag{6.1}
\]

If any ALS counterexample existed, defect-one subset reduction would give a
smallest-arity one, contradicting (6.1).  Hence MDBP implies ALS.  Conversely
ALS makes the class of minimal counterexamples empty, so MDBP is vacuously
true.  Therefore

\[
                         \mathrm {MDBP}\iff\mathrm {ALS}.  \tag{6.2}
\]

This does not say that DBP is a bad target.  It says that calling a universal
minimal-counterexample DBP theorem ``strictly weaker than ALS'' is logically
incorrect.

The genuinely weaker unconditional conclusions are only the projection
circuit (2.1), absence of rational additive stabilizers, smooth genericity,
and nonconstancy of the Gauss map.  The countermodel (3.1) shows that none
contains even rank-one branch propagation.

## 7. Remaining honest entry points

A proof must add an input not present in the minimality ledger.  Examples of
correctly stated entry points are:

1. a classical-exponential specialization theorem identifying the same
   \(\overline{\mathbf Q}\)-locus for enough branches;
2. a global algebraic/admissible horizontal family whose zero component has
   rank-\((n-1)\) deck monodromy;
3. CRDS, bypassing branch propagation through an unexpected \(p\)-adic
   linear relation;
4. an arithmetic auxiliary-family contradiction that bypasses DBP entirely.

None is supplied by minimal arity, irreducibility, a Gauss map, the discrete
deck orbit, or Ax equality.  The present result is therefore a precise no-go,
not a conditional completion claim.

Run

    python tools/check-note2021-minimal-dbp.py

to verify the defect dimensions, the paraboloid circuit model, maximal Gauss
rank, absence of translations, sampled proper-frame dominance, and the
acyclic implication ledger behind (6.1).
