# Multilevel theta virtual-node capacity audit

Date: 2026-11-28

## 0. Verdict

Multilevel theta labels can simulate confluent multiplicity, but the current
Roy/theta packet cannot use them to turn the available orbit window
`R=N^(33/50+o(1))` into `r=N^(6/5+o(1))` effectively separated nodes.
There is an exact dichotomy.

1. If the theta operators commute with the Roy translation/scale operator
   and are polynomial in its nilpotent directions, they can expose more jets
   but do not enlarge the semisimple node spectrum.  The HCIZ row spectrum
   still has only `R` distinct nodes, with multiplicity `H=n/R`.
2. If the theta levels are represented by genuine translated observations,
   then `L=r/R=N^(27/50+o(1))` levels must be packed into each unit orbit
   interval.  Their confluent Vandermonde is smaller than a unit-spaced
   `r`-node determinant by the exact factor

   ```text
   L^(-s^2 r(r-1)/2),
   ```

   whose negative logarithm is

   ```text
   (27/100+o(1)) N^(18/5) log N.
   ```

This is exactly the leading HCIZ deficit left by the largest Roy window.
Thus dense virtual nodes rename the deficit rather than remove it.  The
Wronskian identity for coordinate multiples proves genuine jet independence,
but it belongs to case 1 and is not an independent-node theorem.

```text
THETA_JETS_CAN_INCREASE_LOCAL_RANK:                   TRUE
COMMUTING_THETA_INCREASES_SEMISIMPLE_NODE_SUPPORT:    FALSE
COORDINATE_MULTIPLE_WRONSKIAN_INDEPENDENCE:           PROVED
FORMAL_MULTIPLICITY_COUNTED_AS_NEW_NODES:             FORBIDDEN
REQUIRED_THETA_LEVELS_PER_ORBIT_CELL:                 N^(27/50+o(1))
DENSE_VIRTUAL_NODE_VANDERMONDE_PENALTY_POWER:         18/5
DENSE_VIRTUAL_NODE_LEADING_CONSTANT:                  27/100
HCIZ_27_OVER_100_DEFICIT_REMOVED:                     FALSE
UNIMODULAR_EQUIVALENT_OBSERVATION_REMOVES_DEFICIT:    FALSE
UNIT_SEPARATED_THETA_NODE_RANGE_REQUIRED:             N^(6/5+o(1))
SAME_OBJECT_ARITHMETIC_OWNER_AS_ALTERNATIVE:          OPEN
PSTAR_FULL_ORBIT_PACKET_RANK:                         6
PSTAR_FULL_ORBIT_PACKET_INDEX:                        216
PSTAR_ORBIT_PACKET_SURJECTS_RELATIVE_2_PRIMARY:        FALSE
PSTAR_REQUIRED_COEFFICIENT_DIRECTIONS:                 9*Z, ZW
PSTAR_TWO_DIRECTIONS_GENERATE_RELATIVE_2_PRIMARY:      TRUE
THETA_SMALL_LATTICE_TO_PSTAR_2_PRIMARY_SURJECTION:     OPEN
PSTAR_RELATIVE_QUOTIENT_CAN_OWN_ORDER16_MARK:           FALSE
SCHANUEL_PROVED:                                      FALSE
```

## 1. Typed theta layers

Let `V` be the actual finite Roy coefficient module and let `S` be its
orbit step.  Over a splitting field write

```text
V = direct_sum_(m in Sigma) V_m,
S|V_m = lambda_m (1+N_m),     N_m nilpotent.          (1.1)
```

The existing orbit window has `|Sigma|<=R`.  A vertical theta packet consists
of labelled operators

```text
Theta_(ell,a),  0<=ell<L, 0<=a<q,                    (1.2)
```

and observation rows `omega_m Theta_(ell,a)`.  Labels count as independent
observations only after the rank of these literal rows has been proved.
If every `Theta_(ell,a)` commutes with `S` (in particular if it is a
polynomial in the Roy flow derivation, Euler operator, or their divided
powers), it preserves every primary summand `V_m`.  Therefore

```text
semisimple_support({omega_m Theta_(ell,a)}) subset Sigma.  (1.3)
```

The local rank may grow up to the size of `V_m`; the number of distinct
eigenvalues cannot grow.  Hermite-CRT and the terminating block logarithm
recover generalized-eigen jets inside these same summands and do not alter
(1.3).

This distinction is visible in the exact Wronskian formula.  In a
characteristic-zero differential ring with `D Z=1`, for `q!=0`,

```text
det(D^[i](Z^j q))_(0<=i,j<h) = q^h,                 (1.4)
```

where `D^[i]=D^i/i!`.  Hence the rows are genuinely independent wherever
`q` is nonzero.  They simulate multiplicity `h` at one node; (1.4) does not
turn that node into `h` distinct semisimple orbit nodes.

## 2. What literal virtual nodes cost

To test the strongest possible interpretation, suppose theta level `ell`
really supplies evaluation at a translated node

```text
x_(m,ell)=m+ell/L,
0<=m<R, 0<=ell<L.                                   (2.1)
```

