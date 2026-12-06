# Every clean endpoint band is a nested Newton jet

Status: an exact all-`L`, all-page coefficient formula for the endpoint
map in the clean range, together with its page-to-page moment recursion.
Finite staircase audits are supplied for `2<=L<=5`.  This note does **not**
prove that the endpoint map on `B_(q-1)` is onto; it identifies the precise
nested jet map for which a uniform right inverse is still required.

## 1. One depth coordinate labels every positive row

For any row `(q,n)` put

```text
D=q+L-n.                                             (1.1)
```

For a transformed source column `c=(i,j,u,v)`, write

```text
e=i-j,   r=min(i,j),   delta=L-e-r,
(1+x)^|e| (2+x)^r = sum_h a_h(e,r)x^h.              (1.2)
```

The node triangle `|e|+r<=L` implies `delta>=0`.  In the original
coefficient formula introduce the two exponential exponents `p,s`.  The
two equations

```text
q=r+h+p+s,             n=e+p-s                       (1.3)
```

are equivalent to

```text
2r+delta+h+2s=D,       p=q-r-h-s.                   (1.4)
```

Consequently the exact transformed entry at `(q,q+L-D)` is

```text
Phi_(q,D)(c)
 = q! sum_(h,s: 2r+delta+h+2s=D) a_h(e,r)
       [u!S(p,u)] [v!S(s,v)]/(p!s!),                (1.5)
```

where `p=q-r-h-s`, and a term is zero unless `p>=u` and `s>=v`.
This is an integral identity after multiplying by `q!`; it is not inferred
from a finite rank computation.  The negative row is obtained by reflection:

```text
Phi_(q,D)^-(i,j,u,v)=Phi_(q,D)(j,i,v,u).             (1.6)
```

For `q=2L+2` and `D=2,3`, (1.5) is exactly Note 1044.

## 2. The whole clean endpoint band is a consecutive depth flag

Write a clean page as

```text
q=2L+1+t,                    1<=t<=2L-2.             (2.1)
```

By Note 1047 its positive endpoint labels are

```text
5L-q+1,...,q+L-2.
```

Substitution in (1.1) identifies them, in reverse order, with

```text
D=2,3,...,2t+1.                                   (2.2)
```

The negative band is the reflected copy.  Thus the endpoint quotient is

```text
E_q = J_t^- direct-sum J_t^+,
J_t^+ = span{epsilon_D: 2<=D<=2t+1},               (2.3)
```

and each side has dimension `2t`.  In particular the later bands are not
new unrelated matrices: they form the nested flag

```text
J_1^+ subset J_2^+ subset ...,
J_(t+1)^+/J_t^+ = span{epsilon_(2t+2),epsilon_(2t+3)}. (2.4)
```

This proves the promised depth interpretation of the growth by four rows
per page: two new depths on the positive side and their two reflections.

## 3. Bivariate Newton moments

The formula can be compressed without hiding the transverse coupling.  For
fixed `(r,delta)`, let `X_(r,delta)(u,v)` be the coefficient of the unique
column having

```text
e=L-r-delta                                      (3.1)
```

in a source vector `X`; absent staircase columns have coefficient zero.
Define

```text
M_(p,s)(X_(r,delta))
 = sum_(u,v) X_(r,delta)(u,v)
       u!S(p,u) v!S(s,v).                         (3.2)
```

Since (1.4) gives

```text
h=D-2r-delta-2s,
p=q+r+delta-D+s,                                  (3.3)
```

the positive endpoint functional on an arbitrary source vector is

```text
Phi_(q,D)(X)
 = q! sum_(r,delta,s) a_(D-2r-delta-2s)(e,r)
       M_(q+r+delta-D+s,s)(X_(r,delta))
       /[(q+r+delta-D+s)!s!],                     (3.4)
```

where only nonnegative indices occur.  Formula (3.4) is the arbitrary-`q`
version of the four- and seven-sequence formulas in Note 1042.  It also
shows why separate one-ray Hilbert minors are insufficient: the same
`X_(r,delta)` participates in several depths and in both reflected charts.

