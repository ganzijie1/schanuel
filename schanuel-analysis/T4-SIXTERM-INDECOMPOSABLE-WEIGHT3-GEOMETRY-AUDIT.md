# T4 six-term indecomposable weight-three geometry audit

## 0. Verdict

The optimized six-term surface has enough transcendental cohomology to host
two regulator directions, but no theorem currently turns that capacity into a
second class.  Its natural projective model is a quotient of the degree-seven
surface

```text
-u0^7-u1^7+u2^7-u3^7
 +8 u0 u1 u2 u3^4+3 u0^2 u1^2 u2^2 u3 = 0                 (0.1)
```

by `G=(Z/7)^2`.  The quotient has six cyclic boundary singularities.  On the
minimal resolution `S`, exact invariants are

```text
pg=2, q=0, c2=36, K^2=0, h11=30, b2=34.
```

The 27 exceptional curves and one polarization give `rho(S)>=28`; Hodge
theory gives `rho(S)<=30`.  Therefore

```text
NS_RANK_INTERVAL:             [28,30]
TRANSCENDENTAL_RANK_INTERVAL: [4,6]
```

This is a positive capacity result only.  It neither defines a second element
of `CH^3(S,3)` nor proves that its regulator is independent of the coordinate
symbol.

There is also a decisive weight correction.  The familiar literature on
indecomposable `CH^2(S,1)` cycles and Suslin's `K_3^ind` concerns Adams weight
two.  The coordinate symbol belongs to

```text
CH^3(S,3) = H_M^3(S,Z(3)),
```

so CH^2(S,1) does not directly supply the missing class.  Multiplying such a
cycle by a base unit lands in `H_M^4(S,Z(3))`, still the wrong motivic degree.

