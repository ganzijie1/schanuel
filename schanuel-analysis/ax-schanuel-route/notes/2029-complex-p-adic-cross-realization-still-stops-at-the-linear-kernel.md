# Note 2029: complex--p-adic cross-realization still stops at the linear kernel

## 1. Target and verdict

Let

\[
e^{a_i}=\beta_i\in\overline{\mathbf Q}^{\times},\qquad
a_1,\ldots,a_n\text{ linearly independent over }\mathbf Q,       \tag{1.1}
\]

and suppose a least-arity counterexample to algebraic-logarithm Schanuel has defect one:

\[
\operatorname{trdeg}_{\overline{\mathbf Q}}
\overline{\mathbf Q}(a_1,\ldots,a_n)=n-1,
\qquad F(a_1,\ldots,a_n)=0.                                  \tag{1.2}
\]

For every suitable finite place \(v\mid p\), the same algebraic numbers have logarithms

\[
\ell_{v,i}=\log_v(\iota_v\beta_i)\in\mathbf C_p.              \tag{1.3}
\]

This note re-audits Note 2009 against the p-adic analytic subgroup theorem, recent p-adic 1-motive period results, p-adic Ax--Schanuel developments through 2026, and possible product-formula couplings.

The strongest unconditional conclusion is a **placewise linear synchronization theorem**: at every good finite place, the algebraic-coefficient linear kernel of \(\ell_v\) is exactly the scalar extension of the same torsion-character lattice of \(\beta\).  Varying \(v\) produces no extra kernel vector.  The product formula synchronizes valuations and real absolute-value logarithms, not analytic logarithms.  The analytic subgroup theorem consumes an algebraic linear subspace and therefore recovers this same kernel theorem; it cannot consume the nonlinear complex hypersurface \(F(a)=0\).

The new p-adic period and Ax--Schanuel literature strengthens the theory inside one p-adic realization or along a positive-dimensional p-adic family.  It still supplies no arrow transporting an accidental nonlinear relation between complex period values to any finite place.  Consequently this route does not evade the fixed-slice obstruction of Note 2026 or the constant-slope obstruction of Note 2027.  It reaches the older missing cross-realization specialization (CRDS) from a better local theorem, but does not prove CRDS.

## 2. The common algebraic datum and its local kernels

Define the torsion-character lattice

\[
\Lambda_\beta=
\{u\in\mathbf Q^n:\beta^{Nu}\text{ is a root of unity for some }N\ge1\}.
                                                                    \tag{2.1}
\]

For a good finite place \(v\), after replacing the \(\beta_i\) by a common positive power, they lie in the logarithm domain.  Since \(\log_v\) kills torsion,

\[
\overline{\mathbf Q}\Lambda_\beta
\subseteq
K_v:=\left\{c\in\overline{\mathbf Q}^{,n}:
\sum_i c_i\ell_{v,i}=0\right\}.                              \tag{2.2}
\]

Brumer's p-adic Baker theorem, equivalently the toric case of the p-adic analytic subgroup theorem, gives equality:

\[
\boxed{K_v=\overline{\mathbf Q}\Lambda_\beta
\quad\text{for every good }v.}                                \tag{2.3}
\]

Thus the linear kernels at all good finite places have the same rank.  Stacking more primes cannot shrink or enlarge the expected kernel: there is no meaningful cancellation between numbers lying in different \(\mathbf C_p\)'s, and the intersection of the separately identified coefficient kernels is again \(\overline{\mathbf Q}\Lambda_\beta\).

The complex logarithms behave differently along a character.  For integral \(u\) with \(\beta^u=1\),

\[
u\cdot a=2\pi i k_u\quad(k_u\in\mathbf Z),                    \tag{2.4}
\]

whereas \(u\cdot\ell_v=0\).  Hence the local logarithm has deliberately discarded the Tate/branch coordinate.  The assumed \(\mathbf Q\)-linear independence of the selected \(a_i\) only implies that \(\Lambda_\beta\) has rank at most one; it does not identify the complex kernel with (2.3).

For a minimal defect-one tuple, the unconditional finite-place ledger is therefore

\[
\dim_{\overline{\mathbf Q}}
\operatorname{span}_{\overline{\mathbf Q}}\{\ell_{v,1},\ldots,\ell_{v,n}\}
=n-\operatorname{rank}_{\mathbf Q}\Lambda_\beta\in\{n,n-1\}. \tag{2.5}
\]

