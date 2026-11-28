# Multiscale short shells and the mixed Forney determinant certificate

Date: 2026-11-28

## 0. Verdict

Put `m=A+1` and write the literal origin-jet relation module as

```text
M_T={u(x) in Q[x]^m:
     ord_(z=0) sum_(i<m) z^i u_i(exp z)>=T}.        (0.1)
```

It is free of rank `m` and has determinant ideal `(x-1)^T`.  A finite,
directly checkable multiscale certificate is sufficient to close
`ShortRelationObservability`.

Choose integral relations `u_1,...,u_m`, possibly from different node-window
widths, and let `nu_i=deg u_i`.  Form the polynomial matrix `U` with these
relations as rows.  If

```text
det U=c(x-1)^T,       0!=c in Q,
sum_i nu_i=T,         max_i ||u_i||_2<=H,           (0.2)
```

then, in every global box of node width `W` with `W>max nu_i`, the vectors

```text
x^a u_i,       0<=a<W-nu_i                         (0.3)
```

are a rational basis of the literal finite jet kernel.  In particular

```text
rho_obs(F_T(m,W))<=H,
lambda_1(F_T(m,W)^*)>=H^(-1),
mu_det(F_T(m,W))<=[mW-T]H.                          (0.4)
```

The scalar `c` has no cost in this rational-spanning argument.  Every row in
(0.2) is already an integral vector of the literal coefficient lattice, and
translation preserves its Euclidean norm.  Thus the active gate would close
once (0.2) is proved with

```text
H=exp(N^(1+o(1))).                                  (0.5)
```

This is strictly smaller than testing every dual direction.  It asks for
one `m by m` mixed determinant and `m` row-degree bounds.  It also allows
different windows to supply different polynomial channels; no individual
window has to have full `Q[x]` rank.

There is an exact literal example.  For `(m,T)=(2,3)`, put

```text
u_1=(2(x-1), -(x+1)),          deg u_1=1,
u_2=(x^2-1,  -(x^2+1)),        deg u_2=2.           (0.6)
```

The first relation lives in a two-node window and has squared norm `10`;
the second lives in a three-node window and has squared norm `4`.  Directly,

```text
det [u_1;u_2]=-(x-1)^3,       1+2=3=T.             (0.7)
```

For six global nodes, the five legal shifts of `u_1` and four legal shifts
of `u_2` have rank nine, exactly `2*6-3`.  The two-node family alone has
rank five and the three-node family alone has rank four.  Hence this is a
genuine matrix-channel/mixed-window closure: neither selected channel is
full, while their mixed exterior determinant is the complete invariant
factor.

The example does not prove that the active canonical cutoff contains an
asymptotic certificate (0.2).  It proves that aligned scalar exceptions are
not an obstruction once different scales supply complementary channels,
and it reduces the positive route to a concrete primitive mixed-minor
problem.

