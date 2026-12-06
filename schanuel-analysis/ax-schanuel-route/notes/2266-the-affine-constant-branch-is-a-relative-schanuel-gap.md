# Historical audit: the affine-constant branch looked like a relative gap

**Superseded by Note 2282.** The relative inequality discussed below does
not follow by simply adding lower-arity Schanuel inequalities. However, a
second application of differential Ax--Schanuel inside the generic fibre of
the constant-block projection eliminates the branch without needing that
relative inequality.

Let `a` be a minimal counterexample of arity `n`, and let `W` be the
`Qbar`-locus of `(a,e^a)`. Then `dim W=n-1`.

Suppose a positive-dimensional analytic germ of the exponential graph
through `(a,e^a)` is contained in `W`. Differential Ax--Schanuel implies
that the varying logarithmic coordinates cannot have full rational rank:
after an integral change of coordinates there is a nonzero `m in Z^n` and
a complex constant `c` such that
\[
 m\cdot z=c
\]
along the germ. At the selected point, `c=m dot a`.

This does **not** reduce formally to the homogeneous relation `m dot z=0`.
The constant `c` is generally transcendental, and the affine hyperplane is
not generally defined over `Qbar`. Write the transformed tuple as `(b,c)`,
where `b` has length `n-1`. Minimality gives only
\[
 \operatorname {trdeg}_{\mathbb Q}\mathbb Q(b,e^b)\ge n-1.
\]
Since the full tuple is a defect-one counterexample, equality may hold and
`c,e^c` may be algebraic over `Qbar(b,e^b)`. Schanuel for the one-element
tuple `(c)` does not rule out that relative algebraic dependence. In
particular, the two lower-arity inequalities cannot simply be added.

The missing statement is a relative form such as
\[
 \operatorname {trdeg}_{\mathbb Q(b,e^b)}
 \mathbb Q(b,e^b,c,e^c)\ge1
\]
whenever `c` is rationally independent from `b`. This is already a genuine
Schanuel-type assertion over a transcendental base; it is not supplied by
differential Ax--Schanuel because `c` lies in the differential constant
field.

Therefore the current main route has two distinct arithmetic gaps, not one:

1. **Affine-constant gap:** exclude positive-dimensional exceptional germs
   whose rational relation has a transcendental constant.
2. **Isolated Tate gap:** once the germ is isolated, propagate its algebraic
   relations to the finite period grid.

AJR addresses only the second. A valid global closure theorem must either
prove the relative inequality above, or construct one arithmetic period
principle that handles both the affine constant and isolated Tate cases.
Calling lower-arity induction alone is insufficient.