```text
SECOND_WEIGHT3_CLASS: NOT_CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

## 1. The degree-seven cover

The four vertices of the Newton tetrahedron are

```text
v0=(0,0,0), v1=(1,4,7), v2=(-1,0,0), v3=(0,-1,0).
```

Every maximal cone of its normal fan has lattice index 49.  The four primitive
rays sum to zero, so passing to their generated sublattice gives the fan of
`P^3`; the deck group is `G=(Z/7)^2`.  One diagonal presentation of its
characters on `(u0,u1,u2,u3)` is

```text
q0=(0,0), q1=(1,0), q2=(6,3), q3=(0,1) mod 7.             (1.1)
```

The vertex monomials become `ui^7`.  The two strict interior points have
barycentric numerators `(1,1,1,4)` and `(2,2,2,1)`, giving exactly the two
mixed monomials in (0.1).  Both are invariant under (1.1).

The nonzero toric discriminant at `(A,b)=(8,3)` proves smoothness on the dense
torus.  On a coordinate line the restriction is a sum of two nonzero seventh
powers and has seven simple roots; coordinate points do not lie on (0.1).
Thus the cover is smooth, while all quotient singularities occur at those
boundary roots.

The determinant character of the residue form is `(0,4)`.  Among cubic
numerators exactly

```text
u3^3, u0 u1 u2
```

cancel it.  This independently recovers `pg=2`; it does not identify two
motivic classes.

## 2. Six quotient singularities and the NS bound

For each of the six pairs `(i,j)`, the subgroup equating the eigencharacters
of `ui,uj` fixes their coordinate line.  Its seven intersections with (0.1)
form one orbit under `G`.  The six quotient points have local types

```text
3 x 1/7(1,5),       3 x 1/7(1,6).                         (2.1)
```

Their negative Hirzebruch--Jung expansions are

```text
7/5=[2,2,3],        7/6=[2,2,2,2,2,2].                   (2.2)
```

Hence the exceptional lattice has rank

```text
3*3+3*6=27
```

and discriminant `7^6`.  It is therefore unimodular over `Z_3`.

For completeness, a smooth degree-seven surface has Euler number 189.
Thirty-six nonidentity elements of `G` fix seven surface points and the other
twelve fix none.  Burnside gives

```text
e(S_sing)=(189+36*7)/49=9.
```

Resolving (2.1) adds 27, so `c2(S)=36`.  Quotient singularities are rational;
the cover has `q=0`, while the invariant residue calculation gives `pg=2`.
Noether's formula and the Hodge decomposition now give

```text
chi(O_S)=3, K_S^2=12*3-36=0,
h11=36-2-2*2=30, b2=34.                                  (2.3)
```

The exceptional intersection matrix is negative definite and the pullback
of a Cartier multiple of the quotient polarization is a positive direction
orthogonal to it.  These 28 classes are independent.  Therefore

```text
28 <= rho(S) <= 30,       4 <= rank T(S) <= 6.            (2.4)
```

Determining whether `rho` is 28, 29, or 30 at the arithmetic target still
requires reduction/Frobenius data or an exact divisor computation.  The
interval (2.4), however, is already enough to rule out a Hodge-dimensional
obstruction to two transcendental regulator columns.

## 3. Why standard indecomposable K-theory does not fill the gate

There are three different groups in play:

```text
coordinate-symbol group:       CH^3(S,3)=H_M^3(S,Z(3));
higher K1 surface cycles:       CH^2(S,1)=H_M^3(S,Z(2));
Suslin K3^ind of a field:       Adams-weight-two / Bloch-group sector.
```

The first is in the Milnor range.  A generic representative restricts to a
sum of Milnor triples in `K_3^M(Q(S))`, and extension is the full Gersten
residue condition.  Calling a class "nondecomposable" here can only mean that
it lies outside the already audited Laurent/Boolean symbol sectors; it must
not be confused with Suslin's quotient `K_3/K_3^M`.

The many powerful constructions of regulator-indecomposable `CH^2(S,1)`
cycles on K3 or elliptic surfaces therefore do not transfer by notation.
Their regulator lies in twist two.  Cupping with `a in Q*` has bidegree

```text
H_M^3(S,Z(2)) cup H_M^1(Q,Z(1)) -> H_M^4(S,Z(3)),
```

not `H_M^3(S,Z(3))`.  A localization boundary could change degree, but it
would require a displayed relative cycle and a proved boundary identity;
none is currently available.

This distinction is supported by:

- Doran--Kerr's construction of the toric coordinate class specifically in
  `CH^3(S,3)`: <https://arxiv.org/abs/0809.4669>.
- Totaro's identification of the Milnor range with higher Chow groups:
  <https://www.math.ucla.edu/~totaro/papers/public_html/milnor.pdf>.
- Suslin's exact sequence relating `K_3^ind` to the Bloch group, which also
  makes clear that it is the quotient by Milnor `K_3` rather than a second
  Milnor-range triple:
  <https://www.maths.dur.ac.uk/users/herbert.gangl/Suslin_K3_Bloch_group.pdf>.

The recent explicit `CH^2(K3,1)` constructions remain useful as a method:
degenerate curves, write rational functions, prove divisor cancellation, and
certify regulator independence.  Their classes themselves have the wrong
weight for this gate.

## 4. A finite next Gersten matrix outside the Boolean no-go

The degree-seven cover supplies a controlled enlargement not present in the
completed Boolean partial-sum audit.  For a pair `i<j` and a rational
parameter `lambda`, define the invariant norm-pencil function

```text
F_(ij,lambda)=ui^7-lambda*uj^7.                           (4.1)
```

It is the norm of a linear form after adjoining seventh roots, but it is
defined over `Q` and descends to the quotient.  Ratios

```text
f_(ij;lambda,mu)=F_(ij,lambda)/F_(ij,mu)                  (4.2)
```

are not Boolean ratios unless `lambda,mu` reproduce the finitely audited term
coefficients.  They give moving horizontal divisors and can therefore probe
the two missing `H^(2,0)` directions rather than only the fixed exceptional
NS lattice.

Choose initially

```text
Lambda={-1,1,2,3,8}
```

and factor on (0.1) all divisors of (4.1), including their strict transforms
through the six quotient points.  Let `L_norm` be the multiplicative lattice
generated by (4.2), `2,3`, and the torus characters.  For every triple of
generators make a Milnor-symbol column.  The next exact matrix is

```text
M_norm : Q^(symbol columns)
      -> direct_sum_C (Lambda^2 k(C)^* tensor Q),          (4.3)
