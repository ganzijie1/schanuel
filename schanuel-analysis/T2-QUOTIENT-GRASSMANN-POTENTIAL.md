# T2 quotient splitting and Grassmann graph potential

Date: 2026-11-25

## 1. Exact invariant section

For the corrected normalized transfer `M_e=A_e^(-1)B_e`, the fixed quotient
and quotient action satisfy

```text
Q M_e=CQ,
C=[-5 48; 1/2 -5],
det C=1.                                             (1)
```

There is an explicit rational invariant section `R_e` such that

```text
Q R_e=I_2,
B_e R_e=A_e R_e C,
M_e R_e=R_e C.                                      (2)
```

It is obtained without forming the generic inverse of `A_e`.  Its entries
have numerator degree at most seven and denominator degree at most four, so
the splitting has polynomial rational height on the regular domain.  With
any basis `K` of `ker Q`, the basis `[R_e,K]` block-diagonalizes `M_e` into
the quotient block `C` and an eight-dimensional kernel block `N_e`.

## 2. Endpoint geometry

For every `B>=4`, the actual top four-plane, in the correct first-color
gauge, satisfies

```text
rank(Q G_2 top_B)=2.                                 (3)
```

The proof uses two explicit nonzero minors.  The top-exclusive `28 x 28`
minor is `B^2(2B-1)^2(16B-5)/1728`.  An augmented `36 x 36` minor is
`-B^2(B-1)^2(2B-1)^2P(B)/69984`; every coefficient of `P(1+x)` is strictly
positive.

The bottom statement is uniform.  Put `t=B-1`.  The explicit all-`B` bottom
covectors from the boundary-minor theorem satisfy

```text
C_bot(t) G_t^(-1) R_4=0                             (4)
```

identically.  Thus for every `B>=5` the bottom closure annihilates the
invariant quotient section.  The exceptional `B=4` bottom has only eight
columns and is handled as a separate base case.

### 2.1 Central defect as one explicit transversality minor

Let `d=ceil(B/2)`, let `U_B` be the incoming four-plane immediately before
the defect, and complete the two absent columns of the deficient local
relation.  Write `T_B` for the resulting ordinary ten-to-ten solve.  The two
defect compatibility equations have the canonical form

```text
K_B = last two middle coordinates of the completed solve,  B odd,
K_B = last two outgoing coordinates of the completed solve, B even.       (4a)
```

These rows span exactly the same constraint space as the raw left-nullspace
solver.  On `ker K_B`, the deficient solve is the completed regular solve
with the two missing coordinates set to zero.  Hence the proved local
quotient identity, in the common color-`d` gauge of this relation, gives

```text
Q G_d T_B x = C Q G_d x,               x in ker K_B.                      (4b)
```

Since `det C=1`, immediate post-defect quotient invertibility is equivalent
to the single basis-independent condition

```text
D_B := det([K_B; Q G_d] U_B) != 0.                                      (4c)
```

For even `B`, let `S_B` be the completed ordinary solve at the mandatory
recovery color `d+1`.  The actual `8 -> 10` recovery is exactly the first
eight input columns of `S_B`, and

```text
Q G_(d+1) S_B = C Q G_(d+1).                                            (4d)
```

Thus recovered quotient invertibility is equivalent to

```text
D_B^rec := det([K_B; Q G_(d+1) T_B] U_B) != 0.                           (4e)
```

Equations (4a)--(4e) are exact all-parameter local identities.  They also
isolate the remaining global issue.  Top quotient surjectivity alone does
not imply (4c): a surjective map on a four-plane can become singular after
intersection with an unrelated codimension-two kernel.  The regular
quotient identity controls the quotient rows, not the two moving constraint
rows `K_B`.  Therefore an all-`B` proof of (4c), and of (4e) in the even
branch, still needs a transversality estimate for the actual Grassmann orbit.

### 2.2 Formula and recurrence search

