# Note 2040: the naive p-adic TLS is valuation-trivial and does not receive complex period relations

## 1. Question and verdict

Put \(\tau=2\pi i\), fix an embedding
\(\iota_p:\overline{\mathbf Q}\hookrightarrow\overline{\mathbf Q}_p\), and
write

\[
 \ell_{p,i}=\log_p(\iota_p\beta_i)\in\overline{\mathbf Q}_p\subset
 \mathbf C_p.                                                    \tag{1.1}
\]

Let \(B_{\mathrm{dR}}^+\) be Fontaine's complete discrete valuation ring,
\(B_{\mathrm{dR}}=B_{\mathrm{dR}}^+[1/t_p]\), and

\[
 t_p=\log[\varepsilon],\qquad
 \operatorname{Fil}^m B_{\mathrm{dR}}=t_p^mB_{\mathrm{dR}}^+.    \tag{1.2}
\]

Can a complex relation

\[
 P(a_1,\ldots,a_n,\tau)=0                                      \tag{1.3}
\]

be carried by 1-motive comparison to

\[
 P(\ell_{p,1},\ldots,\ell_{p,n},t_p)=0
 \quad\text{in }B_{\mathrm{dR}}?                               \tag{1.4}
\]

No known comparison theorem gives this implication, and in general (1.4)
is not the p-adic realization of (1.3). Betti--de Rham comparison lives over
\(\mathbf C\); etale--de Rham comparison lives over \(B_{\mathrm{dR}}\).
They are two realization points of a common motivic construction, not a ring
homomorphism \(\mathbf C\to B_{\mathrm{dR}}\). A numerical relation at one
point need not vanish at the other unless it first descends to a formal or
motivic relation. That descent is already period-conjecture strength.

There is nevertheless a clean unconditional result. If the coefficients are
in \(\overline{\mathbf Q}_p\), then \(t_p\) is transcendental over every
subfield of \(\overline{\mathbf Q}_p\), hence in particular over
\(\overline{\mathbf Q}_p(\ell_{p,1},\ldots,\ell_{p,n})\). This is immediate
from the \(t_p\)-adic valuation. Thus a naive p-adic TLS with **scalar**
p-adic logarithms is true for a structural reason, with no independence
hypothesis at all. Precisely for that reason it cannot be the sought
counterpart of complex TLS: it discards the nontrivial Kummer comparison
coordinate.

## 2. Four objects that must not be identified

The relevant ledger is

\[
\begin{array}{c|c|c|c}
\text{object}&\text{ambient ring}&\text{definition/source}&\text{key feature}\\ \hline
2\pi i&\mathbf C&\text{Betti--de Rham period of }\mathbf Q(1)&
\text{nonzero complex scalar}\\
t_p&B_{\mathrm{dR}}^+&\log[\varepsilon]&
v_{\mathrm{dR}}(t_p)=1,\ g(t_p)=\chi_p(g)t_p\\
\log_p\beta&\overline{\mathbf Q}_p&\text{local analytic logarithm}&
v_{\mathrm{dR}}=0\text{ when nonzero}\\
v_p(\beta)&\mathbf Q&\text{discrete valuation}&
\text{not an analytic logarithm.}
\end{array}                                                       \tag{2.1}
\]

The logarithm \(\log_p\) is conventionally extended from principal units by
killing roots of unity and the chosen uniformizer. Therefore it forgets
valuation and torsion/branch information. For example

\[
 \log_p(p)=0,qquad v_p(p)=1,                                   \tag{2.2}
\]

while \(t_p\ne0\). Likewise, a complex logarithm of a root of unity can be a
nonzero rational multiple of \(2\pi i\), whereas its p-adic scalar logarithm
is zero. No substitution \(2\pi i\mapsto t_p\),
\(\log_{\mathbf C}\beta\mapsto\log_p\beta\) can therefore be a homomorphism
of numerical period fields.

## 3. The valuation theorem for the naive p-adic statement

