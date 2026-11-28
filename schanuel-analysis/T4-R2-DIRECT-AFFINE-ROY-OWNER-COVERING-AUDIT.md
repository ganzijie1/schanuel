# T4-R2 DirectAffineRoyOwner covering audit

Date: 2026-11-27

## 1. Verdict

Let `Lambda_N` be the actual coefficient lattice, let

```text
M_N:Lambda_N -> T_N,
M_N z0_N=3E_N,
L_N=ker_Z(M_N),
```

and let `Y_N` be the literal Roy/Taylor row map defining the short body.  The
new proposed gate asks for

\[
 (z_{0,N}+L_N)\cap K_{Roy,N}\ne\varnothing.          \tag{1.1}
\]

If the DROC evaluation square already holds, (1.1) is not merely unproved.
It is false for every sufficiently small Roy radius.  Indeed, DROC gives a
normalized row `epsilon_N` and a bounded Roy row `h_N` with

\[
 h_NY_N=\epsilon_NM_N,
 \qquad \epsilon_N(E_N)=1.                           \tag{1.2}
\]

Consequently

\[
 h_NY_N(k)=0\quad(k\in L_N),
 \qquad h_NY_N(z_{0,N})=3.                           \tag{1.3}
\]

Every point in the real affine space `z0_N+L_N tensor R` therefore satisfies

\[
 h_NY_N(z)=3.                                        \tag{1.4}
\]

If every Roy coordinate used by `h_N` is bounded by `eta_N`, then

