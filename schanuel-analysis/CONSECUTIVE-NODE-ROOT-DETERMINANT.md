# Consecutive-node determinant anchors the principal Borel root

## 1. Exact determinant identity

Let

```text
U=V^2-1,                 phi_m=V+mU,
P(Z)=sum_(i=0)^(n-1) p_i Z^i,
Q_k(Z)=P^(k)(Z)/k!.
```

Choose `n` distinct integer nodes `m_0,...,m_(n-1)` and, at each node, the
two zero-jet columns

```text
P(phi_m),       V P(phi_m).
```

In the output basis `1,V,U,UV,...,U^(n-1),U^(n-1)V`, their determinant is,
up to the fixed column-order sign,

```text
Vandermonde(m_0,...,m_(n-1))^2
  * product_(k=0)^(n-1) Q_k(1) Q_k(-1).              (1)
```

## 2. Proof

As a polynomial in the node parameter,

```text
P(V+mU)=sum_(k=0)^(n-1) m^k U^k Q_k(V).              (2)
```

Changing the `n` node columns to the coefficient columns in (2) has
determinant `Vandermonde(m)`; doing it in both epsilon blocks gives the
square in (1).

Order the output by the `U`-adic filtration. The `k`-th transformed column
pair is

```text
U^k Q_k(V),       V U^k Q_k(V).
```

Modulo `U^(k+1)`, its diagonal two-dimensional block is multiplication by
`Q_k(V)` in `Z[V]/(V^2-1)`. The determinant of that multiplication is
`Q_k(1)Q_k(-1)`. The full matrix is block triangular, proving (1).

## 3. Principal-root coefficient

Each factor `Q_k(1)Q_k(-1)` involves only `p_k,...,p_(n-1)` and has
coefficient one at `p_k^2`. Starting with `p_0`, triangularity shows that
the unique way to obtain `product_i p_i^2` from the product in (1) is to
take `p_k^2` from the `k`-th factor. Therefore

```text
[product_i p_i^2] det = Vandermonde(m)^2.             (3)
```

For consecutive nodes `0,...,n-1`, this is

```text
(product_(j=1)^(n-1) j!)^2.
```

The exact values for `n=2,3,4,5` are `1,4,144,82944`.

## 4. Consequence

Using `n=A+1` nodes gives a uniform, explicit source anchor for the
principal-Borel root. Its only integral content is factorial/Vandermonde
content already visible to the Hasse budget.

This also identifies the failure of the fixed-three-node construction: for
`n=4`, all `735471` three-node maximal minors have zero coefficient at the
principal root, whereas the four-node zero-jet chart has coefficient `144`.
Thus fixed three-node surjectivity onto the full flag ideal is false from
`A=3` onward.

Reproducible calculations:
`computations/principal_borel_root_chart.py` and
`computations/principal_root_chart_search.py`.

The same proof works for `U=V^2+sV-c`. If `alpha,beta` are the two roots of
that quadratic, replace `Q_k(1)Q_k(-1)` in (1) by
`Q_k(alpha)Q_k(beta)`. This is symmetric and therefore integral in `s,c`,
while the principal-root coefficient remains the Vandermonde square. See
`TRANSVERSE-QUADRATIC-CURVE-COVER.md`.
