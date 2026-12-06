# Note 2009. P-adic realizations do not specialize the pure-log hypersurface

## 1. Question left by Note 2008

Let

\[
 e^{a_i}=\beta_i\in\overline{\mathbf Q}^{*},\qquad
 a_1,\ldots,a_n\text{ linearly independent over }\mathbf Q,
 \tag{1.1}
\]

and suppose that the pure-log residue has defect one:

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(a_1,\ldots,a_n)=n-1.             \tag{1.2}
\]

Thus an irreducible polynomial of degree at least two satisfies

\[
 F(a_1,\ldots,a_n)=0.                                 \tag{1.3}
\]

Could one use the p-adic logarithms of the same algebraic numbers,
an adelic product formula, or a comparison isomorphism to turn (1.3)
into a linear relation and then invoke p-adic Baker theory?  The answer
with present theorems is no.  The obstruction is not a missing estimate;
it is a missing cross-realization specialization map.

## 2. What p-adic Baker--Brumer actually gives

Fix a prime p, an embedding
\(\iota_p:\overline{\mathbf Q}\hookrightarrow\overline{\mathbf Q}_p\),
and a good place at which every \(\beta_i\) is a unit.  After a common
positive power, the \(\iota_p(\beta_i)\) lie in the domain of the usual
p-adic logarithm.  Put

\[
 \ell_{p,i}=\log_p\iota_p(\beta_i)\in\mathbf C_p.      \tag{2.1}
\]

This definition is independent of the common power after division by that
power.  Define the rational torsion-character lattice

\[
 \Lambda(\beta)=
 \{u\in\mathbf Q^n:\beta_1^{Nu_1}\cdots\beta_n^{Nu_n}
       \text{ is a root of unity for some }N>0\}.      \tag{2.2}
\]

The p-adic logarithm kills roots of unity, so

\[
 \overline{\mathbf Q}\Lambda(\beta)
 \subseteq
 K_p(\beta):=
 \left\{\lambda\in\overline{\mathbf Q}^{n}:
            \sum_i\lambda_i\ell_{p,i}=0\right\}.      \tag{2.3}
\]

Brumer's p-adic analogue of Baker's theorem says that rationally
independent p-adic logarithms of algebraic units are linearly independent
over \(\overline{\mathbf Q}\).  Applying it after quotienting by all
rational relations gives the exact kernel identity

\[
 \boxed{K_p(\beta)=\overline{\mathbf Q}\Lambda(\beta).} \tag{2.4}
\]

Thus there are no unexpected algebraic-coefficient linear relations at a
good p.  In the setting of Note 2008,
\(\dim_{\mathbf Q}\Lambda(\beta)\leq1\).  The possible one-dimensional
kernel is not a defect: it is the expected character relation.

