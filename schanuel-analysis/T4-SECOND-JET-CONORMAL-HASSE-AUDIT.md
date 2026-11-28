# T4 second-jet conormal Hasse--Schmidt audit

Date: 2026-11-26

## 1. Exact scope and verdict

Fix the regular prime and the genuine Roy derivation

```text
S=Z[U,V,W],
I=(f,g)=(V-U^2,W-UV),
delta=partial_U+V partial_V+W partial_W.
```

The first-jet multigenerator cone now extends to an exact order-two jet
complex.  The construction prolongs the **whole Koszul resolution**, not just
the two relation generators.  It therefore retains the differentiated
Koszul syzygy and the genuinely second-order coherence term with coefficient
`2`.  In the ambient polynomial ring the checker proves `J_2(d1)J_2(d2)=0`;
after evaluation at `(U,V,W)=(3,9,27)` it proves the same identity on the
nonzero returned conormal blocks.

The evaluated complex is tensored with the actual `Phi_q` coefficient-Toeplitz
packet for adjacent production windows `q=1,2`.  All common endpoint and
higher-coherence columns agree literally after embedding both windows in the
same global labelled bases.  After the genuine Spencer forward collar, six
common production cells remain and respectively cancel `36` endpoint columns
and `18` higher-coherence columns.

This is an exact `k=2` prototype for one two-generator Koszul resolution.  It
is not an arbitrary-resolution, arbitrary-prime, all-cutoff, T2 metric, Gate
G, Gate I, or Schanuel result.

## 2. Jet prolongation of the complete resolution

Write the Koszul differentials as

```text
d1=[f,g],                 d2=(g,-f)^T,
d1 d2=0.
```

For any coefficient matrix `d`, let `d^(a)` mean applying `delta^a` to every
entry.  The ordinary order-`k` Hasse--Schmidt/Leibniz prolongation is the block
matrix

```text
J_k(d)_(r,b)=binom(r,b) d^(r-b),       0<=b<=r<=k,            (2.1)
J_k(d)_(r,b)=0,                        b>r.
```

For `k=2`, this is

```text
         [ d       0    0 ]
J_2(d)= [ d'      d    0 ].                                  (2.2)
         [ d''   2d'   d ]
```

Hence the prolonged complex is

```text
S^3 --J_2(d2)--> S^6 --J_2(d1)--> S^3.                       (2.3)
```

Every block of the product is an iterated Leibniz derivative of `d1 d2=0`.
The new bottom-left identity is

```text
d1 d2'' + 2 d1' d2' + d1'' d2 = 0.                           (2.4)
```

The checker verifies all six lower-triangular block identities in `S`, not
only after quotienting by `I`.  This is the order-two syzygy coherence missing
from the first-jet cone.

## 3. Static and returned blocks

Let `D_k(d)=diag(d,...,d)`.  The returned conormal operator is the strict
lower-triangular part

```text
C_k(d)=J_k(d)-D_k(d).                                        (3.1)
```

Thus `J_k=D_k+C_k` is the matrix version of repeated Leibniz.  It retains all
returned columns on both degrees of the Koszul resolution.  For a multiplier
`h=U^m`, relation `a in {f,g}`, and jet level `r`, the corresponding returned
polynomial is

```text
R_(a,m,r)=sum_(j=1)^r binom(r,j)
                 delta^(r-j)(U^m) delta^j(a).                 (3.2)
```

At order two, exact coefficient estimates give

```text
||R_(f,m,1)||_1 <= 3,       ||R_(g,m,1)||_1 <= 3,
||R_(f,m,2)||_1 <= 6m+3,    ||R_(g,m,2)||_1 <= 6m+4.          (3.3)
```

For this fixed ideal, the general formula behind the conservative bound is

```text
||R_(a,m,r)||_1
 <= max_(1<=j<=r)||delta^j(a)||_1 ((m+1)^r-m^r).              (3.4)
```

