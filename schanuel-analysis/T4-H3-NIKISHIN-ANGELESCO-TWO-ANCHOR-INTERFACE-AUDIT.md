# Two-anchor exponential jets versus Nikishin/Angelesco systems

Date: 2026-11-28

## 0. Verdict

The two-anchor exponential-jet problem has an exact Hermite--Pade
reformulation, but it is an **incomplete type-I problem**, not a normal
Nikishin or Angelesco problem.

Let

\[
 F_j(z)=e^{jz}\quad(0\le j\le s),\qquad
 N=\lfloor s^2/2\rfloor .                              \tag{0.1}
\]

For the two columns of the matrix relation, set

\[
 A_j^{(a)}(z)=\sum_{r=0}^{s-1}x_{j,r}^{(a)}z^r
 \quad(0\le j<s),                                    \tag{0.2}
\]

and mark the last coefficient polynomial by

\[
 A_s^{(0)}(z)=1,\qquad A_s^{(1)}(z)=z.                \tag{0.3}
\]

Then the original two-anchor condition is literally

\[
 \sum_{j=0}^{s}A_j^{(a)}(z)F_j(z)=O(z^N),
 \qquad a=0,1.                                       \tag{0.4}
\]

Thus the functions, multi-index and marked anchor are explicit. The natural
multi-index is

\[
 \boldsymbol n=(\underbrace{s,\ldots,s}_{s\text{ source functions}},2),
 \qquad |\boldsymbol n|=s^2+2.                       \tag{0.5}
\]

The earliest failure of the classical interface is already algebraic. A
normal type-I problem for (0.5) asks for contact
\(|\boldsymbol n|-1=s^2+1\) and has one solution line. Equation (0.4) asks
only for contact \(N\sim s^2/2\), and its two marked affine fibers each have
dimension \(s^2-N\). One normal solution line cannot contain both anchor
directions \(1,z\).

After a formal Borel transform the failure becomes analytic: the jet
functions turn into higher-order poles, hence Cauchy transforms of derivative
distributions rather than positive measures. The classical Nikishin and
Angelesco vector-equilibrium matrices therefore have no valid measure system
to act on.

```text
INCOMPLETE_TYPE_I_LITERAL_MAP:                 EXACT
STANDARD_NORMAL_TYPE_I_MAP:                   FALSE
TYPE_II_COMMON_DENOMINATOR_MAP:                FALSE
NIKISHIN_POSITIVE_MEASURE_MAP:                 FALSE
ANGELESCO_DISJOINT_SUPPORT_MAP:                FALSE
EARLIEST_BREAK:                                NORMAL_ORDER_AND_SOLUTION_RANK
SCHANUEL_PROVED:                               FALSE
```

## 1. Literal type-I map

The sampled functions in the original carrier are

\[
 f_{j,r}(z)=z^re^{jz},\qquad 0\le j,r<s,              \tag{1.1}
\]

and the anchors are \(e^{sz}\) and \(ze^{sz}\). Grouping the coefficients
with the same exponential gives (0.2)--(0.4) without a change of variables or
an asymptotic approximation.

In the coefficient basis \((1,z)\) of the last component, the marked anchor
matrix is exactly

\[
 \begin{pmatrix}
 [1]A_s^{(0)} &[1]A_s^{(1)}\\
 [z]A_s^{(0)} &[z]A_s^{(1)}
 \end{pmatrix}
 =\begin{pmatrix}1&0\\0&1\end{pmatrix}.              \tag{1.2}
\]

This is the precise meaning of the two anchors: they are not two measures or
two supports. They are two affine normalizations of the same type-I
coefficient module.

The family

\[
 \{z^re^{jz}:0\le j<s,\ 0\le r<s\}
 \cup\{e^{sz},ze^{sz}\}                              \tag{1.3}
\]

is an extended complete Chebyshev family. Equivalently, its full jet matrix
is a nonsingular confluent Vandermonde matrix. Therefore:

* the first \(N\) source-jet rows have rank \(N\);
* each marked fiber in (0.4) is nonempty and has dimension \(s^2-N\);
* imposing the normal type-I order \(s^2+1\) on (1.3) leaves a
  one-dimensional homogeneous kernel.

The checker verifies these ranks exactly for \(2\le s\le7\); confluent
Vandermonde nonsingularity proves the statements for every \(s\).

## 2. Why normal type I and perfectness do not transfer

For analytic germs \(F_0,\ldots,F_m\), a normal type-I approximant with
multi-index \(\boldsymbol n\) has

\[
 \deg A_j<n_j,qquad
 \sum_jA_jF_j=O(z^{|\boldsymbol n|-1}).               \tag{2.1}
\]

There are \(|\boldsymbol n|\) coefficients and
\(|\boldsymbol n|-1\) homogeneous equations. Normality leaves one projective
solution. Perfectness asserts this normal behavior for all admissible
multi-indices.

For (0.5), the current contact deficit is

\[
 (|\boldsymbol n|-1)-N
 =s^2+1-\lfloor s^2/2\rfloor=\Theta(s^2).             \tag{2.2}
\]

This is not a lower-order perturbation of a normal ray. It changes a unique
type-I line into a module of dimension about \(s^2/2\). Moreover, the normal
line has at most a one-dimensional image under projection to the anchor
coefficient plane \(\langle1,z\rangle\), whereas (1.2) demands rank two.

Consequently the theorem that Nikishin systems are perfect, even if its
function hypotheses were met, would solve a different full-contact problem
and would remove one of the two marked directions rather than control both.

## 3. Exact Borel/partial-fraction form

Define the formal jet Borel transform