\[
 3\le\|h_N\|_1\eta_N.                               \tag{1.5}

For the active row `||h_N||_1=10` and
`eta_N=exp(-N^{u+o(1)})`, so (1.5) is impossible.  The affine owner fibre is
separated from the Roy-short body even over the real numbers, before lattice
covering is considered.

```text
DIRECT_AFFINE_OWNER_INTERSECTION_UNDER_DROC           EMPTY_FOR_LARGE_N
SEPARATION_ALREADY_OVER_REAL_KERNEL                   TRUE
SEPARATING_ROW                                        DROC_ROW_h
AFFINE_ROY_DISTANCE_LOWER_BOUND                       3/10
DESIRED_ROY_RADIUS                                    EXP_MINUS_N_TO_17_OVER_15
LARGEST_COLLISION_FIBRE_IMPLIES_OWNER_INTERSECTION    FALSE
ONE_OWNER_COSET_REMOVES_SIX_COLOR_OBSTRUCTION         YES
ONE_OWNER_COSET_REMOVES_INHOMOGENEOUS_ZERO_CELL_GAP   NO
MINKOWSKI_OR_TRANSFERENCE_CAN_OVERRIDE_SEPARATOR      FALSE
SCHANUEL_PROVED                                       FALSE
```

Thus `DirectAffineRoyOwner` cannot be treated as an independent construction
lemma after DROC.  Its conclusion together with DROC **is the desired scalar
contradiction**.  Current homogeneous collision/entropy results do not imply
that conclusion.

## 2. Typed affine problem

Write the coefficient/Roy body as

\[
 K_{Roy,N}=\{x:\|x\|_{coeff}\le X_N,
                   \ \|Y_Nx\|_\infty\le\eta_N\}.    \tag{2.1}
\]

Every solution to the owner equation is

\[
 z=z_{0,N}+k,\qquad k\in L_N.                        \tag{2.2}
\]

The analytic portion of (1.1) is therefore the inhomogeneous approximation

\[
 Y_Nk\approx -Y_Nz_{0,N}.                            \tag{2.3}
\]

This is not a six-color problem.  There is only one translate of `Y_N(L_N)`.
But it is still inhomogeneous: homogeneous Minkowski produces `k` with
`Y_Nk` close to zero, whereas (2.3) asks it to approximate one prescribed
target.

The elementary linear compatibility condition for (2.3), even without
integrality or coefficient bounds, is

\[
 -Y_Nz_{0,N}\in
 \overline{Y_N(L_N\otimes\mathbf R)}.                \tag{2.4}
\]

Equivalently, every row `q` annihilating `Y_N(L_N tensor R)` must satisfy

\[
 qY_Nz_{0,N}=0.                                      \tag{2.5}
\]

DROC supplies the explicit violating row `q=h_N`: its value is three.  The
problem therefore fails at the affine-span test, strictly before successive
minima, lattice determinant, or Diophantine nonresonance enter.

## 3. Exact distance and polar certificate

Let the analytic target use the sup norm.  From (1.4), Holder's inequality
gives, for every real `k in L_N tensor R`,

\[
 \|Y_N(z_{0,N}+k)\|_\infty
 \ge {3\over\|h_N\|_1}.                              \tag{3.1}
\]

For the six-term row,

\[
 {3\over\|h\|_1}={3\over10}.                        \tag{3.2}
\]

After scaling the analytic coordinates by `eta_N`, the affine target is at
distance at least

\[
 {3\over10\eta_N}
 =\exp(N^{u+o(1)})                                   \tag{3.3}
\]

from the scaled kernel image.  Thus the relevant inhomogeneous covering
radius is not merely too large by a polynomial factor.  The target lies
outside the real span being covered.

If normalization gives a nonzero rational owner `a_N/D_N` instead of `3`,
the same calculation yields

\[
 \|Y_N(z_0+k)\|_\infty
 \ge {1\over D_N\|h_N\|_1}.                         \tag{3.4}
\]

When `log D_N+log||h_N||_1=o(N^u)`, this remains exponentially larger than
`eta_N`.  Hence subcritical scalar denominators do not repair the affine
intersection.

This is the exact affine Farkas/polar obstruction.  A proposed covering
theorem must exclude such a low-cost polar row.  DROC asserts that the row
exists, because it is precisely what reads the owner.

## 4. Exponent budget

At the optimized tuple

\[
 (a,b,h,k,d,u)=
 (1,7/15,16/15,8/15,1,17/15),                       \tag{4.1}
\]

the ambient coefficient rank is

\[
 L=N^{2a+2b+o(1)}=N^{44/15+o(1)}.                   \tag{4.2}
\]

Even granting optimistically that imposing `M_Nx=3E_N` removes only
lower-order rank, the coefficient entropy inside a large affine section has
power

\[
 2a+2b+d={59\over15}.                               \tag{4.3}
\]

The two-variable Taylor partition costs

\[
 3u={51\over15},                                    \tag{4.4}
\]

leaving the positive total-volume margin

\[
 2a+2b+d-3u={8\over15}.                             \tag{4.5}
\]

Equivalently, a largest Taylor fibre can have exceptional affine codimension

\[
 C_N=N^{3u-d+o(1)}=N^{36/15+o(1)},                  \tag{4.6}
\]

well below the ambient rank `N^(44/15)`.

These favourable exponents prove abundance of homogeneous kernel collisions.
They do not alter (3.1).  The exact separator has fixed support and norm; its
cost exponent is zero.  It can occupy one of the `C_N` uncontrolled polar
directions while the other `L-C_N` directions are arbitrarily abundant.

Passing from seven colors to one owner coset changes only a fixed
combinatorial factor.  It does not change any exponent in (4.2)--(4.6), and
it does not force the specified zero Taylor cell to be occupied.

## 5. Why the collision fibre does not contain the needed point

Restrict the coefficient cube to the affine owner lattice

\[
 z_0+L_N.
\]

Partition it into Taylor cells.  The positive entropy margin can force a
cell containing many owner-fibre points.  Differences of any two such points
have the form

\[
 (z_0+k_1)-(z_0+k_2)=k_1-k_2\in L_N                 \tag{5.1}
\]

and are Taylor-small.  They have owner zero:

\[
 M_N(k_1-k_2)=0.                                     \tag{5.2}
\]

Keeping one point instead of taking a difference leaves it in an arbitrary
Taylor cell.  Nothing in the largest-cell argument says that this cell is
the zero cell required by (2.1).  Under DROC it cannot be the zero cell,
because every point in the affine fibre obeys (1.4).

Adding the bounded anchor `z_0` to the partition does not force a collision
with that anchor.  Arbitrarily many other points can collide among
themselves.  Thus a fixed bounded SKI lift reduces coefficient height but
does not reduce the inhomogeneous analytic target to a homogeneous one.

## 6. Transference and covering

Let `B_N` be a lattice basis of `L_N` and put

\[
 A_N=Y_NB_N,\qquad y_N=-Y_Nz_{0,N}.                  \tag{6.1}
\]

A covering formulation asks for an integer `v` with

\[
 A_Nv\approx y_N.                                    \tag{6.2}
\]

DROC gives

\[
 h_NA_N=0,
 \qquad h_Ny_N=-3.                                  \tag{6.3}
\]

Therefore `y_N` lies outside `im(A_N)` already over `R`.  No bound on the
last successive minimum of the lattice image can cover a point outside its
real span.  Banaszczyk/Jarnik transference begins only after restricting to
the correct span; its hypotheses cannot erase (6.3).

Likewise, a torus augmentation with arbitrary integer target shifts is not
a valid repair.  The Roy body needs the Taylor values close to the literal
zero vector, not merely close modulo `Z^m`.  Since `h_Ny_N=-3` is an integer,
passing modulo one would hide the exact obstruction and could return a point
whose Taylor values are near a nonzero integer vector.  Such a point is not
Roy-small.

Before DROC is known, one could seek a pointwise inhomogeneous theorem for
the actual `A_N,y_N`.  It would require both:

1. the real compatibility condition (2.5);
2. quantitative lattice covering or dual nonresonance inside the compatible
   span.

The current homogeneous Taylor theorem supplies neither.  After DROC is
known, condition 1 fails exactly.

## 7. Exact finite countermodel

Let

\[
 \Lambda=\mathbf Z^n,
 \quad M(x)=x_1,
 \quad E=1,
 \quad z_0=3e_1,
 \quad L=\langle e_2,\ldots,e_n\rangle.              \tag{7.1}
\]

Define a six-row analytic map by

\[
 Y(x)=(x_1,0,0,0,0,0)
\]

and use

\[
 h=(1,2,-3,0,-2,2).
\]

Then

\[
 hY=M,qquad Mz_0=3,qquad hY(L)=0.                  \tag{7.2}

The kernel cube

\[
 \{0\}\times[-X,X]^{n-1}
\]

contains `(2X+1)^(n-1)` homogeneous Roy-zero lattice points and `n-1`
independent short directions.  Nevertheless every point of the owner coset
has first Taylor value three, so it misses every Roy body of radius less than
three.  Dimension, volume, perfect integral structure and one-color
restriction all coexist with failure of (1.1).

This countermodel is the one-color analogue of the earlier multicolor model,
but stronger: the failure is witnessed by an exact normalized DROC row.

## 8. Consequence for proof routing

`DirectAffineRoyOwner` should not be listed as a theorem expected from the
existing collision fibre after DROC.  There are only two logically coherent
uses:

1. prove the affine intersection from some additional hypothesis independent
   of DROC, then combine it with DROC to obtain the immediate contradiction;
2. construct the actual owner adaptively on a Roy-short vector, rather than
   forcing that vector into the fixed coset `z_0+ker M`.

Route 1 needs a genuinely new theorem whose conclusion is already
incompatible with the DROC separator; ordinary volume, Minkowski and
transference cannot supply it.  Route 2 changes the owner problem and must
preserve a nonzero integral scalar and the same evaluation square.

The present exact status is:

```text
homogeneous polydisc short space                    proved;
bounded fixed SKI owner lift                        proved;
one-coset affine intersection from those facts      false as an inference;
affine intersection together with DROC              immediate contradiction;
uniform actual DROC evaluation square               still open;
Schanuel                                             not proved.
```

Run:

```powershell
python computations/check_t4_r2_direct_affine_roy_owner_covering.py
```