### The outer depth is a Pade-log residual

The first channel `D=2` has an especially rigid form.  Use the sequences
from Note 1042,

```text
a_u=X_(L,0,u,1),       b_u=X_(L-1,0,u,0),
c_u=X_(L-2,0,u,0),     d_u=X_(L,1,u,0),
g_u=X_(L,0,u,0),       H=a+(L-1)b+2d.              (3.5)
```

For arbitrary `X`, the five possible depth-two summands in (1.5) give

```text
Phi_(q,2)(X)
 = M_q(c)+q M_(q-1)(H)
   +q(q-1) binom(L,2) M_(q-2)(g).                  (3.6)
```

Every `X in B_(q-1)` has `g=0`: the upper outer-edge rows through degree
`2L` form the invertible triangular matrix `u!S(k,u)` of Note 1039.  If

```text
C(z)=sum_u c_u z^u,       H(z)=sum_u H_u z^u,
z=exp(t)-1,                                                 (3.7)
```

then the exponential generating function of the surviving expression is

```text
sum_(k>=0) [M_k(c)+k M_(k-1)(H)] t^k/k!
 = C(exp(t)-1)+t H(exp(t)-1)
 = C(z)+log(1+z)H(z).                              (3.8)
```

For a clean page `q`, every row `(k,k+L-2)` with `0<=k<q` is an earlier
central row.  Hence membership in `B_(q-1)` imposes the consecutive
conditions

```text
C(z)+log(1+z)H(z)=O(t^q)=O(z^q),                  (3.9)
```

and the current outer endpoint is `q!` times its `t^q` coefficient.  Note
1048 supplies the explicit `[2L/(q-2L-1)]` Pade pair for this residual.
Thus `D=2` is an actual closed seed for the growing depth recursion, rather
than only a finite-rank observation.  The unsolved issue begins when this
seed must be extended compatibly to `D>=3` and to the reflected chart.

### Every depth is a type-I Hermite--Pade symbol

The same generating-function calculation does not stop at `D=2`.  Keep a
depth `D=d+2` fixed and sum (1.5) over the row degree.  For one column,

```text
sum_(q>=0) Phi_(q,D)(c)t^q/q!
 = sum_(h,s: L-e+r+h+2s=D)
     a_h(e,r) [v!S(s,v)/s!]
     t^(r+h+s) (exp(t)-1)^u.                       (3.10)
```

Put `z=exp(t)-1`.  Since `ell=r+h+s<=D`, grouping all source coefficients
by `ell` gives polynomials `P_(D,ell)(z)` of degree at most `2L` and

```text
F_D(t)=sum_(ell=0)^D t^ell P_(D,ell)(exp(t)-1)
       =sum_(ell=0)^D log(1+z)^ell P_(D,ell)(z).    (3.11)
```

This is precisely a type-I Hermite--Pade form for

```text
1, log(1+z), ..., log(1+z)^D.                      (3.12)
```

If `D` belongs to the endpoint band at a clean page `q`, all coefficients
of (3.11) below degree `q` vanish on `B_(q-1)`.  Indeed, whenever
`(k,k+L-D)` lies in the earlier central band this is one of the defining
rows of `B_(q-1)`; before it enters that band it lies outside the full
support `[-L-k,L+k]`, so its coefficient vanishes identically.  Therefore

```text
F_D(t)=O(t^q)=O(z^q),
Phi_(q,D)=q![t^q]F_D.                              (3.13)
```

The positive endpoint problem is consequently a *coupled tower* of
Hermite--Pade residuals, one for each `D=2,...,2t+1`; reflection gives the
negative tower.  A possible all-degree proof now has a sharper target:
prove normality after imposing the linear compatibility maps

```text
X |--> {P_(D,ell)}_(D,ell)
```

and the reflected copy.  Ordinary normality of an unconstrained
Hermite--Pade table would not suffice, because the polynomial coefficients
for different `D` come from the same source vector `X`.

## 4. Every column has two triangular first depths

For an active column `c=(e,r,u,v)` with `q>=q0(c)` define