The primary source is Brumer,
[*On the units of algebraic number fields*](https://doi.org/10.1112/S0025579300003703).
Recent p-adic 1-motive work likewise studies and classifies linear period
relations inside a fixed p-adic realization; see Mohajer--Sebbar,
[*P-adic Period Conjectures for 1-motives: Integration and Linear Relations*](https://arxiv.org/abs/2507.15020).
These results strengthen (2.4) on the p-adic side, but do not transport
nonlinear complex relations to that side.

## 3. There is no known algebraic relation between the two logarithms

For one algebraic number \(\beta\), a chosen complex logarithm

\[
 a=\log_{\mathbf C}\beta\in\mathbf C                  \tag{3.1}
\]

and a p-adic logarithm

\[
 \ell_p=\log_p\iota_p(\beta)\in\mathbf C_p             \tag{3.2}
\]

belong to different valued fields.  There is no canonical field map
\(\mathbf C\to\mathbf C_p\), or conversely, compatible with the two
absolute values, the chosen embeddings of \(\overline{\mathbf Q}\), and
the exponential maps.  Abstract field isomorphisms supplied by choice do
not preserve these data and therefore do not send (3.1) to (3.2).

In particular, an expression such as

\[
 P(a,\ell_p)=0                                         \tag{3.3}
\]

is not even an algebraic equation over a common ambient field until extra
comparison data are specified.  No known theorem supplies such data with
the property needed here.  The common algebraic input \(\beta\) determines
two period coordinates, not an equality between those coordinates.

## 4. Why the product formula is the wrong logarithm

For \(\beta\in K^*\), the adelic product formula is

\[
 \sum_v [K_v:\mathbf Q_v]\log|\beta|_v=0              \tag{4.1}
\]

up to the standard normalization.  Its terms are real-valued logarithms
of absolute values.  They are neither chosen complex logarithms nor
p-adic analytic logarithms.  Consequently (4.1):

1. discards the argument and the \(2\pi i\) branch of a complex logarithm;
2. records valuations at finite places, not \(\log_p\beta\in\mathbf C_p\);
3. is linear in one algebraic number and contains no mechanism that acts
   on the polynomial relation (1.3).

The extreme test is \(\beta=-1\).  Every term in (4.1) is zero, every
p-adic logarithm of this root of unity is zero, but a complex logarithm is
an odd multiple of \(\pi i\).  Thus the product formula deliberately
forgets exactly the period/branch direction relevant to pure log.

Putting the local logarithms into an adele does not repair this.  A
polynomial identity in an adelic product is componentwise.  The fact that
\(F(a)=0\) in the archimedean component gives no identity
\(F(\ell_{p,1},\ldots,\ell_{p,n})=0\) at any finite component.

## 5. What comparison isomorphisms compare

The complex realization of a motive has a Betti--de Rham comparison after
extension to \(\mathbf C\).  At p, the de Rham comparison theorem has the
form

\[
 H_{\rm dR}(M)\otimes B_{\rm dR}
 \simeq
 H_{\rm et}(M)\otimes B_{\rm dR}.                     \tag{5.1}
\]

The coefficient ring in (5.1) is Fontaine's p-adic period field
\(B_{\rm dR}\), not \(\mathbf C\).  The two diagrams share an algebraic
de Rham realization, but there is no horizontal comparison arrow

\[
 \mathbf C\not\longrightarrow B_{\rm dR}              \tag{5.2}
\]

that sends numerical complex periods to numerical p-adic periods.
Functoriality transports algebraic tensors and motivic morphisms.  It does
not assert that an accidental polynomial relation among the entries of
one numerical period matrix occurs in another realization.  Declaring
every such algebraic relation motivic is the content of a period
conjecture, not a consequence of the comparison theorem.

For the precise p-adic comparison target, see Bhatt,
[*p-adic derived de Rham cohomology*](https://arxiv.org/abs/1204.6560),
Section 1.1.  The p-adic 1-motive construction above explicitly uses
separate coefficient algebras and classifies relations relative to chosen
p-adic rational structures; it does not produce (5.2).

## 6. Exact type ledger

Let

\[
 I_\infty(\beta,a)=
 \ker\left(\overline{\mathbf Q}[X_1,\ldots,X_n]
       \xrightarrow{X_i\mapsto a_i}\mathbf C\right).  \tag{6.1}
\]

The defect-one hypothesis says that \(I_\infty\) has height one and
contains the nonlinear generator F.  Brumer instead determines
\(K_p(\beta)\), the degree-one kernel (2.3), inside \(\mathbf C_p\).
The known arrows are therefore

\[
 \begin{array}{ccc}
 \text{motivic/algebraic tensors}&\longrightarrow&
       \text{relations in each realization},\\
 I_\infty(\beta,a)&\not\longrightarrow&K_p(\beta).
 \end{array}                                           \tag{6.2}
\]

Neither the product formula nor comparison isomorphisms construct the
missing lower arrow.  This is the exact cross-realization type obstacle.

## 7. A narrow missing cross-realization lemma

The smallest useful p-adic bridge can be stated without asking for all
algebraic relations among all periods.

> **Cross-realization defect-one specialization (CRDS).**  Let
> \(a_1,\ldots,a_n\) be Q-linearly independent complex logarithms of
> \(\beta_1,\ldots,\beta_n\in\overline{\mathbf Q}^{*}\).  If
> \[
> \operatorname {trdeg}_{\overline{\mathbf Q}}
> \overline{\mathbf Q}(a_1,\ldots,a_n)=n-1,
> \]
> then for some good prime p and some embedding \(\iota_p\),
> \[
> K_p(\beta)\supsetneq
> \overline{\mathbf Q}\Lambda(\beta).                 \tag{7.1}
> \]

CRDS says only that a codimension-one nonlinear dependence in the complex
Kummer realization must specialize to one *unexpected linear* dependence
in one p-adic Kummer realization.  It is much narrower than the full
Grothendieck period conjecture or full Schanuel: it concerns only
logarithms of algebraic numbers, only defect one, and only existence of
one detecting good prime.

But CRDS is not currently known.  If it held, (7.1) would contradict the
proved identity (2.4), eliminating the pure-log residue immediately:

\[
 \text{defect one}\xRightarrow{\rm CRDS}
 \text{unexpected p-adic linear relation}
 \xRightarrow{\rm Brumer}\bot.                         \tag{7.2}
\]

Uniformly in all arities, CRDS plus Brumer would prove Schanuel restricted
to logarithms of algebraic numbers: any larger defect contains a
defect-one coordinate subtuple, exactly as in Note 2008.  Hence CRDS is a
sharply localized research target, not a known shortcut around that
restricted Schanuel problem.

## 8. Verdict

The p-adic route supplies an excellent contradiction engine after an
unexpected p-adic linear relation exists.  What it does not supply is the
specialization that creates that relation from \(F(a)=0\).  The present
boundary is therefore:

\[
 \boxed{\text{Brumer and p-adic 1-motive theory are local-linear;
 comparison is motivic; CRDS is the missing cross-realization step.}}
\]

Run

    python tools/check-note2009-padic-cross-realization.py
