# Hurwitz-null mask and congruence-lift audit

Date: 2026-11-28

## 0. Outcome

Let `L=partial_Z+W partial_W`, let `P_dag` be the marked seed from
`T4-FILTERED-SEED-MULTIPLICATION-UNIFORM-SMITH-THEOREM.md`, and put

```text
H_16(W)=(W^8-1)^2=W^16-2W^8+1,
G(Z,W)=P_dag(Z,W) H_16(W).                            (0.1)
```

This fixed mask has two simultaneous properties:

```text
(D^h H_16(e^z))|_(z=0) = 0                         if h=0,
                        = 16^h-2*8^h in 16 Z        if h>=1,
H_16(2W)=1 mod 16.                                   (0.2)
```

Consequently every origin jet of `G(z,e^z)` is divisible by 16, while the
relative node orbit of `G` is congruent modulo 16 to that of `P_dag` after
the substitution `(Z,W)->(Z+1,2W)`.  Direct integral Smith calculation gives

```text
Smith(old G,L G,L^2 G)=(1,1,1),
Smith(new S_1G,S_1LG,S_1L^2G)=(1,1,2),
Smith(full)=(1,1,1,1,1,2),                            (0.3)
```

with the same half-column character, coefficient of `W` modulo 2.  Thus
the old incompatibility between the origin filter and the marked residue is
removed at the level of all mod-16 jets by a fixed `(3,18)` template.

It is **not** yet an exact arbitrary-order origin filter.  Passing from the
mod-16 jet kernel to the integral exact jet kernel has a separate, computable
Bockstein obstruction.  Finite exact calculations show that obstruction can
both vanish and be nonzero.  Dimension counting therefore does not settle
the lift.

```text
HURWITZ_NULL_MASK_ALL_ORIGIN_JETS_MOD16: PROVED
RELATIVE_SMITH_MARK_FOR_FIXED_MASK: PROVED
BOCKSTEIN_LIFT_CRITERION: PROVED
MULTIPLICATIVE_MASK_ACTIVE_BUDGET: INSUFFICIENT
CONGRUENCE_CONSTRAINED_HERMITE_PADE_ACTIVE_LIFT: OPEN
NONORIGIN_ROY_HALO_IMPROVEMENT: OPEN
SCHANUEL_PROVED: FALSE
```

## 1. Why the mask works

Write `D=d/dz` after `(Z,W)=(z,e^z)`.  For a pure mode `W^j`,
`D^h W^j|_0=j^h`.  Hence

```text
D^h H_16(e^z)|_0=16^h-2*8^h                         (1.1)
```

for `h>=1`; this is divisible by 16.  The zeroth value is zero.  By Leibniz,
all jets of `G=P_dag H_16` are therefore in `16 Z`.  In fact `P_dag` has
exact order 6 and `H_16(e^z)` exact order 2, so `G` has exact order 8.

At the relative node,

```text
H_16(2W)=2^16 W^16-2^9 W^8+1 = 1 mod 16.             (1.2)
```

Since `L` commutes with the substitution in the required orbit formula and
differentiating a coefficientwise multiple of 16 remains a multiple of 16,
the complete three-column relative orbit is unchanged modulo 16.  The exact
Smith factors in (0.3) are stronger than this congruence statement and are
checked separately.

The construction is a useful design rule: a **Hurwitz-null mask** is a
polynomial whose complete exponential jet is zero modulo the chosen modulus
at one node but which is a unit at the marked node.  It decouples local jet
compatibility from the relative Smith mark.

## 2. The exact lift obstruction

For bidegrees `(A,B)`, let

```text
Lambda_(A,B)=direct_sum_(0<=i<=A,0<=j<=B) Z Z^i W^j
```

and define the first-`T` jet map

```text
J_T: Lambda_(A,B) -> Z^T,
(J_T P)_h=D^h P(z,e^z)|_(z=0),  0<=h<T.              (2.1)
```

Its matrix entry in row `h` and column `(i,j)` is

```text
0                                      if h<i,
h!/(h-i)! * j^(h-i)                    if h>=i.       (2.2)
```

