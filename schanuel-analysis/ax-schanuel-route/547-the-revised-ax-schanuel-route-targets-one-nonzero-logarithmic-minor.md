# The revised Ax--Schanuel route targets one nonzero logarithmic minor

## Status

`MASTER REDUCTION / VERIFIED GEOMETRIC INPUT / ARITHMETIC COMPARISON OPEN`.
The multiplicity audits of Notes 544--546 change the organization of the
proof, but not the minimal-circuit conclusion.  A hypothetical minimal
Schanuel counterexample supplies a `Qbar`-generic isolated exponential point
on a defect-one circuit.  Genericity and the logarithmic first integrals make
that residual simple.  Hence the proof should select one nonzero maximal
minor of the actual logarithmic Jacobian and force that same minor to vanish.

Auxiliary theta multiplicity, two simple roots, or a large module fibre is
not the endpoint.  Multilevel theta lifting and interpolation are useful only
after an exact comparison identifies their determinant or Schur complement
with the selected circuit minor.

## 1. Verified geometric reduction

Assume Schanuel fails and choose a `Q`-linearly independent counterexample
`a=(a_1,...,a_n)` of minimal arity.  Put

\[
 p=(a,e^a),\qquad
 W=\operatorname {Zcl}_{\overline{\mathbf Q}}(p),
 \qquad d=\dim W=n-1.                                  \tag{1.1}
\]

The established reductions give:

1. `p` is a `Qbar`-generic smooth point of `W`;
2. the germ of `W cap Gamma_exp` at `p` is isolated;
3. `W` is properly rotund under every integer quotient of rank below `n`;
4. the forms
   \[
   \omega_i=dy_i/y_i-dx_i
   \]
   have rank `d` over `K=Qbar(W)`; and
5. the normalized residual ideal in `K[[t_1,...,t_d]]` is the maximal ideal.

Items 4--5 are not multiplicity consequences of Ax--Schanuel.  By Notes 544
and 545, a rank defect at the generic point persists on an open neighborhood;
the first integrals `y_i exp(-x_i)` would then give a positive-dimensional
exponential fibre, contradicting item 2.

Choose an algebraic local frame for `Omega^1_(K/Qbar)`.  Some `d x d` minor

\[
 M_I=\det(\omega_i)_{i\in I} \in K^*                 \tag{1.2}
\]

is nonzero.  It is enough to force this declared minor to be zero.

## 2. Fixed-place all-level exit

Let `S` be a normal arithmetic model of `K`, let `v` be a height-one place,
and clear the fixed poles of `M_I`.  The strongest sufficient arithmetic
theorem is the following.

### Target FP (fixed-place theta comparison)

For arbitrarily large levels `N`, construct in one fixed completion `K_v`
an interpolation determinant `Delta_(N,I)` and a factor `u_(N,I)` such that

\[
 \Delta_{N,I}=u_{N,I}M_I,                              \tag{2.1}
\]

\[
 \sup_N |v(u_{N,I})|<\infty,
 \qquad v(\Delta_{N,I})\longrightarrow\infty.          \tag{2.2}
\]

If `M_I` were nonzero, (2.1) would make its fixed valuation equal to
`v(Delta_(N,I))-v(u_(N,I))`, which is unbounded by (2.2).  This is impossible.
Thus Target FP contradicts (1.2) directly.

The determinant may grow in size with `N`, but its Schur complement after
unit row and column blocks must remain the same `M_I`.  Replacing `M_I` by a
different Fitting ideal, spectral root, or vertical extension at each level
does not satisfy the target.

## 3. Global product-formula exit

If the determinants cannot be normalized to one fixed minor at one place,
one can instead seek a global zero estimate.

### Target PF (polarized function-field interpolation)

Construct algebraic determinants `Delta_(N,I)` on one normal polarized
arithmetic model of `K` such that:

1. theta/Frobenius lifting gives a distinguished-place valuation lower
   bound `L_N`;
2. interpolation gives a bound `H_N` for denominators, every other
   divisorial valuation, and all archimedean metrics;
3. `L_N>H_N` for some `N`; and
4. a unit complementary block identifies
   \[
   \Delta_{N,I}=u_{N,I}M_I,\qquad u_{N,I}\ne0.          \tag{3.1}
   \]

The polarized product formula forces `Delta_(N,I)=0`; equation (3.1) then
forces `M_I=0`, contradicting (1.2).

An ordinary number-field product formula is insufficient because `K` has
positive transcendence degree.  A number-field specialization is acceptable
only if it preserves the selected nonzero minor, (3.1), and all height and
valuation bounds.

## 4. Exact division of labor

The combined method has four typed components.

1. **Ax--Schanuel and minimality:** produce the defect-one, properly rotund,
   isolated generic circuit.
2. **Logarithmic foliation:** prove `M_I` is nonzero and `I_exp=m`.
3. **Multilevel theta lifting:** produce the increasing finite-place
   valuation in (2.2), or the lower bound `L_N` in Target PF.
4. **Interpolation determinant:** construct the unit-cofactor/Schur
   factorization to the actual `M_I`, and in Target PF control all remaining
   heights.

This division explains the earlier no-go results.  Hasse jets can normalize
factorials and expose a Schur complement, but do not create horizontal
multiplicity.  Bocksteins retain extension data, but do not inject a
length-two object into a reduced point.  Fitting ideals recognize module
fibres, but do not identify the scalar logarithmic minor.

## 5. Consequence for the current `Q=7,p=59` packet

Notes 539--540 certify the canonical quotient coefficients, and the packet
has a verified simple Mahler root.  These are valid local arithmetic inputs.
They do not yet instantiate either Target FP or Target PF because no map has
been constructed from the moving circuit cofactor line

\[
 \ker\bigl(K^n\longrightarrow\Omega^1_{K/\overline{\mathbf Q}}\bigr)
\]

to the Katz/theta lattice.  The complete isogeny map, level-14 transport,
and theta jets would finish the external packet, but still would not supply
this comparison.

Therefore the next conceptual gate precedes more packet computation:

\[
 \boxed{\text{construct an integral mixed cofactor--theta comparison whose
 Schur complement is }M_I.}                              \tag{5.1}
\]

Only after (5.1) is defined does it become meaningful to test whether the
verified 59-adic lift yields the unbounded valuation required by Target FP.

## 6. Acceptance checklist

A claimed completion of the arithmetic bridge must exhibit all of:

1. one declared nonzero circuit minor `M_I` over `K`;
2. one common normal arithmetic model and integral lattice;
3. an exact matrix identity or Schur-complement factorization involving
   `M_I`, not only equality of numerical lengths;
4. bounded comparison-factor valuation for Target FP, or complete polarized
   height control for Target PF;
5. an unbounded same-place valuation or a strict product-formula surplus;
6. compatibility with the selected exponential sheet.

Failure of item 3 is the present main obstruction.  Items 4--5 cannot repair
an external theta determinant that has never been identified with the
circuit logarithmic Jacobian.
