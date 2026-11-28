# Actual exponential jets have a critical hereditary forced-basis margin

Date: 2026-11-28

## 0. Verdict

Consider the actual origin-jet matrix

```text
J_T[h;(i,j)]=(h)_i j^(h-i),
0<=h<T, 0<=i<=A, 0<=j<=B.                            (0.1)
```

The forward-difference transformation in `j` gives

```text
K_T[h;(i,k)]=(h)_i k! S(h-i,k).                      (0.2)
```

It is unimodular and preserves the image lattice and Smith factors.  It does
not preserve column restrictions or the coefficient metric: the transformed
column is `Z^i(W-1)^k`, whose coefficient `l1` norm is `2^k`.  Therefore a
Roy-gauge-fixed hereditary statement must first be tested on the original
coefficient columns of (0.1).

On those columns, the exact-kernel Taylor-tail estimate makes the active Roy
body, up to uniform subcritical factors, the ordinary coefficient box.  Its
natural diagonal column gauge is consequently

```text
c_(i,j)=0.                                            (0.3)
```

There is a family of literal restrictions of (0.1) for which the
forced-basis margin is already critical.  At the active scales

```text
A=N^(6/5+o(1)),
B=N^(3/5+o(1)),
T=Theta(N^(27/20)/log N),                            (0.4)
```

the family satisfies

```text
tau >= q(T-A-1),
q=(9/20+o(1)) log_2 N,
tau=Omega(N^(27/20)).                                (0.5)
```

Thus no uniform `o(N^(27/20))` bound can hold over all restrictions and
contractions of the actual jet column matroid.  The obstruction is not the
abstract modular-reweighting example from the preceding audit; it is a
confluent-Vandermonde circuit made from actual columns of `J_T`.

The conclusion does not rule out a specially chosen quotient chain which
avoids these restrictions.  It does rule out using an unrestricted
`ActualJetAllMinorHereditaryTau=o(N^(27/20))` theorem as the missing Bost
all-quotient input.

```text
ACTUAL_ROY_ORIGINAL_COLUMN_GAUGE:                  ZERO
STIRLING_CHANGE_IS_ROY_METRIC_DIAGONAL:            FALSE
ACTUAL_JET_RESTRICTION_CRITICAL_TAU:               PROVED
ACTIVE_TAU_LOWER_POWER:                            27/20
UNIFORM_SUBCRITICAL_HEREDITARY_TAU:                FALSE
NARROW_ADAPTED_QUOTIENT_CHAIN_TAU:                 OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. What the Roy gauge is

Write a coefficient vector as

```text
P(Z,W)=sum_(i,j) p_(i,j) Z^i W^j.                   (1.1)
```

The coefficient part of the active body is `max |p_(i,j)|<=H`, so every
original monomial direction has the same cost.  If `P` lies in the exact
kernel of `J_T`, the Taylor-tail estimate gives, uniformly on `|z|<=R`,

```text
|P(z,exp z)|
 <=2 H D R^A (eBR/(T-A))^(T-A).                     (1.2)
```

Hence the analytic halo is a consequence of the same coefficient norm on
the exact kernel; it is not an independent diagonal weight on individual
columns.  This proves (0.3) for the present kernel-selection problem.

After finite differences, one coordinate vector represents

```text
Z^i(W-1)^k=sum_(j=0)^k (-1)^(k-j) binom(k,j) Z^iW^j. (1.3)
```

Thus its induced coefficient costs are

```text
log_2 ||Z^i(W-1)^k||_1=k,
log_2 ||Z^i(W-1)^k||_infinity
 =log_2 binom(k,floor(k/2)).                         (1.4)
```

More importantly, the induced norm is not diagonal: linear combinations can
cancel their binomial coefficient vectors.  Subtracting arbitrary
elementwise values `c_(i,k)` from the valuations of `K` bases is therefore
not an exact transport of the Roy body.  Formula (0.2) remains useful for
Smith and Bockstein calculations, but it cannot silently redefine the ground
set in a hereditary restriction theorem.

## 2. A literal confluent circuit

Let `m>=2`, choose an integer `q>=1`, and use the nodes

```text
x_*=1,
x_a=2^q a,                  1<=a<=m.                 (2.1)
```

Assume `2^q m<=B`.  Give the odd node load `rho_*=1`, and choose positive
bulk loads

```text
1<=rho_a<=A+1,
sum_(a=1)^m rho_a=T.                                 (2.2)
```

At each node retain the initial derivative columns
`i=0,...,rho_x-1`.  There are `T+1` actual columns.  The first `T` jet rows
have rank `T`, and deleting the top derivative column at any node leaves an
initial confluent-Vandermonde basis.

For a load vector `sigma` of total size `T`, its determinant is

```text
Delta(sigma)
 =product_x product_(i=0)^(sigma_x-1) i!
  *product_(x<y)(y-x)^(sigma_x sigma_y).             (2.3)
