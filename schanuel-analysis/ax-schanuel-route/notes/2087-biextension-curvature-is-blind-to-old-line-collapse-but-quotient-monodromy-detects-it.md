# Note 2087. Biextension curvature is blind to old-line collapse, but quotient monodromy detects it

## 1. The exact question

Retain the rank-one boundary normal form of Notes 2084--2085. At the marked
specialization let

\[
 E=N^*_{V/G_n,a},\qquad L=\langle\eta\rangle
 =E\cap\operatorname{Ann}(\mathcal D),
\]

and let

\[
 \theta_E=(d\log z-dt)|_E.
\]

The Ax--Schanuel route closes if

\[
 [\theta_E]\neq0\quad\text{in }E/L.                  \tag{1.1}
\]

It is not enough to prove merely \(\theta_E\neq0\) in \(E\).

## 2. Curvature alone cannot prove (1.1)

The biextension line bundle attached to a polarized normal function has a
canonical metric. Its first Chern form is semipositive; equivalently, the
height is plurisubharmonic. This detects a nonzero infinitesimal invariant
through a positive semidefinite quadratic expression.

That information does not see the quotient by \(L\). Indeed, take

\[
 E=\mathbf C\eta\oplus\mathbf C\xi,\qquad L=\mathbf C\eta,
\qquad\theta_E=\eta.
\]

For any positive Hermitian form \(H\),

\[
 H(\theta_E,\theta_E)>0,
\qquad [\theta_E]=0\text{ in }E/L.                   \tag{2.1}
\]

Thus even strict positivity of a biextension curvature or height cannot
exclude the exact cancellation \(\theta_E\in L\).

This is a structural no-go, not a weakness of an estimate:

> Any invariant formed before quotienting by the old excess line can be
> nonzero on the cancellation branch and therefore cannot by itself prove
> the second-excess wedge.

The same warning applies to the statement that a residual normal function
or a real biextension is nonsplit. Nonsplitting proves that its period is
nonzero in the full extension space, not that its image in \(E/L\) is
nonzero.

## 3. The quotient-residual biextension condition

The obstruction disappears if the old excess line is realized inside the
variation, rather than only in the conormal fiber.

### Definition 3.1 (QRB realization)

A quotient-residual biextension realization at \(a\) consists of:

1. an admissible unipotent real biextension variation \(\mathbb V\) on a
   smooth quasi-projective boundary stratum \(Y\);
2. a constant Tate subvariation \(\mathbb T_{\rm old}\) whose period maps
   to the old line \(L\);
3. a quotient biextension
   \[
   \overline{\mathbb V}=\mathbb V/\mathbb T_{\rm old};
   \]
4. an injective realization map at the marked point
   \[
   \iota_a:
   \operatorname{Per}(\overline{\mathbb V}_a)
   \hookrightarrow E/L
   \]
   taking the quotient period of \(\overline{\mathbb V}_a\) to
   \([\theta_E]\).

The Tate subvariation in item 2 is the new requirement. A line in a
conormal fiber is not automatically a subvariation, so it cannot simply be
declared quotiented out.

### Proposition 3.2

For a QRB realization,

\[
 \overline{\mathbb V}_a\text{ nonsplit}
 \quad\Longrightarrow\quad
 [\theta_E]\neq0\text{ in }E/L.                       \tag{3.1}
\]

Consequently, if the target excess coefficient
\(c=(\lambda')^tq\) of Note 2085 is nonzero, then

\[
 \eta\wedge\eta'=c\,\eta\wedge\theta_E\neq0.          \tag{3.2}
\]

The second excess conormal and the Frobenius contradiction follow.

The proof is immediate from the injectivity in Definition 3.1 and the fact
that the period of a real biextension vanishes exactly when it splits.

## 4. Hain's nonabelian monodromy theorem supplies generic nonsplitting

Hain's 2026 theorem on periods of real biextensions states that a unipotent
real biextension over a quasi-projective manifold is nonsplit outside a
nowhere-dense real-analytic locus if either:

1. its monodromy image is nonabelian; or
2. its monodromy is abelian but
   \(\operatorname{Gr}_{-2}^W H_1(Y)\) acts nontrivially.

Applied to the quotient variation \(\overline{\mathbb V}\), this gives

\[
 [\theta_{E,y}]\neq0\text{ in }E_y/L_y
\]

for general \(y\in Y\). Therefore a QRB construction plus quotient
nonabelian monodromy is a genuine route to Condition 3 of Note 2085.

There is one remaining marked-point issue: “general \(y\)” does not imply
the assertion at the fixed minimal counterexample \(a\). A complete
construction must either:

1. show directly that \(a\) is outside the splitting locus; or
2. provide an auxiliary family over the fixed incidence \(a\), all of whose
   general members still satisfy the target conormal identification.

Zariski density alone is insufficient because a proper real-analytic set
can be Zariski dense.

## 5. The computable Heisenberg certificate

The most economical quotient-monodromy certificate is a two-loop
Heisenberg block. Write

\[
 U(a,b,c)=
 \begin{pmatrix}
 1&a&c\\
 0&1&b\\
 0&0&1
 \end{pmatrix}.
\]

For two monodromy elements,

\[
 [U(a,b,c),U(a',b',c')]
 =U(0,0,ab'-a'b).                                    \tag{5.1}
\]

Suppose the center has an old component \(C_{\rm old}\) and a residual
quotient \(C/C_{\rm old}\). If

\[
 ab'-a'b\notin C_{\rm old},                           \tag{5.2}
\]

then the quotient monodromy remains nonabelian. Hain's theorem applies to
the quotient biextension.

This gives a concrete boundary target:

\[
 \boxed{
 \text{construct two boundary monodromy directions whose commutator
 survives modulo the old excess Tate line}.}          \tag{5.3}
\]

An ordinary one-parameter Kummer or Tate degeneration has cyclic, hence
abelian, monodromy and cannot satisfy (5.3). This explains why the split
suspensions of Notes 2069 and 2085 collapse. A two-parameter theta or
iterated-path degeneration is the first architecture capable of passing
the quotient test.

## 6. Consequence for the proof program

The biextension route now has an exact division of labor.

* Curvature and height positivity are useful only after the old line has
  been removed at the level of variations.
* The geometric construction must lift \(L\) to a constant Tate
  subvariation.
* The monodromy calculation must exhibit a commutator surviving that
  quotient.
* The marked incidence must avoid the quotient splitting locus.

Once these four statements hold, Notes 2076 and 2085 complete the local
Ax--Schanuel/Frobenius contradiction.

## Sources

* J. I. Burgos Gil, D. Holmes, and R. de Jong,
  *Positivity of the height jump divisor*,
  <https://arxiv.org/abs/1701.00370>.
* P. Brosnan and G. Pearlstein,
  *Jumps in the Archimedean height*,
  <https://arxiv.org/abs/1701.05527>.
* R. Hain, *Periods of Real Biextensions*,
  <https://arxiv.org/abs/2408.13997>, version dated 22 March 2026.

