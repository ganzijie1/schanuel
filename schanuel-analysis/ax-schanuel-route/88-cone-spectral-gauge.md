# A cone spectral gauge and exactness of the second radial block

## 1. Exponentializing one cone coordinate

Work over a characteristic-zero field and complete the quadratic cone at
its vertex:

```text
Rhat=K[[A,B,C]]/(AC-B^2).                         (1.1)
```

Put

```text
f(A)=exp(A)-1=A h(A),       h(A) in 1+A K[[A]],  (1.2)
g(A)=h(A)^(1/2) in 1+A K[[A]].                   (1.3)
```

### THEOREM 1.1 -- LOWER CONE SPECTRAL GAUGE

The assignment

```text
Phi_-(A)=f(A),       Phi_-(B)=B g(A),
Phi_-(C)=C                                             (1.4)
```

defines a continuous filtered automorphism of `Rhat`.  Its associated
graded automorphism is the identity.  It fixes the lower-chart frequency
coordinate `C` and sends every monomial `A^U` to `(exp(A)-1)^U`.

### Proof

The cone relation is preserved because

```text
Phi_-(A)Phi_-(C)=A h(A)C=B^2h(A)=Phi_-(B)^2.      (1.5)
```

The series `f(A)` has linear coefficient one, so substitution by `f` is an
automorphism of `K[[A]]`; both `g` and its inverse are units.  Hence (1.4)
has a continuous inverse.  Since `f(A)=A+O(A^2)` and
`g(A)=1+O(A)`, its associated graded is the identity.  The last two claims
are immediate from (1.4).

There is a reflected upper gauge

```text
Phi_+(C)=exp(C)-1,       Phi_+(B)=B h(C)^(1/2),
Phi_+(A)=A.                                      (1.6)
```

## 2. Finite jets and the rectangle cutoff

All calculations below take place modulo radial order `T`, so the formal
automorphisms are represented by finite unitriangular matrices.  Apply
`Phi_-^(-1)` to the lower spectral columns.  Their finite first-frequency
factor becomes exactly

```text
(exp(A)-1)^U  -> A^U,       0<=U<B.              (2.1)
```

while the constant `C`-frequency packet is unchanged.

The rectangle amplitude and its cutoff ideal are carried to their inverse
images under `Phi_-`.  This does not require the finite rectangle subspace
to be invariant term by term.  An automorphism carries a regular sequence
to a regular sequence, and the associated graded sequence is unchanged
because `gr(Phi_-)=id`.  Consequently:

```text
the deformed rectangle Koszul complex has the same associated graded
parity Koszul--Veronese complex as notes 63--64.   (2.2)
```

This assertion also includes the odd Veronese module, rather than only its
reflexive cone class.  Under the cover

```text
A=x^2,       B=xy,       C=y^2,                  (2.3)
```

the gauge lifts to the explicit parity-preserving automorphism

```text
x -> x g(x^2),       y -> y.                     (2.4)
```

It sends the rectangle regular sequence
`(x^(L+1),y^(L+1))` to another regular sequence with the same initial
forms.  Hence its parity-split Koszul resolution and the odd matrix
factorization remain filtered-isomorphic, including at the cone vertex.

This is the point missing from a factor-by-factor determinant argument:
the shared `A` coordinate is handled by one automorphism of the completed
cone, rather than by pretending that the rectangle and `U` box are
independent tensor factors.

## 3. The relation spectral sequence

Filter the finite lower-chart relation complex by vertex order after the
gauge (1.4).  Its associated graded complex has:

1. the monomial box `1,A,...,A^(B-1)`;
2. the exact parity rectangle Koszul complex of note 64;
3. the odd/even Veronese matrix factorization of note 63;
4. the square-free `C`-frequency Weyl complex of notes 62--73.

The chart homology is therefore the constant frequency section `E/zE`
computed in Theorem 2.1 of note 73.  At its first occurrence it has exactly
the two extremal rectangle representatives

```text
QH_0,       Q(H_1-LzH_0).                         (3.1)
```

The same statement holds on the upper chart by (1.6) and reflection.

### LEMMA 3.1 -- SECOND-BLOCK HOMOLOGY UPPER BOUND

Let `B<=q<2B`.  Modulo relations supported in radial orders below `q`, the
space of new row relations at order `q` has dimension at most four.

### Proof

The filtered complex is finite after truncation, so its standard spectral
sequence converges and the dimension of its homology cannot exceed the
dimension on the first page after taking associated-graded homology.  Each
chart contributes the two classes (3.1).

By Lemma 1.1 of note 87, the lower `P(v)` and upper `P(u)` grid pieces are a
direct sum in total frequency degree below `2B`; a differential between the
two charts would have to factor through the absent Koszul intersection
`P(u)P(v)`.  The punctured-cone Cech complex has no `H^1` by note 74, and
the vertex rectangle complex has no extra homology by note 64.  Thus the
associated-graded quotient has dimension four, proving the upper bound.

## 4. Exact second-block theorem

### THEOREM 4.1 -- SECOND-BLOCK STRICTNESS

For every `L>=1`, with `B=2L+1`, and every `B<T<=2B`,

```text
dim Rel_L(T)=4(T-B),                              (4.1)
rank J_L(T)=sum_(q<T)(B+2q)-4(T-B).              (4.2)
```

The four new relation classes at each order are precisely the radial shifts
of (3.1) and their upper reflections.

### Proof

Lemma 3.1 gives an increase of at most four at each order.  Theorem 3.1 of
note 56 constructs four actual relations at every order beginning at `B`.
Their highest angular coefficients lie respectively at

```text
n=-L-q, -L-q+1, L+q-1, L+q,                     (4.3)
```

so they are independent modulo lower radial orders.  The lower and upper
bounds agree, giving (4.1); subtracting the relation dimension from the
number of formal rows gives (4.2).

### COROLLARY 4.2 -- CENTRAL INTERVAL IN THE SECOND BLOCK

At every `B<=q<2B`, the image of the order-`q` coefficient map is exactly

```text
span {ell_(q,n): -L-q+2<=n<=L+q-2}.              (4.4)
```

### Proof

Note 84 constructs the inclusion of this central interval in the image.
Its codimension is four, equal to Theorem 4.1, so the inclusion is an
equality.

## 5. Spectral meaning and later blocks

The quotient of new relations by lower radial orders is the zero-eigenspace
of the filtered coefficient operator.  Theorem 4.1 says that in the second
block this zero-eigenspace consists only of the four extremal angular
states (4.3); every interior angular state has nonzero symbol.  The exact
computations in

```text
tools/analyze-second-block-top-symbol.py
```

display these four coordinate eigenstates for `L=1,2,3` at every order of
the second block.

The lower and upper gauges do not agree on their overlap in degrees where
`P(u)P(v)` is present.  Therefore this argument does not prove later-block
strictness.  From order `2B` onward, their transition automorphism must be
resolved by the odd/even Veronese matrix factorization; that is the next
spectral-sequence differential to compute.
