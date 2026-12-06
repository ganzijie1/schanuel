# The cofactor support function descends but not arithmetically

## Status

`LOCAL SUPPORT-FUNCTION THEOREM / NONDEGENERATE BASE HESSIAN / ARITHMETIC
BARRIER`.  Notes 558--559 show that a non-big cofactor map has affine
relative-nullity fibres and, on a further positive-dimensional algebraic
subfibre, fixed toric coordinates.  This sharpens the quadratic carrier of
Note 440, but it does not turn that carrier into a number-field evaluation.

Put

\[
 h=\log y-x,\qquad Q=c\mathbin\cdot h,
\]

on the selected logarithmic sheet, where a projective chart fixes a
representative `c` of the cofactor line.  If

\[
 q=\dim\overline{\kappa_W(W)},\qquad r=n-1-q,
\]

then locally on the constant-rank locus

\[
                         \boxed{Q=S\circ\kappa_W}.                  \tag{0.1}
\]

Here `S` is a holomorphic support function on the `q`-dimensional cofactor
image.  At the selected point its Hessian has rank exactly `q`.  Thus for
`q=1`, `S` has an exact double zero.  Nevertheless `S` remains a
branch-dependent logarithmic period, the center `kappa_W(p)` is generic
and transcendental, and no algebraic norm sees its selected-sheet zero.

## 1. Descent along the relative-nullity fibres

On the residual immersion `h:W -> C^n`, the relation

\[
                         c\mathbin\cdot dh=0                         \tag{1.1}
\]

says that `c` is the normal line of the immersed hypersurface `h(W)`.
Choose a projective chart and normalize `c` there.  On a fibre of
`kappa_W`, the normalized vector `c` is constant, and hence

\[
                         dQ=dc\mathbin\cdot h=0.                     \tag{1.2}
\]

Therefore `Q` is constant on every connected local cofactor fibre.  The
constant-rank theorem gives the local factorization (0.1).

This is also visible from Note 558: a generic fibre maps under `h` to an
open subset of an affine `r`-plane whose tangent space is annihilated by
the fixed normal `c`.  The scalar `c dot h` is its affine support value.

The factorization is local and depends on both the logarithmic branch and
the normalization of `c`.  Under

\[
                         h\longmapsto h+2\pi i m
\]

it changes by `2 pi i c dot m`.  Hence (0.1) is not a descent in the
category of algebraic functions or number-field lattices.

## 2. Exact Hessian on the cofactor base

At the selected point `p`, one has `h(p)=0`, so

\[
                         Q(p)=0,\qquad dQ(p)=0.                       \tag{2.1}
\]

The Hessian is the symmetric second fundamental form

\[
                         B(v,w)=dc(v)\mathbin\cdot dh(w).             \tag{2.2}
\]

Because `dh` is an immersion, the kernel of `B` is precisely the relative
nullity space, equivalently the kernel of `d kappa_W`, on the generic
constant-rank locus.  Its dimension is `r`, and therefore

\[
                         \operatorname {rank}B=(n-1)-r=q.             \tag{2.3}
\]

Since `B` kills the vertical tangent space, it descends to the Hessian of
`S` on the cofactor base.  Equation (2.3) proves that this Hessian is
nondegenerate.  The holomorphic Morse lemma consequently puts it locally
in the form

\[
                         S(u)=u_1^2+\cdots+u_q^2                       \tag{2.4}
\]

after an analytic coordinate change and multiplication by a unit.  In
particular, when `q=1`, the selected zero has exact order two.

This strengthens Note 440 from the existence of one nonzero quadratic
direction to the exact rank on the cofactor image.  It does not increase
the contact order: the support function is a Morse quadratic, not a source
of superquadratic tangency.

## 3. Why the low-dimensional support function is still not arithmetic

The selected point `p` is the generic point of `W` over `Qbar`.  Since
`kappa_W` dominates its image, `b_0=kappa_W(p)` is the generic point of the
positive-dimensional cofactor image.  Thus `b_0` is not a closed algebraic
point.

Intersecting `W` with algebraic hyperplanes gives an algebraic curve or
multisection over a curve in the cofactor image.  Along such a multisection,
`x_i`, `y_i`, and `c_i` are algebraic functions, but

\[
                   S(t)=\sum_i c_i(t)\bigl(\log y_i(t)-x_i(t)\bigr)   \tag{3.1}
\]

is still a logarithmic period.  At an algebraic specialization it is a
moving linear form in logarithms of algebraic numbers, not an algebraic
number.  Its other branches differ by the additive monodromy in Section 1.
Consequently neither the circuit norm nor a product formula converts the
double zero at `b_0` into an algebraic lower-bound contradiction.

Even in the most favourable one-parameter model, granting approximants of
height `H` with distance `O(H^-2)` would give only

\[
                         |S(t)|=O(H^{-4}).                            \tag{3.2}
\]

Known lower bounds for a moving linear form with several logarithms and
heights `O(log H)` are of the much weaker shape

\[
                         \exp\{-C(\log H)^A\},\qquad A>1,             \tag{3.3}
\]

which is smaller than the right side of (3.2) for large `H`.  Thus the
quadratic zero plus ordinary Diophantine approximation does not contradict
known logarithmic-form estimates.  An interpolation family is still
necessary.

## 4. Interaction with theta lifting and interpolation determinants

There are two natural ways to insert `S` or `Q` into a determinant, and
both reproduce already identified barriers.

1. Multiplying an exact determinant identity by `Q^m` makes `Q^m` a common
   comparison factor.  Note 556 shows that its divisor cancels from the
   normalized product-formula ledger; it supplies no positive theta density.
2. Taking complete jets of the Gauss-pullback theta block puts derivatives
   of `Q` and the second fundamental form in off-diagonal blocks.  Note 474
   proves that the determinant remains a power of the original diagonal
   minor.  The quadratic Hessian gives rank, but no new primitive Smith
   slope.

The holomorphic Morse normal form (2.4) also shows why repeated powers do
not create a hidden multiplicity source.  They are powers of one quadratic
equation.  In one variable they give order `2m`; in several variables they
do not generate the full jet simplex.  Rees/Macaulay completion restores
the missing rank but, by Note 442, is primitive after saturation.

## 5. Revised use of the support function

The support function remains useful as a geometric diagnostic:

* it packages the exact rank of the moving cofactor Hessian;
* it separates the `q` moving normal directions from the `r` affine
  relative-nullity directions; and
* it supplies an intrinsic quadratic symbol on every transverse cofactor
  slice.

It cannot by itself provide the arithmetic bridge.  A successful theorem
must add one of the following genuinely new inputs:

1. an algebraic or adelic period object whose selected realization is `S`
   and whose finite-place lattice is not gauge split;
2. a residual-dependent congruence on the circuit minor itself, rather than
   a common multiplier; or
3. arithmetic rationalization of the additive ruling from Note 559, which
   would eliminate the non-big branch before interpolation is needed.

## 6. Verdict

`PROVED`: `Q` descends holomorphically to the cofactor image and has a
nondegenerate rank-`q` Hessian there; for `q=1` its zero is exactly double.

`NOT OBTAINED`: algebraic descent, a number-field norm, positive primitive
Smith slope, or a product-formula surplus.

The new relative-nullity geometry improves the typing of the quadratic
carrier but does not reopen the closed theta/interpolation ledger.  The two
live targets remain residual-dependent arithmetic incidence in the big
cofactor regime and rationalization of the additive ruling in the non-big
regime.