Exact evaluation was extended to `5<=B<=20`.  Both determinants in (4c),(4e)
remain nonzero throughout this window, but the recovered even determinant
changes sign at `B=20`.  Hence a fixed-sign or positive-coefficient proof in
the current chart is false, not merely unproved.

The reduced numerator/denominator digit profiles for odd (4c), even (4c),
and even (4e) grow respectively from roughly `41/40`, `42/42`, and `49/45`
digits at the first samples to `244/241`, `245/242`, and `248/244` digits at
the eighth samples.  This is consistent with the product of `Theta(B)`
parameter-dependent transfers, not evaluation of one fixed low-degree
rational function.

A modular holdout search over the eight samples of each parity found

```text
no rational function with numerator and denominator degrees <=3,
no constant-coefficient recurrence of order <=3.                         (4f)
```

Every fit was made on a proper initial subset and required at least two
unused exact samples to pass.  Thus (4f) is a falsification certificate, not
an all-`B` theorem.  Higher interpolation has no proof value until one first
derives a recurrence class and an a priori order/degree bound.  The smallest
rigorous interpolation route is therefore: derive a polynomial-coefficient
recurrence for the transported exterior state, prove its leading coefficient
does not vanish on the relevant integers, and only then certify the finite
initial window required by that recurrence.

### 2.3 Exterior difference-module scan

The determinant (4c) is the pairing of `wedge^4 U_B` with the decomposable
four-covector

```text
omega_B=K_B[0] wedge K_B[1] wedge (QG_d)[0] wedge (QG_d)[1].              (4g)
```

It can be transported backward without forming a `210 x 210` compound
matrix: right-multiply its `4 x 10` row representative by each true regular
solve, then take its 210 four-minors.  The recovered branch replaces the last
two rows in (4g) by `QG_(d+1)T_B` before the same transport.

Modulo `1000003`, the odd immediate, even immediate, and even recovered
branches give the same dimension profile through `B=20`:

```text
each individual path: rank = its full length (2,3,...,9),
all path samples in one branch: 44 vectors, rank 44,
the eight top-endpoint covectors: rank 8.                                (4h)
```

All denominators are nonzero modulo the scan prime.  Therefore rank 44 in
(4h) is also an exact rational independence certificate: reduction modulo a
prime cannot increase rational rank, and there are only 44 sampled vectors.
So the present chart has no constant exterior closure of dimension below 44
even on this finite window, and the endpoint covectors satisfy no constant-
coefficient vector recurrence of order below eight there.  This does not
exclude a low-rank **parameter-dependent** difference module.  It says that
such a module must use a moving rational basis or polynomial coefficients;
a fixed Krylov subspace is not the missing structure.

The same modular exterior data also tests a genuinely variable-coefficient
ansatz at the eight top endpoints:

```text
sum_(i=0)^r p_i(B) omega_(B+2i)=0,
1<=r<=3,  degree p_i<=3.                                                  (4i)
```

For every `(r,degree)` in this box and for all three parity/recovery branches,
the coefficient matrix has full column rank modulo `1000003`.  Thus no
nonzero recurrence (4i) exists on the exact finite window.  In particular,
the first plausible difference module must have order at least four, degree
at least four, or use a non-scalar moving basis.  This is again a finite-
window obstruction, not an asymptotic nonexistence theorem.

### 2.4 Exact reduction to the quotient kernel

The fixed quotient gives a sharper central reduction than the 210-dimensional
four-covector description.  Put `A_B=QG_d`, let `U_B` be the pre-defect
four-plane, choose a `4 x 2` matrix `N_B` spanning `ker(A_B U_B)`, and choose
`L_B` with `A_B U_B L_B=I_2`.  Then `S_B=[N_B,L_B]` is invertible and block
elimination gives the exact identity

```text
det([K_B;A_B] U_B) det S_B = det(K_B U_B N_B).                           (4j)
```

After normalizing by `G_d`, the columns of `U_B N_B` lie in the fixed
eight-dimensional `ker Q`.  If `K_0` is the fixed kernel basis, define

