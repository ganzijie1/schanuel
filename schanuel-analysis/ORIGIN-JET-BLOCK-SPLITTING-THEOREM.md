# Origin-jet block splitting theorem

## 1. Minimal boundary box

Let

```text
E_(A,B)=span_Q{Z^i/i! W^j: 0<=i<=A, 0<=j<=B}
```

and let the first `T` origin jets be defined by

```text
J_T(P)=((D^kP)(0,1))_(0<=k<T),
D=partial_Z+W partial_W.
```

Put

```text
b=B+1,       q=ceil(T/b),       n=qb.               (1)
```

Assume `T<=(A+1)b`, so that this boundary box is contained in `E_(A,B)`.
This is the nonzero-kernel range and holds with a strict power margin in the
Roy parameter box.

On the boundary box `0<=i<q`, the jet matrix is

```text
H[k,(j,i)]=binom(k,i)j^(k-i),
0<=j<B+1, 0<=i<q.                                   (2)
```

This is exactly the consecutive-node Hasse-Hermite matrix with `b` nodes
and multiplicity `q`.  The complete `n` by `n` matrix is invertible, and the
first `T` rows are the map `J_T` on the boundary box.

## 2. Integral right inverse

Let

```text
D_(b,q)=((b-1)!)^q lcm(1,...,b-1)^(q-1).           (3)
```

The block Smith theorem gives `D_(b,q)H^(-1)` integral.  Given
`y in Z^T`, pad it by `n-T` zeroes and apply the complete inverse.  This
constructs an integral vector `R_T(y)` satisfying

```text
J_T(R_T(y))=D_(b,q)y.                               (4)
```

Thus `D_(b,q)` annihilates the cokernel of the truncated origin-jet map;
one fixed right inverse works for every higher additive layer.  Moreover

```text
log D_(b,q)=O(n log(b+1))=O((T+B)log(B+2)).         (5)
```

The explicit cardinal Hermite basis also gives

```text
log ||R_T||=O(n log(n+2)).                          (6)
```

## 3. Integral splitting of the Mahler flag

For every divided-power monomial `M=Z^h/h! W^j` outside the boundary box,
put

```text
K_M=D_(b,q)M-R_T(J_T(M)).                           (7)
```

Then `K_M` belongs to `ker J_T`, has leading additive term
`D_(b,q)M`, and its correction is supported entirely in additive degrees
below `q`.  Hence all quotients of the additive Mahler flag above the first
active layer split simultaneously after localizing at the single integer
`D_(b,q)`.

More precisely, retain the primitive kernel of `J_T` inside the boundary
box and adjoin all vectors (7).  Over `Z[1/D_(b,q)]` these vectors form an
adapted basis of the complete kernel: subtracting the correction (4) reduces
every kernel vector to its boundary component, and the remaining boundary
component lies in the retained primitive kernel.  Thus this is a genuine
filtered direct-sum splitting, not only a collection of individually
corrected monomials.

Since the origin jet entries of `M` are `binom(k,h)j^(k-h)`, equations
(5)--(6) and the elementary entry bound give

```text
log height(K_M)=O((T+B)log(T+B+2)).                 (8)
```

This is a module exponent bound, not one denominator per corrected basis
vector.  It therefore has the rank-one form needed by the primitive
certificate quotient.

## 4. Roy budget

At the Roy scale `T=N^s0` and `B=N^t1`, with `t1<s0<u`,

```text
log D_(b,q)+log||R_T||=N^(s0+o(1))=o(N^u).          (9)
```

Consequently the origin-filtered coefficient lattice can be replaced by an
integral adapted Mahler-flag lattice at subcritical cost.  The formerly
supercritical `AB log B` bound came from inverting the complete coefficient
box; (1)--(4) show that only the minimal `T`-row boundary box is required.

This theorem does not prove exterior strictness of the translated Roy
columns.  It removes the origin-lattice inversion barrier and leaves the
`A/(B+1)` node condenser plus the primitive curve-boundary lift as the active
issues.

`computations/block_confluent_node_capacity.py` verifies both the square
Smith divisibility and all truncated right-inverse identities in the audited
small blocks.
