# The ternary ruling is the dual cofactor curve

## Status

`EXACT PROJECTIVE-DUALITY THEOREM / REFORMULATION OF TARGET AR`.  In the
arity-three non-big branch, the affine ruling direction is determined
algebraically by the cofactor curve.  If `c(b)` is a local lift of that curve,
then

\[
                         \boxed{[V(b)]=[c(b)\times c'(b)]}.            \tag{0.1}
\]

Thus the ruling-direction map is the projective dual of the cofactor curve.
A fixed rational ruling at the selected generic point is not a local
rationalization: it forces the entire cofactor curve to be a projective line
with rational dual point, hence forces a global rational additive cylinder.
Proper-rank rotundity immediately excludes that cylinder.

The remaining non-big branch therefore consists precisely of an irrational
algebraic cylinder or a genuinely moving dual curve.  Restriction of scalars
does not turn either one into a selected rational cylinder by Note 565.

## 1. Ruled residual normal form

Use the arity-three normal form of Note 561:

\[
                         x=A(b)+tV(b),\qquad y=Y(b),                   \tag{1.1}
\]

where `b` is a parameter on the one-dimensional cofactor image and `t` is
the affine ruling coordinate.  On a selected logarithmic branch put

\[
                         U(b)=\log Y(b)-A(b).
\]

Then the residual immersion is

\[
                         h(b,t)=U(b)-tV(b).                            \tag{1.2}
\]

Let `c(b)` be a local nonzero lift of the cofactor line.  Since the Gauss map
is constant on each ruling, `c` depends only on `b` and annihilates both
tangent vectors of (1.2):

\[
                         c\mathbin\cdot V=0,                           \tag{1.3}
\]

and

\[
                         c\mathbin\cdot(U'-tV')=0.                    \tag{1.4}
\]

Equation (1.4) holds for every `t` in an open subset of the ruling.  Hence

\[
                         c\mathbin\cdot U'=0,
                         \qquad c\mathbin\cdot V'=0.                 \tag{1.5}
\]

Differentiating (1.3) and using (1.5) gives

\[
                         c'\mathbin\cdot V=0.                         \tag{1.6}
\]

## 2. Projective duality

The cofactor curve is nonconstant by Note 433.  Thus `c` and `c'` are
linearly independent at the generic point after choosing any local lift;
equivalently, the projective derivative of `[c]` is nonzero.  Equations
(1.3) and (1.6) show that `V` spans the one-dimensional kernel of the two
rows `c,c'`.  Therefore

\[
                         [V]=[c\times c'],                            \tag{2.1}
\]

which proves (0.1).

The formula is independent of the lift.  Replacing `c` by `f c` changes

\[
                         c\times c'
                         \quad\text{to}\quad
                         f^2(c\times c'),                            \tag{2.2}
\]

so its projective class is unchanged.  It is also independent of the base
parameter, up to the expected nonzero scalar from the chain rule.

Geometrically, `[c(b)]` is a curve in the dual projective plane and
`[V(b)]` is its tangent line viewed as a point of the primal plane.  This is
the ordinary projective-dual map.

## 3. A rational direction at the generic point is global

Let `b_0` be the selected point.  It is the `Qbar`-generic point of the
cofactor image curve.  Suppose there is a fixed nonzero

\[
                         v\in\mathbb Q^3
\]

such that `[V(b_0)]=[v]`.  Since `[V]:B -> P^2` is an algebraic rational map
over `Qbar`, equality with the algebraic constant `[v]` at the generic point
implies

\[
                         [V(b)]\equiv[v]                              \tag{3.1}
\]

on a dense open of `B`.

Now (1.3) gives

\[
                         c(b)\mathbin\cdot v=0                       \tag{3.2}

for all `b`.  Hence the nonconstant cofactor curve lies in the projective
line

\[
                         H_v=\{[z]\in\mathbb P^2:z\mathbin\cdot v=0\}.
                                                                    \tag{3.3}
\]

Because both are irreducible curves, the cofactor image is dense in `H_v`.
Conversely, if the cofactor image is a projective line `H_v`, its dual map is
the constant point `[v]`.  We have proved the equivalence

\[
\begin{aligned}
 &[V]\text{ is the fixed rational direction }[v]\\
 &\qquad\Longleftrightarrow
 \overline{\kappa_W(W)}=H_v\text{ with }v\in\mathbb Q^3\setminus\{0\}.
                                                                    \tag{3.4}
\end{aligned}
\]

Thus Target AR in arity three is a global rational-line theorem for the
cofactor image.

## 4. Rotundity excludes the rational dual line

If (3.1) holds, (1.1) shows that `W` is generically invariant under

\[
                         (x,y)\longmapsto(x+s v,y).                   \tag{4.1}
\]

After clearing denominators, choose a rank-two integer matrix `M` with

\[
                         \ker M=\mathbb Q v.                          \tag{4.2}
\]

The fibres of `[M]|_W` contain the ruling lines, so

\[
                         \dim[M](W)\le1.                              \tag{4.3}

But proper-rank rotundity from Note 408 gives

\[
                         \dim[M](W)\ge\operatorname {rank}M=2,       \tag{4.4}

a contradiction.  Therefore the rational alternative in (3.4) cannot
occur in a minimal counterexample.

This recovers the intended contradiction behind Target AR, now in an exact
projective form.

## 5. What remains after the equivalence

There are two surviving geometric possibilities.

1. **Algebraic irrational cylinder.**  The dual map `[V]` is constant at an
   algebraic point of `P^2` not defined over `Q`.  The Note 550 example has
   this form.  Rotundity permits it because no rank-two integer matrix has
   that line as kernel.  Note 565 shows that corestriction rationalizes only
   the full conjugate product, not the selected component.
2. **Moving dual curve.**  The map `[V]=[c cross c']` is nonconstant.  Then
   no fixed additive subgroup, even over `Qbar`, preserves all generic
   rulings.  A trace over a finite coefficient extension can at best produce
   a base-dependent rational vector field, not a constant subgroup quotient.

The selected exponential condition is the support-function incidence

\[
                         U(b_0)=t_0V(b_0),                            \tag{5.1}

or equivalently the simple wedge zero of Note 564.  Turning (5.1) into the
global line degeneration (3.4) would be a strong arithmetic rigidity
theorem: one logarithmic-period incidence at a generic transcendental point
would force the algebraic dual curve to collapse to a rational point.
Neither Ax--Schanuel nor ordinary projective duality supplies that step.

## 6. Revised ternary target

### Target AR-D (dual-curve arithmetic rigidity)

For the cofactor curve of a ternary minimal counterexample, prove from the
selected exponential incidence (5.1) that its dual curve is a rational
point, or bypass this collapse by giving an adelic lower bound for the same
simple wedge residual

\[
                         V\wedge(\log Y-A)                             \tag{6.1}
\]

at `b_0`.

The first conclusion contradicts rotundity by Section 4.  The second is the
moving-base interpolation target of Notes 561 and 564.  These are the two
precise exits from the non-big ternary branch.

## 7. Verdict

`PROVED`: the affine ruling direction is exactly the projective dual of the
cofactor curve.

`PROVED`: a fixed rational direction at the selected generic point forces a
global rational dual line and is impossible by proper-rank rotundity.

`OPEN`: an arithmetic reason for the dual curve to collapse, or an adelic
lower bound for its simple logarithmic wedge incidence.  Pure trace descent
and local multiplicity do not provide either one.
