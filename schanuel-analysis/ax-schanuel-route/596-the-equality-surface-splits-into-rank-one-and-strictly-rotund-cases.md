# The equality surface splits into rank-one and strictly rotund cases

## Status

`EXACT ARITY-TWO DICHOTOMY / RELATIVE-LOGARITHM TARGET REFINED`.

Note 595 transforms the matched irrational cylinder into a nonzero logarithm
`c=log q` of an algebraic number and a rationally independent pair
`u=(u_1,u_2)` satisfying

\[
 \operatorname {trdeg}_{\mathbf Q}
 \mathbf Q(u,e^u)=2,
 \qquad c\in\overline{\mathbf Q(u,e^u)}.                 \tag{0.1}
\]

The two-variable equality locus is not arbitrary.  Every primitive integer
character has image dimension either one or two.  If one has dimension one,
the surface has a saturated rank-one exponential-algebraic quotient.  If
none does, every rank-one quotient has the maximal dimension two; the
surface is free and strictly rotund in every proper quotient.

This gives two disjoint remaining problems.  The first is a relative
specialization problem over a one-variable exponential-algebraic curve.  The
second is an unlikely-intersection problem on a free strictly rotund equality
surface.  Ordinary Ax--Schanuel settles neither at the isolated point, but
the distinction prevents methods for one branch from being incorrectly
claimed for the other.

## 1. The arity-two equality surface

Let `N` be the last two rows of the integral matrix used in Note 595 and set

\[
 V_2=\overline{[N](W)}
      =\operatorname {Zcl}_{\overline{\mathbf Q}}(u,e^u)
      \subset G_2.                                      \tag{1.1}
\]

The matrix `N` has rank two.  Note 408 therefore gives

\[
                         \dim V_2=2                     \tag{1.2}
\]

and says that `W -> V_2` is generically finite.  Thus `(u,e^u)` is the
`Qbar`-generic point of a two-dimensional surface, and the algebraicity of
`c` in (0.1) is also the statement that the character coordinate `s=m dot x`
is an algebraic function on a finite cover of `V_2`.

For a primitive nonzero row `r in Z^2`, put

\[
 d_r=\dim\overline{[r](V_2)}
    =\operatorname {trdeg}_{\mathbf Q}
       \mathbf Q(r\cdot u,e^{r\cdot u}).                 \tag{1.3}
\]

The number `r dot u` is nonzero because `u_1,u_2` are rationally
independent.  Lindemann--Weierstrass gives the arity-one Schanuel inequality,
and hence

\[
                              1\le d_r\le2.              \tag{1.4}
\]

There are exactly two cases.

## 2. Case A: a saturated rank-one quotient

Suppose `d_r=1` for some primitive `r`.  Complete `r` to `R in GL_2(Z)` and
write

\[
                              z=r\cdot u.                \tag{2.1}
\]

Then

\[
 \operatorname {trdeg}_{\mathbf Q}\mathbf Q(z,e^z)=1,
 \qquad \delta(z)=0.                                    \tag{2.2}
\]

The image

\[
 C_r=\operatorname {Zcl}_{\overline{\mathbf Q}}(z,e^z)
       \subset G_1                                      \tag{2.3}
\]

is an algebraic curve whose selected exponential point is generic.  The map
`V_2 -> C_r` has one-dimensional generic fibre.  The total field in (0.1)
has transcendence degree two, so the complementary coordinate contributes
exactly one relative transcendence degree over `Qbar(C_r)`.

This is not automatically a pair of logarithms of algebraic numbers.  The
curve `C_r` can be a general algebraic curve in `G_a times G_m` meeting the
exponential graph at an exponential-algebraic point.  Baker's theorem
handles only the special subcase in which the relevant exponentials are
algebraic.  In general, excluding

\[
                 c\in\overline{\mathbf Q(V_2)}           \tag{2.4}
\]

requires an arithmetic specialization theorem relative to the exponential
curve `C_r`.

The important gain is that this branch has a declared one-dimensional
base.  Any proposed interpolation, normal-function, or period argument must
be tested on that base and must retain the complementary relative
coordinate; a theorem only about the curve `C_r` cannot see the full defect.

## 3. Case B: every rank-one quotient is maximal

Assume instead

