# T4 two-direction theta rational-closure audit

Date: 2026-11-27

## 0. Verdict

The `N^(9/5)` one-direction coefficient-extraction barrier is not intrinsic
to the bidegree box.  It is caused by observing the box only through

```text
D=N+E,        N=partial_Z,        E=W partial_W.
```

If the same auxiliary polynomial were small under the rectangular packet

```text
D^k E^b P,       0<=k<=T_0, 0<=b<=B,                 (0.1)
```

then an explicit integral spectral projector would isolate one `W` mode,
and ordinary `D` jets would extract a nonzero rational coefficient at total
depth `A+B`, with logarithmic cost `O(A log A+B log B)`.  Both have active
power exponent `6/5<27/20`.  Thus (0.1) is a genuine possible replacement
for the failed pure-Tate projection and the failed one-direction inversion.

The existing vector-valued Waldschmidt construction cannot supply (0.1)
through depth `B`.  Requiring `E^bP` simultaneously spends one independent
constraint block per `b` and permits only

```text
h_E < 1+t0+t1-2u = 1/10,
```

whereas `B=N^(t1+o(1))` has `t1=3/5`.  The exact missing theorem is therefore
not another Kummer contraction.  It is a **multilevel theta transverse-jet
supplier** that creates the full Euler packet without paying the ordinary
archimedean constraint count separately at every level.

```text
TWO_DIRECTION_INTEGRAL_COEFFICIENT_SELECTOR:  EXPLICIT
SELECTOR_TOTAL_DEPTH_EXPONENT:                 6/5
SELECTOR_LOG_HEIGHT_EXPONENT:                  6/5
AVAILABLE_EULER_DEPTH_EXPONENT:                1/10
REQUIRED_EULER_DEPTH_EXPONENT:                 3/5
RH_THETA_SUPPLIES_THIS_PACKET:                 FALSE_CURRENTLY
MULTILEVEL_THETA_TRANSVERSE_JET_SUPPLIER:      OPEN
SCHANUEL_PROVED:                               FALSE
```

## 1. Exact integral selector

Let

```text
P(Z,W)=sum_(i=0)^A sum_(j=0)^B c_(i,j) Z^i W^j
```

be nonzero.  Let `i0` be its largest `Z` degree, and choose `j0` with
`c_(i0,j0)!=0`.  Define

```text
R_(j0)(X)=product_(0<=j<=B,j!=j0)(X-j),
d_(j0)=R_(j0)(j0)=(-1)^(B-j0) j0! (B-j0)!.
```

Since `E(W^j)=jW^j`,

```text
R_(j0)(E)P(Z,W)=R_(j0)(j0) W^j0 sum_i c_(i,j0)Z^i.
```

On this single mode `D-j0=N`.  Therefore

```text
(D-j0)^i0 R_(j0)(E)P(L,3)
 =i0! d_(j0) 3^j0 c_(i0,j0),                         (1.1)
```

a nonzero integer.  No specialization `L->Q`, Kummer determinant, or pure
Tate projection is used.  The polynomial `R_(j0)` has degree `B`, and the
remaining derivative order is `i0<=A`; hence the differential depth is
additive, not multiplicative.

The degree `B` is sharp for a universal projector onto one of `B+1`
spectral integers.  A polynomial that vanishes at the other `B` integers
has degree at least `B`.

## 2. Height and halo

The elementary symmetric coefficients of `R_(j0)` satisfy

```text
log ||R_(j0)||_1=O(B log(B+1)).
```

Expanding `(D-j0)^i0` costs `O(i0 log(i0+B+1))`, while the integer in (1.1)
has the additional factorial and node cost

```text
log(i0! |d_(j0)| 3^j0)=O(A log A+B log B).
```

With `A=N^(6/5+o(1))`, `B=N^(3/5+o(1))`, this is
`N^(6/5+o(1))`, below `u=27/20`.  The required `D` order is at most `A`,
which fits `T_0=N^(32/25+o(1))`.  If every entry in (0.1) has the original
`exp(-N^(u+o(1)))` upper bound, (1.1) becomes a nonzero integer of absolute
value less than one and gives the desired contradiction directly.

This last conditional statement is not a proof: the full Euler packet is
exactly what is absent.

## 3. Exact cost of ordinary simultaneous Euler control

At the origin, the rows `(k,b)` of `D^kE^b` on the coefficient box have
entries

```text
(k)_i j^(k-i+b).
```

For `K<=A+1` and `H<=B`, these rows have rank `K(H+1)`.  Consequently
adding `H+1` Euler levels to the Waldschmidt convex-body construction really
multiplies the independent complex constraint count by `H+1`; it is not a
loose estimate.

The size inequality of that construction gives

```text
H=N^(h_E+o(1)),       h_E<1+t0+t1-2u.
```

For the active tuple

```text
(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20),
```

the right side is `1/10`, strictly below `t1=3/5`.  Partitioning spectral
blocks and transverse orders does not help: the previously proved budget
conservation law keeps their combined exponent below the same `1/10`.

## 4. Required theta statement

The RH multilevel theta methodology would become relevant here only through
an exact same-object theorem of the following form:

```text
MultilevelThetaTransverseJetSupplier(N):
  input       the actual Roy auxiliary lattice and its selected P_N;
  levels      b=0,...,B_N;
  output      D^k E^b P_N on the same complex and finite lattices;
  smallness   one common exp(-N^u) bound for all required k,b;
  gain        levelwise finite-place divisibility on one determinant line;
  cost        O(N^(6/5+o(1))) after every Smith/factorial index;
  return      the literal selector (1.1), not a new unrelated section.
```

Repeated automorphic theta lifts in the inspected RH corpus do not provide
this operator or this same-object comparison.  They only motivate seeking a
levelwise gain that is cheaper than repeating all archimedean constraints.

## 5. Reproduction

Run

```text
python computations/check_t4_sixterm_twodirection_theta_rational_closure.py
```

The checker verifies (1.1), sharp projector degree, row independence in
finite ranges, and the exact exponent inequalities.