```text
w_+(c)=L-e+r+2v,          w_-(c)=L+e+r+2u.          (4.1)
```

In (1.4), the smallest allowed `h` is zero and the smallest exponential
index is `s=v`.  Therefore

```text
Phi_(q,D)(c)=0                         for D<w_+(c),
Phi_(q,w_+(c))(c)
 = q! 2^r u!S(q-r-v,u)/(q-r-v)!.                    (4.2)
```

Reflection gives the analogous statement at depth `w_-(c)`.  Moreover

```text
w_+(c)+w_-(c)=2(L+q0(c)),
q0(c)=r+u+v.                                        (4.3)
```

Thus ordering by first depth makes each one-sided endpoint matrix block
lower triangular, with normalized Stirling matrices on its diagonal.  The
identity (4.3) also supplies a separation mechanism: among columns whose
`q0` is close to the current page, a shallow positive first depth forces
the negative first depth to lie far away, and conversely.  This is the
natural source of one-sided birth vectors.  It does not yet show that the
corrections needed to enter `B_(q-1)` preserve that separation.

## 5. Advancing one page raises one moment and births two depths

Let

```text
T_p(u)=u!S(p,u).
```

The Stirling recurrence is

```text
T_(p+1)(u)=u T_p(u)+u T_p(u-1).                    (5.1)
```

Equivalently, for the coefficient-sequence operator

```text
(R_u X)(u,v)=u X(u,v)+(u+1)X(u+1,v),              (5.2)
```

one has

```text
M_(p+1,s)(X)=M_(p,s)(R_u X).                       (5.3)
```

At fixed depth `D`, (3.3) says that replacing `q` by `q+1` leaves
`(r,delta,h,s)` unchanged and replaces `p` by `p+1`.  For divided moments,

```text
Mhat_(p,s)=M_(p,s)/(p!s!),
Mhat_(p+1,s)(X)=(p+1)^(-1) Mhat_(p,s)(R_u X).       (5.4)
```

Hence the exact page transition has two components:

1. every existing depth channel takes the next positive Newton moment;
2. the two new channels `D=2t+2,2t+3` are appended.

The reflected side obeys the same statement with `u` and `v` exchanged.
This is a growing two-sided Hermite flag, not a fixed-width boundary state.

## 6. Exact interface for an inductive right inverse

Suppose a full page right inverse `R_q` has been constructed after adjoining
the new shell `C_q`.  On

```text
B_(q-1) direct-sum C_q
```

put

```text
P_q=1-R_q d_q.                                     (6.1)
```

Then `P_q` is the projection onto `B_q=ker d_q`, and the next missing map is
exactly

```text
(J_(t+1)^- direct-sum J_(t+1)^+) P_q.              (6.2)
```

Equations (2.4), (4.2), and (5.4) give a concrete induction target.  One must prove
that after projection (5.1):

* the next moments of the old depth channels remain independent; and
* two birth vectors on each side supply depths `2t+2,2t+3` while killing
  the opposite endpoint jet.

If these two assertions are proved with controlled denominators, their
block-triangular inverse, followed by the explicit central-shell inverse of
Note 1045, constructs `R_(q+1)`.  This is a structural recipe for the desired
right inverse, but the nonvanishing of the projected old-channel block is
still the central all-degree theorem; (5.4) alone does not prove it.

## 7. Verification

Run

```text
python tools/check-arbitrary-clean-endpoint-moments.py 2 3 4 5
```

The checker compares (1.5) with the original transformed coefficient for
every old column, every endpoint row, and its reflection on every clean page
for `2<=L<=5`.  It checks `671328` integral entries, verifies the nested
depth labels, and checks `242824` fixed-depth page transitions together
with `74734` first-depth Stirling pivots, `37367` depth-two Pade-symbol
entries, and `335664` general Hermite--Pade symbol entries.  These finite counts audit the
implementation.  The coefficient identities (1.4)--(1.6), the first-depth
identities (4.1)--(4.3), and the recurrence (5.1)--(5.4) are algebraic for arbitrary `L,q`; no
all-degree surjectivity claim is drawn from the finite audit.
