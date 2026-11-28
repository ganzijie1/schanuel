# Multi-generator arithmetic Nullstellensatz audit

## 1. Question

Let `C=V(G)` be the fixed algebraic curve arising under the negation of
Schanuel, and let `q_1,...,q_s` be the Roy-small translated jets restricted
to `C`.  Their relevant scales are

```text
deg_C(q_i) = N^(t_0+o(1)),
h(q_i)     = N^(h+o(1)),
h=max(1,t_0,2t_1),
log s      = O(log N).
```

The question is whether putting all `q_i` into one arithmetic
Nullstellensatz can replace the usual degree-height product by a maximum-like
cost.

## 2. What the intrinsic theorem actually gives

D'Andrea--Krick--Sombra, Theorem 1, gives a Bezout identity on a fixed
pure-dimensional variety.  For a curve and two polynomials of degrees
`d_1,d_2` and logarithmic heights `H_1,H_2`, its height scale is

```text
d_1 d_2 h(C)
  + deg(C) (d_2 H_1 + d_1 H_2)
  + O_C(d_1 d_2 log n).
```

Their Corollary 4.38 handles arbitrarily many generators.  In dimension one
the same expression uses only one generator before the final proper
intersection; the dependence on the number of the remaining generators is
only logarithmic.  If all useful Roy generators have degree `d` and height
`H`, the resulting scale is therefore

```text
O_C(d H + d^2 polylog d).
```

Since `h>=t_0`, the Roy exponent of this bound is

```text
t_0+h.
```

The earlier parameter lemma applies unchanged:

```text
t_0+h >= (1+t_0+t_1)/2 > u.
```

Thus the simultaneous theorem remains supercritical throughout the whole Roy
region.  Adding polynomially many generators changes `log s`, not the leading
power of `N`.

## 3. Sparse and Chow refinements do not remove the product

Krick--Pardo--Sombra's intrinsic theorem has the form

```text
h(certificate)
  <= O_n(d (eta + (H+log s) delta + d delta log d)),
```

where `delta` and `eta` are the degree and height of a suitable intermediate
system.  Its sparse corollary replaces Bezout degree by normalized Newton
volume `V`, but still contains

```text
d V (H+log s+...).
```

Passing first to the fixed curve is sharper for the present family.  A
degree-`d` section cuts `O_C(d)` points, and the arithmetic intersection with
a second section sums height over those points.  This is exactly the `dH`
term.  Sparse mixed volumes can identify the correct linear intersection
degree, but cannot turn that arithmetic intersection product into `d+H`.

## 4. The loss is genuinely necessary in general

Already on `C=A^1`, take

```text
f_1=x-M,   f_2=x^d.
```

They have no common zero.  Specializing any integer Bezout identity

```text
alpha=g_1 f_1+g_2 f_2
```

at `x=M` shows that `M^d` divides `alpha`, hence

```text
log|alpha| >= d log M.
```

Extra redundant generators do not change this lower bound.  Consequently no
theorem depending only on the number, degree, height, sparsity and fixed-curve
data can supply the required maximum-like estimate.  A successful result must
use special relations among the full Roy family.

## 5. Corrected target

The remaining target is not a stronger generic Nullstellensatz.  It is a
structured height statement for the actual Roy generator matrix.  In the
certificate quotient notation, one needs a non-coordinate primitive minor or
an equivalent Gram/Plucker estimate of the shape

```text
log covol(Q_E)
  <= O_G(N^h + N^t_0 polylog N) - c N^u
```

at the relevant affine coset, or another estimate with the same subcritical
leading cost.  Such a theorem has to exploit the two commuting translations,
the common origin filtration, and the determinantal relations among all
translated jets.  Generic arithmetic intersection theory cannot provide it.

## 6. Sources

- T. Krick, L. M. Pardo, M. Sombra, *Sharp estimates for the arithmetic
  Nullstellensatz*, Duke Math. J. 109 (2001), Theorems 1--2 and Corollary
  4.12.
- C. D'Andrea, T. Krick, M. Sombra, *Heights of varieties in
  multiprojective spaces and arithmetic Nullstellensatze*, Ann. Sci. ENS 46
  (2013), Theorem 1 and Corollary 4.38.

