# Polynomial symbols on missing-edge collision fibres

## 1. Exact normalized columns

Use the double cover

```text
tz=a^2,       t/z=b^2,       t=ab,       z=a/b.       (1.1)
```

After finite differences in the two frequency indices, put

```text
Phi(X)=(exp(X)-1)/X.
```

Multiplying every column by the common Laurent monomial `a^L b^L` turns
the missing-edge source into

```text
G_(i,j,c,d)=a^P b^Q Phi(a^2)^c Phi(b^2)^d
             (1+ab)^(i+j),                         (1.2)

P=L+2c+i-j,       Q=L+2d-i+j,                      (1.3)

1<=i<=L, 0<=j<=L, 0<=c,d<=2L.
```

All exponents `P,Q` are nonnegative.  The finite-difference and common
monomial operations are invertible, so they preserve injectivity of every
finite jet map up to a common degree shift.

### THEOREM 1.1 -- EXACT COEFFICIENT SYMBOL

For `alpha,beta,h>=0`, the coefficient of

```text
a^(P+2alpha+h)b^(Q+2beta+h)
```

in (1.2) is

```text
p_alpha(c) p_beta(d) binom(i+j,h),              (1.4)

p_alpha(c)=[X^alpha]Phi(X)^c.                   (1.5)
```

Moreover `p_alpha(c)` is a polynomial in `c` of degree `alpha`, with
leading term

```text
c^alpha/(2^alpha alpha!).                       (1.6)
```

### Proof

Expansion of the three factors in (1.2) gives (1.4).  Since

```text
log Phi(X)=X/2+O(X^2),
```

one has `Phi(X)^c=exp(cX/2+cO(X^2))`.  The coefficient of `X^alpha` is
therefore polynomial in `c` of degree at most `alpha`; choosing `alpha`
copies of `cX/2` gives the nonzero leading term (1.6).  QED.

## 2. Geometry of one collision fibre

Fix a lowest exponent pair `(P,Q)` and put

```text
s=i-j,       r=i+j.                             (2.1)
```

Then on its collision fibre

```text
c=(P-L-s)/2,       d=(Q-L+s)/2.                 (2.2)
```

Thus `c,d` are affine functions of the single variable `s`, while `r` is
the second independent amplitude coordinate.

The admissible `s` form one parity class in an integer interval.  For a
fixed `s`, the number of amplitude pairs is

```text
N_s=L+s,       1-L<=s<0,
N_0=L,
N_s=L-s+1,     1<=s<=L.                        (2.3)
```

### THEOREM 2.1 -- COLLISION FIBRE SIZE

Every missing-edge collision fibre has cardinality at most

```text
L(L+1)/2,                                         (2.4)
```

and this bound is attained.

### Proof

Equations (2.2) impose an interval and one parity on `s`.  Hence a fibre
contains at most all amplitude pairs whose difference `i-j` has one fixed
parity.  The rectangle `1<=i<=L, 0<=j<=L` has `L(L+1)` points and exactly
half in either difference parity class.  Formula (2.3) gives the same sum
directly.  For interior `(P,Q)`, the bounds `0<=c,d<=2L` admit the complete
parity class, so equality occurs.  QED.

## 3. Complete polynomial symbols on a fibre

Order polynomials in `(s,r)` first by total degree and, within one degree,
by decreasing `r`-degree.

### THEOREM 3.1 -- TWO-VARIABLE SYMBOL COMPLETENESS

On every collision fibre, the coefficient symbols of (1.2) generate the
restrictions of the full polynomial ring `Q[s,r]`.  More precisely, the
coefficient at shift

```text
(Delta P,Delta Q)=(2u+v,v),       u,v>=0,       (3.1)
```

has total polynomial degree `u+v` and contains a nonzero multiple of
`s^u r^v`; all other top-degree terms have smaller `r`-degree.  These
symbols are triangular against the monomials `s^u r^v`.

### Proof

All triples contributing to (3.1) satisfy

```text
beta=e,       alpha=u+e,       h=v-2e,
0<=e<=floor(v/2).                              (3.2)
```

By Theorem 1.1 and (2.2), the `e=0` term has top part

```text
nonzero_constant * s^u r^v.                    (3.3)
```

For `e>0`, its top part has `s`-degree `u+2e` and `r`-degree `v-2e`.
Every term has total degree `u+v`, but the latter terms have strictly
smaller `r`-degree.  This is triangular in the stated order, with nonzero
diagonal (3.3).  QED.

### COROLLARY 3.2 -- LOCAL UNISOLVENCE

Any polynomial lower set which is unisolvent on the finite lattice points
of a collision fibre gives a nonzero minor of the corresponding Appell
coefficient block.  This recovers, in characteristic zero and directly in
the exponential gauge, the local Ferrers nonvanishing phenomenon of note
126.

## 4. The global allocation barrier

Theorem 3.1 does not prove missing-edge saturation.  Coefficient shifts
chosen for two different base pairs `(P,Q)` may land on the same output
monomial.  The natural local Ferrers allocations have large overlap, so
local minors cannot simply be multiplied.

The remaining theorem can now be stated as a packing problem:

### TARGET DISJOINT COLLISION-LOWER-SET ALLOCATION

For every lowest pair `(P,Q)`, choose a polynomial lower set unisolvent on
its diagonal-band fibre such that the translated output shifts are pairwise
disjoint and all have radial order `<Q_L`.

Theorem 3.1 would then make the global matrix block triangular with nonzero
diagonal blocks, proving `MISSING-EDGE RECTANGLE SATURATION`.

The dimension theorem of note 198 proves that enough output rows exist;
the present note proves that every individual fibre is regular.  Only the
simultaneous disjoint allocation remains.

### Later bottom-layer allocation

Note 200 proves a global disjoint allocation for the complete frequency
layer `c=d=0`: each angular difference uses its binomial radial string, and
all pivots occur before order `L`.  It also proves that a one-shell
allocation is impossible on every nontrivial bottom fibre.  The remaining
packing problem can therefore be organized inductively by `c+d` using
radial bands rather than isolated shells.