It is a strong local theorem, but it is only degree one.

## 3. The product formula has the wrong target

For a number field \(K\) containing \(\beta_i\), the product formula says, coordinate by coordinate,

\[
\sum_{w\in M_K}n_w\log|\beta_i|_w=0.                          \tag{3.1}
\]

At a selected complex embedding, \(\log|\beta_i|=\operatorname{Re}(a_i)\).  At a finite place, however, \(\log|\beta_i|_v\) is a real multiple of the valuation \(v(\beta_i)\), not the p-adic analytic logarithm \(\ell_{v,i}\).  Formula (3.1) therefore gives a linear identity in a real valuation ledger for each \(i\); it supplies neither products \(a_i a_j\) nor a value of \(F(\ell_v)\).

The torsion test is decisive.  For \(\beta=-1\), all absolute-value terms and all finite-place analytic logarithms vanish, while a complex logarithm can be \(\pi i\).  The product formula forgets the exact direction that distinguishes complex branches.

One can form a restricted product of local period rings, but this changes no logic.  A polynomial equality in a product ring is componentwise.  Knowing

\[
F(a)=0\quad\text{in the archimedean component}                 \tag{3.2}
\]

does not make the adelic tuple zero and gives no equality in any finite component.  Product formula arguments apply to a nonzero **algebraic** global scalar whose local norms are being multiplied.  The transcendental number \(F(\ell_v)\), and the pair of numbers \(F(a),F(\ell_v)\), are not localizations of one known algebraic scalar.

Simultaneous lower bounds for complex and p-adic linear forms do not alter this boundary: their input is still a family of degree-one forms already known to be nonzero.  They do not turn the exact nonlinear zero (3.2) into a local linear form.

## 4. What the p-adic analytic subgroup theorem actually consumes

Let \(G\) be a commutative algebraic group over \(\overline{\mathbf Q}\), \(\gamma\in G(\overline{\mathbf Q})\), and let \(V\subsetneq\operatorname{Lie}G\) be an algebraic linear subspace.  The p-adic analytic subgroup theorem says, in the relevant form, that if a p-adic logarithm of \(\gamma\) lies in \(V_{\mathbf C_p}\), then an algebraic subgroup through \(\gamma\) has Lie algebra contained in \(V\).

For \(G=\mathbf G_m^n\), algebraic subgroups are cut out by characters, so the theorem gives precisely (2.3).  Its hypothesis is

\[
c_1\ell_{v,1}+\cdots+c_n\ell_{v,n}=0,
\qquad c_i\in\overline{\mathbf Q},                             \tag{4.1}
\]

not a nonlinear equation \(P(\ell_v)=0\).

There is no automatic linearization by taking a tangent hyperplane.  If \(P(\ell_v)=0\), the tangent coefficients \(\partial_iP(\ell_v)\) are generally p-adic transcendental, whereas the theorem requires an algebraic linear subspace.  Nor can products \(\ell_{v,i}\ell_{v,j}\) simply be promoted to logarithms of algebraic points: that would require the algebraicity of the corresponding p-adic exponentials, exactly a new transcendence assertion.

Taking tensor powers of a 1-motive does not repair this input mismatch.  Functorial morphisms of tori still differentiate to integer linear maps.  A nonlinear polynomial in numerical logarithms is not thereby converted into the Lie algebra of an algebraic subgroup.

Hence the analytic subgroup theorem is the optimal contradiction engine **after** an unexpected algebraic linear relation exists, but it does not create that relation from (1.2).

## 5. Recent p-adic 1-motive results remain linear

Mohajer--Sebbar construct p-adic integration pairings for 1-motives and prove their period conjectures at depths 1 and 2 relative to specified p-adic rational structures.  This is an important strengthening of the local theory, but “depth 2” is not “polynomial degree 2.”  Their formal period space is a vector space of scalar pairings; depth counts how many terms arising from short exact sequences are allowed in the generating linear relations.  Their theorem classifies **linear sums of period values** by bilinearity, functoriality, and exact-sequence relations.

In particular, it does not claim that every polynomial relation among p-adic logarithms is motivic, and still less that a complex polynomial relation occurs p-adically.  Their Kummer and torus examples remain in the local p-adic coefficient algebras.

