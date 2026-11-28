# Finite Smith orbit primitivity: p-adic and confluent audit

Date: 2026-11-28

## 0. Verdict

Let `A=[c;B]` be the intrinsic curve-quotient coefficient matrix, with the
constant row `c`, and assume `rank(A)=rank(B)+1=r+1`.  Put

```text
a(A,B)=Delta_(r+1)(A)/Delta_r(B).                    (0.1)
```

There is an exact and useful local reformulation.  If
`K=ker(B:Z^n->Z^r)` is the **saturated integral kernel**, then

```text
c(K)=a(A,B) Z.                                      (0.2)
```

Consequently `v_p(a)>=e` precisely when `c` annihilates the reduction of
the exact integral kernel `K` modulo `p^e`.  It is not enough to inspect the
usually larger kernel of `B mod p^e`.  Ordinary rank drop modulo `p` is an
equivalent test only away from the primes dividing `Delta_r(B)`.

For a complete confluent polynomial reconstruction packet containing the
node-zero value column, the adjacent ideal is the unit ideal:

```text
a=1.                                                 (0.3)
```

Thus every factorial and node-difference factor in the confluent
Vandermonde determinant cancels from the adjacent Smith quotient.  This is
a genuine positive lemma, but it does not apply after the auxiliary
polynomial `P` has been fixed.

That distinction is sharp.  In the fixed monic curve quotient

```text
G=V^2-U-1,
P=Z^d,
m=0, 0<=k<=d,
```

the unsplit one-flow columns have

```text
a=d!.                                                (0.4)
```

Adding further orbit nodes can only make `a` divide `d!`, but there is no
formal reason for it to become one.  Hence fixed-`G` saturation removes the
relation-lattice torsion while leaving a real, `P`-dependent orbit content.
Small primes can carry arbitrarily deep valuations, so Chebotarev or a
large sieve controlling only the set of bad primes cannot prove the needed
height bound.

```text
FIXED_MONIC_G_RELATION_LATTICE_SATURATED:           YES
COMPLETE_CONFLUENT_RECONSTRUCTION_ADJACENT_INDEX:   1
FIXED_P_ORBIT_ADJACENT_INDEX_AUTOMATICALLY_1:       FALSE
EXACT_P_ADIC_TEST_VIA_SATURATED_KERNEL:             PROVED
NAIVE_MOD_P_RANK_TEST_AT_BAD_B_PRIMES:              FALSE
CHEBOTAREV_OR_LARGE_SIEVE_ALONE_CONTROLS_DEPTH:     FALSE
GENERAL_UNSPLIT_ROY_SUBCRITICAL_SMITH_BOUND:         OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact kernel-return lemma

For an integer matrix `M` of rank `s`, let `Delta_s(M)` denote the positive
gcd of its nonzero maximal minors.  The standard primitive-kernel
contraction identity gives

```text
Delta_(r+1)([c;B]) = [Z:c(K)] Delta_r(B),            (1.1)
```

where `[Z:c(K)]` means the positive generator of the nonzero ideal `c(K)`.
This proves (0.2).  If `N` is any integral basis matrix for the saturated
kernel `K`, then the same statement is the particularly simple formula

```text
a=gcd(entries of cN).                                (1.2)
```

It yields two monotonicity facts which are useful for the Roy grid.

1. Every explicit `z in K` gives `a | c(z)`.
2. Enlarging the column packet enlarges `K` (old relations extend by zero),
   so the new adjacent index divides the old one.

This is stronger than bounding maximal minors separately.  A proof of the
finite gate can therefore target one short exact orbit relation with
subcritical nonzero return, rather than all Pluecker coordinates.

## 2. The correct modulo `p^e` statement

For every prime `p` and `e>=1`, (1.2) gives

```text
v_p(a)>=e
 iff c(K) subset p^e Z
 iff c annihilates image(K -> (Z/p^e Z)^n).           (2.1)
