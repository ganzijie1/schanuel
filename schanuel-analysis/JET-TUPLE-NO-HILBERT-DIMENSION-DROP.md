# Jet tuples prevent the curve Hilbert-dimension drop

## 1. The specialization-jet map

Let

```text
P(Z,W)=sum_(j=0)^B p_j(Z)W^j,
D=partial_Z+W partial_W,
c in Q^*.
```

Define

```text
Psi_(c,B)(P)
 = ((D^kP)(Z,c))_(0<=k<=B)
   in Q[Z]^(B+1).                              (1)
```

Then `Psi_(c,B)` is injective.

## 2. Exact proof

For each `k`,

```text
(D^kP)(Z,c)
 = sum_(j=0)^B c^j (partial_Z+j)^k p_j(Z).     (2)
```

Regard the right side as the product of the operator matrix

```text
M=( (partial_Z+j)^k )_(0<=k,j<=B)
```

with the column `(c^j p_j)_j`.  Since all entries are polynomials in the
single commuting operator `partial_Z`, the ordinary Vandermonde identity
applies:

```text
det M
 = product_(0<=i<j<=B)
     ((partial_Z+j)-(partial_Z+i))
 = product_(0<=i<j<=B)(j-i) != 0.             (3)
```

The inverse matrix exists over `Q[partial_Z]` after division by the nonzero
integer `(3)`.  If every component of `(1)` vanishes, `(2)` therefore gives
`c^j p_j=0` for all `j`, and `P=0`.

This is a finite operator form of the exponent-node separation already
visible in the full derivation Hankel determinant.

## 3. Passage to the hypothetical curve

Assume an irreducible relation

```text
G(U,V)=0
```

for `(x,y)=(log2,log3)`, and put

```text
c=2^m3^n !=0,
Z=mU+nV.
```

For any `(m,n)!=(0,0)`, the element `mU+nV` of the curve function field is
transcendental over `Q`.  Otherwise its selected value

```text
mx+ny=log(2^m3^n)
```

would be algebraic, contradicting Hermite--Lindemann and rational linear
independence (with the trivial sign modifications when negative indices are
allowed).  Hence substitution

```text
Q[Z] -> Q(U,V)/(G),   Z -> mU+nV
```

is injective.  Composing it componentwise with `(1)` shows that

```text
P -> ((D^kP)(mU+nV,c) mod G)_(0<=k<=B)        (4)
```

is also injective.

## 4. Quantitative consequence

The Roy range has

```text
B about N^t_1,
number of controlled jets about N^s_0,
```

and the admissible inequalities give `s_0>t_1`.  Thus the available jet tuple
already contains the first `B+1` components required by `(4)`.

Although the coordinate ring of a fixed curve has a linear Hilbert function,
the tuple of jet sections occupies a direct product of `B+1` such spaces and
retains every additive/multiplicative coefficient mode.  Its effective
dimension is still

```text
(deg_Z P+1)(deg_W P+1)
  about N^(t_0+t_1),                           (5)
```

not `N^t_0`.

Consequently the favorable formal replacement

```text
D^2 Y -> D Y
```

in the Roy 2013 convex-body balance is unavailable when all required
invariant jets are preserved.  The curve dimension saving is exactly offset
by the jet components needed to distinguish the `W` modes.

## 5. Implication for the proof search

A successful quotient must kill or compress some exponent modes.  By `(3)`,
it cannot do so while preserving the first `B+1` invariant jets component by
component.  It must instead exploit one of:

1. nonlinear relations among exterior products of the jet tuple;
2. a sparse spectral theorem forced by the low-transcendence certificate
   (the raw relation `G` alone does not force one);
3. a global cross-scale identity involving different auxiliary polynomials
   `P_N`, rather than a fixed-`N` curve quotient;
4. cancellation that is certified arithmetically before the jet tuple is
   separated by the Vandermonde inverse.

This lemma closes the apparent curve-Hilbert shortcut without excluding a
genuinely nonlinear or cross-scale construction.
