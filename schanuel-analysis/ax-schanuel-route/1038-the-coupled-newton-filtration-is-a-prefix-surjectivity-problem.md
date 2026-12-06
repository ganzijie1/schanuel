# The coupled Newton filtration is a prefix-surjectivity problem

Status: a rigorous formulation of the honest cross-shell quotient, a
choice-free Pluecker boundary frame, and exact/modular page profiles for
`L=1,2,3,4`.  Every tested page is onto.  This is finite evidence, not an
all-`L` proof: the missing theorem is a uniform contraction of the Pluecker
frame (or, equivalently, a uniform right inverse on every page).

## 1. The filtration that permits cross-shell correction

For a transformed staircase column `c=(i,j,u,v)` put

```text
q0(c)=min(i,j)+u+v,       n0(c)=i-j+u-v.
```

Let `C_q` be the span of columns with `q0=q`, and let `R_q` be the central
row block of radial degree `q`.  The exact coefficient formula of Note 1031
gives

```text
A_(p,q)=0 for p<q,                              (1.1)
```

where `A_(p,q):C_q -> R_p`.  Put

```text
C_<=q = direct sum_(s<=q) C_s,
R_<=q = direct sum_(s<=q) R_s,
M_q   = A restricted from C_<=q to R_<=q,
B_q   = ker M_q.                                (1.2)
```

At page `q`, the correct domain before taking the next quotient is

```text
B_(q-1) direct_sum C_q,                         (1.3)
```

not the kernel inside `C_q`.  Taking the degree-`q` coefficient defines the
coupled page map

```text
d_q:B_(q-1) direct_sum C_q -> R_q.              (1.4)
```

Its kernel is exactly `B_q`.  The old boundary component in (1.3) is what
allows a `q0=q` leading term to absorb the degree-`q` error of a column from
an earlier shell.  Thus Notes 1034 and 1036 compute useful fixed-shell jets,
but not (1.4).

## 2. The prefix lemma

Write

```text
c_q=dim C_q,  r_q=dim R_q,
S_q=sum_(s<=q)(c_s-r_s),   S_(-1)=0.             (2.1)
```

**Prefix lemma.**  The following are equivalent for the square terminal
matrix `A`.

1. `A` is an isomorphism.
2. Every prefix map `M_q` is onto.
3. Every coupled page `d_q` is onto and the terminal surplus is zero.

Indeed, (1.1) says that future column shells vanish on `R_<=q`.  Hence the
rank of `M_q` equals the rank of the first row prefix inside the full
matrix.  If `A` is invertible, every subset of its rows is independent, so
`M_q` is onto.  Conversely, surjectivity of the pages gives the exact
sequences

```text
0 -> B_q -> B_(q-1) direct_sum C_q --d_q--> R_q -> 0,           (2.2)
```

and therefore

```text
dim B_q=S_q,        rank d_q=r_q.                (2.3)
```

At the terminal page `S_q=0`, so `ker A=0`; since `A` is square, it is an
isomorphism.  This is the precise all-degree target.  It is stronger and
cleaner than trying to separate each fixed shell independently.

The row count is already closed:

```text
r_q=2L+2q-2 floor((3 floor(q/(2L+1))+1)/2)+1.    (2.4)
```

The column count is also explicit without elimination:

```text
c_q = #{(i,j,u,v) in Lambda_L:
          min(i,j)+u+v=q},                       (2.5)
```

where `Lambda_L` is the total-degree/lex initial segment of Note 1027.
Equations (2.1), (2.4), and (2.5) give the boundary size before any matrix
rank is computed.

## 3. What the leading shell contributes

The diagonal block has the particularly simple formula

```text
[A_(q,q)]_(n,c)=q! 2^min(i,j) delta_(n,n0(c)).  (3.1)
```

Consequently

```text
rank A_(q,q)=#{n0(c):c in Lambda_L, q0(c)=q}.    (3.2)
```

This is a uniform theorem, not finite rank evidence.  The observed label
sets are intervals, so (3.2) is cheap to evaluate.  It also quantifies why
fixed-shell jets cannot be substituted for coupled elimination.  Once
`rank A_(q,q)<r_q`, the missing amount

```text
r_q-rank A_(q,q)                                (3.3)
```

must come from the old boundary `B_(q-1)`.  In the audited degrees this
amount eventually equals the whole row block, because the staircase has no
columns in the late valuations while old boundary states are still being
consumed.

## 4. A boundary frame with no RREF choice

