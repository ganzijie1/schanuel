# The additive-degree-one Mahler flag theorem

## 1. Origin-filtered coefficient space

Let

```text
K_B={P(Z,W)=sum_(j=0)^B (a_j+b_j Z)W^j:
     P(0,1)=DP(0,1)=0},
D=partial_Z+W partial_W.
```

The two conditions are

```text
sum_j a_j=0,
sum_j (b_j+j a_j)=0,
```

so `dim K_B=2B`.

The coefficient map

```text
beta: K_B -> Q^(B+1),       P -> (b_0,...,b_B)       (1)
```

is surjective.  Its kernel is

```text
H_B={(W-1)^2 Q(W): deg Q<=B-2},                    (2)
```

of dimension `B-1`.  Thus `K_B/H_B` has dimension `B+1`.

## 2. Determinantal statement

Put `U=V^2+sV-c`.  At any finite collection of nodes use columns

```text
V^epsilon (D^kP)(mU+tV,w),       epsilon=0,1,       (3)
```

where `w` is nonzero and all required invariant jets are available.  Regard
each column as a vector in

```text
R=Q[V]_(<4)=span{1,V,U,UV}.
```

Let `M_B` be the coefficient span of all `4 x 4` chart determinants in
`Sym^4(K_B^*)`.  If the node/jet family contains two nodes with distinct
`m` values and enough jets to perform binary-additive spectral Hermite
interpolation, then

```text
M_B = I(H_B)^2_4,                                  (4)
```

the degree-four part of the square of the linear ideal of `H_B`.

Its dimension is

```text
binom(2B+3,4)
 - binom(B+2,4)
 - (B+1) binom(B+1,3).                             (5)
```

For `B=1,2,3,4`, formula `(5)` gives

```text
5, 31, 105, 265.
```

## 3. Proof of containment

If `P` belongs to `H_B`, it is independent of `Z`.  Every `D^kP=J^kP`
is therefore a scalar after evaluation at a node.  Columns `(3)` lie in the
two-dimensional subspace `span{1,V}` of `R`.

A `4 x 4` determinant whose column matrix has rank at most two along a
linear subspace vanishes there to order at least two: in the multilinear
expansion, at least two columns must leave that rank-two image before four
independent rows can occur.  Hence every chart determinant lies in
`I(H_B)^2`, proving one inclusion in `(4)`.

## 4. Proof of surjectivity

On the color-`j` block, `D=j+N` with `N=partial_Z` and `N^2=0`.  Hermite
interpolation at the consecutive spectral nodes `0,...,B`, each with
multiplicity two, gives polynomials in `D` of degree at most `2B+1` that
recover both

```text
P_j(Z)=a_j+b_j Z,       NP_j=b_j.                 (6)
```

At two nodes with the same `t` and distinct `m`, subtraction of the first
quantities in `(6)` gives a nonzero scalar multiple of `b_j U`.  The second
quantities give `b_j`.  Multiplication by `1,V` therefore supplies

```text
b_j span{1,V,U,UV}=b_j R                           (7)
```

for every normal coordinate of `(1)`.  Linear combinations of the color
projections also supply

```text
h span{1,V}                                        (8)
```

for every tangent coordinate `h` in `H_B`.

Take any degree-four monomial containing at least two normal factors.  Put
its at most two tangent factors into the two rows `(8)` and put its normal
factors into the remaining distinct rows of `(7)`.  Their determinant is
that monomial up to a nonzero scalar.  These are exactly the monomials of
`I(H_B)^2_4`, proving the reverse inclusion in `(4)`.

## 5. Integral and Roy cost

Put `L_j(T)=product_(k!=j)(T-k)/(j-k)`.  The multiplicity-two Hermite
projectors are built from `L_j(T)^2`, `(T-j)L_j(T)^2`, and the correction
`L_j'(j)=sum_(k!=j)(j-k)^(-1)`.  Their common denominator therefore divides

```text
(B!)^2 lcm(1,...,B),
```

together with powers of the nonzero node value `w`.  Their logarithmic cost is

```text
O(B log B+B log|w|).                               (9)
```

For fixed small Roy nodes this is `N^(t1+o(1))`; even across the growing
box, `t1+s1<u`.  Also `2B+1<K` because `s0>t1`.  Thus the complete base-layer
straightening is inside both the jet and denominator budgets.

## 6. Verification and next layer

`computations/origin_filtered_flag_ideal_audit.py` changes to the integral
basis consisting of the normal vectors `b_0,...,b_B` and the tangent basis
`W^r(W-1)^2`.  It verifies coefficientwise containment and full span for
`B=1,2,3,4`, not merely equality of dimensions.

`computations/spectral_hermite_projector_cost.py` verifies the projector
degrees and common denominators through `B=8`.

For general additive degree and origin order, the analogue is expected to
be a product of powers of linear ideals attached to low derivation-rank
Hermite--Pade strata.  Constructing its cellular mapping cone is the active
generalization target.