Sefzig's 2025 construction of motivic p-adic periods gives a functorial de Rham comparison for 1-motives and explicit Kummer period matrices in \(B_{\mathrm{dR}}\).  It supplies a precise home for the p-adic periods, but no numerical homomorphism

\[
\mathbf C\longrightarrow B_{\mathrm{dR}}                     \tag{5.1}
\]

carrying chosen complex logarithms to the p-adic entries.  Sharing the algebraic de Rham realization synchronizes motivic tensors and functorial morphisms, not accidental numerical polynomial equations in one realization.

Thus the 2024--2026 1-motive advances strengthen the right-hand side of the missing comparison diagram; they do not construct its missing horizontal arrow.

## 6. P-adic Ax--Schanuel is functional, local, or conjectural here

Several distinct statements are called p-adic Ax--Schanuel, and none currently supplies the needed specialization.

1. Formal-map Ax--Schanuel theorems and the p-adic period-map arguments used in Chabauty settings concern a positive-dimensional formal or residue-disc family.  They turn an atypically large analytic intersection into a subgroup or special-subvariety conclusion.  The fixed Kummer point \(\beta\) has differential rank zero.
2. Lawrence--Venkatesh-type p-adic period-map arguments transport an algebraic Gauss--Manin variation on a common base and use a functional Ax--Schanuel dimension inequality.  They do not compare an isolated complex period value with a p-adic value of the same motive.
3. Eterović--Vermeulen (2026) prove functional/model-theoretic consequences for p-adic exponentiation, but explicitly retain the numerical p-adic Schanuel statement as a conjecture.  Even granting p-adic Schanuel would prove algebraic independence of suitable \(\ell_v\) inside \(\mathbf C_p\); without a transfer of (1.2), that is logically compatible with a complex relation among the \(a_i\).
4. Howe--Klevdal (2026) prove p-adic bi-analytic Ax--Lindemann results in their local-Shimura setting and formulate the stronger Ax--Schanuel assertion as a conjecture.  This is again a local geometric theorem/conjecture, not a complex-to-p-adic specialization principle.

Artificially introducing the p-adic family

\[
t\longmapsto
(t\ell_v,\exp_p(t\ell_v))                                    \tag{6.1}
\]

does not help.  Its slope \(\ell_v\) is a constant of the differential/shift structure, exactly as in Note 2027.  Moreover, the complex identity \(F(a)=0\) gives no p-adic identity \(F(\ell_v)=0\) to homogenize along (6.1).  If that p-adic identity were separately assumed, functional Ax--Schanuel would still measure the family relative to its constant field; the arithmetic nature of the selected constants would remain the issue.

## 7. The strongest unconditional proposition

Combining Brumer with the p-adic analytic subgroup theorem and the elementary product-formula audit gives the following.

> **Placewise linear synchronization.**  Let \(\beta\in(\overline{\mathbf Q}^{\times})^n\).  At every good finite place \(v\), the algebraic linear relations among the p-adic logarithms of \(\beta\) are exactly the scalar extensions of \(\Lambda_\beta\).  These kernels are independent of \(v\).  The adelic product formula adds only coordinatewise relations among real log absolute values.  Consequently no collection of known local linear theorems, at any number of places, produces an unexpected finite-place linear relation from a nonlinear relation among chosen complex logarithms.

For the least-arity counterexample, this proposition says more negatively that **every** good prime is already certified not to contain the hoped-for unexpected linear relation.  Any proof by contradiction must therefore show that the hypothetical complex defect forces behavior forbidden by this local theorem.  That forcing statement is precisely new input.

## 8. Exact missing arrows and their strength

There are three progressively stronger possible bridges.

### 8.1 Nonlinear cross-realization specialization

One could ask that (1.2) imply, for some good \(v\), a nonzero algebraic polynomial relation

\[
P_v(\ell_{v,1},\ldots,\ell_{v,n})=0.                          \tag{8.1}
\]

No such theorem is known.  Even (8.1) would not yet trigger the analytic subgroup theorem, because \(P_v\) may be nonlinear.  A p-adic Schanuel conjecture could contradict (8.1) when the local logarithms are rationally independent, but that would combine two conjectural/new arrows and would still require handling the rank-one character branch.

### 8.2 Cross-realization defect-one specialization (CRDS)

