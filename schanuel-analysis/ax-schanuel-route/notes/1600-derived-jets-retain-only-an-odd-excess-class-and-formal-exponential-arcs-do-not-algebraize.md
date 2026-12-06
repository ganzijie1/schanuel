# Note 1600. Derived jets retain only an odd excess class, and formal exponential arcs do not algebraize

## 1. Setup and verdict

Let

\[
 G_n=\mathbf G_a^n\times\mathbf G_m^n,
 \qquad \Gamma_n=\{(a,e^a):a\in\mathbf C^n\},
\]

and let $p\in V\cap\Gamma_n$, where $V/\overline{\mathbf Q}$ is smooth of
dimension $n-1$ at $p$.  Assume the isolated transverse condition obtained
in Note 1579,

\[
                         T_pV\cap T_p\Gamma_n=0.               \tag{1.1}
\]

Hilbert schemes, jet schemes, arc spaces, derived intersections, and
deformation to the normal cone do not turn this point into a
positive-dimensional algebraic exceptional intersection.  More precisely:

1. every classical jet scheme of the local intersection is a point;
2. the derived intersection retains one excess class, but it is an odd
   derived direction and has no classical one-parameter truncation;
3. simultaneous normal-cone degeneration still has classical special fibre
   equal to the origin;
4. even a compatible all-order $\mathbf Q$-defined exponential arc need not
   algebraize;
5. an algebraic family whose moving zero-section really remains in the
   standard exponential graph is necessarily constant.

Thus finite jets fail because they can always be matched, and all jets fail
because formal exponentiation is not an algebraization theorem.  At the
generic point $p$, centring the formal exponential additionally enlarges
the field of definition from $\overline{\mathbf Q}$ to
$\overline{\mathbf Q}(p)$, which is exactly the lost arithmetic anchor in
Notes 1581--1583.

## 2. Classical jets of the isolated intersection are trivial

Write $E=T_p\Gamma_n$.  The combined tangent map has image

\[
                             T_pV+E
\]

of dimension $(n-1)+n=2n-1$.  Equivalently, the $n+1$ conormal equations
of $V$ and the $n$ equations of the analytic graph have joint Jacobian
rank $2n$, with one relation among their differentials.  The analytic
implicit-function theorem therefore puts their union in the local normal
form

\[
                  x_1,\ldots,x_{2n},h(x_1,\ldots,x_{2n}),      \tag{2.1}
\]

where $h\in(x_1,\ldots,x_{2n})$.  Hence

\[
 (V^{\rm an}\cap\Gamma_n,p)_{\rm cl}\simeq\operatorname{Spec}\mathbf C.
                                                                    \tag{2.2}
\]

It follows for every $m\geq0$ that

\[
 J_m(V^{\rm an}\cap\Gamma_n,p)_{\rm cl}=\operatorname{Spec}\mathbf C,
 \qquad
 J_\infty(V^{\rm an}\cap\Gamma_n,p)_{\rm cl}=\operatorname{Spec}\mathbf C.
                                                                    \tag{2.3}
\]

In particular, prolonging the *intersection scheme* cannot manufacture a
classical branch that was absent at order zero.

## 3. The derived excess is an odd line, not a hidden curve

The two smooth embeddings have codimensions $n+1$ and $n$ in a
$2n$-fold.  The cotangent complex of their derived intersection at $p$
is represented by

\[
 [\,N^*_{V/G,p}\oplus N^*_{\Gamma/G,p}\longrightarrow T_p^*G\,]. \tag{3.1}
\]

Condition (1.1) makes the displayed map surjective and gives it a
one-dimensional kernel $L_{\rm exc,p}$.  After the analytic coordinate
change in (2.1), the completed derived local ring is

\[
 \widehat{\mathcal O}_{V\times_G^{\mathbf R}\Gamma,p}
       \simeq \Lambda_{\mathbf C}(\epsilon),
 \qquad |\epsilon|=-1,
 \qquad \mathbf C\epsilon\simeq L_{\rm exc,p}.                 \tag{3.2}
\]

Consequently its classical truncation is still one reduced point.  Derived
jets may prolong the odd class and record obstruction complexes, but their
classical evaluation image cannot be a positive-dimensional subvariety of
$G_n$.  The excess line found in Notes 1453 and 1580 is genuine derived
data; interpreting it as a missing ordinary tangent direction changes its
parity and is invalid.

## 4. Deformation to the normal cone does not create a branch

Apply simultaneous Rees degeneration at $p$.  Its classical special-fibre
intersection is

\[
                         T_pV\cap E=\{0\}.                     \tag{4.1}
\]

The associated graded of (3.2) still contains the same exterior excess
generator, but the classical tangent-cone intersection remains the origin.
Thus deformation to the normal cone makes the one redundant equation
homogeneous; it does not convert that equation into an even parameter.

The same conclusion follows in the quotient coordinates of Note 1587.
There $q:G_n^{\rm an}\to\mathfrak g/E$ sends $V$ immersively to a
hypersurface germ.  The anchored fibre of $q|_V$ is a reduced point.
Replacing the hypersurface by its tangent cone does not change the fact that
the fibre tangent is zero.

