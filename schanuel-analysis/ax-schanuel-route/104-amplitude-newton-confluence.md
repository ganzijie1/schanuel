# Newton confluence in the amplitude rectangle

## 1. Boundary-depth coordinates

For an amplitude label `(i,j)`, put

```text
e=i-j,       r=min(i,j).                          (1.1)
```

Then

```text
i+j=|e|+2r,       0<=r<=L-|e|.                  (1.2)
```

For fixed `e`, the amplitude factor in the centered spectral column is

```text
z^e(1+t)^(|e|+2r).                               (1.3)
```

## 2. Exact Newton basis

### THEOREM 2.1 -- AMPLITUDE-NEWTON-NORMAL-FORM

For every fixed `e`, apply the unitriangular source change

```text
C_(e,r) -> sum_(s=0)^r (-1)^(r-s) binom(r,s) C_(e,s).  (2.1)
```

It changes (1.3) exactly into

```text
z^e(1+t)^|e| [t(2+t)]^r.                        (2.2)
```

Consequently a nonfixed signed spectral-orbit column becomes

```text
z^e t^r (1+t)^|e| (2+t)^r
 [exp(t lambda)+epsilon*(-1)^e exp(-t lambda)],  (2.3)
lambda=az+b/z.                                   (2.4)
```

Its radial order is at least `r`, and its order-`r` symbol is `2^r z^e`
times the constant term of the bracket.  The source change has determinant
one over `Z` and preserves the Krawtchouk eigenspaces because every summand
has the same `e`.

### Proof

Set `X=(1+t)^2`.  Factoring `(1+t)^|e|` out of (2.1), the remaining sum is

```text
sum_(s=0)^r (-1)^(r-s) binom(r,s) X^s
 =(X-1)^r=[t(2+t)]^r.                            (2.5)
```

The change from powers `X^r` to Newton powers `(X-1)^r` is unitriangular.
All other assertions follow directly from (2.2).

## 3. Confluent interpretation

The index `r` is now a genuine jet multiplicity rather than a lacunary
amplitude degree.  After removing the explicit factor `t^r`, the remaining
factor

```text
u_(e,r)(t)=(1+t)^|e|(2+t)^r                     (3.1)
```

is a unit with `u_(e,r)(0)=2^r`.  Combining this with Theorem 2.1 of note
103 shows that the parity blocks are filtered confluent interpolation
matrices on the signed grid.  Their associated-graded entries are ordinary
homogeneous divided monomials evaluated at `(a,b)`, shifted by the explicit
jet order `r`.

This also explains why the raw comparison with a rectangular Birkhoff
matrix in note 101 was dense: it used the power basis `(1+t)^(|e|+2r)` and
therefore hid the radial valuation `r`.

## 4. Remaining regularity statement

### REFINED TARGET NEWTON-SIGNED-GRID-REGULARITY

Filter the two centered parity blocks first by the Newton depth `r` and then
by homogeneous spectral degree.  Prove that the terminal quota rows give a
regular confluent scheme on the signed grid.

The diagonal symbols have nonzero scalar factors `2^r`; the remaining issue
is to prove that the homogeneous signed-grid evaluation blocks have the
required ranks and that their allocations match the central-interval row
counts.  This is strictly narrower than the lacunary formulation in note
103 and was the first Newton form of the unpointed saturation target.
Note 106 restores the high-degree Cayley--Hamilton fold-back omitted here;
notes 114--116 give the current Hahn-jet refinement.
