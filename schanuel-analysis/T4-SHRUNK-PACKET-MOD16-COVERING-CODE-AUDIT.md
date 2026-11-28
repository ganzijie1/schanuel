# Shrunk-packet mod-16 covering-code audit

Date: 2026-11-28

## 0. Verdict

Let `Lambda` be the rank-`d` filtered coefficient lattice, let `K` be the
same-owner balanced Roy body, and let

```text
R_i in epsilon_i K intersect Lambda,       1<=i<=s,
Phi:(Z/16)^s -> Q=Lambda/16Lambda,
Phi(t)=sum_i t_i R_i mod 16Lambda.                    (0.1)
```

For the centered Lee weight

```text
Lee_16(t)=min_(k in Z)|t+16k| in {0,...,8},
```

define the target lift score

```text
TLS_G(Phi,epsilon)
 =min {sum_i epsilon_i Lee_16(t_i): Phi(t) in G}.     (0.2)
```

This is the correct covering-code invariant for the Roy problem.  It
simultaneously records the mod-16 hit and the analytic cost of lifting it.
Balanced convexity gives the exact implication

```text
rho_G(K)<=TLS_G(Phi,epsilon).                         (0.3)
```

Consequently `TLS_G<=1` proves literal membership in the original `K`, with
no `16^d` pointwise multiplier.  The invariant is finite and computable by
a weighted shortest-path, integer-programming, or complete Lee-enumerator
calculation.

For coverage of every class, `Phi` must be surjective.  Over `Z/16`, this is
equivalent to full rank after reduction modulo two, so necessarily `s>=d`.
If `s=d` and the columns form an invertible matrix, centered coordinates give

```text
max_g min_(Phi(t)=g) sum_i Lee_16(t_i)<=8d.           (0.4)
```

Thus the deterministic minimal-packet baseline is

```text
s=d,                epsilon_i<=1/(8d).               (0.5)
```

It already avoids a `16^d` height cost.  At the active Roy rank
`d=N^(9/5+o(1))`, shrinking by `1/(8d)` costs only
`d log(8d)=N^(9/5+o(1))log N` in the volume ledger, below the available
`N^(14/5+o(1))` coefficient-volume logarithm.  The resulting bounded Lee
combination remains in `K`, so it does not spend the analytic smallness
scale `N^(27/20)`.

Redundancy can improve the required shrinkage.  For `s=alpha d`, the
Lee-ball entropy predicts a radius `R=delta_alpha s`, where

```text
H_16(delta_alpha)=1/alpha,
F(z)=1+2(z+...+z^7)+z^8,
H_16(delta)=log_16 min_(0<z<=1) F(z)/z^delta.         (0.6)
```

For example, `alpha=2` gives `R/d about 1.27513`, and `alpha=4` gives
`R/d about 0.856115`, instead of the systematic worst-case `8d`.  A
covering theorem at this radius would permit respectively
`epsilon about 0.78423/d` and `epsilon about 1.16807/d`.  These entropy
numbers are sphere-covering thresholds, not an unconditional theorem for
the actual Roy columns.

Random codes and Construction A prove abstract code existence and provide
diagnostics, but they do not generate same-owner Roy vectors.  To transfer
them, one must prove that reductions of the actual points of
`epsilon_i K intersect Lambda` have the required mod-2 rank, dual distance,
and Lee-enumerator bounds.  This distribution theorem is currently absent.

