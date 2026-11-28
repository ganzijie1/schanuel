# Cyclic derivative strict-mark and Tor criterion

## 0. Purpose

This note extracts the exact local criterion suggested by the successful
adjacent derivative edge.  It applies when the relevant primary edge groups
are cyclic.  It is not an infinitude theorem and not a Schanuel proof.

## 1. Terminal quotient scalar

Write the source and target terminal characteristic quotients as

```text
M_s=p^(-a_s) Z_p / p^(-c_s) Z_p,
M_t=p^(-a_t) Z_p / p^(-c_t) Z_p,
h_s=a_s-c_s,  h_t=a_t-c_t.                           (1.1)
```

Thus `M_s=Z/p^(h_s)` and `M_t=Z/p^(h_t)` after choosing the displayed
old-node generators.  For adjacent ordinary differentiation, the leading
coefficient is multiplied by `m=T+1`.  Relative to those generators its
valuation is

```text
s=v_p(m)+a_t-a_s.                                    (1.2)
```

Compatibility of the lattice map implies the usual well-definedness
inequality.  On the cyclic quotients the degree-zero map is multiplication
by a unit times `p^s`.  Hence the terminal mod-`p` character is transported
by a unit exactly when

```text
s=0.                                                  (1.3)
```

## 2. Derived Tor map

Use the standard presentations

```text
Z_p --p^(h_s)--> Z_p -> M_s,
Z_p --p^(h_t)--> Z_p -> M_t.                          (2.1)
```

If the degree-zero lift is `u p^s`, the chain equation forces the degree-one
lift to be

```text
u p^(s+h_s-h_t).                                     (2.2)
```

whenever it is integral.  After tensoring with `F_p`, the induced
`Tor_1` map is nonzero precisely when

```text
s+h_s-h_t=0.                                         (2.3)
```

Therefore strict mod-`p` marked transport and nonzero marked Tor transport
hold simultaneously if and only if

```text
s=0 and h_s=h_t.                                     (2.4)
```

In that case both the group map and the Tor map are isomorphisms, and the
cyclic marked Fitting staircase is unchanged.  A unit surjection between
cyclic groups of unequal lengths may preserve a quotient mark but has zero
map on `Tor_1`; this is why equality of actual Smith lengths cannot be
replaced by positivity of endpoint residuals.

## 3. Audited examples

For `(14,7,46,2)->(15,7,47,2)`, both actual edge lengths are `4` and
`m=47` is a 2-adic unit.  The exact characteristic exponents give `s=0`.
Thus (2.4) recovers the observed isomorphisms on `Z/16` and on mod-2 Tor.

For `(20,6,57,2)->(21,6,58,2)`, the terminal source and target lengths are
`2` and `1`, while `s=1`.  The group map is zero, so both strict marking and
the combined criterion fail.

For the gap-four example, the falling multiplier has valuation `6`; direct
calculation again gives a zero map.  The adjacent formula (1.2) is not
silently extrapolated to an iterated derivative without including all
intermediate exponent shifts.

## 4. Infinite-tower target

The natural cyclic derivative route now has a sharp arithmetic target:
prove infinitely many consecutive active layers for which

```text
h(q+1,B,T+1,p)=h(q,B,T,p),
v_p(T+1)+alpha^-(q,B,T,p)-alpha^-(q+1,B,T+1,p)=0.    (4.1)
```

In addition, these edges must concatenate rather than occur in isolation,
their final coordinate denominators must obey `RE-5`, and the same marked
object must receive `RE-6`--`RE-8`.  None of those global statements follows
from the local criterion.

```text
CYCLIC_DERIVATIVE_MARK_SCALAR_FORMULA: PROVED
CYCLIC_DERIVATIVE_TOR_SCALAR_FORMULA: PROVED
STRICT_MARK_AND_TOR_IFF_EQUAL_LENGTH_UNIT_SCALAR: PROVED
ADJACENT_Z16_EDGE_SATISFIES_CRITERION: TRUE
PAIR_20_21_SATISFIES_CRITERION: FALSE
INFINITE_CONCATENATED_UNIT_DERIVATIVE_CHAIN: OPEN
SCHANUEL_PROVED: FALSE
```
