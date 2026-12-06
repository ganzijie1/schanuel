# Optimal parameters on the minimal radial envelope

## 1. The additive projection has dimension one

In the minimal-envelope branch, normalize the additive coordinate on the
algebraic line by `x=alpha`. Note 187 proves that a counterexample must have
`alpha` transcendental. Since `W` is defined over a number field and
contains a point with transcendental additive coordinate, its additive
projection cannot be a closed point. Hence

```text
dim closure(pi_x(W))=1.                         (1.1)
```

Thus both mixed Hilbert terms `i=0,1` genuinely have to be retained.

## 2. Exact quotient-kernel constraint

Put

```text
T=Lx,       x->infinity.
```

For `e=m+1` and `a=1`, (2.2) of note 188 gives

```text
rank J^E
 =O_W(L^m(xN^m+x^2N^(m-1))).                   (2.1)
```

Since `dim B_L asymp L^(m+1)`, a fixed-margin kernel exists whenever

```text
xN^m+x^2N^(m-1)=o(L).                          (2.2)
```

The analytic zero packet has size

```text
A=NT=LNx.                                       (2.3)
```

Its optimized logarithmic gain is `A log x` when the anchor order is zero,
and at least this baseline before pointed-height costs for general `S`.

## 3. Optimization in rank two

Let

```text
P=Nx.
```

For `m=2`, the left side of (2.2) is

```text
PN+P^2/N.                                       (3.1)
```

For fixed `P`, this is minimized at `N asymp sqrt(P)`, hence also
`x asymp sqrt(P)`, with minimum of order `P^(3/2)`. Therefore

```text
P=o(L^(2/3)),
N asymp x asymp L^(1/3)                         (3.2)
```

up to a slowly growing margin. The maximal analytic scale is

```text
A log x=L^(5/3-o(1)) log L.                     (3.3)
```

This is the balanced multicenter regime. Neither one center nor a packet
with `x<<N` attains the same power.

## 4. Optimization in higher rank

For general `m`, (2.2) becomes

```text
P N^(m-1)+P^2 N^(m-3)=o(L).                    (4.1)
```

When `m>=3`, increasing `N` cannot improve the leading power of `P`; the
optimum is achieved with a fixed number of centers. Taking `N=1` gives

```text
x^2+x=o(L),
x=L^(1/2-o(1)),
A log x=L^(3/2-o(1)) log L.                     (4.2)
```

Thus multicenter separation is power-optimal only in rank two. In higher
rank a one-center auxiliary is the correct asymptotic model after passing
to the minimal envelope quotient.

## 5. Explicit slowly varying margins

Let `omega(L)->infinity` arbitrarily slowly.

For `m=2`, choose

```text
P=L^(2/3)/omega,
N asymp x asymp sqrt(P).                        (5.1)
```

Then the target/source rank ratio is `O(omega^(-3/2))` and

```text
A log x asymp L^(5/3)log L/omega.               (5.2)
```

For `m>=3`, choose

```text
N=1,
x=sqrt(L/omega).                                (5.3)
```

Then the rank ratio is `O(omega^(-1))` and

```text
A log x asymp L^(3/2)log L/sqrt(omega).         (5.4)
```

The arithmetic Hilbert--Samuel target slope is at most `O(T+NL)` before
logarithmic operator factors. Multiplication by the displayed rank ratios
makes the conditional Siegel height `o(A log x)` in both regimes. Hence
the optimized parameters preserve a strict average-height margin.

## 6. Remaining pointed issue

The optimization does not bound the first surviving anchor order `S` or
the maximum slope of its Plucker line. It sharpens the scale against which
TARGET 3.1 of note 191 must be proved:

```text
m=2:    h_pointed=o(L^(5/3)log L/omega),
m>=3:   h_pointed=o(L^(3/2)log L/sqrt(omega)).  (6.1)
```

Any spectral or modular construction with larger unavoidable height cannot
close the product formula, even if it proves nonvanishing.

