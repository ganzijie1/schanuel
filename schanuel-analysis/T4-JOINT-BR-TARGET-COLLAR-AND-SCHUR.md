# T4 joint B/R target collar and controlled Schur interface

Date: 2026-11-26

## 1. Verdict

For the actual production map `Phi`, the smallest forward/backward-closed
bipartite collar seeded by a colour increase contains every old source
column. Thus the standard coordinate collar leaves no nonzero old source
common bulk. In the stable joint-growth range `M>=2`, `B>=1`, increasing the
ordinary-jet target cutoff `R` has the same consequence.

This is a production-map theorem obtained directly from the displayed
entries of `Phi`. It is not a statement about the undisplayed complete
signed four-face differential. In particular, it neither proves nor
disproves a non-coordinate common subcomplex.

The viable replacement is an explicit low-height integral block
elimination. A precise sufficient interface is given in Section 6.

## 2. Actual support graph

Rows and columns are labelled by

```text
row    y=(t,j,r),
column x=(s,m,k),
```

and the actual entry is

```text
Phi[y,x]
 =2^(mj) binom(r,t-s) m^(t-s)
    (k)_(r-t+s) j^(k-r+t-s).                         (2.1)
```

Make a bipartite graph with an edge exactly when (2.1) is nonzero. For an
adjacent parameter increase, seed the collar with every new target row and
close alternately under target-to-source and source-to-target incidence.
This is the unique smallest coordinate collar with no matrix edge between
it and its complement.

Write `d=t-s` and `a=r-d`. Away from the special zero values of `m,j`, the
support conditions are

```text
0<=d<=r,       0<=a<=k.                               (2.2)
```

The zero-mode and zero-colour conventions are retained exactly in the
checker; no generic-support replacement is used there.

## 3. Colour growth swallows every old source

Let `B_new>B_old`. For every old column `(s,m,k)`, choose the new row

```text
(t,j,r)=(s,B_old+1,0).                                (3.1)
```

Then

```text
Phi[(s,B_old+1,0),(s,m,k)]
 =2^(m(B_old+1))(B_old+1)^k !=0.                      (3.2)
```

Hence one backward-incidence step from the new-colour target face contains
all

```text
N_source=(q+1) M E                                   (3.3)
```

old source columns. The common old source complement has rank zero.

For `M>=2`, a target row is active precisely when

```text
max(0,r-E+1)<=t<=q+r.                                 (3.4)
```

Indeed choose `m=1`, `d` in the permitted interval, and `k=r-d`; this also
works at `j=0` because the remaining colour exponent is zero. Therefore the
number of active rows per colour is

```text
A(q,E,R)=sum_(r=0)^R [q+r-max(0,r-E+1)+1].            (3.5)
```

If `DeltaB=B_new-B_old`, the exact minimal colour-seeded target collar has

```text
(B_old+1) A(q,E,R)
 +DeltaB (q+R+1)(R+1)                                (3.6)
```

rows: every active old-colour row, plus every new-colour row including its
structural zero rows. The target complement consists only of structural
zero rows in old colours. It cannot support a useful common production map.

Thus the standard coordinate collar does not merely grow too quickly: it
eliminates the entire old source bulk as soon as `B` grows.

## 4. Ordinary-jet growth in the joint regime

Let `R_new=R_old+1`, with `M>=2` and `B>=1`. Every source with `m>0` has the
new-row witness

```text
(t,j,r)=(s+R_new,1,R_new),                            (4.1)
```

using `d=r`, `a=0`. In particular all `m=1` columns enter the collar.
Their old row `(s,1,0)` is also incident to every `m=0` column with the same
`s`; hence the alternating closure next reaches every zero-mode column.
Consequently every old source column lies in the minimal `R`-seeded collar.

The hypotheses are sharp for this uniform argument. At `M=1` or `B=0`,
zero powers can disconnect some columns, although the minimal witness in
`T4-FFR-HASSE-ADJACENCY-AUDIT.md` still shows that zero extension already
fails. The actual joint asymptotic family eventually has `M>=2,B>=1`, so
the all-source conclusion applies there.