Therefore the returned cost is polynomial in `m` for each fixed jet order
`r`, but can grow exponentially in `r log(m+1)` when the order varies.  Formula
(3.4) is only a height ledger for this displayed Koszul resolution; it is not
a uniform theorem for arbitrary Schreyer resolutions.

## 4. Evaluation preserves the returned coherence

At the quotient point `(3,9,27)`, the diagonal blocks `D_2(d1),D_2(d2)`
vanish, while the strict returned blocks do not.  The checker obtains

```text
rank J_2(d1)|_I = 2,             rank J_2(d2)|_I = 2,
J_2(d1)|_I J_2(d2)|_I = 0.                                  (4.1)
```

The rank is `2`, not `3`: the zero-order target row and the highest source
jet vanish on the relation locus.  This degeneration is part of the exact
result and prevents a false full-rank inference from the ambient complex.

## 5. Actual adjacent production labels

Use the existing production labels and exact entries

```text
source (s,m,k), target (t,j,r),
Phi[(t,j,r),(s,m,k)]
 =2^(mj) binom(r,t-s) m^(t-s) (k)_(r-t+s) j^(k-r+t-s).       (5.1)
```

For

```text
q_left=1, q_right=2, modes=2, Euler orders=3,
ordinary order=1, colours=1,
```

the two production matrices have shapes `16x12` and `16x18`.  Tensoring with
the evaluated relation jet complex gives

```text
Phi_left  tensor J_2(d1):  Z^72  -> Z^48,
Phi_right tensor J_2(d1):  Z^108 -> Z^48.                    (5.2)
```

The higher maps are `1 tensor J_2(d2)`, and the checker verifies both signed
products are zero.  It also verifies literal global-label identity for

```text
72 common endpoint columns,
36 common higher-coherence columns.                           (5.3)
```

The new `s=2` layer still returns under the actual Spencer arrow

```text
(s,m,k)->(s-1,m,k-1),       coefficient -sk.
```

Its forward collar has twelve cells.  Six common cells survive outside it,
so exactly `36` endpoint and `18` higher-coherence columns cancel there.  The
maximum evaluated endpoint column one-norm is `216`, and every column obeys
the exact tensor identity

```text
||Phi_col tensor c_col||_1=||Phi_col||_1 ||c_col||_1.         (5.4)
```

Thus the second-jet conormal cost is charged once per endpoint column, not
raised to the number of common cells.

## 6. Transferable method and failure boundary

The reusable construction is:

```text
free resolution d
 -> coefficientwise Roy derivatives d^(a)
 -> lower-triangular Hasse--Schmidt matrix J_k(d)
 -> verify every prolonged square block before quotient
 -> split diagonal/static and strict returned blocks
 -> evaluate the same matrices
 -> tensor with globally labelled production columns
 -> take the actual forward collar before adjacent cancellation.             (6.1)
```

This removes a real failure mode of generator-only differentiation: at order
two, omitting `2 d1' d2'` destroys `d^2=0`.  It also shows why comparing local
higher maps before embedding them into one global source basis is invalid.

What remains open is substantial: an arbitrary free/Schreyer resolution may
have many degrees, coefficient denominators after localization, non-Koszul
higher syzygies, and resolution-dependent derivative height.  Nothing here
proves uniform collar size or subcritical height over all Roy cutoffs, nor
does it connect the finite endpoint to the actual T2 metric or Roy smallness.

## 7. Exact checker

Run

```text
python computations/t4_second_jet_conormal_hasse.py
```

It emits `SECOND_JET_CONORMAL_HASSE=PASS` only after checking the ambient and
evaluated square-zero identities, all six Hasse blocks, actual production
labels, global-basis adjacent compatibility, the forward collar, exact tensor
norms, and the order-two multiplier-height bounds.  It explicitly emits
`arbitrary_resolution_claimed=False`, `arbitrary_prime_claimed=False`,
`all_cutoffs_claimed=False`, and `gate_g_closed=False`.
