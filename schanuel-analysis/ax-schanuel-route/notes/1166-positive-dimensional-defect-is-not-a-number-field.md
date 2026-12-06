# Why the Ax--Schanuel bridge cannot use a fixed number field before specialization

This note makes precise a limitation of the current norm-gate proposal.  It
does not weaken the Ax--Schanuel route; it identifies the point at which the
route must acquire a genuine specialization theorem.

## 1. The defect locus has a function field

Suppose a minimal counterexample has

\[
 r=\operatorname{trdeg}_{\mathbf Q}\mathbf Q(c,\exp c)<m.
\]

Let (W\subseteq \mathbf G_a^m\times\mathbf G_m^m) be the irreducible
algebraic locus of ((c,\exp c)).  Unless (r=0), its coordinate field

\[
 F=\mathbf Qbar(W)=\mathbf Qbar(c,\exp c)
\]

is a finitely generated function field of transcendence degree (r), not a
number field.  In particular, the determinant of a local interpolation
packet is naturally an element of (F), and there is no finite product
formula of the form

\[
 \prod_{\sigma:F\hookrightarrow\mathbf C}|\sigma(\Delta)|.
\]

The fixed-number-field norm gate in Note 1152 is therefore applicable only
after all remaining transcendence parameters have been specialized to
algebraic values.

## 2. Why ordinary specialization is insufficient

Let (t=(t_1,\ldots,t_r)) be a separating transcendence basis of (F), and
write the determinant as a rational function Δ(t).  A specialization

\[
 t\longmapsto a\in\overline{\mathbf Q}^{,r}
\]

is useful only if it simultaneously preserves:

1. the exponential-algebraic incidence equations defining the branch;
2. simplicity of the logarithmic Jacobian;
3. the defect-induced vanishing of the infinite interpolation functional;
4. nonvanishing of the selected stable-boundary minor.

The first condition alone defines a proper subvariety in general, so a
generic algebraic specialization need not remain on the exponential graph.
The Ax--Schanuel inequality controls dimensions of such loci, but does not
produce an algebraic point on a prescribed positive-dimensional component.
Consequently, “take a generic algebraic specialization and apply the norm”
is not a valid inference.

## 3. Correct bridge statement

The required arithmetic input should be stated as a separate specialization
theorem:

> **Defect-preserving specialization theorem.**  Given a minimal
> counterexample locus (W) and a nonzero stable-boundary determinant section
> Δ on (W), there exist an algebraic point (a\in W(\overline{\mathbf Q})),
> a finite extension (K/\mathbf Q), and a branch packet over (a) such that
> the defect annihilation identities, simplicity, and Δ(a)\neq0 all persist,
> with denominator and conjugate analytic bounds uniform in the interpolation
> order.

If this theorem held, Notes 1152 and 1157 would give the arithmetic
contradiction.  Conversely, Ax--Schanuel by itself supplies none of the
existence, persistence, or uniformity clauses in this statement.

## 4. Consequence for the current program

The local Hermite/Ferrers calculations remain relevant: they can certify that
Δ is a nonzero section on the defect locus.  The next mathematical target is
not another raw determinant order, but a specialization mechanism (for
example, a height-controlled algebraic section or a function-field product
formula followed by a defect-preserving specialization).  Until such a
mechanism is proved, the Ax--Schanuel reduction stops at a positive-
dimensional function-field statement and does not imply Schanuel.

## 5. The literal algebraic specialization is impossible

Note 1276 sharpens Section 3.  If an algebraic specialization were also to
preserve the exact incidence `Y=e^X`, Lindemann--Weierstrass would force
every additive coordinate to be zero and every multiplicative coordinate
to be one.  It therefore cannot preserve the linearly independent tuple.
The fixed-number-field option is not merely missing a construction in its
literal form; it must be replaced by a single-transcendental-embedding
estimate or by a genuinely adelic analytic leaf.
