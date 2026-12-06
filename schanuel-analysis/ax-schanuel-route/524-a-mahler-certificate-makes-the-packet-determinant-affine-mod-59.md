# A Mahler certificate makes the packet determinant affine modulo 59

## Status

`THEOREM / EXECUTABLE CERTIFICATE / OPEN INPUT`.  Note 521 constructs the
correct analytic `48 x 48` Katz--Iwasawa packet complex at `Q=7,p=59`.
The present note isolates the exact finite certificate that would turn that
complex into an analytic Hensel determinant and a primitive rank-one Ext
class.  The theorem does not use the discontinuous raw weight interpolation.
No genuine Katz coefficient matrix has yet been supplied to the checker, so
the checker currently proves only its own synthetic tests.

## 1. The strong Mahler expansion supplied by a bounded measure

On one Teichmuller component write `K=K_0+58s`.  For
`x in Z_59^x`, put

\[
 x^{58}=1+59q(x),\qquad q(x)\in\mathbf Z_{59}.               \tag{1.1}
\]

If one packet entry is the moment of a fixed bounded measure, then

\[
 \int f(x)x^{58s}\,d\mu(x)
 =\sum_{m\ge0}59^m
   \left(\int f(x)q(x)^m\,d\mu(x)\right){s\choose m}.        \tag{1.2}
\]

Thus the direct Katz matrix has a Mahler expansion

\[
 \boxed{B(s)=\sum_{m\ge0}59^m C_m{s\choose m}},\qquad
 C_m\in M_{48}(\mathcal O),                                  \tag{1.3}
\]

with the `C_m` uniformly bounded.  Equation (1.3) is substantially stronger
than continuity.  It is the all-order Kummer/Amice certificate that the raw
recurrence matrices fail to possess.

Equivalently,

\[
 \Delta^mB(0)\in59^mM_{48}(\mathcal O)                       \tag{1.4}
\]

for every `m`.  A finite list of values can test finitely many instances of
(1.4), but only bounded-measure provenance proves it for all `m`.

## 2. The analytic determinant theorem

Let `A` be the `59`-adically complete algebra of integral analytic functions
on the weight disc, and let `B` satisfy (1.3).

### Theorem 2.1 (Mahler determinant certificate)

Assume:

1. the reduction of `B_0=C_0` has rank 47;
2. one declared `47 x 47` minor of `B_0` is a unit;
3. write `C_1=Delta B(0)/59` and put

\[
 d_0=\frac{\det B_0}{59}\pmod {59},\qquad
 \eta=\operatorname {tr}(\operatorname {adj}(\bar B_0)\bar C_1).
                                                                    \tag{2.1}
\]

Then:

1. the same `47 x 47` minor is a unit in `A`;
2. `det B` is globally divisible by 59 in `A`, so
   `D=det(B)/59` is integral analytic;
3. modulo 59,

\[
 \boxed{D(s)=d_0+\eta s};                                    \tag{2.2}
\]

4. if `eta` is nonzero, `a=-d_0/eta in F_59` is the unique residual zero,
   `D'(a)=eta mod 59`, and Hensel gives a unique
   `alpha in Z_59` with `alpha=a mod 59` and `D(alpha)=0`;
5. in the local analytic ring at `(59,s-alpha)`, invertible row and column
   operations give

\[
 B\sim\operatorname {diag}(1^{47},59D).                      \tag{2.3}
\]

Consequently

\[
 \operatorname {coker}B\simeq A/(59D)                        \tag{2.4}
\]

and it realizes the primitive extension

\[
 0\longrightarrow A/(59)\xrightarrow{D}A/(59D)
 \longrightarrow A/(D)\longrightarrow0.                    \tag{2.5}
\]

Its class is the generator of
`Ext^1_A(A/(D),A/(59))=A/(59,D)`.

### Proof

The Mahler functions satisfying `Delta^m f in 59^m A` form a ring: the
finite-difference product rule expresses `Delta^m(fg)` as sums of products
whose difference orders add to `m`.  Hence every Mahler coefficient of
`det B` of order `m` is divisible by `59^m`.  Rank 47 makes its constant
coefficient divisible by 59 as well.  This proves global divisibility.
After division by 59, all coefficients of order at least two vanish modulo
59, giving (2.2).  The coefficient of `s` is the first determinant
differential, which is the adjugate pairing in (2.1).