```text
MIXED_FORNEY_DETERMINANT_IMPLIES_FULL_MODULE:        PROVED
ROW_DEGREE_SUM_T_IMPLIES_PREDICTABLE_DEGREE:         PROVED
FINITE_LEGAL_SHIFTS_FORM_KERNEL_BASIS:               PROVED
RATIONAL_SPANNING_PAYS_CONSTANT_DETERMINANT_C:       FALSE
DIFFERENT_WINDOWS_MAY_SUPPLY_DIFFERENT_ROWS:         TRUE
LITERAL_M2_T3_MIXED_DETERMINANT:                     -(x-1)^3
LITERAL_SIX_NODE_MIXED_SHIFT_RANK:                   9
EACH_SELECTED_CHANNEL_IS_FULL_BY_ITSELF:             FALSE
ACTIVE_EXP_N_MIXED_FORNEY_CERTIFICATE:               OPEN
FAILURE_REDUCES_TO_GENERIC_OFFPOINT_TADIC_INFINITY:  PROVED
SHORT_RELATION_OBSERVABILITY_AT_EXP_N:               OPEN
JET_KERNEL_MAXIMUM_PROJECTED_SLOPE:                  OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Determinant ideal and module equality

Let

```text
A=Q[z]/(z^T),     E(f)=e^z f mod z^T,
Phi:Q[x]^m -> A,  Phi(q)=sum_(i<m)z^i q_i(E)1.       (1.1)
```

Then `M_T=ker Phi`.  The vector `1` is cyclic for `E`, because
`(E-1)^a1=z^a+O(z^(a+1))`.  Hence `A` is the cyclic `Q[x]`-module
`Q[x]/(x-1)^T`.  The exact sequence

```text
0 -> M_T -> Q[x]^m -> Q[x]/(x-1)^T -> 0            (1.2)
```

shows that `M_T` has rank `m` and determinant ideal `(x-1)^T`.

Let `N` be the row module of `U`.  Since every `u_i` is a jet relation,
`N subset M_T`.  Equation (0.2) says that `N` and `M_T` have the same
determinant ideal up to the unit `c in Q^*`.  Over the PID `Q[x]`, the
determinant of the inclusion `N subset M_T` is therefore a unit.  Thus

```text
N=M_T.                                               (1.3)
```

If more than `m` short rows are available, the equivalent condition is that
the gcd of their `m by m` minors is a nonzero rational multiple of
`(x-1)^T`.  This is the mixed Fitting-ideal form of the same certificate.
It permits every individual scale to have rank less than `m`.

## 2. Why the finite boundary is automatic under the degree equality

For a polynomial row `u`, let `lc(u)` denote the vector of coefficients at
its row degree.  In general,

```text
deg det U<=sum_i nu_i.                              (2.1)
```

Under (0.2), both sides equal `T`.  Therefore the leading coefficient of
the determinant is nonzero, equivalently the matrix with rows `lc(u_i)` is
nonsingular.  Thus `U` is row reduced and has the predictable-degree
property

```text
deg(sum_i f_i u_i)=max_i(deg f_i+nu_i)              (2.2)
```

for every nonzero polynomial row `f`.

Take `deg f_i<W-nu_i`.  Equation (2.2) shows that the shifts in (0.3) are
linearly independent and remain inside the width-`W` coefficient box.  Their
number is

```text
sum_i(W-nu_i)=mW-T,                                 (2.3)

```

which is exactly the dimension of the full-row-rank finite jet kernel.
They are therefore a basis.  This proves (0.3)--(0.4), including both
terminal boundaries; no infinite-module-to-finite-window inference is being
made without a degree check.

## 3. Exact mixed-window example

For a relation `u=(a(x),b(x))`, the corresponding germ is

```text
a(e^z)+z b(e^z).                                    (3.1)
```

For the first row in (0.6),

```text
2(e^z-1)-z(e^z+1)=O(z^3),                           (3.2)
```

and for the second,

```text
e^(2z)-1-z(e^(2z)+1)=O(z^3).                        (3.3)
```

Thus both lie in `M_3`.  Their coefficient arrays, in additive-layer-major
order, are

```text
(-2,2; -1,-1),            (-1,0,1; -1,0,-1).       (3.4)
```

Their squared norms are `10` and `4`.  Expanding the determinant gives

```text
2(x-1)(-(x^2+1))+(x+1)(x^2-1)=-(x-1)^3,            (3.5)
```

which proves (0.7).  The general theorem already gives the six-node rank
nine.  The checker independently constructs all nine shifted coefficient
vectors and computes this rank over `Q`.

It also exhausts all integral vectors in the relevant Euclidean balls:
the two-node shell through squared radius `10` is exactly `+/-u_1`, and the
three-node shell through squared radius `4` is exactly `+/-u_2`.  This
certifies that both rows arise as literal canonical shortest-shell channels
at their respective scales, rather than from an arbitrary rational module
basis.  The cutoffs differ, so this finite observation is not an asymptotic
common-cutoff theorem.

## 4. The active reduced target

For each selected width `W_a`, let `S_a(H)` be the finite set of integral
relations of norm at most `H`, encoded as polynomial rows.  Stack the rows
from a finite multiscale family into `P_H(x)`.  The active theorem is reduced
to either of the following explicitly equivalent sufficient certificates:

```text
MixedShortFitting:
  gcd of the m by m minors of P_H(x) is c(x-1)^T,
  and a row-reduced minor attaining total row degree T exists;             (4.1)

MixedShortForney:
  choose m rows from P_H with determinant c(x-1)^T
  and row-degree sum T.                                                     (4.2)