```text
Z_B = free-row coordinates of G_d U_B N_B,
L_B^ker = K_B G_d^(-1) K_0.                                               (4k)
```

The central all-`B` theorem is therefore exactly the minimal statement

```text
det(L_B^ker Z_B) != 0.                                                     (4l)
```

The even recovered determinant has the identical block formula with quotient
rows `QG_(d+1)T_B`.  Formula (4j) is all-parameter linear algebra.  The
nonvanishing in (4l) is still verified only for `5<=B<=20`.

The Cauchy--Binet expansion of (4l) has 28 nonzero terms.  On the exact
window their signs are mixed, typically 16 positive and 12 negative; hence
the reduction does not uncover a hidden termwise-positive proof.  Moreover,
the normalized vertical Plucker states along the true pre-defect orbits span
all 28 dimensions modulo `1000003`, for both parities by `B=18`.  This is an
exact rational rank certificate and closes every **fixed** proper linear flag
inside `wedge^2 ker Q`.

The first Ore moving-line search also closes cleanly.  For the exact kernel
block `N_e=Num_e/Den_e`, both column and row equations

```text
N_e v(e)=mu v(e-2),
l(e-2)N_e=mu l(e)                                                        (4m)
```

have no nonzero polynomial solution of degree at most six for
`mu in {1,-1,-5,5}`.  The coefficient matrices have full column rank modulo
`1000003`, which proves nonexistence over `Q`, not merely sample failure.
This does not exclude rational `mu(e)`, a higher-rank moving block, or a full
rational cohomological gauge.

Thus the smallest remaining all-`B` target is (4l).  A viable asymptotic
version would prove, separately by parity,

```text
det(L_B^ker Z_B)=c_parity Phi(B)(1+O(B^(-1))),  c_parity != 0,             (4n)
```

with an effective error and a nonvanishing scale `Phi`.  It would imply
nonzero for all sufficiently large `B`, after which exact finite checking
would finish the theorem.  Deriving (4n) requires either a non-scalar rational
moving basis for the full graph/vertical system or a polynomial-coefficient
recurrence whose Newton slopes and leading block can be certified.  The
existing fixed-frame and rank-one Ore ansatzes do not supply it.

### 2.5 Formal infinity scale from the `2+2+2+2` flag

The exact diagonal quadratics give the following **pointwise** roots without
fitting any `D_B` samples.  With `t=e^(-1)`, the three near-unit blocks have

```text
lambda_1,+/- = 1+(3 +/- i sqrt(3))t+O(t^2),
lambda_2,+/- = 1+(3/2 +/- i sqrt(15)/2)t+O(t^2),
lambda_3,+/- = 1+(5/2 +/- i sqrt(7)/2)t+O(t^2).       (4o)
```

In the constant flag, the pointwise roots of the hyperbolic block are

```text
lambda_4,+/-=(-2 +/- sqrt(3))(1+t+O(t^2)).           (4p)
```

These roots are not BT invariants of the difference system: a moving gauge
acts by `S_(e-2)^(-1)C_4(e)S_e`, not pointwise similarity.  The exact gauge
`S_e=[1,0;e,1]` gives the bounded limit

```text
[-5 -3; -8 -5],
```

whose exponential roots are
`rho=-5-2sqrt(6)` and `sigma=-5+2sqrt(6)`.  A formal gauge diagonalizes the
block through order `e^-1`, with diagonal
`diag(rho,sigma)(1+e^-1)` and first off-diagonal leakage at order `e^-2`.
The number of ordinary regular steps before the defect is exactly

```text
n_B=(B-3)/2, B odd;       n_B=(B-4)/2, B even.       (4q)
```

For the **colour-frozen 12-dimensional mixed exterior quotient**, the
corrected exponential-scale candidate is

```text
Phi_exp,frozen(B)=(-5-2sqrt(6))^n_B.                 (4r)
```

