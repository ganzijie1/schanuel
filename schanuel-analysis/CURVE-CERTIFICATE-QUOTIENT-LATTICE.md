# Curve-conditioned certificate quotient lattice

## 1. Macaulay map on the hypothetical curve

Assume that a primitive irreducible polynomial `G` satisfies

```text
G(x,y)=0,  (x,y)=(log 2,log 3),
```

and write `R_G=Z[U,V]/(G)`.  Fix a degree cutoff `E` for multipliers and a
coefficient lattice `L_E` of curve sections.  For the optimized jet family
`q_i=q_(m,k)`, form the integral Macaulay map

```text
Phi_E : direct_sum_i L_E -> L_(E+D),
Phi_E((b_i)) = sum_i b_i q_i.                 (1)
```

Here `D` is any common degree cutoff after reduction modulo `G`.  Homogeneous
or filtered models may be used; the definition below is independent of that
choice once `(1)` is an integral map between finite free lattices.

Let `C=Z*1` be the constant line and define

```text
Lambda_E = Phi_E^(-1)(C),
S_E      = ker(Phi_E).                        (2)
```

Whenever a curve-conditioned Bezout certificate exists at cutoff `E`, the
quotient

```text
Q_E = Lambda_E/S_E                           (3)
```

has rank one.  Its nonzero classes are exactly certificates modulo polynomial
syzygies.  The image of `Q_E` in `C` is an ideal `a_E Z`; this is the Smith
saturation index of the constant direction.

### Exact Smith--Plucker formula

Write the Macaulay matrix with constant row `c` and nonconstant rows `B`.
Replace `B` by any integral row basis of the same rational row space, put
`A=[B;c]`, and assume `rank(A)=rank(B)+1`.  If `Delta_r(M)` is the gcd of the
maximal minors of a rank-`r` integer matrix, Smith normal form gives

```text
a_E=Delta_(r+1)(A)/Delta_r(B).                (P1)
```

The quotient direction is the projection of `c` to `ker_R(B)`.  Therefore

```text
covol(Q_E)
 = a_E/||Proj_(ker B)(c)||
 = [Delta_(r+1)(A)/Delta_r(B)]
   sqrt(det(B B^T)/det(A A^T)).               (P2)
```

Cauchy--Binet writes each Gram determinant as the sum of squares of maximal
minors.  Dividing each minor vector by its gcd cancels every Smith factor:

```text
covol(Q_E)=||pl_prim(B)||_2/||pl_prim(A)||_2. (P3)
```

Thus the missing estimate is an adjacent primitive-Plucker norm ratio, not a
bound for one determinant or for `a_E` alone.

### Dual lower bound forced by Roy smallness

Let `e_(x,y)` be the row-coordinate evaluation vector of the target section
space, normalized so that its constant coordinate is one.  Then

```text
A^T e_(x,y)=c^T+B^T e'_(x,y),
```

and projection to `ker_R(B)` gives

```text
Proj_(ker B)(A^T e_(x,y))=Proj_(ker B)(c).
```

Combining this with `(P2)` yields the mandatory lower bound

```text
covol(Q_E) >= a_E/||A^T e_(x,y)||_2.          (P4)
```

The coordinates of `A^T e_(x,y)` are precisely the values of the allowed
multiplier monomials times the Roy-small jets.  Hence

```text
log covol(Q_E) >= N^u-O_G(E+log s).            (P5)
```

This is a consistency test, not the desired estimate.  Small jets force the
certificate quotient to be large.  A proof under `G(x,y)=0` must derive a
subcritical upper bound for the same quantity, producing the contradiction.

## 2. The actual quantitative invariant

At the selected point define the certificate seminorm

```text
||(b_i)||_(x,y) = sum_i |b_i(x,y)|.           (4)
```

The quotient norm on `Q_E` is the infimum of `(4)` over representatives modulo
`S_E`.  The corrected target `SDB_G` is precisely an upper bound for the first
minimum of this rank-one quotient:

```text
lambda_1(Q_E, ||.||_(x,y)) < exp(N^u).        (5)
```

Indeed a nonzero class has

```text
Phi_E(b)=a,  a in Z\{0},
```

and evaluation at `(x,y)` gives

```text
1 <= |a| <= exp(-N^u) ||b||_(x,y),
```

contradicting `(5)`.

