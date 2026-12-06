# Hamiltonian weight geometry of the boundary complex

## 1. The symplectic structure is exact, not decorative

Use the rational-curve coordinates of note 57,

```text
r=s(1+sz),       u=s/(1+sz).                     (1.1)
```

On the `(r,u)` plane put

```text
omega=dr wedge du,       K=ru.                   (1.2)
```

With the convention `i_(X_K)omega=dK`, the Hamiltonian vector field is

```text
X_K=r partial_r-u partial_u.                     (1.3)
```

Its flow is

```text
Phi_tau(r,u)=(exp(tau)r,exp(-tau)u).             (1.4)
```

### THEOREM 1.1 -- HAMILTONIAN-CHART IDENTIFICATION

Starting at `(s,s)` and choosing

```text
exp(tau)=1+sz,
```

the Hamiltonian flow (1.4) gives exactly (1.1).  Moreover

```text
K=ru=s^2,
exp(ruz)-1=exp(Kz)-1                              (1.5)
```

is invariant along the Hamiltonian orbit.

### Proof

Substitution in (1.4) gives

```text
Phi_tau(s,s)=(s(1+sz),s/(1+sz)).
```

The product of the two coordinates is `s^2`, proving (1.5).

Thus the first centered frequency factor does not interfere with the
Hamiltonian weight decomposition.  This is the precise usable content of
symplectic geometry in the present proof route.

## 2. The rectangle is a finite weight module

Let

```text
H=r partial_r-u partial_u.                        (2.1)
```

Then

```text
H(r^i u^k)=(i-k)r^i u^k.                         (2.2)
```

For the source rectangle put `k=L-j`.  Its total boundary degree and weight
are

```text
b=i+k=L+i-j,
e=i-k=i+j-L.                                     (2.3)
```

For `0<=b<=L`, the degree-`b` piece is the full binary-form representation

```text
span {r^i u^(b-i):0<=i<=b}=Sym^b(Q^2),           (2.4)
```

with weights

```text
-b,-b+2,...,b.                                   (2.5)
```

For `L<b<=2L`, factoring `(ru)^(b-L)` leaves the reflected degree
`2L-b` weight string.  Consequently the entire rectangle has the symmetric
weight decomposition

```text
0,1,...,L,L-1,...,1,0                            (2.6)
```

for its highest weights.  This is the Gorenstein reflection of the box
`0<=i,k<=L`.

The equality between (2.5) and the exponents
`e=-b,-b+2,...,b` in note 58 is therefore representation-theoretic, not an
accident of coordinates.

## 3. Why the tail complexes split by parity

The involution

```text
(r,u)->(-r,-u)                                   (3.1)
```

preserves `K=ru` and acts on total degree `b` by `(-1)^b`.  Hence the
Hamiltonian-invariant frequency factor cannot mix the even and odd boundary
degree sectors.

Within a fixed parity, a weight recurs in the chain

```text
Sym^b, Sym^(b+2), Sym^(b+4), ... .                (3.2)
```

The negative extreme `u^b` is the lowest-weight vector of `Sym^b`.  The
odd-tail hierarchy

```text
b=1,3,5,...
```

from note 58 is exactly the sequence of new lowest-weight lines in the odd
sector.  The even tails belong to the separate even sector and are expected
to become boundaries of the layerwise complex.

### REDUCTION 3.1 -- PARITY-EXACTNESS FORM

To prove `ODD-TAIL-LIFT` and `EVEN-TAIL-EXACTNESS`, it is enough to construct
the boundary complex as a complex of finite `H`-weight modules and prove:

1. in the odd sector, one new lowest-weight homology class appears when
   `b` increases from `2m-1` to `2m+1`;
2. in the even sector, the corresponding lowest-weight class is hit by the
   layerwise differential;
3. the reflected degrees `b>L` are dual to `2L-b` and introduce no new
   homology.

This is still a target because the differential operators `P^h` and `P'`
must be shown to intertwine the proposed weight complex.  The weight
decomposition alone does not prove exactness.

## 4. The anchor is the lowest-weight coefficient

At the anchor of note 57,

```text
z_*=-1/log(2),       u->infinity,       r->0.
```

After division by `u^L`,

```text
u^(-L) r^i u^(L-j) -> 0
```

unless `i=j=0`.  The surviving rectangle monomial is

```text
u^L,                                                   (4.1)
```

the lowest-weight vector of the middle representation `Sym^L`.

### THEOREM 4.1 -- ANCHOR-AS-LOWEST-WEIGHT

Under the Hamiltonian compactification, the rational anchor functional is
the tensor product of

1. projection onto the lowest-weight line `Q u^L` in `Sym^L`, and
2. evaluation of the two centered frequency variables at
   `(-1/2,-2/3)`.

This is equivalent to Theorem 4.1 of note 57, now expressed intrinsically
in the boundary representation.

## 5. A sharper pointed target

### TARGET LOWEST-WEIGHT-SURVIVAL

At the last nonsaturated jet order, prove that the kernel of the filtered
restriction map has a nonzero image on the lowest-weight line `Q u^L`, and
that its resulting frequency polynomial does not vanish at
`(-1/2,-2/3)`.

This splits pointed normality into two questions:

```text
geometric: does the terminal kernel reach the extremal weight u^L?
arithmetic: is the resulting frequency polynomial nonzero at (-1/2,-2/3)?
```

The first should follow from self-duality of the completed boundary complex.
The second is a finite perfect-system or resultant statement.

## 6. Candidate duality mechanism

The rectangle algebra

```text
A_L=Q[r,u]/(r^(L+1),u^(L+1))                     (6.1)
```

is Artinian Gorenstein, with socle `r^L u^L`.  Its perfect pairing is

```text
<r^i u^k,r^(L-i)u^(L-k)>=1.                      (6.2)
```

The Hamiltonian weights in (6.2) are opposite.  Therefore any self-dual
resolution of the filtered restriction module should pair its terminal
highest-weight and lowest-weight classes.

### TARGET HAMILTONIAN-SELF-DUALITY

Construct the boundary-tail resolution so that:

1. its differential is adjoint, up to the Gorenstein pairing (6.2), to the
   reflected differential;
2. its terminal homology pairs perfectly with the extremal line `Q u^L`;
3. the pairing agrees with the leading-coefficient functional at
   `u=infinity`.

If proved, this closes the geometric half of `LOWEST-WEIGHT-SURVIVAL` and
turns the remaining anchor gate into an explicit frequency resultant.

## 7. Research consequence

The useful symplectic input is now sharply delimited:

```text
Hamiltonian Cartan flow
        -> parity-separated weight complex
        -> Gorenstein reflected duality
        -> extremal-weight interpretation of the anchor.
```

No general symplectic-capacity or Floer-theoretic theorem is currently
needed.  The next task is algebraic: construct the weight-intertwining
boundary differential and prove its self-dual exactness.