```

The last module is the reduction of the exact integral kernel.  In general
it is smaller than

```text
ker(B mod p^e).                                      (2.2)
```

The discrepancy is the `Tor_1` term produced by the `p`-primary torsion in
`coker(B)`.  In particular, if `p` does not divide `Delta_r(B)`, reduction
of the kernel is exact and

```text
p | a  iff rank_Fp(A mod p)=rank_Fp(B mod p).        (2.3)
```

At a bad prime of `B`, (2.3) can fail.  For example

```text
A=[-2 -2 -1; 0 0 -2],  B=[0 0 -2].                  (2.4)
```

Here `a=2`, while modulo two the ranks are respectively one and zero: the
new row does increase the naive modular rank.  The modular kernel contains
relations which do not lift to exact integral relations.

Even perfect knowledge of (2.3) for almost all primes controls only the
radical of `a`.  The family

```text
A_t=diag(p^t,1),  B_t=[0 1]                          (2.5)
```

has the same rank pattern modulo `p` for every `t`, but `a(A_t,B_t)=p^t`.
Thus a Chebotarev theorem can remove good primes after a geometric generic-
primitivity theorem, and a large sieve can limit exceptional residue
classes, but neither bounds the depths at the remaining primes.  A Hensel-
stable orbit relation or a direct valuation estimate is still required.

## 3. Complete confluent Vandermonde packet

Let `x_0=0,x_1,...,x_s` be distinct integers and choose multiplicities
`c_j>=1` with total `n`.  The coefficient matrix of the Hermite functionals
`f -> f^(k)(x_j)`, `0<=k<c_j`, on `1,T,...,T^(n-1)` is

```text
H[i,(j,k)]=(i)_k x_j^(i-k).                          (3.1)
```

Its determinant is, up to sign,

```text
product_j product_(k=0)^(c_j-1) k!
* product_(j<l)(x_l-x_j)^(c_j c_l).                 (3.2)
```

Despite these potentially huge factors, deleting the constant-coefficient
row gives

```text
Delta_n(H)=Delta_(n-1)(H_without_constant_row),      (3.3)
```

so `a=1`.  Indeed the `(x_0,k=0)` column is exactly `e_0`.  Every maximal
minor containing it is a deleted-row minor.  Conversely, expansion in the
constant row expresses every full minor as an integral combination of
deleted-row minors.  The two determinantal ideals are equal.

This shows why charging (3.2) chartwise is a false finite-place cost.  It
also identifies the missing hypothesis in the Roy application: the actual
unsplit packet consists of the orbit of one fixed `P`; it is not the full
coefficient reconstruction matrix and need not contain `e_0`.

## 4. Exact fixed-`P` curve counterfamily

Take `P=Z^d`.  Since `P` is independent of `W`, its invariant derivatives
are ordinary derivatives.  At `m=0`, after reduction modulo
`G=V^2-U-1`, the columns are

```text
q_k=(d)_k V^(d-k),  0<=k<=d,
V^(2q)=(U+1)^q,
V^(2q+1)=V(U+1)^q.                                  (4.1)
```

Apart from the terminal column `q_d=d!`, the nonconstant parts of these
normal forms are triangularly independent.  Hence the kernel after deleting
the constant row is generated by the terminal column, and (1.2) gives

```text
a=d!.                                                (4.2)
```

The coefficients of `P` have height zero, so this is a degree/factorial
effect, not coefficient height.  Legendre's formula

```text
v_p(d!)=sum_(j>=1) floor(d/p^j)                      (4.3)
```

exhibits the deep small-prime contribution invisible to a square-free bad-
prime count.  If further nodes `m=1,...,M` are appended, Section 1 gives
`a_M | d!`.  Exact samples show strict cancellation, but not universal
primitivity.

At the current scale `d=A=N^(6/5+o(1))`, the witness `d!` has logarithm
`N^(6/5+o(1))`, which is below `N^u`, `u=13/10`.  Thus (4.2) is not a
counterexample to the desired exponent.  It is a rigorous supplier model:
if an all-`P` construction can produce an analogous returned relation with
cost `exp(O(A log A))`, the finite gate closes.  Generic confluent
Vandermonde inversion over the full `(A+1)(B+1)`-dimensional space instead
charges the large rank and remains supercritical.

## 5. Fitting ideals and the remaining theorem

Over `Z`, the top Fitting ideals in the adjacent pair satisfy the exact
principal-ideal identity

```text
I_(r+1)(A)=a I_r(B).                                 (5.1)
```

Fitting ideals therefore package the invariant correctly and commute with
localization, but (5.1) does not bound `a`; it is another form of the
problem.  Fixed monic `G` supplies an identity relation block, so it adds no
finite Fitting support.  All remaining support and depth in (5.1) belong to
the fixed-`P` orbit map.

The strongest now-justified finite target is:

> Construct, in the saturated integral kernel of the deleted constant-row
> unsplit Roy matrix, one vector `z_N` with nonzero return and
> `log|c_N(z_N)|=o(N^u)`.

By (1.2), this immediately implies `log a_N=o(N^u)`.  A primewise version
must control the image of the exact kernel modulo every `p^e`, not merely
the rank of the specialized matrix modulo `p`.

## 6. Reproduction

Run

```powershell
python computations/check_finite_smith_orbit_primitivity_padic.py
```

The checker verifies the determinantal-ideal equality for complete
confluent packets, formula (3.2), the failure of the naive bad-prime rank
test, arbitrary valuation depth in (2.5), the exact curve family `a=d!`,
Legendre's formula, and divisibility after adding orbit nodes.