```text
TARGET_LIFT_SCORE_TLS:                                DEFINED
RHO_G_LE_TLS:                                         PROVED
TLS_LE_ONE_IMPLIES_LITERAL_ROY_BODY_HIT:              PROVED
ALL_CLASS_COVERING_REQUIRES_S_GE_D:                   PROVED
SYSTEMATIC_PACKET_BASELINE:                           (s,epsilon)=(d,1/(8d))
SYSTEMATIC_PACKET_PAYS_16_POWER_POINT_HEIGHT:         FALSE
SYSTEMATIC_SHRINK_VOLUME_COST:                        d*log(8d)
SYSTEMATIC_SHRINK_VOLUME_COST_SUBCRITICAL:            TRUE
WEIGHTED_LEE_ENUMERATOR_TLS_CERTIFICATE:              CONSTRUCTED
DUAL_DISTANCE_FOURIER_TLS_CERTIFICATE:                CONSTRUCTED
DUAL_DISTANCE_ALONE_IMPLIES_SMALL_TLS:                FALSE
RANDOM_Z16_CODE_ABSTRACT_SUPPLIER:                    AVAILABLE
CONSTRUCTION_A_SAME_OBJECT_ROY_SUPPLIER:              FALSE
ROY_REDUCTION_PSEUDORANDOMNESS:                       OPEN
ROY_SHRUNK_PACKET_FULL_MOD2_RANK:                     OPEN
ROY_SHRUNK_PACKET_TLS_LE_ONE:                         OPEN
WINDOW_UNIFORM_TLS_CERTIFICATE:                       OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. The shrunk-packet covering theorem

Choose for each `t in Z/16` its centered representative in
`{-8,-7,...,7}`.  If `Phi(t)=g`, then

```text
P(t)=sum_i centered(t_i) R_i
```

belongs to the cylinder `g+16Lambda`.  Since `R_i in epsilon_i K` and `K`
is balanced and convex,

```text
P(t) in (sum_i epsilon_i Lee_16(t_i))K.               (1.1)
```

Minimizing first over the fibre and then over `g in G` proves (0.3).

This yields the theorem:

```text
ShrunkPacketMod16CoveringCode:
  same based columns R_i own the origin filtration, Roy halo,
  mod-16 map, and relative-edge consumer;
  R_i in epsilon_i K;
  G is the filtered marked good set;
  TLS_G(Phi,epsilon)<=1;
  -------------------------------------------------------------
  P=sum centered(t_i)R_i lies in K and in a good cylinder.
                                                               (1.2)
```

No primitivization or division by content is allowed after (1.2).

For unequal shrinkages, (0.2) is a shortest-path problem on the finite
group `Q`: start at zero, and for each column allow the sixteen transitions
`x -> x+tR_i` with cost `epsilon_i Lee_16(t)`.  Dynamic programming gives
the exact TLS for an explicit finite packet without enumerating
`16^s` coefficient vectors.

## 2. Algebraic rank and the deterministic baseline

A matrix over the local ring `Z/16` is onto `(Z/16)^d` if and only if its
reduction modulo the maximal ideal `(2)` has rank `d`.  This is Nakayama's
lemma in this finite setting.  Therefore

```text
Phi onto  <=> rank_F2(Phi mod 2)=d,       and s>=d.   (2.1)
```

If `s=d`, an invertible matrix gives a unique coefficient vector for every
target.  Centering its coordinates proves (0.4).  With uniform shrink
`epsilon`, all-class literal coverage follows from

```text
8d epsilon<=1.                                       (2.2)
```

This bound is worst-case sharp for a systematic generator: the target with
all systematic coordinates equal to eight has Lee cost `8d`.

For a target set `G` rather than all of `Q`, surjectivity and `s>=d` are not
necessary.  If `|G|=16^(d-kappa)`, a random-position heuristic places the
threshold near `s=kappa`, and the exact information bound for a coefficient
set `T` is

```text
|T| |G| >= 16^d.                                     (2.3)
```

Equation (2.3) is necessary for uniform guaranteed intersection over all
relative positions, and is the first-moment threshold in a random model.
It is not sufficient for the structured Roy image.

## 3. Complete Lee enumerators and an exact Fourier formula

For uniform shrinkage define the fibre Lee enumerator

```text
A_g(z)=sum_(Phi(t)=g) z^(sum_i Lee_16(t_i)).          (3.1)
```

Then the least exponent occurring in `A_g` is the minimal Lee lift of `g`.
For unequal `epsilon_i`, use the multivariate monomial
`prod_i z_i^Lee(t_i)` or the real exponent
`x^(sum epsilon_i Lee(t_i))`.

Let `Q^*=Hom(Q,Z/16)` and put

```text
F_a(z)=sum_(t in Z/16) z^Lee_16(t) exp(2 pi i at/16).
```

Character orthogonality gives the exact identity

```text
A_g(z)=16^(-d) sum_(y in Q^*) exp(-2 pi i y(g)/16)
                    prod_i F_(y(R_i))(z).             (3.2)
