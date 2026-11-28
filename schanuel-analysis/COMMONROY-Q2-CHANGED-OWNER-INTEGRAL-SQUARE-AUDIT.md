# Common--Roy `q=2` changed-owner integral square audit

Date: 2026-11-26

## 1. Verdict

The direct-sum first edge from the typed mixed corner is

```text
F=(f0,f1) : Z^12 -> Z^21 + Z^21,
rank(f0)=11, rank(f1)=10,
SNF(F)=(1^12).
```

There is a minimal lowering- and window-compatible completion to an
injective four-node integral square.  The two mode edges require supplement
chains of dimensions two and three:

```text
U0=(e1,e5),       U0 T=M0 U0,   M0[0,1]=-2,
U1=(e0,e4,e8),    U1 T=M1 U1,   M1[0,1]=-1, M1[1,2]=-4.
```

Put `g0=[f0;U0] : Z^12 -> Z^23` and
`g1=[f1;U1] : Z^12 -> Z^24`.  There is a smallest-rank common free owner
`D=Z^24`, with injective partner maps `j0,j1` and

```text
j0 g0 = j1 g1 : Z^12 -> D.
```

The equality has the intrinsic nonzero finite scalar `lambda=1`.  It does
not use the RH exchange scalar `kappa`.

This is a finite linear-algebra square.  It is not a uniform Common--Roy
frame, an analytic matched-pair theorem, a Rallis adjoint identity, or G1.

## 2. Why the original square is insufficient

Let

```text
K0=ker(f0)=<e1+e10>,
K1=ker(f1)=<e0+e9, e3-2e4+e11>.
```

The direct-sum map `F` is primitive and injective, so `K0 intersect K1=0`.
The unsupplemented universal pushout is

```text
Praw=(Z^21 + Z^21)/im(f0,-f1).
```

Since `SNF(f0,-f1)=(1^12)`, `Praw` is free of rank 30.  However, the common
path to `Praw` kills `K0+K1`; it has rank 9 and kernel rank 3.  Its nonzero
Smith factors are `(1^6,2,2,2)`.  Freeness of the pushout therefore does not
repair the failure of either individual mode edge.

Ignoring lowering, rank alone requires at least one supplementary row on
the `f0` side and two on the `f1` side.  Those three rows cannot form a typed
square.

## 3. Typed minimality forces five supplementary coordinates

All source coordinates have levels 0, 1 or 2, and right multiplication by
`T` moves a row to the next level.

For a homogeneous level-zero row `r`, evaluation on the generator of `K0`
satisfies

```text
(r T)[e5] = -2 r(e1+e10).
```

Thus every row detecting `K0` has a nonzero level-one successor.  A
`T`-stable supplement of `f0` has dimension at least two.  The displayed
`U0=(e1,e5)` attains the bound.

For `a=e0+e9`, the first generator of `K1`,

```text
(r T)[e4]   = -r(a),
(r T^2)[e8] = 4 r(a).
```

The three terms lie in distinct window levels.  Any homogeneous supplement
that detects `a` and is closed under `T` therefore has dimension at least
three.  The chain `(e0,e4,e8)` also detects the second generator because
`e4(e3-2e4+e11)=-2`; hence `U1` attains the bound.

Consequently the typed minimum is

```text
dim U0 + dim U1 = 2+3=5.
```

These are precisely the two missing lowering chains exposed by the original
five-coordinate mixed corner, now assigned as mode partners.

## 4. Integral pushout and minimal partner owner

The augmented maps have exact invariants

```text
rank(g0)=rank(g1)=12,
SNF(g0)=(1^12),
SNF(g1)=(1^9,2,2,2).
```

Set `J=(g0,-g1) : Z^12 -> Z^47`.  Its Hermite form is `[I12;0]`, so

```text
SNF(J)=(1^12),
P=coker(J)=Z^35.
```

The quotient map `Q:Z^47->P` gives a universal square with canonical partner
maps.  It is not the smallest target because it retains both free
complements.

The image of `g1` has a rank-12 saturation `Sat1` of index eight.  Exact
calculation gives

```text
Z^24=Sat1 + C1,       rank(C1)=12,
g1=Sat1 A,            SNF(A)=(1^9,2,2,2),
N=A T A^-1 integral,  N^3=0.
```