The shortest useful bridge remains:

\[
F(a)=0\quad\Longrightarrow\quad
K_v\supsetneq\overline{\mathbf Q}\Lambda_\beta
\quad\text{for some good }v.                                \tag{8.2}
\]

Then (2.3) gives an immediate contradiction.  CRDS is unknown.  Uniformly over all arities, CRDS plus the defect-one subset reduction proves algebraic-logarithm Schanuel, so it is not a presently established weaker theorem masquerading as a technical lemma.

### 8.3 Motivic algebraicity of the complex relation

A full period principle could say that every algebraic relation among the complex Kummer periods is generated by motivic tensors.  Functorial comparison would then transport the motivic relation to other realizations.  In the toric Kummer setting, however, this is the relevant Grothendieck period conjecture and already contains the desired algebraic-logarithm Schanuel statement.  The proved 1-motive theorem classifies linear period relations, not the whole polynomial ideal.

The implication ledger is therefore

\[
\begin{array}{rcl}
\text{known product formula}&\not\Rightarrow&F(\ell_v)=0,\\
\text{known comparison isomorphisms}&\not\Rightarrow&F(\ell_v)=0,\\
\text{p-adic analytic subgroup theorem}&+&\text{unexpected linear relation}
\Rightarrow\text{algebraic subgroup},\\
\mathrm{CRDS}&+&\text{Brumer}\Rightarrow\bot,\\
\text{full motivic period algebraicity}&\Rightarrow&\mathrm{ALS}
\quad\text{(conditional/conjectural).}
\end{array}                                                   \tag{8.3}
\]

## 9. Relation to the 2026 and 2027 no-go results

This route is not literally the same construction as the moving power-orbit carrier of Note 2026, but it does not evade its arithmetic specialization barrier.  The tuple of local realizations is a list indexed by places, not a finite-type algebraic family over \(\overline{\mathbf Q}\) on which the complex hypersurface specializes.  Treating the place as a variable does not produce a common coefficient field or a fixed algebraic slice.

When one tries to create a family using \(\beta^t\) or a shift equation, the route falls directly under Note 2027: \(\ell_v\) is the logarithmic slope and is absorbed into the local constant field.  Multiple primes give multiple unrelated constant fields, not extra differential rank.

Therefore the cross-realization idea is an independent conditional frontier, not a bypass:

\[
\boxed{
\text{local p-adic theory is strong enough after specialization;}
\quad\text{the specialization itself remains ALS-strength.}}       \tag{9.1}
\]

## 10. Primary references

1. A. Brumer, “On the units of algebraic number fields,” *Mathematika* **14** (1967), 121--124, [DOI](https://doi.org/10.1112/S0025579300003703).
2. T. Matev, “The p-adic analytic subgroup theorem and applications,” [arXiv:1010.3156](https://arxiv.org/abs/1010.3156).
3. C. Fuchs and D. H. Pham, “The p-adic analytic subgroup theorem revisited,” *p-Adic Numbers, Ultrametric Analysis and Applications* **7** (2015), 143--156, [arXiv:1502.00768](https://arxiv.org/abs/1502.00768), [DOI](https://doi.org/10.1134/S2070046615020065).
4. M. Mohajer and A. Sebbar, “P-adic Period Conjectures for 1-motives: Integration and Linear Relations,” [arXiv:2507.15020](https://arxiv.org/abs/2507.15020), especially Definitions 4.4--4.6 and Theorems 2, 4, and 5.
5. F. Sefzig, “Motivic p-adic periods of 1-motives,” [arXiv:2510.20525](https://arxiv.org/abs/2510.20525), especially Theorem 3.1 and the Kummer computation.
6. S. Eterović and F. Vermeulen, “Hensel minimality, p-adic exponentiation and Tate uniformization,” [arXiv:2602.16433](https://arxiv.org/abs/2602.16433).
7. S. Howe and C. Klevdal, “Admissible pairs and p-adic Hodge structures III: Variation and unlikely intersection,” [arXiv:2603.22610](https://arxiv.org/abs/2603.22610).
8. B. Lawrence and A. Venkatesh, “Diophantine problems and p-adic period mappings,” *Inventiones Mathematicae* **221** (2020), 893--999, [arXiv:1807.02721](https://arxiv.org/abs/1807.02721).