\[
 \mathcal Bf(w)=\sum_{h\ge0}f^{(h)}(0)w^{-h-1}.       \tag{3.1}
\]

Direct expansion gives

\[
 \mathcal B(z^re^{jz})(w)
 ={r!\over(w-j)^{r+1}}.                              \tag{3.2}
\]

Hence (0.4) is equivalent to the two partial-fraction conditions

\[
 {1\over w-s}+\sum_{j,r}x_{j,r}^{(0)}
 {r!\over(w-j)^{r+1}}=O(w^{-N-1}),                  \tag{3.3}
\]

\[
 {1\over(w-s)^2}+\sum_{j,r}x_{j,r}^{(1)}
 {r!\over(w-j)^{r+1}}=O(w^{-N-1}).                  \tag{3.4}
\]

The literal supports and marks in this representation are

\[
 \Delta_j=\{j\}\ (0\le j<s),\qquad
 \Delta_*=\{s\},                                    \tag{3.5}
\]

with marked principal parts \((w-s)^{-1}\) and \((w-s)^{-2}\).

One can write (3.2) distributionally as

\[
 {r!\over(w-j)^{r+1}}
 =\int {d\mu_{j,r}(x)\over w-x},\qquad
 \mu_{j,r}=(-1)^r\delta_j^{(r)}.                    \tag{3.6}
\]

For every \(r>0\), this distribution has total mass zero but nonzero
\(r\)-th moment \(r!\). It is therefore not a positive measure. Equivalently,
the Cauchy transform of an ordinary atomic measure has only simple poles,
while (3.2) has order \(r+1\).

Equations (3.3)--(3.4) are a useful rational **incomplete type-I** form. They
are not type II: after putting them over a common denominator, that
denominator is the fixed polynomial

\[
 D_s(w)=(w-s)^2\prod_{j=0}^{s-1}(w-j)^s,             \tag{3.7}
\]

whereas a type-II Hermite--Pade problem requires a variable common
denominator whose zeros are the objects governed by equilibrium.

## 4. Attempted Angelesco interaction

For two genuine Angelesco components the logarithmic interaction matrix is,
up to a conventional common factor,

\[
 C_{\rm Ang}=\begin{pmatrix}2&1\\1&2\end{pmatrix},   \tag{4.1}
\]

and the two positive measures live on disjoint supports
\(\Delta_1\cap\Delta_2=\varnothing\). If the two marked columns were declared
to be the components, their literal Borel support is the same singleton
\(\{s\}\), and the second one is the derivative distribution
\(-\delta_s'\). Thus both disjointness and positivity fail.

Alternatively, grouping by source node would give \(s\) components and the
Angelesco matrix

\[
 C_{\rm Ang}^{(s)}=I_s+\mathbf1\mathbf1^T             \tag{4.2}
\]

(diagonal 2, off-diagonal 1). The singleton supports are distinct, but every
component contains derivative distributions of orders \(1,\ldots,s-1\).
Their logarithmic self-energy is not a finite positive-measure energy. Hence
(4.2) is only a formal matrix with no admissible literal measures.

## 5. Attempted Nikishin interaction and Riemann surface

For a two-component Nikishin chain the standard interaction matrix is

\[
 C_{\rm Nik}=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}. \tag{5.1}
\]

For a longer chain it is the type-\(A\) Cartan matrix

\[
 (C_{\rm Nik}^{(m)})_{aa}=2,
 \quad(C_{\rm Nik}^{(m)})_{a,a+1}
 =(C_{\rm Nik}^{(m)})_{a+1,a}=-1,                   \tag{5.2}
\]

with all other entries zero. These matrices describe nested Cauchy transforms
built from positive generating measures on consecutive disjoint supports.

No ordering of (3.5) supplies that structure. At an atom, a Cauchy transform
of a finite measure has a simple pole. The double anchor pole and all source
poles of order greater than one require distributional derivatives. This is
an invariant analytic obstruction, not a missing choice of ordering.

The scalarization on a two-sheeted Riemann surface used for a Nikishin pair
also has no literal input here. The original functions \(e^{jz}\) are entire
and have no compact branch cuts; after (3.1) they become rational functions
with a fixed pole divisor. Thus there is no moving cut or variable zero
divisor whose equilibrium measure could live on the proposed surface.

A future non-Hermitian theory could replace positive measures by matrix-valued
jets, signed critical measures, or growing nilpotent residues. That would be a
new confluent Riemann--Hilbert problem, not an application of the classical
Nikishin/Angelesco equilibrium theorems cited in the literature routing.

## 6. Exact interface boundary

The audit leaves the following precise ledger.

| layer | status | literal data |
|---|---|---|
| local HP algebra | exact | (0.1)--(0.5) |
| marked anchor | exact | identity matrix (1.2) |
| Borel partial fractions | exact | (3.2)--(3.5) |
| standard normal type I | fails | order/rank mismatch (2.2) |
| type II | fails | denominator (3.7) is fixed |
| Angelesco | fails | same anchor support; derivative distributions |
| Nikishin | fails | higher poles; no positive nested measures |
| Suetin Riemann-surface scalarization | fails at input | no cuts or moving zero divisor |

Therefore the earliest break is not the steepest-descent asymptotics or a
missing estimate on an interaction energy. It is the normal-order and
solution-rank axiom needed before the classical vector equilibrium is
attached. Positivity and support provide independent later obstructions.

## 7. Reproduction

Run

```powershell
python computations/check_t4_h3_nikishin_angelesco_two_anchor_interface.py
```

The checker performs exact rank calculations through \(s=7\), verifies the
Borel coefficient identity, checks the mass/moment positivity obstruction,
and records the two standard interaction matrices. It uses no large lattice
or numerical asymptotic computation.