There are `K=RL=r` distinct nodes in an interval of length `R+O(1)`.  Give
each node multiplicity `q=s`, so the total rank remains `n=rs`.  Relative to
the unit-spaced nodes `0,1,...,r-1`, the Hasse-confluent Vandermonde cross
factor is exactly

```text
product_(0<=i<j<r) ((j-i)/L)^(s^2)
 = L^(-s^2 r(r-1)/2)
   product_(0<=i<j<r)(j-i)^(s^2).                   (2.2)
```

The within-cluster Hasse normalization is identical on both sides, so it
does not affect this ratio.  With

```text
r=N^(6/5+o(1)), s=N^(3/5+o(1)),
R=N^(33/50+o(1)), L=r/R=N^(27/50+o(1)),              (2.3)
```

(2.2) gives

```text
-log(ratio)
 = (s^2 r(r-1)/2) log L
 = (27/100+o(1)) N^(18/5) log N.                    (2.4)
```

This equals the leading constant in the established largest-window HCIZ
bound.  Splitting one multiplicity-`H=sL` node into `L` multiplicity-`s`
nodes is algebraically legitimate, but packing the split nodes into the old
window returns the whole lost capacity through their spacing.

The conclusion is not tied to the uniform mesh.  A family of `r` real nodes
with separation bounded below by a positive constant has diameter
`Omega(r)`.  Consequently a theta packet with `r` genuinely unit-separated
nodes necessarily expands the geometric observation range from `R` to
`Omega(r)`.  An arbitrary nonuniform packed family requires a capacity
estimate rather than the equality (2.2), but it cannot be advertised as
unit-separated effective nodes.

## 3. Smallness and height ledger

For a polynomial of additive degree at most `A`, the literal fractional
translation is

```text
tau_(ell/L)
 = sum_(k=0)^A (ell/L)^k partial_Z^[k].              (3.1)
```

One row has rational coefficient-height at most

```text
A log L + O(A log A).                                (3.2)
```

At `A=N^(6/5+o(1))` this is below the scalar Roy smallness exponent
`N^(27/20+o(1))`; thus an individual translated row is not excluded by the
local budget.  However, the top exterior class uses all `n` observations.
The exact determinant factor (2.2), not the maximum height of one row, is
the relevant global cost.  Charging (3.2) only once while claiming all
`r` virtual nodes would confuse scalar smallness with determinant-line
smallness.

The RH coordinate-multiple packet has a similarly honest ledger:

```text
labels:       (m,j), 0<=m<R, 0<=j<H;
independence: local determinant q_m^H by (1.4);
smallness:    requires every literal D^[i](Z^j q_m) used by the wedge to
              inherit the declared Roy estimate;
height:       Hasse normalization/coordinate multiplication must be charged;
node support: still the original m=0,...,R-1.        (3.3)
```

Thus (1.4) is useful for rank and multiplicity-zero arguments, but it does
not change the HCIZ parameter `R`.

## 4. Equivalent observation objects

Let `E` be the based observation matrix.  Replacing it by

```text
E' = U E V                                             (4.1)
```

with based unimodular integral maps preserves its determinant ideal and its
archimedean determinant up to sign.  It cannot remove (2.2).  A rational or
nonunimodular normalization can make the displayed matrix well-conditioned,
but then `det U`, `det V`, their denominators, or the inverse comparison map
owns exactly the displaced determinant-line cost.  Such a normalization is
useful only if a same-object arithmetic theorem proves that this comparison
factor is cancelled at finite places; no current theta/Roy map does so.

Therefore a genuinely different observation object must provide more than
a relabelling or basis change.  It needs its own nonvanishing lower bound,
an integral based chain map to the selected Roy exterior class, and a full
height/smallness comparison.

## 5. Finite-quotient use: a different and viable theta target

Failure to create new HCIZ nodes does not make theta packets useless.  A
rank packet of Roy-small polynomials could solve the affine-coset gate for a
finite relative node edge.  This requires a finite-quotient surjectivity
theorem, not just rational rank.

Let `Lambda_N` be the integral coefficient lattice, let `Gamma_N` be the
lattice generated by literal Roy-small theta outputs, and let

```text
phi_N: Lambda_N -> Q_N                               (5.1)
```

be the based map to the required finite edge quotient of exponent dividing
`16`.  The exact acceptance condition is

```text
phi_N(Gamma_N)=Q_N,
equivalently Gamma_N+ker(phi_N)=Lambda_N.             (5.2)
```

If `Gamma_N` has full rank in `Lambda_N`, (5.2) for every quotient of
exponent `16` follows from all Smith invariants of `Gamma_N subset Lambda_N`
being odd.  For one specified small quotient, full 2-saturation is stronger
than necessary; one only needs the images of the packet generators to pass
the mod-2 rank and mod-4 lift tests for that quotient.  Rational independence,
real covolume bounds, and many short homogeneous vectors do not imply (5.2).
For example `2 Z e_1 + sum_(i>1) Z e_i` has covolume two and arbitrarily many
unit vectors, but misses one mod-2 direction.