```

This is the finite Construction-A/Poisson formula for the packet.  It is a
checker for an actual same-owner column matrix, not a license to replace
that matrix by an independent random code.

## 4. Dual distance plus a tail bound

For `0<z<=1`, let

```text
beta(z)=max_(a!=0) |F_a(z)|/F_0(z) <1,
D_perp=min_(0!=y in Q^*) #{i:y(R_i)!=0 mod 16}.       (4.1)
```

The quantity `D_perp` is a column-dual distance.  Formula (3.2) implies, for
the product distribution

```text
Pr_z(t)=prod_i z^Lee(t_i)/F_0(z),
```

the uniform discrepancy bound

```text
|Pr_z(Phi(t)=g)-16^(-d)|
 <=16^(-d)(16^d-1) beta(z)^D_perp.                   (4.2)
```

Put

```text
E=(16^d-1)beta(z)^D_perp.
```

Let `W=sum_i Lee(t_i)`.  A Chernoff bound gives

```text
Pr_z(W>R)
 <= inf_(theta>0)
    exp(-theta R)(F_0(z exp(theta))/F_0(z))^s.        (4.3)
```

For a good set `G`, (4.2)--(4.3) prove a low-weight hit whenever

```text
|G|16^(-d)(1-E) > Pr_z(W>R).                         (4.4)
```

Then some `t` has `Phi(t) in G` and `W<=R`, so uniform
`epsilon<=1/R` proves `TLS_G<=1`.  This is a fully checkable dual-distance
TLS certificate.

Large `D_perp` alone is insufficient: if shrinkages are not charged, the
only available coefficients may have Lee cost too large.  Conversely a
small Lee ball is useless if all its words map into the wrong residue
submodule.  Conditions (4.2) and (4.3) are the two ledgers that must meet.

For unequal weights, replace the product in (3.2) by
`prod_i F_(y(R_i))(z^(epsilon_i))` and use the corresponding weighted
Chernoff transform.

## 5. Lee-ball entropy and packet budgets

The one-coordinate Lee enumerator is

```text
F(z)=1+2z+2z^2+...+2z^7+z^8.                         (5.1)
```

For `R=delta s`, the exponential size of the Lee ball is

```text
|B_s^Lee(delta s)|=16^(s H_16(delta)+o(s)).           (5.2)
```

Thus any all-output covering needs

```text
s H_16(R/s)>=d.                                      (5.3)
```

For random codes with `s=alpha d`, (5.3) predicts the following thresholds:

```text
alpha       delta_alpha       R/d=alpha delta_alpha
  1.25       1.663406             2.079258
  1.50       1.102959             1.654438
  2.00       0.637566             1.275132
  3.00       0.328184             0.984551
  4.00       0.214029             0.856115
  8.00       0.082816             0.662530
