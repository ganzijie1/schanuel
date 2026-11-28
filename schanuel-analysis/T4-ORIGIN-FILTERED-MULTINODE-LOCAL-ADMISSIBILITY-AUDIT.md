# Origin-filtered local admissibility at alternative and multiple nodes

Date: 2026-11-27

## 1. Verdict

The obstruction `(2,V)` at the node `3` is one instance of a general exact
rule.  Let `alpha_s` be integral evaluation nodes and keep the same
Waldschmidt origin filtration

```text
(D^hP)(0,1)=0,                  0<=h<T,
D=partial_Z+W partial_W.
```

At a prime ideal `p`, the origin-row congruence forces the joint output at
nodes `alpha_s` into the maximal ideal `(p,V)` when

```text
alpha_s congruent to 1 modulo p for every s.             (1.1)
```

The prime ideals forced by this node-collision mechanism are exactly those
containing all differences `alpha_s-1`.  For rational integer nodes this
means

```text
p divides gcd_s(alpha_s-1).                              (1.2)
```

Thus a single node `c>2` always has at least one origin-collision prime, but
the prime is not always two.  The integer node `2` has none.  Multiple nodes
can also remove every *common* origin-collision prime: both `{2,3}` and
`{3,6}` have gcd one in (1.2).

The pair `{3,6}` is the strongest current candidate.  It stays in the same
legal discrete Roy orbit:

```text
(Z,W)=(V,3)  ->  (U+V,6).
```

Its first node is obstructed at two and its second at five, so neither prime
is common to the joint output.  Both nodes are fixed, making their raw
substitution, jet, and evaluation heights subcritical.

This result removes only the universal maximal ideal forced by the origin
filtration.  It does not prove that the outputs of the selected auxiliary
polynomial generate the unit ideal.  The present Common--Roy endpoint owns
one scalar evaluation row at `3`; a joint `3,6` output is a new two-node
consumer.  Its relation descent, finite content, weighted metric, nonzero
joint certificate, and return to the literal endpoint remain open.

```text
NODE-3 / PRIME-2 OBSTRUCTION SPECIAL: FALSE
SINGLE INTEGER NODE c ORIGIN-BAD PRIMES: p | (c-1)
MULTINODE COMMON ORIGIN-BAD PRIMES: p | gcd_s(c_s-1)
NODE 2 ORIGIN-FORCED FINITE PRIME: NONE
NODES 3 AND 6 COMMON ORIGIN-FORCED PRIME: NONE
ALGEBRAIC NODE alpha BAD PRIME IDEALS: p | (alpha-1)
GENERIC ALGEBRAIC REPLACEMENT ROY-SMALL: NOT SUPPLIED
FIXED 3,6 RAW ROY SMALLNESS / HEIGHT: ADMISSIBLE
SAME-OBJECT TWO-NODE COMMONROY ENDPOINT: OPEN
UNIT IDEAL FOR THE ACTUAL SELECTED P_N: OPEN
GATE I: OPEN
SCHANUEL PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. The prime-ideal collision theorem

Let `O_K` be the ring of integers of a number field and write

```text
P(Z,W)=sum_(j,i) x_(j,i) Z^i W^j.
```

For an algebraic integer `alpha`, put

```text
q_(alpha,h)(V)=(D^hP)(V,alpha).
```

The constant coefficient is

```text
q_(alpha,h)(0)
 =sum_(j,i) alpha^j binom(h,i) i! j^(h-i) x_(j,i),       (2.1)
```

with zero terms for `i>h`.  At the origin node `1`, the same formula holds
with `alpha^j` removed.  Therefore, for every prime ideal `p` with
`alpha-1 in p`,

```text
q_(alpha,h)(0)
 congruent to (D^hP)(0,1)=0 modulo p,                    (2.2)
