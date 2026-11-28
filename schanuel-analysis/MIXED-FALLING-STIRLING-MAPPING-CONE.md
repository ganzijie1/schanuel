# Mixed falling-Stirling mapping cone

## 1. Exact Hankel core

Use divided-power coefficients

```text
P_i=i!p_i,       R_i=i!r_i,
P(Z)=sum_i P_i Z^i/i!.
```

Then

```text
partial_Z^k P=sum_h P_(h+k) Z^h/h!.                   (1)
```

Thus the ordinary-jet coefficient kernel is exactly the truncated Hankel
matrix `[P_(h+k)]`.  The spectral colour is its Pascal/Jordan adjacent
transform.  All factorials in passing between (1) and the integral monomial
basis are structural and already belong to the Hasse/Smith budget.

## 2. Why existing Hankel SAGBI theorems do not finish the proof

Nam's extended-Hankel theorem controls products of determinantal ideals in
one extended-Hankel family.  Jafari's stronger product-compatible SAGBI
theorem applies only to the four endpoint cuts

```text
(1,N), (1,N-1), (2,N), (2,N-1).
```

The paper explicitly records failure of

```text
in(I_(1,N),2 I_(3,N),2)
 = in(I_(1,N),2) in(I_(3,N),2)
```

for `N>=6`.  The orbit induction uses all nested additive tails, so it is not
a close-cut specialization.  Equation (1) is an exact structural match, but
the published product-SAGBI theorem does not cover the required cut family.

## 3. Why the first associated graded is too small

Keeping only the minimum derivative order in every falling-factorial column
gives the sparse limit

```text
k=0:  sum_i (p_i+lambda r_i) phi^i,
k=1:  sum_i lambda r_i phi^i,
k>=2: sum_i i(c_k p_i+lambda d_k r_i) phi^(i-1),
```

with `c_k=(-1)^(k-1)(k-1)!` and
`d_k=(-1)^(k-2)(k-2)!`.  At `A=1` its maximal-minor coefficient rank is only

```text
12/22.
```

The missing ten directions are extension terms coupling the top Koszul
packet to the old additive row pair.  Therefore strictness cannot be proved
by discarding higher derivative paths and checking a single associated
graded matrix.

## 4. No direct total-positivity shortcut

At positive coefficient specializations and `q=2`, the full falling-Stirling
matrices for `A=1,2` were tested for oriented-matroid reorientation.  There
is no assignment of fixed signs to columns that makes all nonzero maximal
Plucker coordinates have one sign.  Hence the matrices are not points of a
totally nonnegative Grassmannian after a mere column reorientation.

Real-osculating-flag and Wronski positivity theorems remain useful templates,
but they do not directly imply noncancellation for this orbit matrix.

## 5. Correct remaining complex

The exact factors must be retained:

```text
Q_k(D)=D(D-1)...(D-k+1),
Q_k(D+1)=(D+1)D...(D-k+2).
```

In the divided-power basis, each factor is a two-edge transfer: stay with an
integer stage weight, or lower the additive degree with unit derivative
weight.  Combining these transfers with the forward-Jordan colour edge gives
a two-dimensional factorial path network.  Its determinant expansion, not
its first symbol, is the source mapping cone.

The precise theorem still required is:

> the full factorial-path Plucker complex maps strictly onto the
> principal-Borel/Eliahou--Kervaire complex, and the homology of its integral
> mapping cone is supported only at the spectral collision and factorial
> divisors.

The all-`n` highest-layer theorem proves the boundary case of this statement.
The next step is to construct the chain map by matching each EK lowering move
with one forward-Jordan edge while retaining the complete `Q_k(D)` path
homotopy.