```

Let `V(rho)=v_2(Delta(rho))`, where the same formula is used at total size
`T+1`.  The weight of the basis obtained by deleting the top column at node
`x` is

```text
w_x=V(rho)-L_x,
L_x=v_2((rho_x-1)!)+sum_(y!=x)rho_y v_2(|x-y|).      (2.4)
```

Every difference `2^q a-1` is odd, so

```text
L_*=0.                                               (2.5)
```

For every bulk node, all distances to other bulk nodes contain `2^q`, and
therefore

```text
L_a>=q sum_(b!=a)rho_b=q(T-rho_a)>=q(T-A-1).         (2.6)
```

Consequently

```text
w_*-w_a=L_a-L_*>=q(T-A-1).                          (2.7)
```

## 3. Why a cofactor range is a forced-basis margin

For any two valid deletion bases `C\{e}` and `C\{f}`, put

```text
S=C\{e,f}.                                           (3.1)
```

Then `S` is independent.  The minimum basis containing `S` is the cheaper
of the two deletion bases.  If the element whose addition forces the more
expensive deletion is adjoined, the increase is the absolute difference of
their weights.  Hence the forced-basis margin on this restriction obeys

```text
tau >= |w(C\{e})-w(C\{f})|.                          (3.2)
```

Combining (2.7) and (3.2) proves

```text
tau >=q(T-A-1).                                      (3.3)
```

This argument does not assume that top deletions minimize all cofactors.
Internal deletion minors may have smaller valuation, but the set `S` in
(3.1) leaves only the two displayed completions, so they cannot reduce the
forced increment.

## 4. Active exponent

Set

```text
m=ceil(T/(A+1)).                                     (4.1)
```

Distribute total bulk load `T` among these `m` nodes with every load at most
`A+1`, and choose

```text
q=floor(log_2(B/(2m))).                              (4.2)
```

At (0.4),

```text
m=N^(3/20+o(1))/log N,
q=(9/20+o(1))log_2 N.                               (4.3)
```

Since `A=o(T)`, (3.3) becomes

```text
tau >=(9/20+o(1))T log_2 N
     =Omega(N^(27/20)).                              (4.4)
```

The simple transformed-column coefficient gauges in (1.4) have maximum
size `B=N^(3/5+o(1))`.  Even the crude individual disk-column logarithmic
cost `A log R+BR` has power at most

```text
max(6/5,3/5+33/50)=63/50<27/20.                     (4.5)
```

Therefore none of these natural single-column corrections can cancel the
critical gap (4.4).  The actual analytic norm is non-diagonal in any event,
so (4.5) is only a robustness check, not its definition.

## 5. Consequence for the Bost route

Bost's filtered slope inequality still recovers the average homogeneous
height exponent.  What fails is the proposed universal supplier

```text
all restrictions/contractions have subcritical normalized tau.       (5.1)
```

The circuit above is already a restriction, so hereditary closure carries
the obstruction automatically.  A viable replacement must specify a
smaller, construction-dependent class of quotient flags and prove that the
chosen flag avoids parity loss and clustered-node circuits simultaneously.
The correct remaining target is therefore

```text
AdaptedHNFlag:
  construct one Bost/Harder--Narasimhan quotient flag, compatible with the
  marked mod-16 class, whose actual non-diagonal Roy quotient norms are all
  subcritical.                                       (5.2)
```

This is strictly weaker than an all-minors hereditary tau theorem and is not
proved here.

## 6. Reproducibility

Run

```powershell
python computations/check_t4_actual_jet_roy_gauge_hereditary_tau_counterexample.py
```

The checker uses exact integers.  It verifies the finite-difference/Stirling
identity, the induced binomial column costs, a concrete profile with nodes
`(1,8,16,24)` and loads `(1,3,3,3)`, all top-deletion determinant formulas,
and the resulting forced-basis gap.