```

throughout `h<H<T`.  Hence every such output belongs to `(p,V)`.

For a node set `S={alpha_s}`, the row identity (2.2) forces all joint outputs
into one origin maximal ideal whenever a prime ideal contains every
`alpha_s-1`.  Define

```text
J_S=(alpha_s-1 : s) subset O_K.                          (2.3)
```

The origin primes forced by this congruence mechanism are exactly the prime
divisors of `J_S`.  In particular:

```text
J_S=O_K  <=>  no common origin-collision prime.           (2.4)
```

If every `alpha_s=1`, then `J_S=(0)` and the outputs lie in `(V)` even before
reduction, so every finite prime gives a maximal ideal above it.

Statement (2.4) is an exact classification of the maximal ideals forced by
the origin row identity.  It is not a classification of every possible
common zero of a particular output tuple.

## 3. Exact full local test

There is also an exact finite linear-algebra test for any other residue point.
Fix coefficient bounds `(A,B)`, filtration depth `T`, output depth `H`, a
residue field `k`, and a point `v in k`.  Let

```text
O_T       rows of P -> (D^tP)(0,1),       0<=t<T;
E_(S,H,v) rows of P -> (D^hP)(v,alpha_s), s in S, h<H.
```

Every origin-filtered coefficient vector vanishes at that joint residue point
if and only if

```text
row(E_(S,H,v)) subset row(O_T),                         (3.1)
```

or equivalently

```text
rank([O_T;E_(S,H,v)])=rank(O_T).                        (3.2)
```

If the rank increases, some vector in `ker O_T` has a nonzero joint output
there, so that maximal ideal is not universally forced by the filtration.
This criterion is exact prime by prime and remains valid over residue-field
extensions.  To certify a unit ideal for one *specific* `P_N`, one must still
exclude all its common closed residue points, not merely the origin point.

The accompanying checker evaluates (3.2) in representative finite windows.
There the forced origin points agree exactly with (1.1).  Those computations
are checks of the criterion, not an asymptotic theorem that the selected
Waldschmidt vector is locally good everywhere.

## 4. Integer nodes and the actual Roy grid

For integer nodes, `J_S` is generated by

```text
g_S=gcd_s(c_s-1).                                       (4.1)
```

The exact origin-prime table is:

| Nodes `S` | `g_S` | Common origin primes |
| --- | ---: | --- |
| `{3}` | `2` | `2` |
| `{6}` | `5` | `5` |
| `{2}` | `1` | none |
| `{2,3}` | `1` | none |
| `{3,6}` | `1` | none |
| `{3,9}` | `2` | `2` |
| `{6,36}` | `5` | `5` |

For a single integer node, no origin prime occurs only when `c-1` is an
integer unit, namely `c=0` or `c=2`.  Among the positive exponential grid
nodes `2^m3^n>1`, the only singleton with this property is `2`.

The raw Roy family already contains the fixed nodes

```text
(m,n)=(1,0): (Z,W)=(U,2),
(m,n)=(0,1): (Z,W)=(V,3),
(m,n)=(1,1): (Z,W)=(U+V,6).                            (4.2)
```

For the pair `3,6`, the discrete map

```text
T_U P(Z,W)=P(Z+U,2W)                                    (4.3)
```

sends the first node to the second and commutes with `D` before
specialization.  Thus `{3,6}` preserves the same auxiliary polynomial and
the same relation variables more directly than replacing the base node by an
unrelated value.  At the common curve origin `(U,V)=(0,0)`, (1.1) applies
with maximal ideal `(p,U,V)`.

This is genuine raw same-object compatibility.  It does not yet imply
endpoint compatibility: the actual T4/Common--Roy record declares the one
row at `3`, its `Cone(3)` finite consumer, and its weighted scalar metric.
Adding the row at `6` changes the consumer rank and finite module.

## 5. Algebraic nodes

For one algebraic integer `alpha`, the forced primes are precisely the prime
ideal divisors of `(alpha-1)`.  There are none exactly when `alpha-1` is a
unit.  Equivalently,

```text
|Norm_(K/Q)(alpha-1)|=1.                                (5.1)
```

For example, in `Z[sqrt(2)]`, `alpha=2+sqrt(2)` has
`alpha-1=1+sqrt(2)` of norm `-1`, so it has no forced origin prime.  By
contrast, `alpha=1+sqrt(2)` has difference `sqrt(2)` of norm `-2`, hence a
prime above two is forced.

This supplies many algebraically admissible nodes, but not Roy-small nodes.
The analytic smallness is known at the exponential grid values
`2^m3^n`, coupled to additive points `mx+ny`.  Evaluating the same polynomial
at an arbitrary algebraic integer of small height does not inherit that
estimate.  A generic algebraic replacement therefore fails the same-object
analytic field even when (5.1) is favorable.

For several algebraic nodes the exact replacement for (5.1) is the unit-ideal
condition `J_S=O_K`; individual norms are not enough because the issue is
whether one prime ideal contains all differences.

## 6. Height and consumer ledger

For a fixed grid node `(m,n)`, substitution of `Z=mU+nV` costs at most

```text
A log max(1,|m|+|n|)
```

in coefficient height, evaluation at `W=2^m3^n` costs

```text
B log(2^m3^n),
```

and `H` invariant jets cost `O(H log(A+B))`.  For a fixed pair such as
`(0,1),(1,1)`, the current exponents are therefore bounded by

```text
max(t0,t1,rho)=max(6/5,3/5,33/50)<u=27/20.              (6.1)
```

There is no growing-node Vandermonde cost for two fixed rows.  If one instead
uses geometric nodes with `m=N^(sigma+o(1))`, the `W` evaluation alone has
exponent `t1+sigma`, requiring `sigma<u-t1=3/4`; interpolation or determinant
return can impose stronger bounds.

A valid two-node repair must emit one literal record containing:

1. the same selected `P_N`, relation `G`, and discrete-flow labels for nodes
   `3` and `6`;
2. joint relation descent and Roy smallness for both rows;
3. the exact Smith/content module of the two-row evaluated endpoint at every
   prime, rather than separate single-node gcd statements;
4. a nonzero rank-two or joint resultant certificate on those same rows;
5. one product-formula owner for its finite divisor and one weighted metric
   on the same alternating object;
6. a return map to the actual endpoint, with every determinant or index
   charged once;
7. a proof excluding all common residue points of the selected output, not
   only `(p,U,V)`.

Call this missing interface

```text
TwoNodeDiscreteRoyConsumer(3,6).
```

Until it is constructed, the correct conclusion is that the origin-induced
common maximal ideal is avoidable, while the unit certificate and Common--Roy
product-formula endpoint remain open.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_origin_filtered_multinode_local_admissibility.py
```

The checker verifies the row collision prime by prime, the integer gcd table,
the exact rank-inclusion criterion on finite windows, quadratic-unit examples,
the legal Roy nodes `2,3,6`, and the fixed/growing-node height inequalities.
