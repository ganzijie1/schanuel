# T4 canonical short-space cross-window audit

Date: 2026-11-28

## 0. Verdict

For a literal `R`-node saturated kernel lattice `L_R`, define the canonical
short space

```text
U_R(H)=span_Q{v in L_R: ||v||_2<=H}.                 (0.1)
```

Translation of the node interval is a coordinate isometry of kernel
lattices, so the short spaces in all translated windows are exactly the
translated copies of (0.1).  This canonicity still does not force fixed-
threshold cross-window observability.

There is an exact literal counterexample.  For

```text
(m,T,R,W)=(2,3,3,6),
```

the canonical space `U_R(sqrt(6))` has dimension two.  All four sliding
translates together have dimension eight, whereas the global kernel has
dimension nine.  Thus even **all** canonical short vectors in **all**
windows leave a one-dimensional common annihilator.  At the next threshold,
`U_R(sqrt(8))` is the full three-dimensional local kernel and its translates
do span all nine global dimensions.

For general thresholds `H_0<H`, the exact rank expansion is controlled by a
shell observability matrix.  If

```text
S_W(H)=sum_s tau_s U_R(H),
A_0=(K_W/S_W(H_0))^dual,
```

and `v_b` represent a basis of `U_R(H)/U_R(H_0)`, then

```text
dim S_W(H)-dim S_W(H_0)
 =rank (ell_a(tau_s v_b))_(a;s,b),  ell_a basis of A_0.  (0.2)
```

Hence a larger `exp(o(N))` threshold closes the active exception precisely
when its new successive-minimum shell is observable against every old
global annihilator.  Bombieri--Vaaler bounds the number of missing local
directions but gives no nonzero minor of (0.2).

```text
LOCAL_SHORT_SPACE_IS_TRANSLATION_CANONICAL:           PROVED
TWO_THRESHOLD_SHELL_OBSERVABILITY_RANK_FORMULA:       PROVED
CANONICAL_FIXED_THRESHOLD_MULTIWINDOW_OBSERVABILITY:  FALSE_IN_LITERAL_EXAMPLE
LITERAL_CANONICAL_H2_6_LOCAL_RANK:                     2
LITERAL_CANONICAL_H2_6_GLOBAL_SHIFT_RANK:              8_OF_9
LITERAL_CANONICAL_H2_8_GLOBAL_SHIFT_RANK:              9_OF_9
TRANSLATION_AND_OVERLAP_FORCE_CANONICAL_OBSERVABILITY: FALSE
ACTIVE_SHELL_OBSERVABILITY_MINOR:                      OPEN
ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                    OPEN
SCHANUEL_PROVED:                                       FALSE
```

## 1. Translation is an exact lattice isometry

Write a local coefficient vector as a distribution

```text
Lambda_c(p)=sum_(j=0)^(R-1) sum_(i=0)^(m-1)c_(i,j)p^(i)(j).
```

It lies in `L_R` exactly when it annihilates every polynomial of degree
less than `T`.  The same coefficient array placed at nodes `s,...,s+R-1`
acts as

```text
Lambda_(tau_s c)(p)=Lambda_c(p(X+s)).                (1.1)
```

Translation preserves degree, so (1.1) is zero for all such `p` if and only
if `Lambda_c` is.  The map `tau_s` only moves ambient coordinates and is
therefore an integral Euclidean isometry.  Consequently

```text
tau_s L_R=L_[s,s+R-1],
tau_s U_R(H)=U_[s,s+R-1](H).                         (1.2)
```

Thus the counterexample below uses the canonical set of all short vectors;
there is no arbitrary local-subspace choice.

## 2. Exact two-threshold expansion lemma

Let `K_W=ker_Q(J_W)` and let the allowed shifts be
`0<=s<=W-R`.  Define `S_W(H)` as in the verdict.  For `H_0<H`, choose
vectors `v_1,...,v_t in U_R(H)` whose classes form a basis of

```text
U_R(H)/U_R(H_0).                                     (2.1)
```

The quotient map `K_W -> K_W/S_W(H_0)` sends the enlarged shifted span to
the span of the classes `tau_s v_b`.  Therefore

```text
S_W(H)/S_W(H_0)
 =span_Q{[tau_s v_b]:0<=s<=W-R,1<=b<=t}.             (2.2)
```

Dualizing (2.2) proves (0.2).  In particular:

* local rank expansion (`t>0`) need not by itself imply global expansion,
  because all new shifted classes may vanish in the old global quotient;
* closure occurs if and only if the matrix in (0.2) has row rank
  `dim A_0`;
* a quantitative integral reconstruction additionally requires a controlled
  nonzero maximal minor after rational dual denominators are cleared.

This is the requested two-threshold lemma.  It converts the vague instruction
"raise the threshold" into one exact cross-window rank supplier.

## 3. Complete canonical enumeration in a literal jet lattice

Take `m=2`, `T=3`, and `R=3`.  A saturated integral basis of the local
kernel is the column matrix

```text
B = [ 2  3  4
      1  2  3
     -2 -4 -4
      1  0  0
      0  1  0
      0  0  1 ],                                    (3.1)
```

with Gram matrix

```text
G=B^tB=[10 16 19
        16 30 34
        19 34 42].                                  (3.2)
```

Its inverse is

```text
G^(-1)=[ 4/5   -1/5    -1/5
        -1/5   59/130 -18/65
        -1/5  -18/65   22/65].                      (3.3)
```

For an integral coefficient vector `a`, Cauchy--Schwarz in the `G` metric
gives

```text
a_i^2 <= (a^tGa)(G^(-1))_(i,i).                     (3.4)
```

Thus `a^tGa<=8` forces `|a_0|<=3`, `|a_1|<=2`,
`|a_2|<=2`.  Exhaustion of this rigorously bounded box gives the successive
rank jumps

```text
norm squared 4: rank 1,
norm squared 6: rank 2,
norm squared 8: rank 3.                              (3.5)
```

Representatives for the three new directions are

```text
a=(0,-1,1),   Ba=( 1,1,0,0,-1,1),       ||Ba||^2=4,
a=(-2,0,1),   Ba=( 0,1,0,-2,0,1),       ||Ba||^2=6,
a=(-1,-1,1),  Ba=(-1,0,2,-1,-1,1),      ||Ba||^2=8. (3.6)
```

Therefore (3.5) describes the spans of **all** integral vectors at the
three thresholds, not merely three selected vectors.

## 4. Sliding ranks and the common canonical exception

Embed the first two vectors in (3.6) into each of the four windows
`{s,s+1,s+2}`, `s=0,1,2,3`, in the six-node ambient space.  Exact rational
row reduction gives

```text
dim S_6(sqrt(6))=8,
dim K_6=2*6-3=9.                                    (4.1)
```

The integral functional supported on the value coordinates of the even
nodes,

```text
y=e_(value,0)+e_(value,2)+e_(value,4),               (4.2)
```

annihilates every shifted vector of squared norm at most six, but does not
annihilate `K_6`.  It spans the remaining quotient dual modulo the ordinary
three-dimensional jet row space.

At squared threshold eight, the third vector in (3.6) enters.  Its shifts
pair nontrivially with (4.2), and exact row reduction gives

```text
dim S_6(sqrt(8))=9.                                  (4.3)
```

Thus the shell observability matrix (0.2) has rank one here, exactly the
dimension needed to close the old exception.  The same example proves that
translation isometry, overlap, use of every sliding window, and canonicity
alone do not make the matrix nonzero at the lower threshold.

## 5. Active implication

For an active large window, Bombieri--Vaaler and the Hadamard upper bound
give

```text
codim U_R(H)<=log covol(L_R)/log H.                  (5.1)
```

Two admissible choices such as

```text
log H_0=N/log N,       log H=N/log log N             (5.2)
```

are both `o(N)`.  Formula (5.1) gives a better local upper bound at `H`,
but it does not prove that the newly admitted vectors have nonzero image in
the old global exceptional quotient.  The literal example shows exactly
the missing datum.

A valid next theorem must prove, for the actual jet successive-minimum
shell between two `exp(o(N))` thresholds, that the matrix in (0.2) has rank
comparable to the old exceptional dimension.  Iterating such a theorem
would close the canonical cross-window exception without ever using the
supercritical minimal-window basis.  No such active shell-minor estimate is
proved here.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_canonical_short_space_cross_window.py
```

The checker verifies saturation of (3.1), the exact Gram inverse and bounded
enumeration, canonical ranks at all three thresholds, all sliding ranks,
the common annihilator, the two-threshold rank identity, and every status
marker.

