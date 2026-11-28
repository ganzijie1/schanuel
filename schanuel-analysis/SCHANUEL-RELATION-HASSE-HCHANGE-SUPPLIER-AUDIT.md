# Fixed-relation Hasse contribution to the augmented endpoint change

Date: 2026-11-26

## 1. Result

Fix the Schanuel counterexample data `(ell,z,p)` before `N`.  Work with one
fixed localized monic, `t`-saturated Rees/Schreyer package for `p`, as in
`T4-BIR-HASSE-CONTRACTION-EXISTENCE.md`.  Let `T` be the relation/multiplier
window radius and `h` the Hasse cutoff.

The normal-form contraction and its connection-Hasse prolongation satisfy

```text
log(1+||J_h(H_T)||_1)
 =O_p(T+h log(T+h+2)).                                  (1.1)
```

At the current common Roy tuple

```text
(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20),
T=N^(t0+o(1)),       h=N^(s0+o(1)),                  (1.2)
```

equation (1.1) is `o(N^u)`, since

```text
max(t0,s0)=32/25 < 27/20=u,
u-s0=7/100.                                           (1.3)
```

Thus the fixed localized **relation-factor** contribution to the endpoint
change has subcritical archimedean height.  Hasse order does not multiply the
finite clearing exponent: connection functoriality transports the single
identity

```text
d H_T+H_T d=D_p^L(id-P_T)
```

to all Hasse levels with the same `D_p^L`.

This is a strict partial supplier for `H_change`; it is not the complete
augmented endpoint change.

## 2. Proof ledger

The fixed monic package gives a positive comparison weight.  Every normal-form
or Schreyer rewrite path in a radius-`T` window has length `O_p(T)`, every edge
has fixed coefficient height, and the number of possible monomials is
polynomial in `T`.  Clearing the maximal negative valuation along one path
gives

```text
L(T)=O_p(T),
log ||D_p^L h_T||_1=O_p(T+log r_T).                   (2.1)
```

For integral connection matrices of polynomial norm, the Hom-connection
Leibniz identity

```text
Delta(AB)=Delta(A)B+A Delta(B)
```

implies `J_h(AB)=J_h(A)J_h(B)`.  Repeated commutators add no denominator and
their binomial/coefficient growth gives the additional
`O_p(h log(T+h+2))` term.  This proves (1.1).

The estimate is column/path based.  It never multiplies a determinant cost by
the number of relation cells, Hasse layers or standard monomials.

## 3. Primary-literature boundary

The following primary results support the effective-algebra strategy but do
not by themselves close the actual endpoint comparison.

- Matthias Aschenbrenner, *Ideal Membership in Polynomial Rings over the
  Integers* (2003), https://arxiv.org/abs/math/0305172, gives effective degree
  bounds for integral ideal membership.  It does not provide the required
  original-basis chain homotopy, evaluation augmentation, or weighted metric.
- Teresa Krick, Luis Miguel Pardo and Martin Sombra, *Sharp estimates for the
  arithmetic Nullstellensatz* (1999),
  https://arxiv.org/abs/math/9911094, gives degree and height estimates,
  including intrinsic estimates with linear dependence on system height.
  Its Bezout identity is not the same object as the extension cocycle
  `C_N` and does not preserve the returned-face labels.
- Matthias Aschenbrenner, *Bounds and definability in polynomial rings*
  (2003), https://arxiv.org/abs/math/0306240, gives uniform degree bounds for
  syzygy generators over arithmetic rings.  Degree generation alone does not
  bound the condition number of the required augmented based chain change.

These theorems therefore justify effective finite generation and membership,
not the missing same-object endpoint shear.  The sharper bound (1.1) comes
from the fixed-package path ledger already proved in the workspace.

## 4. Exact remaining contribution

After (1.1), the unresolved term in

```text
B_eval <= B_raw+H_change
```

is not an unspecified relation-resolution height.  It is the actual
production/four-face extension:

```text
d_N C_N=P_N X'_N+Y'_N R_N,
lambda_raw Y'_N+d_N lambda_ext=0,                    (4.1)
```

in the original forward-closed bases, with

```text
log(1+||X'_N||_1)+log(1+||Y'_N||_1)=o(N^u).          (4.2)
```

The remaining tasks are:

1. emit the actual all-window blocks `P_N,C_N,R_N`;
2. identify the localized relation retract with the literal production bulk;
3. descend integrally at primes dividing the fixed localization;
4. cancel or control the returned-face block while preserving evaluation;
5. transport the same change to the actual weighted Gram.

No cited primary theorem supplies all five clauses.

## 5. Status

```text
fixed localized relation contraction height                 CLOSED;
connection-Hasse height and one-copy denominator             CLOSED;
current-tuple subcriticality                                 CLOSED;
actual production/four-face augmented null-homotopy          OPEN;
H_change / CRC-1 / Gate I / Schanuel                         OPEN.
```

Run `python computations/schanuel_relation_hasse_hchange_supplier.py` for
the exact exponent and source-anchor audit.