This is not yet (4n).  Modulo the hyperbolic determinant line, the
colour-frozen mixed exterior system is an exact 12-dimensional quotient.  It
formally splits into six expanding and six contracting channels, and its
three expanding two-blocks have unipotent Jordan limits.  Thus a frozen
endpoint pairing can carry one power of the number of steps.

The actual colour connection is not a controlled perturbation in this
gauge.  In the exact quotient-section/kernel frame its quotient-to-kernel and
kernel-to-quotient blocks both have rank two; the former has polynomial
orders up to `e^3`, before multiplication by the colour increment `1/j`.
It also changes quotient degree in exterior power.  Therefore the current
exact data do **not** prove that (4r) is the exponential scale of the actual
orbit, nor do they prove a power of `B`, a nonzero `c_parity`, or an effective
remainder.  See `T2-SIX-CHANNEL-AMPLITUDE-AUDIT.md`.

The earlier seven-denominator modular screen has now been superseded.  Exact
shift-pole endpoint resultants have no positive integer dispersion root, so
any rational solution of each Sylvester equation would be polynomial.  The
unique formal expansion at infinity bounds its degree by one, while exact
coefficient systems have rank `8` and augmented rank `9`.  Therefore all
three equations have no solution in `Q(e)^(2x2)`.  This completely closes the
rational splitting route for this flag, but does not supply a convergent
nonrational gauge or control the actual colour-varying Plucker orbit; see
`T2-KERNEL-SYLVESTER-ALL-ORDER-THEOREM.md`.

To obtain an actual all-`B` asymptotic one still needs:

1. a joint mode-colour moving frame or a larger difference module that
   controls the bidirectional colour leakage;
2. an exact recurrence/transport formula for their boundary amplitude;
3. proof that its parity-specific leading scalar is nonzero;
4. an effective `O(B^(-1))` remainder, followed by a finite exact check.

## 3. Exterior rather than vector growth

The quotient eigenvalues are `-5-2sqrt(6)` and `-5+2sqrt(6)`.  One expands
as a vector, but they are reciprocal and

```text
wedge^2 C=det C=1.                                  (5)
```

The cap state is a four-plane and the closure is an exterior pairing.  Its
complete quotient contribution is one neutral two-area, not one expanding
eigenvector.  This explains why vector cones
and raw operator norms were structurally mismatched to the actual T2 state.

## 4. Candidate Grassmann potential

In `V=R_e(QV) direct-sum ker Q`, a four-plane with full quotient projection
is represented by a vertical kernel two-plane and a graph map from the
quotient into the kernel.  A regular step has four contributions:

1. neutral quotient area by (5);
2. `wedge^2 N_e` on the vertical two-plane;
3. connection terms from the variation of `R_e`;
4. `O(1/j)` color leakage, whose linear sum is `O(log B)`.

The target is a weighted exterior-height inequality

```text
H_(j+1) <= H_j+c/j+Delta_j,
sum_j Delta_j=O(log B).                              (6)
```

Equation (6) is a precise next theorem, not a proved estimate.  It must also
include the central defect, even-`B` recovery, and finite primitive content.

The mode connection is already compatible with a harmonic budget.  In the
fixed kernel coordinates indexed by `(1,2,3,5,6,7,8,9)`, give the coordinates
weights

```text
(2,0,2,3,3,3,2,3).                                  (7)
```

The raw shear `R_e-R_(e-2)` has polynomial order at most two, but after
division by the corresponding row weights every nonzero entry has order at
most `e^(-1)`.  Thus both mode-section drift and color-gauge leakage are
harmonic.  The kernel block itself has now been computed exactly in
`T2-WEIGHTED-KERNEL-BLOCK-AUDIT.md`.  In this metric it is a rank-two
nilpotent `O(e)` shear and its exterior two-area norm is genuinely
`Theta(e^2)`.  The quadratic vector term cancels over two adjacent steps,
but a nonzero `O(e)` nilpotent term remains.  Thus (7) controls the section
drift but does not itself prove the required average-slope bound.

