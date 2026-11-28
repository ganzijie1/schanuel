# Origin-filtered flag vanishing theorem

## 1. The Mahler flag

Let

```text
E=K_(A,B,T)
 ={P: deg_Z P<=A, deg_W P<=B,
       (D^kP)(0,1)=0 for 0<=k<T},
D=partial_Z+W partial_W.
```

Filter `E` by additive degree:

```text
F_h=E intersect {deg_Z P<=h},       -1<=h<=A,
F_(-1)=0.                                           (1)
```

The first `T` origin jets on the box of additive degree `h` form the initial
rectangular part of the confluent Wronskian for

```text
1,z,...,z^h times 1,e^z,...,e^(Bz).
```

The exponential system is perfect, so this matrix has maximal rank.  Hence

```text
dim F_h=max(0,(h+1)(B+1)-T).                       (2)
```

In particular, after the first possibly partial layer, every active
successive quotient `F_h/F_(h-1)` has dimension `B+1`.

## 2. Curve-output flag

On a monic quadratic curve

```text
U=V^2+sV-c,
```

every translated invariant jet of a polynomial in `F_h`, multiplied by
`1` or `V`, lies in

```text
R_h=Q[V]_(<=2h+1),       dim R_h=2h+2.             (3)
```

Let `Delta_C` be any `2A+2` by `2A+2` chart determinant formed from the
Roy translated-jet columns.  It is a homogeneous polynomial of degree
`2A+2` on `E`.

## 3. Vanishing theorem

For every `0<=h<A`,

```text
Delta_C belongs to I(F_h)^(2(A-h)),                 (4)
```

where `I(F_h)` is the linear ideal of the subspace `F_h` in `E`.
Consequently the complete coefficient image is contained in the flagged
ideal

```text
J_(A,B,T)
 = intersection_(h=0)^(A-1) I(F_h)^(2(A-h))        (5)
```

in degree `2A+2`.

### Proof

At a point `P in F_h`, every column of the chart lies in `R_h` by `(3)`.
The chart matrix therefore has rank at most `2h+2`.  Perturb it by
`P+epsilon Q`.  Since every column depends linearly on `P`, at least

```text
(2A+2)-(2h+2)=2(A-h)
```

columns must be taken from the perturbation before a full determinant can
occur.  Thus `Delta_C(P+epsilon Q)` is divisible by
`epsilon^(2(A-h))` for every `P in F_h`.  For a linear subspace, vanishing
to order `q` is equivalent to membership in the ordinary power `I(F_h)^q`.
This proves `(4)` and `(5)`.

## 4. Borel interpretation

Choose coordinates adapted to the flag `(1)`.  A degree-`2A+2` monomial
belongs to `(5)` exactly when, for every `h`, at least `2(A-h)` of its
factors lie outside `F_h`.  These are the nested-tail Hall inequalities of
a principal Borel ideal, with block sizes prescribed by `(2)` rather than
by the raw coefficient box.

Thus the origin constraints do not destroy the earlier Borel target.  They
replace the uniform two-color flag by a Mahler flag whose active layers have
spectral width `B+1`.

For `A=1,T=2`, `F_0=(W-1)^2 Q[W]_(<=B-2)`, and `(5)` is precisely
`I(F_0)^2`.  Equality with the chart span is the theorem in
`ORIGIN-FILTERED-A1-MAHLER-FLAG-THEOREM.md`.

## 5. Equality obstruction and replacement problem

The natural higher-degree equality would be

```text
coefficient span of actual Roy charts
 = J_(A,B,T)_(2A+2).                               (6)
```

For independent universal affine slots, the previous Hall-polarization
argument strongly suggests `(6)`: an adapted basis of each quotient
`F_h/F_(h-1)` has a nonzero leading additive coefficient, and the inequalities
in Section 4 are exactly its matching conditions.  For the actual low-height
Roy box, `(6)` additionally requires a block Mahler--Pluecker mapping cone
whose local spectral projectors and node exchanges stay within the jet and
adelic budgets.

The theorem above proves the necessary target and every vanishing
multiplicity.  Equality `(6)` holds in the listed finite cases, but it is
asymptotically impossible in the Roy node box.  The monomial
`x_h0^(2(h0+1)) product_(h>h0)x_h^2`, with
`h0=floor(T/(B+1))`, requires `A-h0+1` distinct additive nodes.  See
`ORIGIN-FILTERED-PRINCIPAL-ROOT-NODE-LOWER-BOUND.md`.

For the complete space of all flag-preserving column operators, the reverse
inclusion is now proved abstractly by Hall matching; see
`PARABOLIC-MINOR-FLAG-IDEAL-THEOREM.md`.  The commutative-algebra description
therefore remains correct, but the actual proof cannot require its complete
coefficient image.  The replacement problem is to identify the smallest
quotient of this flag ideal that still controls the adjacent
primitive-Pluecker norm ratio and is reachable by the Roy packet.

The first higher-layer finite case is also closed for actual nodes.  At
`(A,B,T)=(2,2,4)`, one has `dim E=5`, `dim F_1=2`, and the target
`I(F_1)^2_6` has dimension 185.  Exhausting all 134,596 charts from the two
nodes `(m,t)=(1,1),(2,1)` gives modular rank 185.  The containment theorem
then upgrades this to characteristic-zero equality.
