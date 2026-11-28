# Dual certificate norm lemma

## 1. Exact cancellation

Let the integral curve Macaulay matrix be

```text
M=[c;B],
```

and assume that adjoining `c` raises the rational row rank by one. Put

```text
a = delta([B;c])/delta(B),
d = distance(c,row_R(B)).
```

The certificate quotient satisfies `covol(Q)=a/d`. Let `x` be any integral
column vector such that

```text
Bx=0,        E=cx != 0.                                    (1)
```

Then

```text
covol(Q) <= ||x||_2.                                       (2)
```

### Proof

The Smith duality formula gives

```text
a = gcd {c y : y in Z^n and By=0},
```

so `E=a q` for a nonzero integer `q`. If `c_perp` is the orthogonal
projection of `c` to `ker_R(B)`, then `||c_perp||=d` and

```text
|E|=|<c_perp,x>| <= d ||x||_2.
```

Therefore

```text
a/d <= a ||x||_2/|E| = ||x||_2/|q| <= ||x||_2.
```

No estimate for `a`, `d`, or `E` is used separately.

## 2. Unified DLA target

It is sufficient to construct, for every primitive auxiliary polynomial `P`,
one curve-conditioned integral vector `x(P)` satisfying (1) and

```text
log ||x(P)||_2
 <= O_G(h_entry + K log K + B^2 log(B+2) + L^2).           (DCN)
```

At the optimized parameters the right side is
`N^(1.225+o(1))=o(N^u)`. Hence `(DCN)` implies `(DLA)` immediately and closes
the two-logarithm certificate contradiction.

This is a sufficient but generally over-strong target. When the available
certificate is homogeneous of degree `r` in `P`, its norm may grow like
`H(P)^r` while its produced constant grows like `H(P)^(r+1)`. Retaining the
factor `|E|/a` yields the projective cancellation in
`PROJECTIVE-SYZYGY-RATIO-LEMMA.md`; one should not discard it when `r` grows.

The value `E` may contain large fixed-fiber, factorial, collision, or
coefficient-dependent factors. They cancel against the adjacent Smith index
through the divisibility `a|E`. This is why estimating an arithmetic
resultant itself was unnecessarily strong.

## 3. Logical restriction

The vector must be constructed after quotienting by the hypothetical curve
`G`. A relation-free construction with the same subcritical norm would
contradict Waldschmidt's unconditional auxiliary polynomial. Thus `(DCN)` is
exactly a curve-conditioned small Bezout certificate, but stated in the
minimal rank-one form and with no requirement that the produced constant be
`1`.

## 4. Boundary-functional interface

The Hasse--Smith analysis now has one job: produce `x(P)`, not separately
bound finite torsion. A valid construction may accumulate one `K!`, one
Euler spectral discriminant in degree `B`, orbit-collision factors through
the first `L` nodes, and fixed curve denominators, provided these factors
bound the **coefficient norm of x** only once. Formula (2) then performs the
adelic cancellation automatically.
