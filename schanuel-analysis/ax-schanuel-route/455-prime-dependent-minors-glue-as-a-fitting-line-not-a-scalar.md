# Prime-dependent minors glue as a Fitting line, not a scalar

## Status

`THEOREM` for an integral rectangular map over a Dedekind ring.
`CAPACITY AUDIT` for reconnecting it to the ordered-word interpolation
simplex.

## 1. The legitimate global object

Let

\[
 A:\mathcal O_K^m\longrightarrow\mathcal O_K^n,
 \qquad m\ge n,
\]

have generic rank \(n\).  Its maximal minors generate

\[
 I_n(A)=\operatorname{Fitt}_0(\operatorname{coker}A).
\]

At every finite prime,

\[
 v_{\mathfrak p}(I_n(A))
 =\min_{|J|=n}v_{\mathfrak p}(\Delta_J).
\]

Therefore different primes may legitimately use different minimizing
minors.  These are local generators of one determinant quotient line or
Fitting ideal; they are not values of one globally fixed scalar minor.

If one insists on a scalar, principalization and its ideal-class,
discriminant, and infinite-place costs must be included.  The intrinsic
formulation is the Arakelov determinant line.

## 2. The analytic object must be the full Pluecker vector

The archimedean metric is controlled by

\[
 \|\wedge^nA\|_2^2=\sum_{|J|=n}|\Delta_J|^2,
\]

or an equivalent quotient norm.  Bounding one favorite minor is
insufficient when finite places use other minors.  Note 454 supplies
exactly the required full-Pluecker upper bound for the normalized
checkerboard matrix.

This does not yet make the Bernoulli-normalized moment map integral.  One
must specify source and target fractional lattices for which \(A\) is an
integral morphism.  Every comparison index introduced in doing so is part
of the Fitting line.  Otherwise the apparent local minimum merely hides
the original antidiagonal denominators in the lattice definition.

Adding columns also cannot amplify a common rank defect: if
\(\operatorname{rank}(A\bmod\mathfrak p)\le R<n\), every maximal minor
has valuation at least \(n-R\), and the Fitting ideal has the same lower
bound.  Redundancy permits a different pivot; it creates no new Smith
slope by itself.

## 3. Ordered-word capacity

For the three-variable full word simplex,

\[
 M_D=\binom{D+3}{3}\sim D^3/6.
\]

If \(n\sim M_D\), new independent columns require increasing the degree.
One additional degree shell has size

\[
 M_{D+1}-M_D=\Theta(D^2)=\Theta(n^{2/3}).
\]

Thus:

- \(m=n+1\) already permits local pivot variation;
- a natural one-shell enlargement has redundancy
  \(r=\Theta(n^{2/3})=o(n)\) and preserves the leading cubic Hilbert
  constant;
- redundancy \(r=\Theta(n)\) changes the leading Ax/interpolation
  constants and requires a new critical-wall optimization;
- redundancy \(r=\Theta(n^2)\) forces degree roughly \(D^2\), raising a
  \(D^4\)-scale collision ledger to \(D^8\), and is unusable.

A basic Siegel-kernel estimate divides Pluecker height by \(r=m-n\).
Keeping one kernel vector at single-column height would require
\(r=\Theta(n)\), incompatible with preserving the present critical
constant.  Hence the rectangular route must use the determinant line or
full slope polygon, not rely on one elementary short kernel vector.

## 4. Refined rectangular target

`TARGET.` Construct the normalized moment evaluation as an integral map
between explicit fractional lattices, with either \(r=1\) or the natural
\(r=\Theta(n^{2/3})\) shell, and prove:

1. its Fitting valuation uses low-loss local minors at the irregular
   primes;
2. the lattice comparison indices are \(O(n^2)\);
3. Note 454's full Pluecker contraction survives in the same metric; and
4. the enlarged source still fits the ordered-word Hilbert and
   multiplicity ledger.

This is the first redesign in the current route for which prime-dependent
minor selection is globally legitimate and the full archimedean norm is
already controlled.  Its unresolved part is the explicit integral
Bernoulli/Kummer lattice, not the determinant-line formalism.

