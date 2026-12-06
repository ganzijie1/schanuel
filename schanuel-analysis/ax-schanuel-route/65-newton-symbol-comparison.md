# Newton triangularization of the centered Stirling symbol

## 1. Reindex the rectangle

For a rectangle index `(i,j)`, put

```text
d=i-j,
m=min(i,j).
```

Then

```text
i=max(d,0)+m,
j=max(-d,0)+m,
i+j=|d|+2m,                                       (1.1)
0<=m<=L-|d|.
```

After multiplying by `t^L`, the exact cone germ (4.2) of note 55 is, up to
a nonzero power of `a`,

```text
G_(d,m,U,V)=
t^(L-|d|) z_1^max(d,0) z_2^max(-d,0)
(1+t)^(|d|+2m)
(exp(z_1)-1)^U(exp(z_2)-1)^V.                     (1.2)
```

All dependence on `m` occurs through a consecutive power of one polynomial.

## 2. The integral finite-difference transform

Put

```text
Q=(1+t)^2.
```

For fixed `(d,U,V)`, replace the columns `G_m` by

```text
Gtilde_m=sum_(r=0)^m (-1)^(m-r)binom(m,r)G_r.     (2.1)
```

The column transformation is integral unitriangular.  Since (2.1) replaces
`Q^m` by `(Q-1)^m`, it gives the exact identity

```text
Gtilde_(d,m,U,V)=
t^(L-|d|+m) z_1^max(d,0) z_2^max(-d,0)
(1+t)^|d| (2+t)^m
(exp(z_1)-1)^U(exp(z_2)-1)^V.                     (2.2)
```

### THEOREM 2.1 -- NEWTON SYMBOL DIAGONALIZATION

In the cone-degree filtration, the initial symbol of (2.2) is

```text
2^m t^(L-|d|+m)
z_1^(max(d,0)+U) z_2^(max(-d,0)+V).               (2.3)
```

The change from the original centered columns to (2.2) is invertible over
`Z`, and its symbol diagonal is nonzero in characteristic zero.

### Proof

The binomial transform (2.1) has diagonal entries one.  The identities

```text
Q-1=t(2+t),
(exp(z)-1)^U=z^U+higher degree
```

show that the lowest term has coefficient `2^m` and is exactly (2.3).

## 3. Hamiltonian interpretation

For the lower half `b=L+d<=L`, one has

```text
d=b-L,
0<=m<=b,
e=i+j-L=2m-b.                                     (3.1)
```

Thus `m=0,...,b` indexes the Hamiltonian weights

```text
-b,-b+2,...,b
```

of `Sym^b(K^2)`.  The finite-difference transform sends these `b+1`
columns to distinct successive `t`-adic orders.  It is therefore the
explicit triangular comparison between the weight model of notes 59 and 63
and the radial Stirling filtration.

The upper half is obtained by Gorenstein reflection
`b -> 2L-b`, `d -> -d`.

## 4. Double-cover monomials

On the double cover

```text
z_1=x^2,       z_2=a y^2,       t=xy,
```

the symbol (2.3), up to a nonzero power of `a`, is

```text
2^m x^(L+d+m+2U)y^(L-d+m+2V).                    (4.1)
```

The residual collisions in (4.1) are exactly multiplication relations in
the even Veronese ring.  They are governed by the matrix factorization of
note 63; no collision involving the rectangle index `m` remains hidden.

### REDUCTION 4.1 -- COARSE CONE SYMBOL

At the level of first cone monomials, the residual collisions in (4.1) are
Veronese multiplication relations, and the rectangle index `m` has been
triangularized. This does not prove surjectivity for the actual Stirling jet
module: note 66 proves that the coarse monomial symbol has only
`17L^2+6L+1` distinct values. The refined symbol must retain the frequency
roots and their polynomial Jordan orders.

## 5. Arithmetic cost

The column transform itself is unimodular.  The only new symbol factors are
`2^m`, with `m<=L`, so their logarithmic cost is at most

```text
L log 2                                                   (5.1)
```

per pivot.  They are nonzero modulo every odd prime and account explicitly
for the exceptional role of the prime `2`.  No factorial denominator has
been introduced.

This is why the Newton basis, rather than the Appell basis of note 62,
should be used for the final integral height ledger.

## 6. Remaining part of the comparison

Theorem 2.1 proves the integral triangularization of the rectangle weights,
and notes 63--64 give the Veronese and vertex complexes. The coarse cone
symbol is nevertheless too small by note 66. The actual comparison must use
the refined filtration

```text
boundary degree + frequency root + polynomial Jordan order.
```

Only after a complex with that associated graded is constructed can the
finite filtered-complex argument be used to lift exactness and derive the
one-center Hilbert formula.
