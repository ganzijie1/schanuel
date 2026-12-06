# Note 1592. The Kummer normal function either forgets the anchor or is not admissible

## 1. Question and verdict

Let \(k=\overline{\mathbf Q}\), let \(V/k\) be geometrically integral, and
let \(S\subset V_{\mathrm{sm}}\) be a nonempty open on which

\[
 a=(a_1,\ldots,a_n)\in\Gamma(S,\mathcal O_S)^n,\qquad
 b=(b_1,\ldots,b_n)\in\Gamma(S,\mathcal O_S^\times)^n.       \tag{1.1}
\]

At the selected \(k\)-generic complex point \(p\), choose the standard
logarithmic branch and assume

\[
                         a(p)-\log b(p)=0.                    \tag{1.2}
\]

The proposed bridge is the relative Kummer 1-motive

\[
 M_b=[\,\mathbf Z^n\xrightarrow{e_i\mapsto b_i}\mathbf G_m^n\,]. \tag{1.3}
\]

There is a sharp dichotomy.

1. The natural Kummer variation is admissible, but its intrinsic zero is
   \(b=1\).  Subtracting \(a\) from a logarithmic coordinate is an
   algebraic change of splitting; its coordinate zero is not the
   gauge-invariant zero of that normal function.
2. If \(a-\log b=0\) is required to be the intrinsic zero, the required
   torus section is \(b e^{-a}\).  For nonconstant algebraic \(a\), this
   is not algebraic.  Equivalently one must introduce \(d-da\), which is
   irregular at infinity and has scalar p-curvature \(-1\).  It is not an
   admissible VMHS or an algebraic Gauss--Manin connection.

Thus the relative 1-motive route does not extend the isolated anchor.
Bakker--Tsimerman's geometric André--Grothendieck theorem does not repair
the gap: it requires an admissible geometric variation and controls
function-field period germs, not descent of a zero through one selected
complex value.

## 2. What the genuine Kummer 1-motive gives

The enriched Hodge realization of (1.3) is an admissible,
graded-polarizable integral VMHS of Kummer type.  Locally its extension
coordinate is

\[
 \nu_b=[\log b]\in
 \mathcal O_{S^{\rm an}}^n/(2\pi i\mathbf Z)^n,               \tag{2.1}
\]

and hence

\[
                  \nu_b=0\quad\Longleftrightarrow\quad b=1.  \tag{2.2}
\]

Relative 1-motives give admissible VMHS of types
\((0,0),(-1,0),(0,-1),(-1,-1)\).  Conversely, under the standard
split-torus, constant-lattice, and boundary hypotheses, such variations
come from relative 1-motives, in general up to isogeny.  A Kummer-type
admissible candidate must therefore be represented by an algebraic torus
section.

For the desired residual,

\[
 [\log b-a]=0\quad\Longleftrightarrow\quad
 \sigma:=b e^{-a}=1.                                        \tag{2.3}
\]

The missing object is not \(M_b\), which already exists, but the
algebraic unit \(\sigma\).  Such a unit does not exist when some \(a_i\)
is nonconstant.

## 3. The algebraic-gauge dichotomy

The logarithmic differential of the proposed coordinate is

\[
                         \omega=d\log b-da.                   \tag{3.1}
\]

Put it into a rank-two unipotent connection

\[
 \nabla=d+\begin{pmatrix}0&\omega\\0&0\end{pmatrix}.          \tag{3.2}
\]

Changing the extension splitting by the algebraic function \(a\)
replaces \(\omega\) by

\[
                         \omega+da=d\log b.                   \tag{3.3}
\]

Thus (3.2) is algebraically gauge-equivalent to the ordinary Kummer
connection.  In this admissible interpretation, \(\log b-a\) is a
splitting-dependent coordinate.  Its vanishing at one point is not an
intrinsic normal-function zero.

To make (2.3) invariant one must use the multiplicative section
\(\sigma=b e^{-a}\), or tensor by

\[
                              E^a=(\mathcal O_S,d-da).         \tag{3.4}
\]

This retains the anchor but exits the admissible algebraic category.  The
two branches cannot be combined: (3.3) removes \(a\) precisely because it
gives up the claim that the chosen coordinate zero is intrinsic.

## 4. Two independent obstructions

### 4.1. Essential singularity

Restrict to an algebraic curve on which a nonconstant \(a_i\) remains
nonconstant.  At a pole, in a parameter \(t\),

\[
                         a_i=u t^{-m},\qquad m>0,             \tag{4.1}
\]

so

\[
                da_i=-m u t^{-m-1}dt+\cdots.                 \tag{4.2}
\]

The connection \(d-da_i\) is irregular and its horizontal solution
\(e^{a_i}\) has an essential singularity.  An algebraic function, even
after finite cover, has a Puiseux expansion and only a meromorphic
singularity.  Therefore

\[
 e^{a_i}\notin\overline{k(S)},\qquad
 b_i e^{-a_i}\notin\overline{k(S)}                            \tag{4.3}
\]

for nonconstant \(a_i\).  Thus \(\sigma\) cannot be a relative 1-motive
section.

### 4.2. p-curvature and Gauss--Manin

Reduce (3.4) modulo a good prime and take
\(\partial=\partial/\partial a_i\).  Then

\[
 \nabla_\partial=\partial-1,\qquad
 \psi_p(\partial)=(\partial-1)^p-\nabla_{\partial^{[p]}}=-1.  \tag{4.4}
\]

