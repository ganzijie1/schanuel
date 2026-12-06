# The matched character peels off a relative logarithm defect

## Status

`EXACT DEFECT LEDGER / LOWER-ARITY REDUCTION / CONJUGATE-FIBRE BARRIER`.

Note 594 leaves a ternary algebraic-irrational cylinder with a primitive
integer character `m` such that

\[
                 Y^m=q\in\overline{\mathbf Q}^{*},
                 \qquad m\cdot V=0.                     \tag{0.1}
\]

This note makes the resulting arity reduction exact.  Complete `m` to an
integer basis and use the corresponding automorphism of
`G_a^3 times G_m^3`.  The first transformed multiplicative coordinate is
the constant `q`; at the selected exponential point the first additive
coordinate is a nonzero branch

\[
                              c=\log q.                  \tag{0.2}
\]

The other two transformed coordinates are not a smaller Schanuel
counterexample.  Minimality forces them to attain equality in the
two-variable Schanuel bound.  The complete ternary defect is exactly the
failure of `c` to contribute one further transcendence degree over that
equality field.

Thus the cylinder branch reduces to a sharply typed relative statement:
a nonzero logarithm of an algebraic number must not be algebraic over a
two-variable equality case that remains rationally independent from it.
Ordinary Ax--Schanuel, Baker's theorem, and the known arity-two Schanuel
inequality do not prove this relative assertion.

## 1. Integral character coordinates

Let

\[
 p=(a,e^a)\in W(\mathbf C),
 \qquad a=(a_1,a_2,a_3),                                \tag{1.1}
\]

be the selected point of a minimal ternary counterexample.  Hence the
coordinates of `a` are linearly independent over `Q` and

\[
 \operatorname {trdeg}_{\mathbf Q}
 \mathbf Q(a,e^a)=2.                                    \tag{1.2}
\]

Choose `M in GL_3(Z)` whose first row is the primitive vector `m`, and put

\[
                         w=Ma,\qquad \eta=(e^a)^M=e^w.   \tag{1.3}
\]

The map

\[
 (x,y)\longmapsto(Mx,y^M)                               \tag{1.4}
\]

is an algebraic group automorphism.  It preserves the exponential graph,
the transcendence degree, and rational linear independence.  Write its
image of `W` as `W'`.

Equation (0.1) gives

\[
                              \eta_1=q                  \tag{1.5}
\]

identically on `W'`, while at the selected point

\[
                              w_1=c,\qquad e^c=q.         \tag{1.6}
\]

The number `c` is nonzero because the three coordinates of `w` are
`Q`-linearly independent.  Lindemann--Weierstrass then implies

\[
                              c\notin\overline{\mathbf Q}.
                                                                  \tag{1.7}
\]

On the cylinder normal form, `w_1=m dot A(b)` is nonconstant by Note 594
and is independent of the ruling parameter because `m dot V=0`.  After a
finite base change one may therefore use `s=w_1` as the cofactor-base
parameter.  The selected fibre is the transcendental fibre `s=c`, not an
arithmetic closed fibre.

## 2. The exact predimension ledger

Put

\[
 K_2=\mathbf Q(w_2,w_3,e^{w_2},e^{w_3}),
 \qquad K_3=K_2(c,q).                                   \tag{2.1}
\]

Minimality of the original counterexample gives Schanuel's inequality in
arity two.  Since `w_2,w_3` are `Q`-linearly independent,

\[
                         \operatorname {trdeg}_{\mathbf Q}K_2\ge2.
                                                                  \tag{2.2}
\]

On the other hand `K_2 subset K_3` and (1.2) gives

\[
                         \operatorname {trdeg}_{\mathbf Q}K_3=2.   \tag{2.3}
\]

Therefore both inequalities are equalities:

\[
 \boxed{
 \operatorname {trdeg}_{\mathbf Q}K_2=2,
 \qquad c\in\overline{K_2}.}                            \tag{2.4}
\]

Here the bar denotes algebraic closure in `C`; the algebraic number `q`
adds no transcendence degree.  Equivalently,

\[
 \delta(w_2,w_3)=0,
 \qquad
 \operatorname {trdeg}(c,q/K_2)=0,
 \qquad
 \operatorname {ldim}_{\mathbf Q}(c/w_2,w_3)=1.         \tag{2.5}
\]

Thus the entire defect `-1` is concentrated in the last relative step.  It
is not a hidden absolute counterexample of arity two.

## 3. The exact remaining relative theorem

The cylinder branch would be eliminated by the following statement.

### Target RLI-2 (relative logarithm independence in an equality field)

Let `u_1,u_2,c in C` be linearly independent over `Q`.  Assume

\[
 e^c\in\overline{\mathbf Q}^{*},
 \qquad
 \operatorname {trdeg}_{\mathbf Q}
 \mathbf Q(u_1,u_2,e^{u_1},e^{u_2})=2.                  \tag{3.1}
\]

Then

\[
 c\notin
 \overline{\mathbf Q(u_1,u_2,e^{u_1},e^{u_2})}.         \tag{3.2}
\]

Target RLI-2 is precisely Schanuel's missing relative contribution for the
triple `(c,u_1,u_2)` after the two-variable equality contribution has been
accounted for.  It is implied by Schanuel in arity three, so invoking it
without an independent proof would be circular.