Thus the saturation is stable under lowering.  Since `g0` is primitive,
`Z^23=im(g0)+C0` with `rank(C0)=11`.  Define `D=Z^24`, take `j1=id`, map
`g0(x)` to `g1(x)`, and embed `C0` into eleven of the twelve directions of
`C1`.  This gives the exact square

```text
             g0
       Z^12 -----> Z^23
         |            |
      g1 |            | j0
         v            v
       Z^24 ----->   D=Z^24
             j1
```

and the common path has rank 12.  The target rank 24 is minimal because an
injective `j1` already embeds the rank-24 lower middle node.

The source lowering descends throughout the square.  Integral target
operators `S0,SD` exist with

```text
S0 g0=g0 T,   SD g1=g1 T,   S0^3=SD^3=0.
```

They vanish on the chosen complements and satisfy

```text
SD j0=j0 S0,   SD j1=j1 SD,   SD^3=0.
```

Equip `im(g0)` with the source filtration transported by `g0`, equip
`Sat1` with the saturation of the filtration transported by `g1`, and give
the eleven paired complement directions identical declared levels (the last
unpaired direction is free).  Then `j0,j1` are filtered maps.  Stability
follows from `N A=A T`; saturation introduces no new downward window edge.

The added rows are homogeneous in levels `(0,1)` and `(0,1,2)`, so no
lowering or window transition is introduced outside the existing three
levels.

## 5. Smith and Ext boundary

The square exists, but the minimal common path is not primitive:

```text
SNF(j0 g0)=(1^9,2,2,2).
```

Equivalently, its cokernel contains `(Z/2)^3`.  The partner asymmetry is

```text
SNF(j0)=(1^20,2,2,2),
SNF(j1)=(1^24).
```

Thus `j1` is primitive while `j0` is not.  The exact sequence defined by the
common path has a non-split 2-primary extension component; there is no
integral left inverse for the common path.  This is a Smith/Ext obstruction
to upgrading the minimal square to a primitive same-owner square, not an
obstruction to the square equality itself.

The obstruction is forced at the minimal dimension.  The mode-one map has
rank seven modulo 2.  Three supplementary rows can raise that rank by at
most three, so a three-dimensional supplement can never make its
twelve-dimensional image primitive.  A primitive completion would require
at least five mode-one supplement rows and is a different, nonminimal
problem.

This 2-primary extension is separate from the pre-existing changed-owner
loss

```text
SNF(D R_st)=(1,1,2,2).
```

Neither cost may be silently identified with the other.

## 6. Finite square scalar

Because the two paths are literally equal over `Z`, define

```text
lambda=1 in Z subset Q.
```

Then `lambda != 0` and

```text
j0 g0 = lambda * j1 g1.
```

This is an intrinsic finite scalar, with denominator one.  It is not the RH
`kappa/c`: no Fourier matching, exchange integral, adjoint identity or
Rallis norm has been proved for these maps.  In particular, `lambda=1`
cannot be used to infer analytic nonvanishing or chain determinant
cancellation.

## 7. Status

```text
ORIGINAL FREE PUSHOUT                                      CLOSED
ORIGINAL COMMON PATH INJECTIVE                             FALSE (KERNEL RANK 3)
MINIMAL UNTYPED SUPPLEMENT DIMENSIONS                      (1,2)
MINIMAL T/WINDOW-TYPED SUPPLEMENT DIMENSIONS               (2,3)
INTEGRAL FOUR-NODE PUSHOUT SQUARE                          CLOSED FINITELY
MINIMAL COMMON OWNER RANK                                 24
PARTNER MAPS INJECTIVE                                     CLOSED
COMMON PATH INJECTIVE                                      CLOSED
COMMON PATH PRIMITIVE                                      FALSE: (Z/2)^3
NONZERO FINITE SQUARE SCALAR                               1
RH MATCHED / ADJOINT / RALLIS SQUARE                       OPEN
UNIFORM q,N OWNER COST / NEAR-ISOMETRY / HS / G1           OPEN
```

Machine check:
`computations/check_commonroy_q2_changed_owner_integral_square.py`.
