# A fixed elliptic target cannot algebraize the circuit exponential coordinate

## Status

- **THEOREM:** no nonconstant algebraic map from the circuit curve to a fixed
  elliptic curve can pull an invariant differential back to
  `dlog(y)-dx`.
- **COROLLARY:** periodizing the circuit exponential against one fixed lattice
  cannot repair the algebraicity obstruction of Note 790.
- **REDUCTION:** a surviving Poincare-kernel bridge must use a genuinely
  varying elliptic family and a nonhorizontal normal-function/Ext class; a
  constant elliptic factor is impossible.

## 1. Fixed-target theorem

Let `k` be an algebraically closed field of characteristic zero, let `C` be a
smooth connected algebraic curve over `k`, and let

\[
 x\in k(C),\qquad y\in k(C)^*.                              \tag{1.1}
\]

Let `E/k` be an elliptic curve and let `eta` be a nonzero invariant
differential on `E`.

### Theorem 1.1

There is no nonconstant algebraic morphism `f:C->E` satisfying

\[
 f^*\eta={dy\over y}-dx.                                   \tag{1.2}
\]

### Proof

Take a smooth projective compactification `Cbar` of `C`.  Since `E` is
proper, `f` extends uniquely to a morphism

\[
 \bar f:\bar C\longrightarrow E.                           \tag{1.3}
\]

Consequently `f^*eta` extends to a holomorphic differential on `Cbar`.

Suppose `x` has a pole of order `s>0` at a point `P` of `Cbar`.  In a local
parameter `t`, the differential `dx` then has a pole of order `s+1`.  The
logarithmic differential `dy/y` has at most a simple pole.  The two principal
parts therefore cannot cancel.  Equation (1.2) would have a pole, a
contradiction.  Hence `x` has no poles on the projective curve and is
constant.

Now (1.2) says `f^*eta=dy/y`.  At a zero or pole of `y` the right side has a
simple pole with nonzero integral residue, whereas the left side is
holomorphic.  Thus `y` has no zeros or poles on `Cbar`, so `y` is constant.
It follows that `f^*eta=0`.

In characteristic zero a nonconstant morphism of smooth curves is generically
separable.  Its differential is therefore nonzero at the generic point, and
the pullback of a nonzero invariant differential cannot vanish.  This
contradiction proves the theorem. `square`

The argument remains valid after a finite extension of `k` and after
replacing `C` by any finite cover.  Thus neither a level cover nor a finite
choice of theta characteristic evades it.

## 2. Relation to the analytic Jacobi coordinate

On a local logarithmic sheet the coordinate required in Note 790 is

\[
 \zeta=y e^{-x},\qquad {d\zeta\over\zeta}={dy\over y}-dx.   \tag{2.1}
\]

Quotienting `C^*` by a fixed multiplicative period `q^Z` gives a fixed Tate
elliptic curve analytically.  If (2.1) descended to a nonconstant algebraic
map to that fixed elliptic curve and its logarithmic differential matched the
invariant differential, Theorem 1.1 would apply after algebraization.  Hence
the quotient does not turn the transcendental lift into the required
algebraic circuit morphism.

This is stronger than the statement that `zeta` itself is not algebraic.
Even forgetting the lift and retaining only its class modulo one fixed
elliptic period lattice cannot produce the desired map.

## 3. Why a varying elliptic family is not covered

The theorem deliberately concerns a constant elliptic target.  For an
elliptic scheme

\[
 \pi:{\cal E}\longrightarrow U                              \tag{3.1}
\]

with nonconstant modulus, the relevant derivative of a section is not the
pullback of an absolute invariant one-form on a fixed proper curve.  It is a
covariant derivative in the Gauss--Manin/Poincare extension, and it contains
the variation of the Hodge bundle.  Thus Theorem 1.1 does not rule out the
relative Ext correspondence isolated in Notes 518 and 791.

It does impose two exact requirements:

1. the Kodaira--Spencer class of (3.1) must be nonzero on the circuit curve;
2. the circuit residual must occur in the mixed base/elliptic derivative of
   the Poincare kernel, not as the pullback of a fixed invariant form.

If the family becomes isotrivial after a finite cover, Theorem 1.1 applies
on that cover and again forces the proposed coefficient to vanish.  Hence the
surviving family must be genuinely nonisotrivial.

## 4. Updated bridge target

Combining Notes 790--792 leaves the following minimum geometric input:

\[
 \begin{array}{c}
 \text{nonisotrivial elliptic scheme with integral level/ordinary structure}\cr
 +\ \text{Poincare biextension carrying a framed exponential normal function}\cr
 +\ \text{Jacobi heat connection and primitive arithmetic trace}\cr
 \longrightarrow\ \text{the same circuit cofactor line}.
 \end{array}                                                \tag{4.1}
\]

The mixed derivative must contain a Kodaira--Spencer term.  That term is the
only place where the two elliptic derivatives in the heat equation can cross
into a base derivative without contradicting Theorem 1.1.  Therefore the
next calculation should be the exact second fundamental form of the
Poincare biextension along a nonisotrivial cofactor map, followed by its
integral Hasse/Fitting audit.

## 5. Verdict

`CLOSED`: fixed-modulus Jacobi theta, fixed Tate quotient, and every
isotrivial elliptic target, even after finite level cover.

`OPEN`: a nonisotrivial elliptic Poincare normal function whose mixed
Gauss--Manin derivative is exactly `dlog(y)-dx` and whose finite-place trace
retains a strict divisor after saturation.  This is now the unique geometric
theta route not excluded by the preceding audits.