## 5. Consequence for literal cancellation

For `B` growth, and for generic joint `R` growth, a coordinate decomposition

```text
Phi_old = Phi_common direct-sum Phi_old_face,
Phi_new = Phi_common direct-sum Phi_new_face           (5.1)
```

cannot have a nonzero source for `Phi_common`: closure of the new target
face already contains the whole old source. Hence the previously desired
norm-one `Cone(id)` cannot be obtained from the standard global coordinates
by enlarging a target collar.

This conclusion concerns the two-term production map. A chain-complex
conclusion would require the complete signed incidence matrices at every
degree. Four named face supports and `d^2=0` do not supply those matrices.

## 6. Exact integral Schur interface

Write the new production map relative to old/new coordinates as

```text
Phi_new=[[A,C],[B,D]],                                 (6.1)
```

where `A=Phi_old`, `B` is the new-target tail of old columns, and `C` is the
old-target part of new columns. A sufficient integral elimination datum is

```text
B=Y A,       C=A Z                                    (6.2)
```

with explicit integer matrices `Y,Z`. Then the unimodular shears

```text
L=[[I,0],[-Y,I]],       R=[[I,-Z],[0,I]]              (6.3)
```

give the exact block diagonalization

```text
L Phi_new R=[[A,0],[0,D-BZ]],                         (6.4)
```

because `BZ=YAZ=YC`. This restores a literal old block without a determinant
or Hilbert-rank cost. Required quantitative bounds are

```text
log ||Y||, log ||Z||,
log ||Y^(-shear)||, log ||Z^(-shear)|| =o(N^u),       (6.5)
```

equivalently the two unitriangular shears and their inverses must have
subcritical norm. Their Smith cost is one.

The two integral equations are independently decidable:

```text
B=YA  iff every row of B lies in row_Z(A),
C=AZ  iff every column of C lies in col_Z(A).          (6.5a)
```

Hermite or Smith normal form emits the solutions and detects failure. It
also gives the least denominator needed after rational saturation. The
one-cell example `A=[2]`, `B=C=[1]` has the same rational row and column
spaces but requires denominator `2` on both sides; hence rational rank data
cannot replace (6.2).

If only

```text
d_B B=Y A,       d_C C=A Z                            (6.6)
```

is available, (6.3) becomes a rational controlled isogeny. Its exact
inverse denominators, prime support and cyclic endpoint map must be emitted;
they may be charged once only after identification with the same BIR-7
consumer. Equality of rational row spaces is not enough.

For the distinguished constant and evaluation, the data must additionally
satisfy the literal fixing/transport equations. In the simplest fixed-line
form these include

```text
Y E_constant=0,
epsilon_new L^(-1)|old=epsilon_old.                  (6.7)
```

The actual T2 metric must be pulled through the same `L,R`; Smith
block-diagonalization alone gives no metric comparison.

## 7. Complex-level interface

Equation (6.4) proves only a two-term map statement. To obtain a common
subcomplex, one must emit shears `L_i,R_i` at every homological degree such
that they intertwine every complete signed differential, agree on shared
bases, and satisfy the analogues of (6.2) simultaneously. The transformed
residual differentials must still carry the constant, evaluation, BIR
consumer and T2 metric diagrams.

Until those matrices are supplied, the valid status is:

```text
standard-coordinate joint B/R common bulk       impossible;
production-map Schur replacement                exact condition emitted;
actual low-height Y,Z for Phi                    open;
complete signed four-face Schur complex          open.
```

## 8. Low-memory checker

Run

```text
python computations/t4_joint_br_target_collar.py
```

It evaluates (2.1) exactly, computes the alternating bipartite closure in
108 colour-growth and 108 jet-growth boxes, proves the active-row formula,
and verifies (6.4) on a nontrivial integer block example. It reports
`complete_signed_four_face_complex_claimed=False` and
`JOINT_BR_TARGET_COLLAR=PASS`.
