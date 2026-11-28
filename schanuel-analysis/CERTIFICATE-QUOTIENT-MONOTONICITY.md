# Certificate-quotient monotonicity under oversampling

## 1. Fixed target lattice

Let an integral Macaulay map into a fixed target lattice have matrix

```text
M=[c;B],
```

where `c` is the constant row and `B` consists of the nonconstant rows.  Put

```text
a(M) Z = image(M) intersect Z e_0,
d(M)   = distance(c,row_R(B)).
```

When adjoining the constant row raises rank by one, the rank-one certificate
quotient has

```text
covol(Q(M))=a(M)/d(M)
           =||pl_prim(B)||/||pl_prim([B;c])||.             (1)
```

## 2. Monotonicity theorem

Append any collection of generator columns, without changing the target row
lattice, and write

```text
M'=[c c'; B B'].
```

Then

```text
covol(Q(M')) <= covol(Q(M)).                              (2)
```

Indeed, enlarging the source enlarges the image lattice, so

```text
a(M') Z superset a(M) Z,
```

and hence `a(M')` divides `a(M)`.  On the archimedean side,

```text
d(M')^2
 = inf_x (||c-xB||^2+||c'-xB'||^2)
 >= inf_x ||c-xB||^2
 = d(M)^2.                                                (3)
```

Combining the two inequalities proves (2).  This is exact; no genericity or
height estimate is used.

If new columns introduce new target monomial rows, first embed both maps in
the same final target lattice.  Formula (2) applies once the row set is fixed.
For fixed curve `G`, fixed multiplier cutoff, and fixed bidegree of `P`, all
translated invariant jets have a common target cutoff, so this condition is
available.

## 3. Roy packet reduction

Use the optimized derivative order `K=N^kappa` and retain only

```text
L=C_G AB/K=N^(ell+o(1)),
ell=t_0+t_1-kappa,
```

early translation nodes, with the constant chosen above the qualitative
multiplicity threshold.  The full Roy packet contains this subpacket, so (2)
shows that an upper bound for the subpacket is automatically an upper bound
for the full certificate quotient.

The structural entry height of this minimal packet is

```text
O(N+K log(A+B)+LB)
 =N^(max(1,kappa,ell+t_1)+o(1)).              (4)
```

For `(t_0,t_1,kappa,u)=(1.2,0.5,1.225,1.3)`,

```text
ell=0.475,
ell+t_1=0.975,
max(1,kappa,ell+t_1)=1.225<u.                 (5)
```

Thus late nodes and their large powers of two are not part of the remaining
height obstruction.  The missing theorem only has to avoid multiplying the
subcritical entry height (4) by the curve target rank `O_G(A)`.

## 4. Exact evidence

`computations/curve_oversampling_scan.py` works in
`Z[U,V]/(V^2-U-1)` with multiplier basis `{1,V}`.  In all tested examples,
the exact Smith--Gram quotient decreases after adding nodes or jets.  For a
fixed bidegree `(1,1)` polynomial, adding nodes `m=0,...,10` changes
`log covol` from `-3.101388` to `-7.933712`, with Smith index one throughout.
Origin-filtered examples show the same behavior after the first few columns
remove a small finite index.

These computations illustrate (2); the theorem itself follows directly from
the lattice image and Euclidean distance definitions.
