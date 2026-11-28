# Multilevel primorial hierarchy: uniform Wronskian rank criterion

Date: 2026-11-28

## 0. Verdict

Use the raw coefficient rectangle

```text
V=Z[Z,X]_(deg_Z<m,deg_X<=B),
D=partial_Z+E,  E=X partial_X,
F_h(P)=(D^hP)(0,1),
ell_(k,a)(P)=(D^a E^kP)(0,1),
L=intersection_(0<=h<T) ker_Z F_h.                 (0.1)
```

For fixed `K` and growing `R`, the whole rectangle

```text
ell_(k,a),  1<=k<=K, 0<=a<R                       (0.2)
```

is uniformly independent on `L` under an explicit degree criterion.  Put

```text
d_s=(T-1)+(s-1)(R-1)-s(s-1)/2.                    (0.3)
```

If

```text
T>=R,  m>=K+1,  B>=K,
d_s < (m-s+1)(B-K+s)  for every 1<=s<=K+1,        (0.4)
```

then

```text
rank_Q([F_0,...,F_(T-1); ell_(k,a)])=T+KR.         (0.5)
```

Thus the multilevel common kernel in `L` has codimension exactly `KR`.
For the active schedule and fixed `K`, (0.4) holds whenever
`R<=T` and `R=O(T)`, since
the left side is `O_K(T)` and the right side is
`N^(9/5+o(1))`.

The rank result and the primorial image indices do not by themselves prove
short HN directions.  The numerator-height audit proves `KR` independent
exponentially short dual classes only for

```text
R=o(T/log T).                                       (0.6)
```

For `R` proportional to `T`, uniform rank is proved but shortness is not.

```text
FIXED_K_GROWING_R_UNIFORM_RANK:                    PROVED_UNDER_EXPLICIT_CRITERION
MULTIPOLYNOMIAL_WRONSKIAN_ZERO_ESTIMATE:           PROVED
ACTIVE_FIXED_K_KR_INDEPENDENCE:                    PROVED_FOR_R_EQUALS_O_T
ACTIVE_MULTILEVEL_COMMON_BULK_DIMENSION:           N^(9/5+o(1))
ACTIVE_PROVED_SHORT_DUAL_BATCH:                    KR_FOR_R_EQUALS_o_T_OVER_LOG_T
ACTIVE_R_EQUALS_THETA_T_SHORT_HN_BATCH:            NOT_PROVED
MINIMAL_K2_COUNTEREXAMPLE:                         m2_B3_T3_R2
COUNTEREXAMPLE_OWNER:                              SPENCER_PARTIAL_Z_SQUARED
SCHANUEL_PROVED:                                   FALSE
```

## 1. Polynomial form of a row relation

The coefficient rows are

```text
F_h[i,j]=(h)_i j^(h-i),
ell_(k,a)[i,j]=(a)_i j^(a-i+k).                    (1.1)
```

A rational dependence among the rows in (0.5) is equivalent to polynomials

```text
A(x)=sum_(h<T) alpha_h x^h,       deg A<T,
C_k(x)=sum_(a<R) beta_(k,a)x^a,   deg C_k<R,        (1.2)
```

such that for every node `j=0,...,B`,

```text
A(x)+sum_(k=1)^K j^k C_k(x) = 0 mod (x-j)^m.       (1.3)
```

Indeed, the `i`-th derivative of the left side at `x=j` is exactly the
coefficient of column `(i,j)` in the row dependence.

## 2. Rank by the true component dimension

Let `S` be the rational span of the `K+1` component polynomials
`A,C_1,...,C_K`, and suppose its dimension is `s>=1`.  Choose a basis
`G_1,...,G_s` from these components and write

```text
A+sum_(k=1)^K y^k C_k
 =sum_(nu=1)^s phi_nu(y)G_nu.                      (2.1)
```

The coefficient polynomials `phi_nu` are linearly independent and have
degree at most `K`.  If their common gcd has degree `q`, then after removing
it there remain `s` independent polynomials of degree at most `K-q`.
Therefore

```text
q<=K-s+1.                                           (2.2)
```

Among the `B+1` integer nodes, at most `K-s+1` can make every
`phi_nu(j)` vanish.  There are consequently at least

```text
B-K+s                                               (2.3)
```

nonexceptional nodes.

Fix one such node.  The nonzero combination
`H_j=sum phi_nu(j)G_nu` has a zero of order at least `m` at `x=j` by
(1.3).  Complete `H_j` to a basis of `S`.  Expanding its `s` by `s`
Wronskian along the `H_j` column shows

```text
(x-j)^(m-s+1) divides Wr(G_1,...,G_s).              (2.4)
```