## 5. The decisive all-order counterexample

There is nevertheless a positive-dimensional *formal* anchored object over
$\mathbf Q$.  At the algebraic identity of $G_1$, define

\[
 \widehat\gamma:\operatorname{Spf}\mathbf Q[[t]]\longrightarrow
                  \widehat G_{1,(0,1)},
 \qquad a=t,\qquad b=\sum_{k\geq0}{t^k\over k!}.               \tag{5.1}
\]

Every truncation modulo $t^{m+1}$ is a $\mathbf Q$-defined algebraic
$m$-jet, the truncations are compatible, and the formal first integral
$b\exp(-a)$ is exactly $1$.  Hence neither finite-order compatibility nor
the complete inverse system of jets is missing.

Yet (5.1) is not the completion of any positive-dimensional algebraic
subvariety of $G_1$.  In fact the following stronger statement holds.

### Theorem 5.1

If $C$ is an irreducible algebraic curve over $\mathbf C$ and
$s:C\dashrightarrow G_n$ is a rational map such that a nonempty analytic
open subset of $s(C)$ lies in $\Gamma_n$, then $s$ is constant.

### Proof

Pass to the smooth projective normalization $\bar C$.  Write the coordinate
functions as $a_i,b_i\in\mathbf C(\bar C)$, with $b_i\ne0$.  On the given
open set, $b_i=e^{a_i}$, and hence

\[
                              d\log b_i=da_i.                  \tag{5.2}
\]

At a pole of a rational function $b_i$, the logarithmic differential
$d\log b_i$ has at most a simple pole.  If $a_i$ has a pole of order
$r\geq1$, then $da_i$ has a pole of order $r+1\geq2$.  Equation (5.2)
therefore implies that $a_i$ has no poles.  It is constant on the projective
curve, and then so is $b_i$.  This holds for every $i$.  $\square$

Thus an all-order $\mathbf Q$-formal exponential arc exists but has no
algebraization.  This is a minimal counterexample to the inference

\[
 \text{compatible algebraic jets of every order}
 \Longrightarrow
 \text{positive-dimensional algebraic exponential locus}.    \tag{5.3}
\]

Artin approximation does not repair (5.3): it algebraizes solutions of a
finite algebraic system.  The condition $b=e^a$ is precisely the
nonalgebraic infinite system under investigation, and its finite-order
approximants need not come from one algebraic curve.

## 6. Why a Hilbert-family section cannot preserve the anchor

Let $B/\overline{\mathbf Q}$ be a positive-dimensional algebraic parameter
space, let $\mathcal V\subset G_n\times B$ be an algebraic Hilbert family,
and suppose it has an algebraic section $s:B\to G_n$ selecting the proposed
moving exceptional point.  If

\[
                              s(B)^{\rm an}\subset\Gamma_n,    \tag{6.1}
\]

then restriction to every algebraic curve in $B$ and Theorem 5.1 show that
$s$ is constant.  A nonconstant anchored section must therefore be analytic
or formal rather than algebraic.  Its image is Zariski dense in the relevant
weakly-special ambient group, exactly as in Note 1580, so the Hilbert scheme
does not supply an algebraic exceptional locus to which Ax--Schanuel can be
reapplied.

At a fixed generic $p=(a^0,b^0)$, the normalized formal graph is

\[
 a=a^0+t,\qquad b=b^0\exp(t).                                 \tag{6.2}
\]

Its shape has rational Taylor coefficients after normalization, but its
embedding and zero-jet are defined over $\overline{\mathbf Q}(p)$, not over
$\overline{\mathbf Q}$.  Infinitesimal Hilbert deformations containing the
fixed $p$ may form a positive-dimensional linear space, but they do not
move the anchored point.  Allowing it to move requires a section as in
(6.1), which cannot be algebraic unless constant.

This also explains the translation incidence.  The analytic family of
leaves

\[
                         b=c\,e^a                              \tag{6.3}
\]

has identical normalized formal jets for every $c$.  The all-order jet
shape is translation-blind; $c=1$ is zero-jet/global period data, not a
derived or Hilbert-theoretic invariant of the normalized germ.

## 7. Exact remaining bridge

Jet and derived geometry still identify useful canonical data: the excess
line, its higher fundamental forms, and the formal $c=1$ solution.  What
they do not provide is algebraization with arithmetic control.  A successful
bridge must add a theorem of one of the following genuinely stronger forms:

1. an arithmetic algebraization criterion for the formal exponential arc
   using uniform degree and height bounds, not mere compatibility;
2. an algebraic differential equation whose solution space singles out the
   standard $c=1$ period and whose coefficients lie in a fixed number
   field;
3. an adelic slope estimate proving that the nonalgebraizable formal arc
   cannot occur as the selected section of the minimal
   $\overline{\mathbf Q}$-locus.

Without such an input, Hilbert schemes and all jet orders repackage the
isolated anchor but do not promote it to the positive-dimensional branch
already excluded by Note 1579.

The checker `tools/check-derived-jet-algebraization-no-go.py` verifies the
linear excess ledger, compatible rational exponential jets, and the
confluent independence that rules out low-degree algebraic relations.
