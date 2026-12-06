# An explicit Hermite root retraction and the transverse parameter

## 1. The univariate root retraction

Let `S` contain `n` distinct scalars and let `U>=1`.  By the Chinese
remainder theorem there is a unique polynomial `R_U` of degree

```text
deg R_U<(U+1)n                                             (1.1)
```

such that, for every `a in S`,

```text
R_U(z)=a mod (z-a)^(U+1).                                  (1.2)
```

Put

```text
delta_U(z)=z-R_U(z).                                       (1.3)
```

Then at every root `a`,

```text
delta_U(a)=0,
delta_U'(a)=1,
delta_U^[j](a)=0,             2<=j<=U.                    (1.4)
```

Here divided derivatives may be used throughout.

## 2. Explicit global transverse parameter

Let `D=alpha partial_s+beta partial_t` and define

```text
Y_U(s,t)=beta delta_U(s)-alpha delta_U(t).                 (2.1)
```

### THEOREM 2.1

The polynomial `Y_U` satisfies Proposition 2.1 of note 260.  Consequently

```text
I_[U]=I^(U+1)+(Y_U).                                      (2.2)
```

Moreover,

```text
deg Y_U<(U+1)n.                                           (2.3)
```

### Proof

At `(a,b) in S^2`, equation (1.4) gives

```text
Y_U=beta(s-a)-alpha(t-b)+terms of order >=U+1.             (2.4)
```

Thus its cotangent class is the nonzero transverse covector
`beta ds-alpha dt`.  For `j=1`,

```text
D Y_U=alpha beta delta_U'(s)-alpha beta delta_U'(t),       (2.5)
```

which vanishes at `(a,b)`.  For `2<=j<=U`, both terms in `D^jY_U`
contain a derivative of `delta_U` of order `j`, and vanish by (1.4).
The zeroth value also vanishes.  Hence `Y_U in I_[U]`, and Proposition 2.1
of note 260 proves (2.2).  Bound (2.3) follows from (1.1). `square`

For `U=1`, this `Y_1` and the discrete Wronskian in note 259 differ by a
unit modulo `I^2`; both generate the same ideal together with `I^2`.

## 3. Why the degree is the right one

Set

```text
N=(U+1)n.                                                  (3.1)
```

The construction produces the transverse generator strictly below degree
`N`, while the desired interpolation range is `T<N`.  Thus the observed
terminal exceptional factors occur exactly where the highest radial layer
can first interact with the leading part of the root-retraction generator.

This proves the geometric part of Target 4.1 in note 260: the apparent
`n^2` cost of a two-dimensional Chinese-remainder construction collapses
to a separated one-dimensional Hermite problem of length `N`.

It does not by itself prove rectangle injectivity.  One must still show
that division by

```text
I^(U+1)+(Y_U)                                              (3.2)
```

has no nonzero remainder of `x`-degree `<N` and `y`-degree `<n`.  This is
now an explicit two-generator-plus-power normal-form problem rather than a
general Birkhoff interpolation problem.

## 4. Arithmetic form

The standard Hermite idempotent formula writes

```text
R_U(z)=sum_(a in S) a e_(a,U)(z),                          (4.1)
```

where

```text
e_(a,U)=1 mod (z-a)^(U+1),
e_(a,U)=0 mod (z-b)^(U+1) for b!=a.                       (4.2)
```

For the consecutive integer grid, the denominators in these idempotents
are powers of

```text
F'(a)=product_(b!=a)(a-b).                                (4.3)
```

Their logarithmic size is `O(U n log n)` per idempotent before common
content is removed.  This is compatible with the linear-in-`U n` target
up to the remaining `log n`; determining whether falling-factorial divided
powers make the transition unimodular is now the precise arithmetic
question behind note 257.

## 5. Immediate next lemma

The next rank statement can be formulated without jets:

### TARGET 5.1 -- ROOT-RETRACTION RECTANGLE DIVISION

For every invertible pair of linear coordinates `(x,y)` and every `T<N`,

```text
[I^(U+1)+(Y_U)] intersect
span{x^q y^k:0<=q<T,0<=k<n}=0.                            (5.1)
```

For `U=0`, note 258 proves the analogous statement directly by the
coefficient-gap lemma.  For `U>=1`, equations (1.2) and (2.1) provide the
extra separated structure that a subresultant proof can exploit.
