# The Heisenberg K2 variation does not descend the wedge

## Status

`EXPLICIT MIXED-TATE CALCULATION / INF-W GATE 0 AND GATE 4 FAILURE`.
Let `U` be the common open curve of Note 577 and let `Y,Z` be algebraic
units. The rational depth-two Heisenberg variation attached to their two
Kummer classes has an algebraic rank-four de Rham model. Its first filtered
connection quotient sees only `dlog Y` and `dlog Z`. The regulator form

\[
             \log Y\,d\log Z-\log Z\,d\log Y              \tag{0.1}
\]

appears only after locally splitting the middle Kummer extensions; it is a
secondary central coefficient, not a component of an ordinary
Pearlstein--Schnell infinitesimal invariant.

This distinction survives the weight audit. The Heisenberg fibre has Tate
weights `0,-2,-4`, whereas the global base regulator in
`H^1(U,Q(2))` has weights `-3,-2`. Neither is a pure weight-`-1`
coefficient. The open mixed-weight constructibility proposition of Note 588
can be applied to an actual strict extension, but it does not change what
the filtered connection quotient contains.

For the antisymmetric symbol of Note 577, branch changes of the secondary
coefficient are exactly the changes of the chosen Kummer splittings. Any
coherent quotient which kills all of those changes kills the central
one-form generically on a curve. Therefore the natural universal
K2/Heisenberg object fails INF-W Gate 4, in addition to not satisfying the
original Pearlstein--Schnell weight hypothesis in Gate 0.

## 1. The pulled-back rank-four connection

Put

\[
              \alpha=d\log Y,\qquad \beta=d\log Z.         \tag{1.1}
\]

On the trivial algebraic bundle with ordered frame

\[
                         (e_0,e_Y,e_Z,e_C)                  \tag{1.2}
\]

define

\[
 \begin{aligned}
 \nabla e_C&=0,\\
 \nabla e_Y&=\beta e_C,\\
 \nabla e_Z&=-\alpha e_C,\\
 \nabla e_0&=\frac12(\alpha e_Y+\beta e_Z).
 \end{aligned}                                             \tag{1.3}
\]

Thus, with the convention `nabla e_j=sum_i e_i Omega_ij`, the connection
matrix is

\[
 \Omega=
 \begin{pmatrix}
 0&0&0&0\\
 \alpha/2&0&0&0\\
 \beta/2&0&0&0\\
 0&\beta&-\alpha&0
 \end{pmatrix}.                                             \tag{1.4}
\]

The factor `1/2` matches the rational antisymmetrization in Note 577; it can
be removed by a rational rescaling of the top frame. Direct calculation gives

\[
                      \nabla^2e_0=-\alpha\wedge\beta\,e_C. \tag{1.5}
\]

Since `U` is a curve, (1.5) vanishes. Equation (1.3) is therefore the
pulled-back flat Heisenberg connection. On a higher-dimensional base the
displayed matrix by itself is not flat; a universal model needs its central
connection correction. Nothing below uses such a higher-dimensional model.

The weight filtration is

\[
 \begin{aligned}
 W_{-4}&=\mathcal O e_C,\\
 W_{-2}&=\mathcal O e_C\oplus\mathcal O e_Y\oplus\mathcal O e_Z,\\
 W_0&=\mathcal V,
 \end{aligned}                                             \tag{1.6}
\]

and the Hodge filtration in this algebraic frame is

\[
 \begin{aligned}
 F^0&=\mathcal O e_0,\\
 F^{-1}&=\mathcal O e_0\oplus\mathcal O e_Y\oplus\mathcal O e_Z,\\
 F^{-2}&=\mathcal V.
 \end{aligned}                                             \tag{1.7}
\]

The graded pieces are `Q(0)`, two copies of `Q(1)`, and `Q(2)`.
Equations (1.3) preserve `W` and satisfy Griffiths transversality for (1.7).
Together with the rational Heisenberg Betti local system, they give the
standard rational mixed-Tate variation pulled back by `(Y,Z)`. Integral
normalizations retain the familiar central `1/2` issue; this note uses
rational coefficients throughout.

## 2. The regulator is a secondary coefficient

On a simply connected analytic open choose

\[
                         \ell=\log Y,\qquad z=\log Z.       \tag{2.1}
\]

The two middle flat splittings are

\[
                  e_Y^f=e_Y-z e_C,
                  \qquad e_Z^f=e_Z+\ell e_C.               \tag{2.2}
\]

Indeed both have zero covariant derivative. Substitution into the last line
of (1.3) gives