The residue map

\[
 \theta:B_{\mathrm{dR}}^+\longrightarrow\mathbf C_p,
 \qquad \ker\theta=t_pB_{\mathrm{dR}}^+                         \tag{3.1}
\]

identifies \(B_{\mathrm{dR}}^+\) as a complete DVR with uniformizer \(t_p\).
Every nonzero algebraic p-adic scalar \(c\in\overline{\mathbf Q}_p\) is a
unit of this DVR: its image under \(\theta\) is the same nonzero \(c\). Thus

\[
 v_{\mathrm{dR}}(c)=0,qquad v_{\mathrm{dR}}(t_p)=1.            \tag{3.2}
\]

Let \(K\subseteq\overline{\mathbf Q}_p\) be any field and suppose
\(\sum_{j=0}^dc_jt_p^j=0\), with \(c_j\in K\), not all zero. If \(m\) is
the least index with \(c_m\ne0\), the terms have pairwise distinct
valuations

\[
 v_{\mathrm{dR}}(c_jt_p^j)=j.                                  \tag{3.3}
\]

The non-archimedean valuation of a sum with a unique least-valuation term
equals that least valuation, so the sum cannot vanish. Hence

\[
 \boxed{t_p\text{ is transcendental over every }
 K\subseteq\overline{\mathbf Q}_p.}                             \tag{3.4}
\]

In particular, because each \(\ell_{p,i}\) is algebraic over \(\mathbf Q_p\),

\[
 t_p\text{ is transcendental over }
 \overline{\mathbf Q}_p(\ell_{p,1},\ldots,\ell_{p,n})
 =\overline{\mathbf Q}_p.                                      \tag{3.5}
\]

This proves only one-variable transcendence of \(t_p\) over scalar
coefficients. It emphatically does not prove that the \(\ell_{p,i}\) are
algebraically independent: they already lie in the algebraically closed
field \(\overline{\mathbf Q}_p\), and indeed each is algebraic over
\(\mathbf Q_p\). The phrase “already independent p-adic logs” can at most
mean linear independence over a smaller algebraic coefficient field in the
p-adic Baker theorem, not algebraic independence over
\(\overline{\mathbf Q}_p\).

## 4. What the Kummer comparison matrix actually contains

For the Kummer 1-motive

\[
 M_\beta=[\mathbf Z^n\longrightarrow\mathbf G_m],
 \qquad e_i\longmapsto\beta_i,                                  \tag{4.1}
\]

the complex comparison matrix has a Tate entry \(2\pi i\) and extension
entries given by selected complex logarithms. Its p-adic etale realization is
an extension of \(\mathbf Q_p\) by \(\mathbf Q_p(1)\), classified by Kummer
cocycles. After tensoring with \(B_{\mathrm{dR}}\) the extension splits, and
a basis-dependent period matrix has the schematic shape

\[
 \begin{pmatrix}
 1&\kappa_{p,1}&\cdots&\kappa_{p,n}\\
 0&t_p&\cdots&0
 \end{pmatrix}.                                                  \tag{4.2}
\]

The entries \(\kappa_{p,i}\in B_{\mathrm{dR}}\) encode compatible systems
of p-power roots and the Kummer cocycle. Their image or first-order shadow
under suitable integration/Hodge--Tate maps recovers the scalar
\(\log_p\beta_i\); the full \(\kappa_{p,i}\) is not canonically equal to
that scalar. Changing etale splittings can also alter it by multiples of
\(t_p\). Consequently

\[
 (a_i,2\pi i)\quad\hbox{corresponds motivically to}\quad
 (\kappa_{p,i},t_p),                                            \tag{4.3}
\]

not directly to \((\log_p\beta_i,t_p)\). The easy theorem (3.4) concerns
only the latter scalar tuple and does not establish genericity of the
comparison point (4.2).

There is a second warning. The 2025 p-adic integration theory for 1-motives
takes values in

