# The normalized endpoint cone is cyclic before the pointed leakage map

## 1. Scope

This note computes the finite-cap endpoint complex after the common factor
`x=tw` has been removed.  The computation is exact over any coefficient
algebra on which the three normalized factors are units.

It proves that the source-type endpoint obstruction is cyclic.  It does
**not** prove that its image vanishes in the actual old-row quotient, and
therefore does not prove `C_s subset row(E_s)`.

## 2. The targetwise normalized complex

Let

\[
 \mathcal T_D=\{(a,r,v):0\le r\le a, a+r+2v\le D\}.       \tag{1}
\]

At the terminal target fiber `u=B-1`, a target
`tau=(a,r,v)` has incoming normalized channels

\[
\begin{aligned}
 R&\quad\Longleftrightarrow\quad r\ge1,\\
 H&\quad\Longleftrightarrow\quad v\ge1,\\
 S\text{ from }u=B-2&\quad\Longleftrightarrow\quad a\ge1, r<a.
\end{aligned}                                                \tag{2}
\]

Write `I(tau)` for the available set.  For each target form

\[
 C_1(\tau)=\bigoplus_{c\in I(\tau)}\mathcal A e_{\tau,c},
 \qquad C_0(\tau)=\mathcal A e_\tau,                         \tag{3}
\]

with

\[
 d_1(e_{\tau,c})=U_c e_\tau.                                \tag{4}
\]

Every `U_c` is a unit.  If `I(tau)` is nonempty, choose one channel `c0`
and put in degree two the relations

\[
 U_c e_{\tau,c_0}-U_{c_0}e_{\tau,c},qquad c\ne c_0.        \tag{5}
\]

Equations (4)--(5) give an explicit contraction:

\[
 H_1(C(\tau))=0,qquad H_0(C(\tau))=0                       \tag{6}
\]

whenever `I(tau)` is nonempty.  If it is empty, `H_0` is one free copy of
`A e_tau`.

This targetwise direct-sum description is stronger than a dimension count;
it excludes hidden higher relations in the normalized type complex.

## 3. First take R/H homology

With `S` omitted, a target has no incoming channel exactly when

\[
 r=v=0.                                                     \tag{7}
\]

Therefore

\[
 \boxed{
 H_0(C_{RH})=\bigoplus_{a=0}^{D}\mathcal A e_{(a,0,0)},
 \qquad H_1(C_{RH})=0.}                                    \tag{8}
\]

Targets with `r>=1,v>=1` have both incoming arrows.  Their apparent
`R/H` overlap kernel is exactly the relation (5), so it contributes no
homology.

More explicitly, the ``kernel packet'' recorded in Note 1124 is only

\[
 \ker(d_{1,RH}:C_1\longrightarrow C_0),                    \tag{8a}
\]

the kernel of the binary first boundary.  The complete incoming simplex
also has the second boundary (5), and target by target

\[
 \operatorname {im}d_{2,RH}=\ker d_{1,RH}.                 \tag{8b}
\]

Consequently that packet is not `H_1`.  This distinction is essential:
stopping after the two-arm row map computes a syzygy module, not the
homology of the full cap complex.

## 4. Incoming S is an ordinary path complex

On (8), the incoming `S` arrow from `u=B-2` is

\[
 e_{(a,0,0)}\longmapsto U_S e_{(a+1,0,0)},qquad0\le a<D.   \tag{9}
\]

After rescaling by the unit `U_S`, this is the ordinary length-`D` path

\[
 e_0\longrightarrow e_1\longrightarrow\cdots
 \longrightarrow e_D.                                     \tag{10}
\]

The map from the first `D` vertices to the last `D` vertices is injective,
and its cokernel is the initial vertex.  Hence the endpoint mapping cone has

\[
 \boxed{
 H_0(C_{\partial})=\mathcal A e_{(0,0,0)},
 \qquad H_1(C_{\partial})=0.}                              \tag{11}
\]

Equivalently, using all incoming channels at once, every target except
`(0,0,0)` has a nonempty incoming set in (2).  The targetwise contractions
(5) give (11) directly.