```

where `C` runs over every irreducible horizontal, toric-boundary, and
exceptional curve, and each block is the tame-symbol valuation.  The quotient
to compute is

```text
ker(M_norm) /
  (Steinberg relations + coordinate-symbol line + base-field classes). (4.4)
```

This is genuinely new relative to the 1710-letter Boolean calculation:
`lambda` moves the divisor in a pencil.  It is still finite and falsifiable.
No candidate may proceed to a regulator calculation unless (4.4) is nonzero.

## 5. Prime-three integral separation test

The cover symmetry is especially useful at three.  Since `49` is a 3-adic
unit, the projector

```text
e_G=(1/49) sum_(g in G) g
```

is integral over `Z_3`.  After the unramified degree-six extension containing
the seventh roots of unity, all character projectors are integral.  Thus
taking `G`-invariants creates no hidden 3-primary denominator.  Also, the
exceptional lattice has discriminant `7^6`, so it contributes no 3-adic
Smith defect.  Any remaining defect belongs to the global primitive
log-prismatic complex, not to the quotient resolution chains.

For an explicit survivor `eta` of (4.4), compute the invariant log-prismatic
syntomic cone

```text
C_syn = fib(N^3 RGamma_Delta{3} --(iota-phi/27)--> RGamma_Delta{3})[-1].
```

After integral bases and cohomological reduction, retain the presentation
matrix `M_syn` for `H^3(C_syn)` and append cocycle coordinate columns for the
known coordinate symbol `xi` and the proposed class `eta`:

```text
                         [ M_syn | v_xi | v_eta ]
                         = M_syn,xi,eta.                  (5.1)
```

The exact p=3 acceptance test is:

1. both columns are closed and survive the image relations in `M_syn`;
2. their images in the torsion-free quotient have rank two over `Q_3`;
3. the gcd of their two-by-two minors in a Smith basis is a 3-adic unit,
   equivalently their mod-three images have rank two after removing torsion;
4. `v_eta` has zero coordinates in every unresolved naive-PD defect quotient,
   or those coordinates are explicitly paid rather than erased rationally.

Conditions 2--3 prove independence and saturated primitivity at three.  They
do not prove the complex regulator determinant.  One must additionally pair
`xi,eta` with two primitive transcendental cycles and show the resulting
two-by-two period determinant is nonzero modulo the integral period lattice.

## 6. Status

```text
P3_COVER_AND_G_ACTION:                         EXPLICIT
QUOTIENT_SINGULARITIES_AND_RESOLUTION:          EXPLICIT
NS_RANK_LOWER_BOUND:                            28
TRANSCENDENTAL_RANK_INTERVAL:                   [4,6]
EXCEPTIONAL_LATTICE_AT_3:                       UNIMODULAR
STANDARD_CH2_1_OR_SUSLIN_K3_IND_DIRECT_TRANSFER: INVALID_WEIGHT
NON_BOOLEAN_NORM_PENCIL_GERSTEN_MATRIX:          SPECIFIED_NOT_COMPUTED
SECOND_WEIGHT3_CLASS:                           NOT_CONSTRUCTED
P3_TWO_COLUMN_NYGAARD_PRIMITIVITY:              NOT_COMPUTED
COMPLEX_TWO_COLUMN_REGULATOR_DETERMINANT:        NOT_COMPUTED
SCHANUEL_PROVED:                                FALSE
```

## 7. Reproducibility

Run

```text
python computations/check_t4_sixterm_indecomposable_weight3_geometry.py
```

The checker verifies the index-49 normal fan, degree-seven quotient cover,
group invariance, the two canonical residue numerators, all six local quotient
types, Hirzebruch--Jung chains, Euler/Hodge invariants, NS/transcendental rank
bounds, 3-adic exceptional unimodularity, motivic degree bookkeeping, and the
declared next matrices.
