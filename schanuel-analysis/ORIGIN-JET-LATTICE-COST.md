# The integer-lattice cost of the origin filtration

## 1. Exact jet matrix

Let

```text
C_(A,B)=span_Z{Z^i W^j: 0<=i<=A, 0<=j<=B},
R=(A+1)(B+1),
D=partial_Z+W partial_W.
```

The first `T` origin jets define an integral matrix `O_(A,B,T)` with

```text
O[k,(i,j)] = (D^k Z^i W^j)(0,1)
           = (k)_i j^(k-i)                         (1)
```

for `0<=k<T`.  Here the entry is zero for `i>k`.  If `T<=R`, this matrix
has row rank `T`: it consists of the first `T` rows of the square confluent
Vandermonde matrix with nodes `0,...,B`, each of multiplicity `A+1`.

Write `Delta_T` for the gcd of its `T`-rowed minors.  The primitive kernel

```text
F_T=ker(O_(A,B,T):Z^R -> Z^T)
```

has exact Euclidean covolume

```text
covol(F_T)=sqrt(det(O O^t))/Delta_T.               (2)
```

Thus Smith factors, rather than the raw Gram determinant, are mandatory.

## 2. A uniform upper bound

For `B>=1`, row `k` has Euclidean norm at most

```text
sqrt(R) T^A B^k.
```

Since `Delta_T>=1`, Hadamard and `(2)` give

```text
log covol(F_T)
 <= (T/2)log R + A T log T + T(T-1)/2 log B.       (3)
```

Minkowski consequently gives a nonzero vector of `F_T` with logarithmic
sup norm at most

```text
log covol(F_T)/(R-T)+O(log R).                     (4)
```

This does not reproduce Waldschmidt's simultaneous disk estimate, but it
measures the arithmetic price of imposing the exact jets inside any later
convex-body or exterior-algebra argument.

## 3. Roy exponents

Put

```text
A=N^t0, B=N^t1, R=N^(t0+t1),
T asymp N^u/log N.
```

After division by `R-T`, the two leading terms in `(3)` are

```text
O(N^(u-t1))
and
O(N^(2u-t0-t1)/log N).                             (5)
```

For Roy's standard parameters

```text
(t0,t1,u)=(1.2,0.5,1.3),
```

these are `O(N^0.8)` and `O(N^0.9/log N)`, both `o(N)`.  Therefore the
critical-scale origin filtration costs only `exp(o(N))` per remaining
coefficient direction, below the allowed coefficient height `exp(N)`.

The exact computations in `computations/origin_jet_lattice.py` confirm two
features obscured by a raw determinant estimate:

1. Smith factors cancel a genuine factorial part of the Gram growth.
2. Once enough consecutive `W`-nodes are present, those factors stabilize,
   while the Euclidean covolume still grows with `B`.

The conclusion is positive but limited: the filtration is arithmetically
affordable; this alone does not prove that it lowers the curve-certificate
quotient by a critical amount.

## 4. Exact block improvement

The later block splitting theorem replaces the rough Gram estimate by an
explicit integral right inverse.  In the divided-power basis `Z^i/i!`, take
only the minimal boundary box of additive width
`q=ceil(T/(B+1))`.  Its first `T` rows are the truncated block matrix

```text
binom(k,i)j^(k-i),
```

and one common denominator of logarithmic size
`O((T+B)log(T+B))` clears a right inverse.  The same inverse corrects every
higher additive layer.  Thus the origin lattice has a single module exponent,
not merely a small average covolume per coefficient.  See
`ORIGIN-JET-BLOCK-SPLITTING-THEOREM.md`.