## 5. No normalized higher differential or extension

There is no spectral-sequence ambiguity in (11).  The `R/H` complex and
the full incoming complex split as direct sums indexed by their targets,
and (5) is an explicit contraction on every non-root summand.  Taking
`R/H` homology first merely exposes the path (10); it does not discard a
higher connecting map.

The statement remains valid with the full normalized unit series, not only
their constants, provided those units act on the chosen successor-closed
finite coefficient module.  The contractions use `U_c^(-1)` targetwise.

This conclusion does not extend across multiplication by the common
nonunit `x` without an endpoint correction.

## 6. Restoring x and the pointed leakage map

On the finite Newton source truncation,

\[
 \operatorname {Ann}(x)\supseteq
 \mathbb Q T^{B-1}                                        \tag{12}
\]

(with equality in the one-variable `T` factor).  For the `x`-divisible
adjacent-cap packets used by the descent, the normalized contraction is
unique only modulo this terminal annihilator.  Combining (11)--(12), every
finite-cap ambiguity factors through the single cyclic module

\[
 \boxed{
 \operatorname {Ann}(x)\,e_{B-1,0,0,0}.}                   \tag{13}
\]

Thus the finite endpoint does not create an independent obstruction for
every honest source type.  All type directions reduce to one terminal root
before the old-row quotient is taken.

Let `Eval_s` be the actual evaluation into the finite source matrix and let
`rho_A` be reduction by the chosen old pivot minor.  The only possible
endpoint leakage is the image

\[
 \boxed{
 \mathcal L_s=
 \rho_A\operatorname {Eval}_s
 \bigl(\operatorname {Ann}(x)e_{B-1,0,0,0}\bigr).}          \tag{14}
\]

This is precisely the cyclic leakage module tested by pointed QRSB: its
vanishing means the terminal source functional reduces into the already
completed source prefix; a nonzero image produces an early Schur column.

Equation (14) shows that the cap truncation introduces no *larger*
source-type obstruction than pointed QRSB.  It does not show that
`L_s=0`.  Establishing that the actual cascade-to-intermediate evaluation
diagram factors through (14), and that its generator is absorbed by
`row(E_s)`, remains the pointed-QRSB/JNB step.

## 7. Relation to actual common-row containment

The normalized cone supplies the upper-left part of the required diagram:

\[
 C_{\partial}
 \longrightarrow \text{finite source module}
 \xrightarrow{\rho_A}\text{old-row Schur quotient}.        \tag{15}
\]

To deduce `C_s subset row(E_s)`, one still needs a commuting right-hand
square identifying the transpose of (15) with the actual cascade rows and
the selected intermediate Ferrers rows.  Notes 1121--1122 check the formal
row path and the `(q,d)` cutoffs, but not the vanishing of (14).  Therefore
the containment conclusion remains conditional.

## 8. Verification

Run

```text
python tools/check-global-endpoint-cap-cone.py 1 2 3 4 5 6 7 8
```

The checker constructs the exact rational `R/H` and full incoming
complexes, verifies all degree-two relations, computes `H_0,H_1`, checks
the pure-`a` basis (8), and verifies the rank-`D` path map (9).  This is an
all-order combinatorial proof accompanied by finite matrix audits; it does
not numerically certify the actual old-row image (14).

## 9. Correction to Notes 1124--1125

Note 1124's normalized `R/H` kernel remains a correct description of the
binary map `d_1`, but it must not be promoted to homology after the full
degree-two Koszul boundaries are installed: (8b) kills every such class.

Accordingly, the two-local-homology-arm interpretation in Note 1125 is
invalid.  In particular, its classes `kappa_(a,r,v)`, their `S` paths, and
the second endpoint arm in equations (4), (7), and (12)--(15) do not
survive in normalized/type associated-graded homology.  The numerical
identity counted there may still be useful combinatorics, but it gives no
RCI upper bound through that complex.  Any genuine second arm would have
to arise only after restoring the common nonunit `x` and applying actual
evaluation/old-row reduction.  At present that information is exactly the
single pointed leakage module (14), not an additional normalized homology
family.
