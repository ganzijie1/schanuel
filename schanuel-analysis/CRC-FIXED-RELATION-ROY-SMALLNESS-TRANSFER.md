# Fixed-relation Roy-smallness transfer through conormal jets

Date: 2026-11-26

## 1. Verdict

Fix a Schanuel relation prime `p`, a finite based polynomial resolution of
the required truncated relation module, and one of its polynomial matrix
entries `f`.  Constants are allowed to depend on this fixed data, but not on
the Roy parameter `N`.

Let `delta_m` be a Roy orbit derivation whose coefficients are linear in an
integer node vector `m`, with `||m||_infinity<=M`.  For every `r>=0`,

```text
|ev_z(delta_m^r f)| <= C_f (C_f(M+1))^r (r+1)^d,       (1.1)
```

where `d` is a fixed additive degree bound.  Consequently every finite
Leibniz, conormal, or syzygy-returned combination of Roy jets of orders at
most `K` has logarithmic overhead

```text
O_p(K log(M+1)+K+log(K+1)).                           (1.2)
```

For the fixed admissible parameter tuple used in the assembly,

```text
K_N<=N^s0,  M_N<=N^s1,  s0=32/25<u=27/20,
```

(1.2) is `o(N^u)`.  Thus a Roy-box estimate `exp(-N^u)` transfers through
all such fixed-resolution returned columns as

```text
exp(-N^u+o(N^u)).                                    (1.3)
```

This closes the analytic *smallness-preservation rule* needed by CRC-6 once
the actual endpoint theorem identifies each returned column with one of
these combinations.  It does not construct that all-window endpoint, the
T2 metric, or the augmented based equivalence, and hence does not close
CRC-6, CRC-7, Gate I, or Schanuel's conjecture by itself.

## 2. Exact one-axis formula

Put

```text
delta=partial_X+sum_(i=1)^n Y_i partial_(Y_i).
```

The additive derivative and the total Euler operator commute.  For the
monomial

```text
h=X^a product_i Y_i^b_i,       B=sum_i b_i,
```

the binomial theorem gives the exact identity

```text
delta^r h
 =sum_(c=0)^min(r,a) binom(r,c) (a)_c B^(r-c)
      X^(a-c) product_i Y_i^b_i.                     (2.1)
```

Here `(a)_c` is the falling factorial, and the convention `0^0=1` is used.
After evaluation at a fixed point, the sum has at most `a+1` terms and
`binom(r,c)<= (r+1)^c`.  Hence

```text
|ev_z(delta^r h)| <= C_h (r+1)^a max(1,B)^r.          (2.2)
```

Summing over the fixed support of `f` proves (1.1) for one axis.

## 3. Weighted multi-axis bound

For a Schanuel tuple, the relevant direction is a weighted sum of commuting
axis derivations,

```text
delta_m=sum_i m_i delta_i.
```

On the finite-dimensional vector space spanned by all monomials obtainable
from the fixed resolution entries by additive differentiation, each
`delta_i` is a fixed matrix.  Therefore, for any submultiplicative
coefficient norm,

```text
||delta_m|| <= sum_i |m_i| ||delta_i|| <= C_p(M+1),
||delta_m^r f|| <= ||f|| (C_p(M+1))^r.                (3.1)
```

Evaluation at the fixed base tuple is a fixed linear functional on this
space.  This proves (1.1), with an optional polynomial factor absorbing
divided-power or basis normalizations.  No constant is required to be
uniform in `p`; Roy's quantifier order fixes `p` before `N` tends to
infinity.

## 4. Leibniz and coherence cells

Suppose all Roy jets of the auxiliary polynomial which occur in a cell obey

```text
|ev_z(delta_m^j P_N)| <= exp(-N^u),       0<=j<=K.    (4.1)
```

For a typical relation cell,

```text
delta_m^k(f P_N)
 =sum_(a=0)^k binom(k,a)(delta_m^a f)
                         (delta_m^(k-a)P_N).          (4.2)
```

Equations (1.1) and (4.1), followed by the binomial theorem, give

```text
|ev_z(delta_m^k(fP_N))|
 <= exp(-N^u) C_f (1+C_f(M+1))^k (k+1)^d.            (4.3)
```

The same estimate applies entrywise to a fixed finite matrix resolution and
to its Hasse--Schmidt blocks: binomial coherence coefficients add only
`O(K)` to the logarithm.  A fixed number of generators and syzygy rows adds
`O_p(1)` or `O_p(log K)`, not a Hilbert-rank multiplier in the exponent.

With `K<=N^s0` and `M<=N^s1`, the logarithm of the factor in (4.3) is

```text
O_p(N^s0 log N)=o(N^u),                               (4.4)
```

because `s0<u`.  This proves (1.3).

## 5. Exact boundary

The result is uniform in `N` only after the relation prime, resolution, and
coordinate charts are fixed.  It does not cover a resolution whose number
of rows or polynomial degrees grow with `N` without an additional bound.
It also does not prove that the current finite `144x1164` integer prototype
is the endpoint at an arbitrary Schanuel tuple: that prototype specializes
the conormal coefficients at `(3,9,27)` to test integral Smith behavior.

Accordingly the remaining CRC-6 task is algebraic and type-level:

```text
all-window relation endpoint
  -> literal identification of every evaluated column with (4.2)
  -> apply the smallness-transfer lemma above.
```

CRC-7 still independently requires the actual T2 pullback metric on the
same endpoint.

## 6. Checker

Run

```text
python computations/crc_fixed_relation_roy_smallness_transfer.py
```

It checks (2.1) symbolically on a nontrivial multivariate polynomial,
checks the Leibniz identity through a finite range, verifies the exact
parameter inequalities, and verifies that
`N^s0 log N / N^u -> 0` through the positive exponent gap `u-s0=7/100`.