\[
 B_2=B_{\mathrm{dR}}^+/t_p^2B_{\mathrm{dR}}^+.                 \tag{4.4}
\]

It proves classifications of **linear** period relations at formal depths
one and two relative to specially constructed rational structures. “Depth
two” here is neither a quadratic polynomial theorem nor injectivity of the
full \(B_{\mathrm{dR}}\)-valued tensor-period algebra. In particular
\(t_p^2=0\) in \(B_2\), so this quotient cannot by itself test algebraic
independence of \(t_p\).

## 5. Why comparison does not transport a numerical zero

Let \(\mathcal P_M\) denote the formal motivic period algebra. The complex
and p-adic realizations give different evaluation maps, schematically

\[
 \operatorname{ev}_\infty:\mathcal P_M\to\mathbf C,
 \qquad
 \operatorname{ev}_p:\mathcal P_{M,p}\to B_{\mathrm{dR}}.       \tag{5.1}
\]

Even after a conjectural identification of appropriate formal source
algebras, there is no implication

\[
 \operatorname{ev}_\infty(x)=0
 \quad\Longrightarrow\quad
 \operatorname{ev}_p(x)=0                                     \tag{5.2}
\]

for an arbitrary formal element \(x\). Comparison theorems assert that two
cohomology realizations become isomorphic after scalar extension; they do not
assert equality of the kernels of two numerical points on a period torsor.

The valid route would be:

\[
 \begin{array}{c}
 P(a,2\pi i)=0\\
 \Downarrow\quad\text{complex period conjecture / motivic descent}\\
 \text{the formal tensor-period class }[P]\text{ is zero}\\
 \Downarrow\quad\text{realization functor}\\
 P(\kappa_p,t_p)=0.
 \end{array}                                                     \tag{5.3}
\]

But the first downward arrow is exactly the hard complex period-genericity
problem. For the Kummer logarithm tensor algebra it contains TLS/ALS by Note
2037 and Note 2033. If instead one conjectures equality of the complex and
p-adic numerical kernels, that cross-realization statement is again at least
as strong as the desired conclusion.

Nor can (5.3) end by replacing \(\kappa_p\) with \(\log_p\beta\): that
requires an additional compatibility/injectivity statement retaining the
extension coordinate rather than merely its scalar shadow.

## 6. Audit of the current p-adic literature

### 6.1 Fontaine, Colmez and the Fargues--Fontaine curve

Fontaine's comparison theorems provide the etale--de Rham isomorphism and
the period rings. Colmez's density theorem says that
\(\overline{\mathbf Q}_p\) is dense in \(B_{\mathrm{dR}}^+\) for its induced
topology. Density gives no algebraic approximation theorem and no equality
of complex/p-adic period kernels. The Fargues--Fontaine curve geometrizes
the period rings and identifies \(B_{\mathrm{dR}}^+\) as the completed local
ring at the untilt point. It explains the valuation argument (3.3), but does
not attach a complex numerical zero to the p-adic point.

### 6.2 P-adic period conjectures for 1-motives

Mohajer--Sebbar construct a perfect p-adic integration pairing for good
reduction 1-motives with values in \(B_2\), canonical rational structures,
and prove their depth-one and depth-two linear relation conjectures. This is
a substantial local theorem. Its scope is nevertheless linear relations in
the stated period spaces; it does not prove polynomial algebraic
independence of the full entries (4.2), and it supplies no complex-to-p-adic
transport of an accidental tensor relation.

### 6.3 Andre's p-adic periods

Ancona--Fratila define a countable algebra of Andre p-adic periods inside
\(\overline{\mathbf Q}_p\), construct a motivic homogeneous space, and
formulate a p-adic Grothendieck period conjecture as injectivity/genericity of
its evaluation point. The conjecture remains open in general, and its
periods are explicitly different from Fontaine's \(B_{\mathrm{dR}}\) ring.
Their mixed-motive extension is outlined rather than a theorem that transfers
Kummer tensor zeros from \(\mathbf C\).