\[
 \nabla e_0=\frac12\alpha e_Y^f+\frac12\beta e_Z^f
       -\frac12(\ell\beta-z\alpha)e_C.                     \tag{2.3}
\]

Thus the central coefficient is `-S(Y,Z)/2`, where

\[
                   S(Y,Z)=\ell\,d\log Z-z\,d\log Y.        \tag{2.4}
\]

The connection (1.3) is algebraic and branch-independent. The logarithms
in (2.3) enter only because (2.2) is a local analytic splitting of the two
Kummer extensions. Consequently (2.4) is secondary extension data. It is
not an algebraic entry of the connection in the Hodge frame.

For two indexed pairs, antisymmetrization gives exactly Note 577's form

\[
 S_{ij}=\ell_i dz_j-z_jd\ell_i-\ell_jdz_i+z_id\ell_j.      \tag{2.5}
\]

With `F_ij=z_j ell_i-z_i ell_j`,

\[
 \frac12(S_{ij}+dF_{ij})
 =D_{ij}:=\ell_i dz_j-\ell_jdz_i.                          \tag{2.6}
\]

Under `dz_k=V_k nu`, the algebraic correction of Note 577 gives

\[
                         D_{ij}+C_{ij}=-R_{ij}\nu.          \tag{2.7}
\]

Equations (2.3)--(2.7) explain both the exact success and the categorical
limitation of the regulator identity: it computes a secondary coefficient
after a splitting, not a first filtered derivative in an algebraic Hodge
frame.

## 3. The first infinitesimal-invariant quotient

Regard (1.6) as the one-step extension

\[
 0\longrightarrow H:=W_{-2}\mathcal V
 \longrightarrow\mathcal V\longrightarrow\mathbf Q(0)
 \longrightarrow0.                                        \tag{3.1}
\]

The kernel `H` is mixed of weights `-2,-4`, so (3.1) is not the ordinary
normal function of Pearlstein--Schnell, whose kernel is polarizable and pure
of weight `-1`. It may nevertheless be inserted into Proposition 2.1 of
Note 588 when the stated strict algebraic hypotheses hold.

The decisive calculation is

\[
                              F^0H=0.                       \tag{3.2}
\]

Therefore the Pearlstein--Schnell-type first quotient has no Hodge gauge:
for a tangent vector `delta`, its representative is simply

\[
 [\nabla_\delta e_0]
 =\frac12\bigl(\alpha(\delta)e_Y+\beta(\delta)e_Z\bigr).
                                                               \tag{3.3}
\]

There is no `e_C` coefficient in (3.3). Passing to the first weight quotient
`V/W_{-4}` records only the two Kummer derivatives `(alpha,beta)`. The lower
extension records the reverse central incidences `(beta,-alpha)`. Neither
one records (2.4). The central regulator is their Yoneda/depth-two
interaction after a middle splitting.

Calling (3.1) an ordinary normal function would hide two errors at once: its
kernel is mixed rather than pure, and its Tate weights are even rather than
`-1`. A direct one-step connection whose derivative were (2.4) would contain
logarithms in its algebraic connection matrix and would fail branch descent;
the Heisenberg variation avoids that failure precisely by storing (2.4) as
secondary data.

## 4. The separate weights `-3,-2`

The Tate weights in (1.6) are fibre weights of the unipotent Heisenberg
variation. They must not be identified with the weights of the global
regulator class. For the open curve,

\[
 H^1(U,\mathbf Q(2))
 \quad\hbox{has weights}\quad -3,-2,                       \tag{4.1}
\]

as computed in Note 581. The `-3` part is interior cohomology and the `-2`
part is boundary cohomology. Taking cohomology of a variation shifts and
mixes weights; it does not turn (1.6) into a pure coefficient variation on
`U`.

If a genuinely relative construction supplied an extension of `Q(0)` by a
graded-polarizable coefficient `H_rel` with weights `-3,-2`, it would still
be outside the original Pearlstein--Schnell theorem. Proposition 2.1 of
Note 588 would prove open constructibility only after all strict filtered
algebraic extension data had been supplied. For the Hodge types occurring in
`H^1(U,Q(2))`, one again has

\[
                              F^0H_{rel}=0.                 \tag{4.2}
\]

Thus its first derivative would have no `nabla F^0` ambiguity. Weight alone
does not prevent such a new extension from having a desired derivative, but
the absolute base `K_2` class does not construct it by Notes 583 and 587,
and the explicit Heisenberg extension (3.1) has derivative (3.3), not
`R_ij nu`.

There is also no formal Tate twist that repairs this. Twisting a weight
`-3` coefficient to weight `-1` simultaneously twists the quotient
`Q(0)` and changes the extension problem. A valid Gate 0 solution requires
an actual pure weight-`-1` subquotient and pushout, or the proved mixed-weight
open construction of Note 588 with its hypotheses.