The finite `P_*` model makes this distinction exact.  Its six orbit columns
with labels `(m,k)`, `m=0,1`, `k=0,1,2`, have

```text
Smith=(1,1,1,1,2,108),  index=216.                  (5.3)
```

Thus this packet is full over `Q` but not 2-saturated.  More strongly, in the
relative node-adjunction presentation its old-node columns project to zero
and its new-node columns are the declared boundaries.  Hence the whole
six-column orbit packet has zero image in relative homology and cannot hit
the affine mark.

There is nevertheless a minimal positive target.  Let `C` be the unit-step
relative `3 by 3` boundary matrix and `Q` the emitted ambient quotient map.
The two vectors

```text
v_2=9 Q e_Z=(-27,2916,1908)^t,
v_4=Q e_ZW=(0,2,1)^t                                  (5.4)
```

have orders two and four.  The gcds of maximal minors are

```text
delta_3(C)=216,
delta_3([C|v_2])=108,
delta_3([C|v_4])=54,
delta_3([C|v_2|v_4])=27.                             (5.5)
```

Therefore `v_2,v_4` generate the complete two-primary quotient
`Z/2 direct-sum Z/4`.  A theta-small lattice need not cover all six
coefficient residues: it suffices to generate these two classes.

This finite success would not make the `P_*` quotient an owner of the
order-16 Hasse mark.  Its two-primary exponent is only four, so no map from
`Z/16` to this quotient can preserve the order of that mark.  Surjectivity
here supplies the common finite image/affine class needed by a homotopy
pullback; the order-16 element must remain on the Hasse side of that pullback.

There is no asymptotic penalty from choosing a prescribed class after
surjectivity is known.  If `t` small generators surject onto a quotient of
exponent `16`, coefficients may be represented in `[-8,7]`, so the selected
combination loses at most

```text
log(8t)                                                (5.6)
```

in both coefficient height and analytic smallness.  For polynomially many
theta levels this is `O(log N)`, negligible against the Roy exponent.  The
hard input is entirely the 2-adic saturation/character theorem (5.2).

The coordinate-multiple Wronskian suggests a conditional supplier.  Over a
2-adic local Hasse chart, the packet `q,Zq,...,Z^(h-1)q` has determinant
`q^h`; it is locally 2-unimodular precisely when the anchor `q` is a unit.
Thus an odd/unit anchor plus a based factorization of `phi_N` through this
Hasse chart would prove the needed finite surjectivity.  The current Roy
packet lacks both ingredients on one object key: the analytic nodes use
translation `log 2`, the finite edge uses unit translation, and no theorem
forces the selected anchor to be a 2-adic unit in the required chart.

This yields a separate conditional tool:

```text
ThetaAffineCosetHit(N):
  (i)   literal theta outputs span Gamma_N and are jointly Roy-small;
  (ii)  phi_N is a based map from the same coefficient object;
  (iii) the mod-2 character matrix has full target rank;
  (iv)  every order-four character has a mod-4 lift in the packet;
  (v)   the common saturated determinant line and metric charge packet
        covolume only once.

Then every P*-type affine class has a Roy-small representative with only
log(8t) additional loss.                               (5.7)
```

No current multilevel-theta theorem establishes (iii)--(iv).  In particular,
the RH covolume iteration controls normalized real/Arakelov slopes; without
a common integral reduction theorem it does not imply residue equidistribution
modulo `16`.

## 6. Conditional positive theorem

The multilevel-theta route would bypass the present HCIZ no-go if one proves
one of the following alternatives on the same selected Roy object.

**Separated-node alternative.**  Construct `r` observation functionals
`Omega_i` and parameters `x_i` such that:

```text
(a) Omega_i are literal generalized-eigen/evaluation rows, not labels;
(b) |x_i-x_j| >= c|i-j| with c=N^(o(1));
(c) all required multiplicity-s jets are independent;
(d) their joint Roy smallness survives with total exterior cost
    o(N^(52/15+o(1)));
(e) the based integral comparison to the final endpoint has subcritical
    determinant height and retains the nonzero mark.                 (5.1)
```

Condition (b) forces range `Omega(r)`; hence this is mathematically a new
node/range theorem, even if theta lifts construct it without iterating the
original orbit step.

**Arithmetic-owner alternative.**  Keep the `R`-node confluent packet, but
construct a rank-`n` same-object integral complex whose local determinant
section cancels the HCIZ factorial/capacity quotient prime by prime and whose
archimedean map is the same top exterior class.  This is the previously
identified owner-split target.

Without (5.1) or the arithmetic owner, multilevel theta supplies valuable
local multiplicity but cannot by itself remove the `n^2 log(r/R)` term.

## 7. Reproduction

Run

```text
python computations/check_t4_multilevel_theta_virtual_node_capacity.py
```

The checker verifies the finite Wronskian identity, primary-support
preservation for commuting theta polynomials, the exact compressed-node
Vandermonde ratio, all exponent arithmetic in (2.3)--(2.4), the Smith/index
defect of the full `P_*` orbit packet, and the maximal-minor certificates
(5.5) for the two finite marks.