Suppose `g` is in `ker(J_T mod 16)`.  Define

```text
beta_16(g mod 16)=[J_T g/16] in coker(J_T).           (2.3)
```

This is well-defined: replacing `g` by `g+16r` changes the representative by
`J_T r`.  Moreover

```text
there is P=g+16r with J_T P=0
iff -J_T g/16 is in im(J_T)
iff beta_16(g mod 16)=0.                              (2.4)
```

Thus `beta_16` is the exact connecting obstruction to lifting a marked
mod-16 cylinder into the integral Hermite--Pade kernel.  This criterion is
elementary, but it prevents a serious false inference: `rank ker J_T>0`
does not imply that a prescribed residue class meets that kernel.

The checker computes (2.4) by row-Hermite normal forms of the column-image
lattice.  For the fixed residue `G`, it proves the following finite facts:

```text
(A,B,T)=(3,18,18): beta_16(G)=0,
(A,B,T)=(3,18,19): beta_16(G)!=0,
(A,B,T)=(4,22,24): beta_16(G)=0,
(A,B,T)=(4,22,25): beta_16(G)!=0,
(A,B,T)=(5,26,45): beta_16(G)=0.                      (2.5)
```

The first two apparent cutoffs therefore do not extrapolate uniformly in
`A`; the last line is included specifically to reject that extrapolation.
No all-parameter vanishing theorem for (2.3) is claimed.

## 3. A rigorous no-go for multiplicative filtering alone

There is an explicit all-depth marked family

```text
P_(r,m)=Z^r P_dag H_16^m,
ord_0 P_(r,m)(z,e^z)=6+r+2m,
bideg P_(r,m)=(3+r,2+16m).                            (3.1)
```

It interpolates between the old `Z^r` filter and the new Hurwitz-null mask,
and its relative marked residue is retained.  But under hard bidegree bounds
`deg_Z<=A`, `deg_W<=B`, every member satisfies

```text
ord_0 <= 6+(A-3)+2 floor((B-2)/16)
      <= A+B/8+O(1).                                  (3.2)
```

At the active scales

```text
A=N^(6/5),  B=N^(3/5),  T=N^(27/20-o(1)),             (3.3)
```

the right side of (3.2) is `N^(6/5+o(1))`, strictly below the required
`T`.  Therefore no product of the two available filters can solve the
active origin condition.  This is a theorem about this multiplicative
family, not a no-go for general Hermite--Pade cancellation.

## 4. What a positive Hermite--Pade theorem would need

The ambient coefficient count is

```text
D=(A+1)(B+1)=N^(9/5+o(1)) >> T.                       (4.1)
```

So the rational exact kernel is large.  A production theorem must prove all
of the following for a marked residue `g` (the fixed `G` is only one choice):

```text
1. beta_16(g)=0;
2. an integral affine lift P=g+16r has log height <=N^(1+o(1));
3. the same P has the required nonorigin Roy orbit/halo bounds;
4. its relative orbit keeps the order-two Smith mark.                (4.2)
```

A formal homogeneous Siegel estimate suggests the exponent

```text
2*(27/20)-9/5=9/10<1,                                 (4.3)
```

which is compatible with the height budget.  This is only a feasibility
signal.  Homogeneous Siegel bounds do not control the affine residue coset,
and (2.5) shows why the missing affine determinant cannot be omitted.

The next viable target is therefore a **residue-adapted Hermite--Pade
basis**: compute or factor the 2-primary Smith data of (2.2), choose the
marked mod-16 class inside the reduction of the saturated integral kernel,
and only then optimize height and the nonorigin halo.  The fixed mask (0.1)
provides a compact marked starting class, while `beta_16` is the exact test
that any proposed correction must pass.

## 5. Reproducibility

Run

```text
python computations/check_t4_hurwitz_null_mask_bockstein_lift.py
```

The checker uses exact integer arithmetic.  The largest finite lift test is
`(A,B,T)=(5,26,45)` and is intentionally small enough to avoid a large
memory footprint.