A subsequent flag reduction isolates a fixed hyperbolic kernel two-plane and
three fixed two-dimensional quotient blocks.  The normalized Plucker product
on the hyperbolic plane is polynomial, bounded by
`(e_top/e_bottom)^6`, and all four internal block determinant lines have zero
BT exponential slope.  The actual sampled graph planes are transverse to,
not equal to, this plane; three extension blocks remain.  See
`T2-KERNEL-INVARIANT-FLAG.md`.

The ordinary regular-step recurrence is explicit.  Let `K` be the fixed
kernel basis, let `L` read its eight coordinates, and write an incoming
normalized two-plane as `Y=R_e+KZ`, so `QY=I_2`.  Put

```text
N_e=L M_e K,
D_j=G_(j+1)G_j^(-1),
Y_0=R_e+K N_e Z C^(-1),
H=Q D_j Y_0.
```

Whenever `H` is invertible, the next graph in the `R_(e-2)` splitting is

```text
Z_next=L(D_j Y_0 H^(-1)-R_(e-2)).                   (8)
```

Thus the post-defect 45-coordinate Plucker evolution is exactly a
16-coordinate rational Riccati system.  Its denominator is the `2 x 2`
quotient determinant `det H`; proving that it never vanishes is one of the
remaining transversality statements.  The defect and even-`B` recovery are
single exceptional transition maps rather than repeated bulk losses.

## 5. Remaining obligations

1. Prove the explicit transversality determinants (4c) and (4e) never vanish,
   then keep the quotient projection invertible through all later colors.
   Exact checks cover `5<=B<=20`; the local defect/recovery quotient dynamics
   are already reduced to the all-parameter identities (4b) and (4d).
2. Turn the degree certificate (7) into explicit uniform constants for the
   mode and color connections.
3. Replace the failed raw weighted norm by an actual-plane product estimate
   or a full rational moving frame.  The canonical quadratic unipotent shear
   is obstructed by a rank-one `e^3` lower-Laurent resonance.
4. Prove uniform transversality to the explicit bottom eight-dimensional
   kernel.
5. Bound the transported state content.

Only then does this splitting yield the balanced inverse and nonzero closure
needed by Schanuel Gates E and H.

## 6. Reproducers

- `computations/t2_invariant_quotient_section.py` proves (2) and its degree
  bounds.
- `computations/t2_quotient_endpoint_projection.py` proves (4) and checks
  immediate and recovered post-defect quotient invertibility for `5<=B<=12`.
- `computations/t2_defect_quotient_minor.py` constructs (4c),(4e), proves the
  local quotient identities exactly, and checks both parity branches.
- `computations/t2_defect_sequence_search.py` records digit growth and performs
  modular holdout searches for low-degree rational formulas and recurrences.
- `computations/t2_defect_exterior_module.py` transports the decomposable
  four-covectors and proves the finite-window rank certificate (4h).
- `computations/t2_defect_kernel_pairing.py` proves (4j), checks the kernel
  pairing and its mixed Cauchy--Binet signs, and certifies full 28-dimensional
  vertical-orbit span on the finite window.
- `computations/t2_kernel_ore_flag_search.py` gives the modular full-rank
  obstruction to the low-degree moving lines (4m).
- `computations/t2_kernel_formal_asymptotic.py` proves the formal root data
  (4o)--(4r) and verifies the three rank-one extension couplings.
- `computations/t2_kernel_sylvester_ansatz.py` gives the bounded modular
  obstruction for the seven pole-informed rational Sylvester ansatz classes.
- `computations/t2_top_quotient_rank.py` proves (3) for every `B>=4`.
- `computations/t2_bottom_plucker_content.py` supplies the uniform bottom
  covectors and content.
- `computations/t2_grassmann_graph_state.py` verifies the exact 16-coordinate
  graph reduction and bottom factorization for `5<=B<=12`.