Baker's theorem does not apply to (3.2): it controls algebraic-coefficient
linear forms in logarithms of algebraic numbers, while `u_1,u_2` and their
exponentials need not be algebraic.  Lindemann--Weierstrass proves only
(1.7).  Algebraic independence of two logarithms of algebraic numbers is
not available either, and the equality field in (3.1) is more general than
a logarithm field.

## 4. Why ordinary Ax--Schanuel stops at the special fibre

In the transformed cylinder, the map

\[
                          W'\longrightarrow\mathbf A^1_s,
 \qquad s=w_1                                             \tag{4.1}
\]

is dominant.  At the selected point the first exponential equation is

\[
                          e^s=q,\qquad s=c.              \tag{4.2}
\]

Its solutions are the discrete fibres

\[
                          s=c+2\pi i k,\qquad k\in\mathbf Z.         \tag{4.3}
\]

The two remaining exponential equations cut the one-dimensional ruling in
the fibre of (4.1).  At the selected branch their common solution is
isolated.  Hence there is no positive-dimensional analytic component to
which functional Ax--Schanuel can be applied.

Applying Ax--Schanuel to the generic functions on the two-dimensional
`(s,t)` parameter space gives the expected functional transcendence.  It
does not prevent transcendence degree from dropping at the single
transcendental value `s=c`.  This is the same arithmetic-specialization
boundary as Target IPS, now with the special parameter explicitly identified
as a logarithm of an algebraic number.

Kirby's exponential-algebraic-closure pregeometry also does not supply
(3.2).  Its weak Schanuel property isolates essential counterexamples inside
`ecl(emptyset)`; replacing that closed base by the empty set in the
predimension inequality is the full Schanuel property itself.

## 5. Galois fibre products do not return an exponential point

Let `k/Q` be a finite Galois field containing the coefficients of the
constant ruling `v` and of a model of the cylinder.  Every conjugate ruling
`sigma(v)` remains in the rational plane `m dot x=0`.  If these conjugates
span that plane, their trace combinations give rational directions on the
restriction-of-scalars product, exactly as in Note 565.

The matched character permits a slightly sharper common base than was
available there: every conjugate component maps to the same character line
by

\[
                        s=m\cdot x,\qquad y^m=\sigma(q).  \tag{5.1}
\]

After restricting to automorphisms fixing `q`, form the fibre product of
the conjugate components over `A^1_s times {q}`.  Its fibre at `s=c` is
nonempty algebraically after the usual finite base changes.  Nevertheless,
the selected data provide only one exponential point, on the identity
factor:

\[
              (x_{\rm id},y_{\rm id})=(a,e^a).            \tag{5.2}
\]

An algebraic point on another factor above `s=c` satisfies the first
equation `e^s=q`, but there is no reason for either of its remaining two
multiplicative coordinates to equal the exponentials of its additive
coordinates.  Those are two additional analytic equations on a
one-dimensional ruling.

Consequently the fibre product rationalizes the collection of ruling
directions but does not produce a point of the product exponential graph.
Taking a norm back to the selected component has one vanishing residual
factor and conjugate unit factors, so its reduced local germ is unchanged.
The matched character improves the description of the common quotient; it
does not solve selected-component conjugate matching.

## 6. Relation to recent exponential-intersection reductions

Recent work reducing strong exponential-algebraic closedness to intersections
with finitely generated graph subgroups having algebraic exponentials uses
Schanuel's conjecture as an explicit hypothesis.  Its algebraic-exponential
subgroup is therefore a useful comparison for (0.1), but its reduction
cannot prove Target RLI-2 without circularity.

Likewise, geometric existence theorems for exponential equations with
dominant additive projection address existence or asymptotic families of
solutions.  They do not give a transcendence-degree lower bound for the
particular isolated solution in (4.2).

## 7. Consequence for the main route

The algebraic-irrational cylinder is now separated into two independent
gates.

1. **Relative logarithm gate:** prove Target RLI-2, preferably using the
   additional circuit geometry rather than as a general statement.
2. **Selected-conjugate gate:** construct exponential points on enough
   coefficient-conjugate factors, or a correspondence returning their
   rational trace directions to the selected component.

The first gate directly eliminates the matched rank-one character branch.
The second would rationalize the ruling and contradict rotundity.  Ordinary
Ax--Schanuel, restriction of scalars, and the current Kummer/Heisenberg
incidences pass neither gate.

## 8. Verdict

`PROVED`: an integral character change transforms the matched cylinder into
one constant algebraic exponential coordinate `q` with additive coordinate
`c=log q` at the selected point.

`PROVED`: the remaining pair is an exact arity-two equality case, and the
ternary defect is exactly the algebraicity of `c` over its exponential
field.

`REDUCED`: the character branch is equivalent to Target RLI-2 together with
the extra algebraic cylinder geometry.

`NOT CLOSED BY AX`: functional Ax--Schanuel controls the generic `(s,t)`
family but not the isolated fibre `s=log q`.

`NOT CLOSED BY GALOIS DESCENT`: conjugate fibre products share the character
coordinate but do not acquire the two remaining exponential equations.