```

For fixed `alpha>1`, this still asks for `epsilon=Theta(1/d)`, but with a
much better constant than (2.2).  If `s=d^(1+eta)`, the sparse Lee-ball
regime gives heuristically

```text
R=Theta(d/log(s/d)),       epsilon=Theta(log(s/d)/d). (5.4)
```

The shrink-volume charge remains

```text
d log(1/epsilon)=O(d log d),                          (5.5)
```

which is subcritical against `N^(14/5)` when `d=N^(9/5)`.  Producing
`s>d` distinct same-owner points and proving their residue distribution is
the actual bottleneck, not this exponent ledger.

At `alpha=1`, entropy describes a typical target near Lee weight `4d`; it
does not improve the worst-case covering radius of a bijective square code,
which is exactly `8d`.  This distinction prevents a random-target estimate
from being substituted for all-class coverage.

## 6. Random codes and Construction A

For a uniformly random `d` by `s` matrix over `Z/16`, surjectivity is
equivalent to full rank of its mod-two reduction.  Its exact probability is

```text
prod_(j=0)^(d-1) (1-2^(j-s)).                         (6.1)
```

Thus `s=d+c` gives positive probability bounded away from zero for fixed
`c`, and `c=O(log(1/delta))` makes failure probability small.  Once full
rank holds, selecting an invertible `d`-column submatrix recovers the
deterministic `8d` bound.

Random-code Lee entropy can improve that radius, and Construction A packages
a mod-16 code `C` as

```text
Lambda_C={x in Lambda: x mod 16 in C},
[Lambda:Lambda_C]=16^d/|C|.                          (6.2)
```

Neither construction proves the Roy statement.  External random columns
are not polynomials in the actual Roy short body; an abstract Construction-A
lattice does not inherit the origin zeros, analytic halo, or relative-edge
map.  A valid transfer needs a theorem that sampling actual points from
`epsilon K intersect Lambda` yields a reduction matrix satisfying (2.1),
(4.1), and (4.4), with all metrics attached to those same points.

## 7. Roy parameter decision

With

```text
d=N^(9/5+o(1)),        u=27/20,
```

the deterministic baseline has

```text
s_min=d,
epsilon_base=1/(8d)=N^(-9/5+o(1))/8,
log shrink-volume=d log(8d)=N^(9/5+o(1))log N.       (7.1)
```

This is affordable in the coefficient-volume budget and preserves the
literal analytic body after the final centered combination.  But it
requires `d` mod-two independent actual points already inside `K/(8d)`.
The current Waldschmidt theorem controls only a near-full rational short
space in the unshrunk body and does not supply this.

A redundant packet with `s=alpha d` and certified Lee radius
`R=c_alpha d` would need only

```text
epsilon<=1/(c_alpha d).                               (7.2)
```

The gain is a constant for fixed `alpha`, or a logarithm for polynomially
larger `s`.  It is useful, but it does not remove the need for a mod-16
distribution theorem.

No pointwise factor `16^d` occurs in (1.2), (4.4), or (7.2).  The finite
quotient appears only through a bounded centered lift, a code enumerator,
or a determinant entropy.  This is the required distinction from the fatal
`exp(N^(9/5))` point-height route.

## 8. Window interface

The H12-style supplier must output, uniformly on the required scales, the
same based map `Phi_N` together with:

```text
1. R_(N,i) in epsilon_(N,i) K_N under one halo owner;
2. image(Phi_N) intersects the filtered marked G_N;
3. TLS_(G_N)(Phi_N,epsilon_N)<=1, certified either directly,
   by the enumerator, or by (4.4);
4. s_N and every inverse/minor/halo constant are uniform in the window;
5. the selected centered combination feeds the same relative-edge map.
```

An abstract random code chosen after the scale, or a Construction-A lattice
with unrelated columns, fails items 1 and 5.  A packet with rank only over
`Q` fails item 2.  A mod-16 surjection with unshrunk columns fails item 3.
No current theorem supplies all five clauses at one scale or uniformly in
an H12 window.

## Sources

- The finite Fourier formula is character orthogonality/Poisson summation on
  `(Z/16)^d`; no probabilistic assumption is used in (3.2).
- For the lattice transference and Gaussian framework behind the random and
  Poisson comparisons, see W. Banaszczyk,
  [Inequalities for convex bodies and polar reciprocal lattices in R^n](https://doi.org/10.1007/BF02574039).
- For modern covering-radius control by log-concave/Gaussian measures, see
  B. Letwin, V. Reis and T. Rothvoss,
  [Strongly log-concave measures and lattices](https://arxiv.org/abs/2610.29238).