### 6.4 Howe--Klevdal admissible pairs

Howe--Klevdal prove transcendence criteria for de Rham lattices of basic
admissible pairs and bi-analytic Ax--Lindemann-type results in local p-adic
geometry. Their 2026 Ax--Schanuel strengthening remains conjectural. These
are local structural or family results for admissible pairs and period maps,
not an algebraic-independence theorem for the entries
\(\kappa_{p,i},t_p\) of one arithmetic Kummer comparison point. They also do
not compare its numerical kernel with a Betti--de Rham point over
\(\mathbf C\).

## 7. Exact remaining statements

It is useful to name two logically separate bridges.

**Complex motivic descent (CMD).** If an algebraic-coefficient polynomial in
the selected complex Kummer periods vanishes numerically, its corresponding
formal tensor-period class is motivically zero.

**P-adic Kummer genericity (PKG).** Evaluation of selected formal Kummer
tensor periods at the full comparison tuple \((\kappa_p,t_p)\) is injective,
after quotienting by known functorial, Kummer-character and Tate relations.

Then

\[
 \mathrm{CMD}+\text{realization compatibility}
 \Longrightarrow P(\kappa_p,t_p)=0,                             \tag{7.1}
\]

whereas PKG would contradict a nonzero formal class. But CMD already contains
the complex target, while PKG is a p-adic period-conjecture-strength input.
The valuation theorem for \((\log_p\beta,t_p)\) proves neither.

Thus the missing content is **not only** complex-to-p-adic motivicity. If one
had a fully faithful motivic transport of a zero formal class, no p-adic
transcendence theorem would be needed; zero remains zero in every
realization. If one tries instead to derive a contradiction from p-adic
genericity, one needs both a transport mechanism and a theorem for the full
Kummer comparison coordinates. The latter is not supplied by scalar
\(\log_p\) or by \(t_p\)-adic valuation.

## 8. Route verdict

The p-adic Tate period gives a sharp diagnostic but not a shortcut.

1. \(t_p\) is unconditionally transcendental over every algebraic p-adic
   scalar field, by valuation.
2. Hence scalar p-adic TLS is trivial and much weaker than complex TLS.
3. A complex numerical relation cannot be substituted into
   \(B_{\mathrm{dR}}\); no map \(\mathbf C\to B_{\mathrm{dR}}\) is supplied
   by comparison.
4. The correct p-adic coordinates are full Kummer extension periods
   \(\kappa_{p,i}\), not merely \(\log_p\beta_i\).
5. Current 1-motive depth-two, Fargues--Fontaine and admissible-pair results
   do not prove tensor-period genericity at this fixed arithmetic point.

Accordingly this route relocates the same frontier: complex motivic descent
plus p-adic Kummer-period genericity. It does not reduce TLS to the elementary
transcendence of Fontaine's uniformizer.

## References

- M. Mohajer and A. Sebbar, [*P-adic Period Conjectures for 1-motives:
  Integration and Linear Relations*](https://arxiv.org/abs/2507.15020), 2025.
- S. Howe and C. Klevdal, [*Admissible pairs and p-adic Hodge structures I:
  Transcendence of the de Rham lattice*](https://arxiv.org/abs/2308.11065),
  2023.
- S. Howe and C. Klevdal, [*Admissible pairs and p-adic Hodge structures III:
  Variation and unlikely intersection*](https://arxiv.org/abs/2603.22610),
  2026.
- G. Ancona and D. Fratila, [*Algebraic classes in mixed characteristic and
  Andre's p-adic periods*](https://arxiv.org/abs/2207.09213), 2022, revised
  2026.
- M. Morrow, [*The Fargues--Fontaine curve and diamonds*](https://www.imo.universite-paris-saclay.fr/~matthew.morrow/Exp-1150-Morrow%2C%20La%20Courbe%20de%20FF.pdf),
  Bourbaki seminar exposition.