There is a canonical, albeit very redundant, description of `B_q`.  Let
`m_q=sum_(s<=q)r_s` and view `M_q` as an `m_q` by `n_q` matrix.  For every
`(m_q+1)`-element subset

```text
J={j_0<...<j_(m_q)}
```

of active columns define the circuit

```text
v_J=sum_(a=0)^m_q (-1)^a
       det(M_q[:,J\{j_a}]) e_(j_a).              (4.1)
```

Laplace expansion gives `M_q v_J=0`.  If `M_q` has full row rank, the
vectors (4.1) span `B_q`: choose any nonzero maximal minor `I`; then the
circuits `v_(I union {j})`, for `j` outside `I`, give a basis after division
by `det M_q[:,I]`.  Thus (4.1) is a completely choice-free Pluecker boundary
frame and does not invoke RREF.

What is still missing is a **small uniform anchor or contraction** of this
frame.  The most tempting anchor already fails: order active columns by
`(q0,i,j,u,v)` and take the first `m_q`.  At `q=1` its ranks are

```text
L                  1    2    3    4
number of rows     8   12   16   20
anchor rank         7   10   13   16.            (4.2)
```

The defects are `1,2,3,4`.  Hence the desired boundary basis cannot be the
naive lowest-column Pluecker chart.  Formula (4.1) remains valid, but the
uniform proof must exploit a different chart or contract the whole circuit
frame locally.

## 5. Exact and modular page profiles

The checker constructs the full coupled matrix, not the fixed-shell jet.
Characteristic zero proves full rank for `L=1,2`; two unrelated large
primes prove it for `L=3,4`.  By the prefix lemma this certifies every page
in those four finite degrees.  The compact signatures are:

```text
L=1:
 c_q = 3,7,11,5,1
 r_q = 3,5,7,5,7
 S_q = 0,2,6,6,0
 rank A_(q,q) = 3,5,7,4,1

L=2:
 c_q = 5,13,22,31,40,39,32,21,5,0,0,0,0,0
 r_q = 5,7,9,11,13,11,13,15,17,19,19,21,23,25
 S_q = 0,6,19,39,66,94,113,119,107,88,69,48,25,0
 rank A_(q,q) = 5,7,9,11,13,11,9,7,3,0,0,0,0,0

L=3:
 c_q = 7,19,34,50,66,82,98,100,92,78,62,46,22,5,0,...,0
 r_q = 7,9,11,13,15,17,19,17,19,21,23,25,27,29,29,31,
       33,35,37,39,41,39,41,43,45,47,49
 S_q = 0,10,33,70,121,186,265,348,421,478,517,538,533,
       509,480,449,416,381,344,305,264,225,184,141,96,49,0
 rank A_(q,q) = 7,9,11,13,15,17,19,17,15,13,11,9,7,3,0,...,0

L=4:
 c_q = 9,25,46,70,95,120,145,170,195,202,195,178,155,130,
       105,80,55,30,6,1,0,...,0
 r_q = 9,11,13,15,17,19,21,23,25,23,25,27,29,31,33,35,37,
       39,39,41,43,45,47,49,51,53,55,53,55,57,59,61,63,65,
       67,69,69,71,73,75,77,79,81,83
 S_q = 0,14,47,102,180,281,405,552,722,901,1071,1222,1348,
       1447,1519,1564,1582,1573,1540,1500,1457,1412,1365,
       1316,1265,1212,1157,1104,1049,992,933,872,809,744,
       677,608,539,468,395,320,243,164,83,0
 rank A_(q,q) = 9,11,13,15,17,19,21,23,25,23,21,19,17,15,
       13,11,9,7,4,1,0,...,0.
```

In every line the actual coupled page rank is `r_q`; the difference between
`r_q` and the last line is supplied by `B_(q-1)`.  This is the first audit
that measures the cross-shell contribution itself.

## 6. Verification and remaining theorem

Run

```text
python tools/check-coupled-newton-shell-elimination.py 1 2 3 4
```

The calculation takes exact ranks in the first two degrees and modular
ranks at `1000003` and `1000033` in the next two.  It also computes every
`c_q,r_q,S_q`, every diagonal-shell rank (3.2), and the failed lowest-column
anchor (4.2).

The next theorem needed for the central minor is now sharply isolated:

```text
for every L and every q, construct a right inverse of d_q
whose coefficients and boundary support admit uniform control.             (6.1)
```

Surjectivity alone would close the algebraic central-minor problem via the
prefix lemma.  Controlled coefficients are additionally needed later for
the height/adelic part of the Ax--Schanuel route.