## 5. Branch changes are changes of middle splitting

Let `tau=2 pi i` and change branches by

\[
                  \ell\mapsto\ell+\tau m,
                  \qquad z\mapsto z+\tau n.                \tag{5.1}
\]

Then

\[
 \begin{aligned}
 e_Y^f&\mapsto e_Y^f-\tau n e_C,\\
 e_Z^f&\mapsto e_Z^f+\tau m e_C,
 \end{aligned}                                             \tag{5.2}
\]

and

\[
                  \Delta S=\tau(m\beta-n\alpha).           \tag{5.3}
\]

Equation (5.3) is exactly the change in the central coefficient induced by
the rechoice (5.2). It is not an element of `nabla F^0H`, because (3.2)
gives

\[
                              \nabla F^0H=0.                \tag{5.4}
\]

More fundamentally, the first quotient (3.3) never contained `S`.

For the antisymmetric, exact-gauged form, changes of the `Y` branches give

\[
 \Delta D_{ij}=\tau(m_i dz_j-m_jdz_i)
 =\tau(m_iV_j-m_jV_i)\nu=-\Delta R_{ij}\nu.                \tag{5.5}
\]

Thus (2.7) remains a correct branchwise identity, but neither side is a
single-valued scalar coefficient. Equation (5.5) is splitting dependence,
not a hidden `F^0` gauge.

## 6. Why a secondary coherent quotient also fails

One might define a second invariant by quotienting the central one-form by
all changes caused by middle splittings. In the one-pair model, descent then
requires the quotient morphism to kill both `alpha` and `beta`, because
(5.3) allows their integral linear combinations. Any morphism of coherent
`O_U`-modules killing those sections kills the `O_U`-submodule

\[
                    \mathcal O_U\alpha+\mathcal O_U\beta.  \tag{6.1}
\]

At the generic point of a curve, `Omega_U^1` is one-dimensional. If either
unit is nonconstant, (6.1) equals `Omega_U^1` generically. Hence the
splitting-invariant central quotient is generically zero and kills (2.4)
along with its branch changes.

The same conclusion holds for (5.5). Under logarithmic integrability all
changes are multiples of `nu`; as soon as one coefficient
`m_iV_j-m_jV_i` is generically nonzero, their coherent span is the entire
line `O_U nu`. A quotient that kills every overlap term therefore cannot
retain `R_ij nu` as a generically nonzero section.

This does not prove that no enriched arithmetic construction can exist. A
fixed Betti framing, a constrained sublattice, or a new relative cycle could
add data which does not quotient by the full coherent span. Such data are
not supplied by the universal Heisenberg variation and would have to pass
the arithmetic and weight gates independently.

## 7. Decision for INF-W

For the natural pulled-back K2/Heisenberg mixed-Tate variation:

1. **Gate 0 fails as an invocation of Pearlstein--Schnell.** Its coefficient
   is mixed of weights `-2,-4`, not pure of weight `-1`; the global regulator
   coefficient has weights `-3,-2`, also not pure weight `-1`.
2. **The open generalization does not recover the wedge.** Applying Note
   588, Proposition 2.1, gives the first derivative (3.3), containing only
   `dlog Y,dlog Z`.
3. **Gate 4 fails.** The desired regulator form is secondary and changes by
   (5.3) or (5.5), while `nabla F^0H=0`.
4. **Quotienting harder is fatal on a curve.** The coherent quotient needed
   to kill all splitting changes is generically zero on the central
   one-form line.

Therefore the universal Heisenberg construction cannot provide the section
`q_N=R_ij u` required by Note 588. The remaining positive target is not a
different coordinate on the same object, but a genuinely relative higher
cycle or framed arithmetic extension whose first filtered derivative is
already `-R_ij nu` before any logarithmic splitting.

## 8. Verdict

`COMPUTED`: the algebraic rank-four connection, weight filtration, Hodge
filtration, and all branch changes are explicit in (1.3)--(1.7) and
(5.1)--(5.5).

`DEPTH DISTINCTION`: the ordinary first filtered quotient is (3.3); the
K2 regulator is the secondary central coefficient (2.3).

`WEIGHT DISTINCTION`: Heisenberg fibre weights `0,-2,-4` and regulator
cohomology weights `-3,-2` are different constructions, and neither meets
the original pure weight-`-1` hypothesis.

`NEGATIVE FOR THE NATURAL OBJECT`: branch descent is not `nabla F^0` descent,
and the coherent secondary quotient that kills every branch change also
kills the desired central coefficient generically.