For transfer to the RH lattice library it is cleaner to put the ordinary
Euclidean coefficient norm on the multiplier space.  If `s` is the number of
jet generators, elementary monomial evaluation gives

```text
log ||b||_(x,y)
 <= log ||b||_2 + O_G(E+log s).                (6)
```

In the current parameter box `E=O(N^t_0)`, `t_0=1.2<u=1.3`, while
`log s=O(log N)`.  Thus a coefficient-norm first-minimum bound with exponent
`kappa<u` is sufficient; no special non-Hilbert norm is required.

## 3. Why oversampling alone does not work

The source of `(1)` has roughly `M K` generator blocks, much larger than the
curve Hilbert dimension.  A direct Siegel-lemma count therefore appears to
promise very short vectors.  Most of those vectors lie in `S_E`: they are only
syzygies among the many jets.  Siegel's lemma controls `Lambda_E` or
`ker(Phi_E)` but does not control the nonzero rank-one quotient `(3)`.

This is the exact linear-algebra reason that relation-free oversampling cannot
prove a contradiction.  Waldschmidt's auxiliary polynomials force the quotient
minimum in the ambient, relation-free problem to be at least `exp(N^u)` even
though its syzygy lattice contains many short vectors.

Thus every future slope argument must work on `Q_E`, not on the full kernel or
on a convenient collection of minors before quotienting by syzygies.

## 4. Finite curve-versus-ambient comparison

For the deterministic polynomial used in
`computations/structured_curve_bezout_experiment.py`, take `m=0,1` and use the
same multiplier space `span_Z{1,V}` in the plane and in
`Z[U,V]/(V^2-U-1)`:

```text
jets k     ambient (a_E,covol)       curve (a_E,covol)
0,1        (1319,209.423017)         (1,0.072905)
0,1,2      (1,0.078529)              (1,0.051826)
0,...,5    (1,0.016355)              (1,0.015423)
```

The curve sharply changes the first quotient at low jet order, but its
covolume advantage nearly disappears after adding more jets.  Earlier
unit-certificate MILP figures are not the right invariant: the contradiction
permits any nonzero integer `a_E`, not only `a_E=1`.  These corrected data
justify studying `(P3)` but do not support an asymptotic claim.  They are
reproduced by
`computations/curve_certificate_comparison.py`.

## 5. Exact RH-toolchain transfer

The RH corpus contains the correct finite-place algebraic skeleton:

- `ReciprocityTheory/DualLattices/UpSmith.lean` constructs Smith data;
- `HasLenCokerDet.lean` identifies local cokernel length with determinant
  valuation;
- its `hasLen_ext'` multiplies lengths in a short exact sequence;
- `SmithNormalFormStatement.lean` transports quotient data through a larger
  lattice construction.

These results can formalize the saturation index `a_E` and its decomposition
over finite places.  `Formalism/LatticeSlopes` supplies two more directly
reusable pieces: `DegQuot` makes covolume degree additive for a saturated
quotient, and `ShortVector` bounds a nonzero vector by the covolume.  Since
`Q_E` has rank one, the remaining quantitative statement can be reduced to

```text
log covol(Q_E) = O_G(N^kappa polylog N),       (7)
```

for some `kappa<u`, with the Euclidean coefficient metric.  Equations `(6)`
and `(7)` then imply `(5)` with a strict Roy margin.

The inspected RH statements do **not** prove `(7)`.  Degree additivity only
rewrites it as

```text
log covol(Q_E)=log covol(Lambda_E)-log covol(S_E);
```

it supplies no cancellation estimate between the large certificate lattice
and its large syzygy sublattice.  Smith data controls the finite-place index,
but not the archimedean covolume difference at the required exponent.

The missing theorem is therefore narrower than an unrestricted arithmetic
Nullstellensatz:

> Prove the quotient-covolume bound `(7)`, equivalently the primitive-Plucker
> ratio bound `(P3)`, for the discrete-flow jet Macaulay map on `R_G`, using
> the curve relation in both its finite-place saturation and the cancellation
> of the archimedean source/syzygy degrees.

Any proposed RH transfer that controls only a determinant, a cokernel length,
or the full syzygy lattice has not yet reached this target.

## 6. Status

The quotient-lattice formulation is proved finite-dimensional linear algebra.
The subcritical bound `(5)` is open.  This is now the precise two-logarithm
interface between the curve module and the reusable RH Smith/slope machinery.