The Wronskian is changed only by a nonzero scalar under this basis change.
Thus the fixed nonzero Wronskian has degree at least

```text
(m-s+1)(B-K+s).                                     (2.5)
```

On the other hand, because `T>=R`, a basis selected from the components has
at most one member of degree `T-1` and all others have degree at most `R-1`.
The standard Wronskian degree bound gives

```text
deg Wr(G_1,...,G_s)
 <=(T-1)+(s-1)(R-1)-s(s-1)/2=d_s.                 (2.6)
```

Conditions (0.4) make (2.5) and (2.6) incompatible.  Hence no nonzero row
relation exists, proving (0.5).  Considering every possible true dimension
`s`, rather than only the full `(K+1)`-Wronskian, is essential: a full
Wronskian can vanish merely because the component polynomials are linearly
dependent.

## 3. Why a dimension condition is necessary

On `V`,

```text
(D-E)^m=partial_Z^m=0.                              (3.1)
```

For `K=2`, `m=2`, this yields

```text
F_2-2 ell_(1,1)+ell_(2,0)=0.                       (3.2)
```

The smallest counterexample with `K=2`, `B>=K`, and no more selected rows
than columns is

```text
(m,B,T,R)=(2,3,3,2):
selected rows=7, actual rank=6.                     (3.3)
```

An exhaustive exact scan of the smaller coefficient rectangles finds no
earlier example.  Here `m>=K+1` fails, exactly as (3.1) predicts.

For `K=3`, the corresponding smallest scan example is

```text
(m,B,T,R)=(2,4,1,3):
ell_(1,2)-2ell_(2,1)+ell_(3,0)=0,                  (3.4)
```

which is `E(D-E)^2=0`.  These examples are genuine operator relations, not
modular-rank artifacts.

Condition (0.4) is sufficient, not asserted necessary.  Further
dependencies can occur near the ambient-dimension boundary from the joint
annihilator generated by `(D-E)^m` and
`prod_(j=0)^B(E-j)`.

## 4. Primorial indices and numerator height

For every prime `p>max(m,B)` with `kp+a<T`, Fermat and the falling-factorial
congruence give

```text
F_(kp+a)=ell_(k,a) mod p.                           (4.1)
```

Therefore

```text
Pi_(k,a)=product_(p>max(m,B), kp+a<T) p
 divides gcd ell_(k,a)(L).                          (4.2)
```

At the active scale, for fixed `K` and `a=o(T)`,

```text
log Pi_(k,a)=T/k-o(T)>=T/K-o(T).                   (4.3)
```

This is only the denominator side of a dual-norm estimate.  From (1.1),

```text
||ell_(k,a)||_2
 <=sqrt(m(B+1)) max(1,a^a B^(a+k)),                 (4.4)
log ||ell_(k,a)||_2
 =O(a log(a+B)+K log B+log(mB)).                    (4.5)
```

Let `g_(k,a)=gcd ell_(k,a)(L)`.  Orthogonal projection of the ambient
coefficient vector of `ell_(k,a)/g_(k,a)` gives a dual vector of no larger
norm.  Under (0.4), all `KR` restrictions are independent.  If additionally
`R=o(T/log T)`, then (4.3)--(4.5) give `KR` independent dual classes with

```text
log norm <=-T/K+o(T)=-Omega_K(T).                  (4.6)
```

For `R=Theta(T)`, the crude numerator height can be `O(T log T)`, so neither
(4.2) nor the rank theorem proves shortness.  One would need a reduced
representative modulo the `F_h` row space, or a different metrized owner.

## 5. Active bulk

With

```text
m=N^(6/5+o(1)), B=N^(3/5+o(1)), T=N^(27/20+o(1)),
d=rank(L)=N^(9/5+o(1)),                             (5.1)
```

fixed `K`, `R<=T`, and `R=O(T)` satisfy (0.4), because every
`d_s=O_K(T)` while
every right side in (0.4) is `N^(9/5+o(1))`.  Hence

```text
rank(common multilevel bulk)=d-KR=N^(9/5+o(1)).    (5.2)
```

Thus both the exact `KR` quotient rank and bulk dimension survival are now
proved.  What remains unproved for a proportional-`T` rectangle is metric:
short dual representatives for its high-`a` layers and a short integral
basis/covolume distribution for the common bulk.

## 6. Reproduction

Run

```powershell
python computations/check_t4_multilevel_primorial_wronskian_rank.py
```

The checker verifies the explicit criterion on exact matrices, independently
finds the minimal `K=2` and `K=3` counterexamples, checks their Spencer
relations, checks the coefficient-height bound, and verifies the active
exponent comparison.