```

Here `H=exp(N^(1+o(1)))`.  Certificate (4.2) implies (4.1); (4.1) may use
polynomial combinations of more rows and is slightly more flexible.  For a
fixed finite `N`, both are decidable by fraction-free polynomial gcd, Popov,
or Sylvester-rank computation.  They contain no quantification over all dual
directions.

The available Bombieri--Vaaler estimates show that every mesoscopic window
contains many rows below `H`, but do not control the mixed maximal minors.
The aligned-exception counterexample concerns arbitrary chosen subspaces and
does not refute (4.1) for canonical norm shells.  Conversely, simply adding
window dimensions does not prove (4.1).  The remaining asymptotic input is a
primitive mixed-minor theorem, naturally approachable through:

1. a matrix Christoffel--Darboux identity whose exterior determinant is
   `(x-1)^T`;
2. a multiscale Popov exchange proving that a missing leading channel at one
   width appears below the same norm cutoff at a neighboring width;
3. a prime-by-prime Fitting argument plus an Archimedean bound for the same
   selected rows.

Scalar high-order propagation remains excluded: it can only manufacture one
common factor channel and needs spectral degree at least the number of
additive layers crossed.  The mixed determinant (3.5) demonstrates the
minimal escape: two different vector channels cancel all residual factors
in the exterior power.

## 5. Dual disappearance certificates for failure

The mixed Fitting formulation gives a smaller exhaustive classification of
failure.  Let `N_H subset M_T` be the `Q[x]`-module generated by all selected
short shells and let `P_H(x)` be any finite row-generating matrix.  Compute
its `m`-th determinantal divisor `d_H`; use `d_H=0` if its generic rank is
less than `m`.  Since `N_H subset M_T`,

```text
d_H=0,  or  d_H=(x-1)^T e_H(x)                     (5.1)
```

up to a nonzero rational scalar.  Therefore failure of full module
generation has one of the following forms.

1. **Generic channel.**  If `d_H=0`, there is a nonzero vector
   `y(x) in Q(x)^m` annihilated by every row of `P_H`.  Clearing denominators
   gives a polynomial matrix-channel certificate.
2. **Off-point spectral certificate.**  If an irreducible `p(x)!=(x-1)`
   divides `e_H`, then at a root `alpha` of `p`, the matrix `P_H(alpha)` has
   rank less than `m`.  Hence a nonzero `y_alpha` annihilates every short row
   at that single algebraic spectral point.
3. **Excess origin length.**  If `(x-1)|e_H`, localization at
   `t=x-1` shows that `M_T/N_H` has positive `t`-primary length.  Equivalently
   there is an extra truncated `t`-adic dual/Bockstein certificate beyond the
   mandatory total length `T`.
4. **Infinity boundary.**  Even if `N_H=M_T`, a chosen `m`-row minor may fail
   the finite-box basis test when the leading row-coefficient matrix is
   singular.  This is exactly the strict inequality
   `deg det U<sum_i deg u_i`; Popov row reduction or a different minor is
   required.

These cases are exhaustive by Smith normal form over the PID `Q[x]`, followed
by localization at the irreducible factors of `e_H`.  They turn the active
problem into three finite algebraic inequalities plus one leading-minor
condition:

```text
no generic polynomial channel;
no common off-point spectral annihilator;
exact t-primary Fitting length T;
one mixed leading minor of total degree T.          (5.2)
```

This is materially smaller than checking every functional in the
`N^(9/5+o(1))`-rank Euclidean dual lattice.  It also clarifies how the finite
and Archimedean parts must meet: prime-local/Bockstein tools address the third
line, while a matrix-valued uncertainty or Christoffel theorem must exclude
the first two for the same norm cutoff.  Ordinary determinant means do not
exclude any one of these localized certificates.

The exact example displays the generic repair.  The single row `u_1` is
annihilated over `Q[x]` by

```text
y=(x+1,2(x-1))^t.                                  (5.3)
```

Adjoining `u_2` makes the determinant `-(x-1)^3` and destroys that channel.
Conversely, replacing `u_1` by `(x+1)u_1` creates the off-point factor
`x+1`, and replacing it by `(x-1)u_1` creates one unit of excess origin
length.  The checker verifies all three statements exactly.

## 6. Reproduction

Run

```powershell
python computations/check_t4_multiscale_short_shell_mixed_forney_determinant.py
```

The checker verifies the module relations, determinant, row degrees,
exhaustive shortest shells, individual and mixed finite shift ranks, the
generic/off-point/origin-local failure certificates, the dimension count,
and all report markers.
