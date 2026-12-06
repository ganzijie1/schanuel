# The central border-state module saturates in one step

Status: an exact no-go theorem for a fixed-width coefficient-state module,
and finite characteristic-zero certificates for the minimal presentation in
degrees `L=1,2`.  Enlarging the central observation by its multiplication
translates does make the kernel a submodule, but in the first two degrees it
already gives the full source dual and leaves zero kernel.  Thus this
construction does not prove the central minor.

## 1. The smallest presentation module

Let `R_L` be the finite source box of Note 1032, let `O_L` be the span of the
last-preterminal central coefficient functionals, and let `m_s` denote box
multiplication by `s in {A,B,Z,W}`.  The smallest row module containing the
central observations is

```text
P_L = span { ell o m : ell in O_L, m a word in A,B,Z,W }.       (1.1)
```

Its annihilator is the largest source submodule contained in the central
kernel:

```text
ann(P_L) = {f : m f is in K_L for every source monomial m}.      (1.2)
```

This is the canonical minimal presentation enlargement: any target carrying
the four multiplication transitions and extending the central observation
must contain (1.1).

For `L=1,2`, exact integral matrices reduced modulo `1000003` give

| `L` | source dimension | `dim O_L` | `dim K_L` | `dim(O_L+O_L m_s)` |
|---:|---:|---:|---:|---:|
| 1 | 36  | 27  | 9  | 36 for every `s` |
| 2 | 225 | 208 | 17 | 225 for every `s` |

Every displayed full rank is a characteristic-zero certificate.  Hence

```text
P_L=R_L^*,   ann(P_L)=0                         (L=1,2).          (1.3)
```

In fact one does not need all four transitions: any single one of `A,B,Z,W`
already completes the central rows to the full dual.  Equivalently, if a
submodule `I` were contained in `K_L`, then `f in I` would imply both
`f in K_L` and `s f in K_L`; the stacked full-rank matrix forces `f=0`.

Thus the minimal multiplication-stable enlargement exists and is finite for
each finite box, but it is algebraically maximal rather than a useful small
border module.  Its kernel has no nontrivial initial module, and its standard
set is the whole source box, not the candidate staircase `Lambda_L`.

## 2. Explicit interior and exit states

Write the central interval at radial order `q` as

```text
I_q=[-L-q+c(q), L+q-c(q)],
c(q)=floor((3 floor(q/(2L+1))+1)/2).              (2.1)
```

Formula (5.1) of Note 1032 gives the following state transitions.

* `A` reads the same and previous radial levels one spectral step to the
  lower side; `B` is its upper reflection.
* `Z` reads `(q-r,n-r)` for every `0<=r<=q`; `W` is its upper reflection.

The checker splits all accessed labels into the interior, lower exits, and
upper exits.  The first two degrees give:

| `L` | generator | lower exits | upper exits | maximum depth |
|---:|:---:|---:|---:|---:|
| 1 | `A` | 8 | 0 | 2 |
| 1 | `B` | 0 | 8 | 2 |
| 1 | `Z` | 14 | 0 | 6 |
| 1 | `W` | 0 | 14 | 6 |
| 2 | `A` | 25 | 0 | 2 |
| 2 | `B` | 0 | 25 | 2 |
| 2 | `Z` | 162 | 0 | 23 |
| 2 | `W` | 0 | 162 | 23 |

The individual exit labels are redundant: their new row span has dimension
exactly `9` and `17`, respectively, which is precisely the old central
kernel dimension.  After adjoining them no source kernel remains.

## 3. There is no uniform finite boundary width

The obstruction is already visible in one `Z` transition.  Take the lower
central endpoint at order `q` and the summand `r=q` in the `Z` recurrence.
It reads the coefficient

```text
(0, -L-q+c(q)-q).                                  (3.1)
```

The lower endpoint of `I_0` is `-L`, so (3.1) has exit depth

```text
d_Z(q)=2q-c(q).                                    (3.2)
```

This tends to infinity.  The reflected `W` transition has the same upper
exit depth.  At the last preterminal order `q=Q_L-1`, (3.2) equals `6` for
`L=1` and `23` for `L=2`.  Therefore no state consisting of the interior
plus a fixed number of lower and upper boundary layers can be closed under
the four exact coefficient recurrences.  At cutoff `Q`, the required halo
has width at least `2(Q-1)-c(Q-1)`.

This is a geometric no-go independent of matrix rank.  A finite-state
description can only be uniform after compressing the whole `Z/W`
convolution (for example by a generating-function or Toeplitz state), not by
retaining finitely many coefficient layers.

## 4. Relation to Ferrers and to the nearest-neighbour differential

The `A/B` part has a depth-two boundary transition and is compatible in
shape with the local lower/upper edges of the Ferrers complex in Notes
1020--1022.  It is also consistent with the `n-1,n,n+1` support of the first
collision differential in Note 1034.  This explains the observed local
nearest-neighbour formulas.

It does not identify the complexes.  The coupled filtration also permits a
column whose first shell is `q0=2` to correct the `q=2` error of a `q0=1`
relation.  In the coefficient presentation that correction lives in the
new border quotient `P_L/O_L`; for `L=1,2` this quotient has dimensions
`9,17` and completes the observation to the full source dual.  Moreover the
`Z/W` transitions see the unbounded depths (3.2), which are absent from a
fixed nearest-neighbour chain.

Consequently the Note 1034 differential is best viewed as an associated-
graded, fixed-shell projection of the border dynamics.  It is not a closed
differential on the full coupled presentation.  A viable continuation must
compress the convolutional boundary state before comparing it with the
Ferrers contraction; simply adding finitely many neighbouring rows cannot
do so.

## 5. Verification

Run

```text
python tools/check-central-border-state-module.py
```

It verifies the one-generator saturation ranks, enumerates the interior and
lower/upper exits from all four recurrences, checks the exact last-cutoff
depths for `L=1,2`, and audits the monotone growth of (3.2).  The two rank
calculations are finite certificates; formula (3.2) is a uniform proof.
