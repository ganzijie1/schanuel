# Origin-jet cyclic derivative splitting: exact criterion and obstruction

Date: 2026-11-28

## 0. Verdict

Let

```text
F_s=ker_Z J_s,
J_s(P)=((D^kP)(0,1))_(0<=k<s),
D=partial_Z+W partial_W,
```

inside the ordinary coefficient box `0<=deg_Z<=A`,
`0<=deg_W<=B`.  Put `L=T+q-1`.  If one integral polynomial
`P in F_L` has exact order `L`, then

```text
P,DP,...,D^(q-1)P                                  (0.1)
```

give `q` independent classes in `F_T/F_(T+q)`.  Moreover

```text
max_(r<q) log ||D^rP||_1
 <=log ||P||_1+(q-1)log(A+B).                      (0.2)
```

At the active scale `q=N^(3/5+o(1))`, the added cost in (0.2) is
`N^(3/5+o(1))`, hence is below the required `N^(1+o(1))` logarithmic
height.  Thus the Archimedean part of the `q`-direction problem really can
be reduced to one short exact-order vector.

There is, however, an exact Smith obstruction.  Write

```text
c=J_L(P),
d_adj=[Z^q:J_[T,T+q)(F_T)]
     =Delta_(T+q)(J_(T+q))/Delta_T(J_T).            (0.3)
```

The derivative packet (0.1) has index

```text
[J_[T,T+q)(F_T):J_[T,T+q)(span_Z{D^rP})]
   =|c|^q/d_adj.                                   (0.4)
```

Consequently it is a Smith-normalized adjacent basis if and only if

```text
|c|^q=d_adj.                                       (0.5)
```

In particular, a single derivative orbit can work only if the actual
adjacent determinantal-divisor ratio is a perfect `q`-th power.  This
necessary condition already fails for the literal finite packet

```text
(A,B,T,q)=(3,4,8,3),
adjacent Smith factors=(16,48,48),
d_adj=36864,                                       (0.6)
```

because `36864` is not a cube.  Hence one cyclic orbit does not prove
`ActiveAdjacentPrimitiveSmallSplitting` in general.  A successful cyclic
replacement needs either several exact-order seeds whose leading-jet
determinant realizes the full Smith index, or a genuinely short integral
extension/saturation theorem.  Rational saturation alone does not supply
short integral representatives modulo `F_(T+q)`.

```text
ONE_EXACT_ORDER_SEED_GIVES_Q_INDEPENDENT_DIRECTIONS: PROVED
DERIVATIVE_ORBIT_ADDED_LOG_HEIGHT:                   (q-1)log(A+B)
ACTIVE_ADDED_HEIGHT_IS_SUBCRITICAL:                  PROVED
DERIVATIVE_ORBIT_IMAGE_DETERMINANT:                  |J_L(P)|^q
EXACT_SMITH_NORMALIZATION_CRITERION:                 |J_L(P)|^q=d_adj
SINGLE_ORBIT_ALWAYS_SMITH_NORMALIZED:                FALSE
FINITE_NONCUBE_OBSTRUCTION:                          PROVED
ACTIVE_SHORT_EXACT_ORDER_SEED:                       OPEN
ACTIVE_MULTI_SEED_SMITH_REALIZATION:                 OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Triangular derivative packet

Set `a_k=J_k(P)`.  Since `P in F_L` and `a_L=c!=0`, one has

```text
J_k(D^rP)=J_(k+r)(P)=a_(k+r).                       (1.1)
```

Order the adjacent rows by `k=T,...,L` and the packet columns by
`D^(q-1)P,...,P`.  Entry `(u,v)` is an `a_k`.  It is zero below the
anti-diagonal before the column reversal, and after reversal the matrix is
upper triangular with every diagonal entry equal to `c`.  Therefore

```text
det J_[T,T+q)(D^(q-1)P,...,P)=c^q.                 (1.2)
```

This proves both independence in the adjacent quotient and the packet
determinant formula.  Notice that no divided-power change of lattice is
used.

## 2. Coefficient height

On an ordinary monomial,

```text
D(Z^iW^j)=i Z^(i-1)W^j+j Z^iW^j.                  (2.1)
```

Both output monomials remain in the same coefficient box, and the column
sum of the matrix of `D` is at most `A+B`.  Hence

```text
||D^rP||_1<=(A+B)^r||P||_1,                        (2.2)
```

which gives (0.2).  Sup norm differs from the one-norm by at most the box
dimension, so its logarithmic comparison is only `O(log((A+1)(B+1)))`.

For the active values

```text
A=N^(6/5+o(1)), B,q=N^(3/5+o(1)),                  (2.3)
```

the orbit cost is `N^(3/5+o(1))`, strictly below power one.  Therefore a
short seed of coefficient log height `N^(1+o(1))` would produce `q`
independent short representatives.  Exact order, rather than differentiating
the packet, is the remaining Archimedean selection issue.

## 3. Exact Smith index

The adjacent image lattice is

```text
I=J_[T,T+q)(F_T) subset Z^q.                       (3.1)
```

Its index is the standard adjacent determinantal-divisor ratio in (0.3).
Let `I_P` be the image of the derivative packet.  Equation (1.2) gives

```text
[Z^q:I_P]=|c|^q.                                   (3.2)
```

Since every packet member lies in `F_T`, `I_P subset I`.  Multiplicativity
of lattice indices gives

```text
[I:I_P]=[Z^q:I_P]/[Z^q:I]=|c|^q/d_adj,             (3.3)
```

and proves (0.4)--(0.5).  It also proves that `d_adj` divides `|c|^q` for
every exact-order seed.

This criterion is stronger than rational spanning.  Over `Q`, every such
packet spans the adjacent quotient.  But replacing it by a basis of the
integral quotient requires eliminating the index in (3.3).  Doing that by
abstract saturation can introduce representatives with uncontrolled deep
`F_(T+q)` components, exactly the extension-height problem under audit.

## 4. Perfect-power obstruction

For `(A,B,T,q)=(3,4,8,3)`, exact Smith computation of the literal ordinary
jet matrices gives adjacent factors

```text
16,48,48,
```

so `d_adj=36864=2^12*3^2`.  A cube has every prime valuation divisible by
three, while `v_3(d_adj)=2`.  Thus (0.5) is impossible for every integral
seed `P`, irrespective of its height.

The smaller packet `(2,2,4,2)` has factors `(2,2)` and `d_adj=4`, which is
a square.  This shows that perfect-power compatibility can occur, but it
does not prove the existence of a short seed with `|J_L(P)|=2`.  The
criterion separates the finite Smith condition from the exact-order height
condition.

## 5. Correct successor target

The single-seed reduction should be replaced by a block-cyclic one.  Choose
exact-order seeds `P_1,...,P_s` and selected derivative lengths whose total
number is `q`.  The needed theorem must prove simultaneously:

1. every selected derivative has coefficient log height `N^(1+o(1))`;
2. their adjacent determinant has absolute value exactly `d_adj`;
3. the determinant is computed in the literal ordinary coefficient lattice.

Condition 2 is the integral content statement missing from rational
Hermite--Pade perfectness.  It permits nonuniform Smith factors such as
`(16,48,48)` and is therefore strictly more flexible than one cyclic orbit.

## 6. Reproduction

Run

```powershell
python schanuel-analysis/computations/check_t4_origin_jet_cyclic_derivative_splitting.py
```

The checker verifies the derivative intertwining and triangular determinant
on exact finite packets, the coefficient norm bound, the adjacent Smith
ratio, the square-compatible example, the noncube obstruction, and the
proof-status contract.