\[
                              d_r=2
 \quad\text{for every primitive }r\in\mathbf Z^2.        \tag{3.1}
\]

Then every nontrivial proper exponential-group quotient of `V_2` has
dimension strictly larger than its rank:

\[
                         \dim[r](V_2)=2>1.               \tag{3.2}
\]

This also forces the usual additive and multiplicative freeness.  If
`r dot x` were constant on `V_2`, or if `y^r` were constant, the image
`[r](V_2)` would have dimension at most one, contradicting (3.1).

Thus `V_2` is a free, strictly rotund dimension-two surface in the exact
sense needed for every proper rank-one quotient.  Calling it perfectly
rotund additionally requires the standard Kummer-genericity condition; that
condition is not inferred here.  It can be arranged only after the usual
finite root-cover analysis, and no conclusion below depends on silently
assuming it.

The selected point nevertheless satisfies the extra incidence

\[
 c=\log q\in\overline{\mathbf Q(V_2)},
 \qquad q\in\overline{\mathbf Q}^{*}.                   \tag{3.3}
\]

This is an unlikely-intersection condition between the generic exponential
point of `V_2` and a finite-rank logarithmic graph coordinate.  Proving that
(3.3) is impossible is exactly the strictly rotund branch of Target RLI-2.

## 4. Why the recent SEAC reduction is comparison, not proof

The 2026 reduction from strong exponential-algebraic closedness to dense
intersections with finitely generated graph subgroups having algebraic
exponentials is naturally aligned with (3.3): the point `(c,q)` belongs to
such a rank-one graph subgroup.

Its logical direction is different.  The reduction assumes the generalized
Schanuel property and studies density of nongeneric solutions on perfectly
rotund varieties.  Here the aim is to prove Schanuel by ruling out one
generic point whose field algebraically contains `(c,q)`.  Therefore the
paper identifies the right finite-rank boundary but cannot be imported as
the missing contradiction.

Likewise, exponential-algebraic closedness gives existence or density of
solutions on free rotund varieties.  It does not state that a specified
solution has the transcendence degree predicted by Schanuel.

## 5. Relation with logarithms of algebraic numbers

If the equality surface specializes further so that both `e^{u_1}` and
`e^{u_2}` are algebraic, then (0.1) becomes the next induction step for
algebraic independence of logarithms of algebraic numbers.  Even the
two-variable equality assertion in that pure-toric subcase is the open
algebraic-independence problem for two rationally independent logarithms.

Consequently Target RLI-2 cannot be justified by citing Baker's linear
independence theorem.  Baker proves that a nonzero algebraic-coefficient
linear form in such logarithms is transcendental; it does not prove their
products or general polynomial relations nonzero.  This is the same
boundary encountered by attempts to prove the irrationality of
`log(2)log(3)`.

The circuit branch contains more geometry than the pure-toric subcase, but
any successful proof must use it explicitly.  A statement valid only after
assuming algebraic independence of two logarithms would merely relocate the
original transcendence problem.

## 6. Refined targets

The sole cylinder exception is eliminated by proving both of the following
conditional statements in their respective cases.

### Target RLI-curve

For Case A, a nonzero algebraic logarithm `c` cannot be algebraic over the
function field of the selected generic exponential point on `V_2`, when
`V_2` is a one-dimensional extension of the saturated exponential curve
`C_r` arising from the minimal circuit.

### Target RLI-rotund

For Case B, a free strictly rotund equality surface cannot have a generic
exponential point whose field algebraically contains a nonzero logarithm of
an algebraic number that is rationally independent from its additive
coordinates.

Both targets include the finite-cover and selected-point data of Note 595.
Neither follows from the dimension inequalities alone.

## 7. Verdict

`PROVED`: the pair left by the matched character is the generic exponential
point of a dimension-two equality surface, and the original circuit is
finite over it.

`DICHOTOMY`: either one rank-one quotient is an exponential-algebraic curve,
or every rank-one quotient has maximal dimension and the equality surface is
free and strictly rotund.

`BOUNDARY`: the curve branch needs relative arithmetic specialization; the
strictly rotund branch needs a finite-rank unlikely-intersection theorem
that does not assume Schanuel.

`NOT BAKER`: the pure logarithmic specialization already reaches the open
algebraic-independence boundary behind `log(2)log(3)`.