The declared complementary minor is a unit modulo the maximal ideal and
remains a unit throughout the disc because (1.3) makes its reduction
constant.  Gaussian elimination leaves one scalar entry, equal to the
determinant up to that unit, proving (2.3)--(2.4).  If `eta` is a unit,
`(59,D)` is a regular parameter pair.  Exactness and primitivity of (2.5)
follow, and its Yoneda class is 1 modulo `(59,D)`.  This also identifies
`eta` with the primitive kernel--cokernel derivative pairing times the
declared complementary-minor unit.

## 3. What must be computed for the 48-point packet

Only the following finite objects are needed once (1.3) has been proved
from the Katz measure:

1. `B_0` modulo `59^3`;
2. `C_1=Delta B(0)/59` modulo `59^2`;
3. fixed row and column index sets for a unit `47 x 47` minor.

The checker computes

\[
 d_0=\det(B_0)/59,
 \quad
 \eta=\frac{\det(B_0+59C_1)-\det(B_0)}{59}\pmod {59},        \tag{3.1}
\]

checks the minor, and verifies directly that the predicted residual root
makes the determinant divisible by `59^2`.  Formula (3.1) equals (2.1), but
avoids constructing a 48 by 48 symbolic adjugate.

The input format of
`check-q7-p59-analytic-determinant-certificate.py` is JSON with fields

```text
prime: 59
size: 48
mahler_0: 48 by 48 integer matrix B_0
mahler_1_div_p: 48 by 48 integer matrix C_1
minor_rows: 47 distinct indices
minor_columns: 47 distinct indices
```

The JSON is only a finite algebra certificate.  It cannot certify that its
matrices came from the measures of Note 521; that provenance and the
all-order bound (1.3) must appear in a mathematical derivation or in a
separate exact measure-construction program.

## 4. Exactly what 59 sampled weights can prove

Without (1.3), values at all 59 residues prove only facts about a function
on `F_59` and its unique degree-`<59` representative.  They can:

1. locate the observed `p^3` Smith fibres;
2. compute the degree-`<59` interpolation polynomial;
3. falsify a proposed Mahler certificate when the sampled matrices violate
   its necessary congruences or when `D mod 59` is not affine.

They cannot prove:

1. that all higher Mahler coefficients satisfy (1.3);
2. that one fixed 47-minor is a unit in an analytic family;
3. global divisibility `det B in 59A` rather than divisibility at samples;
4. the analytic derivative of `D` or a Hensel digit; or
5. that fibrewise residual lines are specializations of one primitive Ext
   class.

This remains true even for exact values at all 59 integer representatives.
The polynomial

\[
 59\prod_{a=0}^{58}(s-a)                                    \tag{4.1}
\]

vanishes at every sampled integer but, after division by 59, changes the
derivative at each simple sample by a unit.  If values are known only modulo
`59^2`, the smaller perturbation `59(s^59-s)` is already invisible at all
59 residues and changes the divided derivative by `-1` modulo 59.

Thus the old values `11,39` become genuine derivatives only if an
independent measure construction proves (1.3) and identifies its `B_0,C_1`
with the matrices used to obtain those values.  The raw continuity failure
of Note 520 proves that this identification cannot be an invertible analytic
gauge of the existing recurrence lattice.

## 5. Relation to the primitive Ext class

The three numerical conditions have distinct roles:

```text
unit 47-minor       -> one coherent residual generator;
det B = 59 D        -> vertical Hasse class times horizontal divisor;
D'(alpha) a unit    -> transverse divisor and unique Hensel zero.
```

Together they force `coker B=A/(59D)`, whose first Fitting ideal is the
unit ideal.  The split module `A/(59) direct-sum A/(D)` has the same zeroth
Fitting ideal `(59D)` but first Fitting ideal `(59,D)`.  Retaining the full
matrix or filtered cokernel therefore proves primitivity; retaining only the
interpolated determinant does not.

For the present packet the unit-minor and derivative checks must be made on
the direct Katz matrix of Note 521.  The fixed-fibre raw minor and framing
are useful comparison targets, but they cannot substitute for these checks.

## 6. Current verdict

The analytic theorem is now finite once a genuine Katz measure certificate
is available.  The minimum new arithmetic computation is `B_0`, `C_1`, and
one complementary minor in the normalization of Note 521.  Until those are
computed, the executable checker is deliberately a framework with synthetic
self-tests, not evidence that either observed raw residue is an analytic
zero.  This keeps the finite scan, the analytic interpolation theorem, and
the primitive Ext conclusion logically separate.