This survives every generically separable pullback, as Note 1588 proves.
Geometric Gauss--Manin connections are regular singular with
quasi-unipotent local monodromy in characteristic zero, and their good
reductions have nilpotent p-curvature.  Hence (3.4) cannot be a
subquotient of the geometric object required by the period theorem.

Bakker--Brunebarbe--Klingler--Tsimerman make the same boundary explicit:
the VMHS on \(\mathbf A^1\) whose period map is
\(\exp:\mathbf C\to\mathbf C^\times\) is not admissible.  This is exactly
the local model required by (2.3).

## 5. Zero-locus algebraicity is not arithmetic descent

Brosnan--Pearlstein prove that the zero locus of an admissible normal
function on a smooth complex algebraic variety is algebraic.  Their
conclusion is algebraicity over \(\mathbf C\), not definition over \(k\).

A \(k\)-generic point can lie in a proper \(\mathbf C\)-algebraic subset:
the singleton \(\{p\}\subset V_{\mathbf C}\) already does.  Therefore

\[
 p\in Z(\nu),\quad Z(\nu)\text{ algebraic over }\mathbf C
 \quad\not\Longrightarrow\quad Z(\nu)=V.                     \tag{5.1}
\]

If \(Z(\nu)\) were \(k\)-closed, genericity would imply \(Z(\nu)=V\).
Genuine algebraic 1-motive sections have this descent: \(\sigma=1\) is
defined over \(k\).  But \(\sigma=b e^{-a}\) is nonalgebraic by (4.3).
The field-of-definition hypothesis needed to use genericity is therefore
the same missing exponential algebraization.

## 6. What Bakker--Tsimerman does and does not prove

The geometric André--Grothendieck theorem proves, for a motive over a
finitely generated extension inside a field of meromorphic germs,

\[
 \operatorname{trdeg}_k K(\text{period germs of }M)
       \ge \dim G_{\rm mot}(M/\mathbf C).                     \tag{6.1}
\]

Its Ax--Schanuel input assumes an admissible graded-polarizable integral
VMHS.  Formula (6.1) concerns period germs pulled back along a
Zariski-dense analytic section.  It is not:

- persistence of one numerical equality at \(p\);
- descent of a \(\mathbf C\)-algebraic zero locus to \(k\);
- applicable to the nonadmissible exponential twist (3.4).

Their Kummer example explains that logarithms are periods of relative
cohomology, while numerical Schanuel remains part of the conjectural
classical period statement.  The proved geometric theorem does not turn
a selected numerical equality into a function-field identity.

## 7. Exact conditional bridge and no-go

**Conditional arithmetic-normal-function bridge.**  Suppose that on a
nonempty \(k\)-open \(S\subset V\) there is an admissible normal function
\(\nu\), defined over \(k\), such that:

1. its scheme-theoretic zero locus \(Z(\nu)\) is defined over \(k\);
2. the selected branch of (1.2) implies \(p\in Z(\nu)\);
3. \(\nu\equiv0\) implies \(b=e^a\) on a nonempty analytic open.

Then \(k\)-genericity forces \(Z(\nu)=S\), hence \(b=e^a\) functionally.
If some \(a_i\) is nonconstant, this contradicts (4.3).  Such a normal
function would close the anchored-generic-point step.

**Kummer realization no-go.**  No ordinary relative Kummer 1-motive can
satisfy those hypotheses for nonconstant \(a\):

- in an algebraic unipotent frame, \(-da\) is gauge-removable and the
  anchored coordinate zero is not intrinsic;
- if the intrinsic zero is \(b e^{-a}=1\), its section is nonalgebraic,
  its connection irregular, and its p-curvature nonnilpotent.

The constant exception is trivial.  If \(a_i\in k\) and
\(b_i=e^{a_i}\in k^\times\), Lindemann--Weierstrass forces
\(a_i=0,\ b_i=1\).

## 8. Sources and status

Primary sources:

- C. Bertolin, *1-motives and admissible variations of mixed Hodge
  structures*, arXiv:2603.16545v3, Proposition 1.1 and Theorem 2.1.
- B. Bakker, Y. Brunebarbe, B. Klingler, J. Tsimerman,
  *Definability of mixed period maps*, arXiv:2006.12403.
- P. Brosnan, G. Pearlstein, *On the algebraicity of the zero locus of an
  admissible normal function*, arXiv:0910.0628.
- B. Bakker, J. Tsimerman, *Functional Transcendence of Periods and the
  Geometric André--Grothendieck Period Conjecture*,
  arXiv:2208.05182v2, Theorems 1.3 and 4.25.
- N. Katz, *Nilpotent connections and the monodromy theorem*,
  Publ. Math. IHÉS 39 (1970).

PROVED: the natural Kummer object is admissible but has intrinsic zero
\(b=1\); subtracting \(a\) is gauge-dependent.

PROVED: an intrinsic anchored zero requires \(b e^{-a}\), which is
nonalgebraic for nonconstant \(a\), irregular, and has nonzero
p-curvature.

PROVED: complex algebraicity of the zero locus does not provide the
\(k\)-descent needed to exploit a \(k\)-generic point.

CONDITIONAL: a \(k\)-defined admissible normal function satisfying the
three bridge hypotheses would close the anchor, but ordinary Kummer
1-motives cannot supply it.

The checker tools/check-kummer-normal-function-gauge-no-go.py verifies the
gauge cancellation, pole-order jump, and scalar p-curvature calculation.
