# The third stable boundary has a symbolic unit gauge

Status: exact stable boundary theorem for page `s=3`.  The calculation now
includes every non-tail deficit `d=0,...,49`; the companion tail recurrence
starts at `d=50`.  Together with that recurrence and note 1057, this proves
the third clean page for every `L>=3`.

## 1. Use the intrinsic rectangular module

For `s=3` keep all forty actual endpoint families

```text
(a,r,v),  0<=r<=a,  a+r+2v<=7.
```

No arbitrary square chart is chosen.  Their function-field rank is `32`,
and note 1053 gives intrinsic Smith defect `232` and memory `19`.  Put
`B=19`.  The `608` lower rows therefore have rank

```text
608-232=376.                                           (1.1)
```

First retain deficits `d=0,...,31`.  The three complete old boundary layers
have deficits `d=2,...,31`; the current layer has `d=2,...,7`.  Integer
reduction modulo `1000003` gives

```text
376 -> 406 -> 436 -> 466 -> 472.                       (1.2)
```

Every arrow reaches the upper bound supplied by the number of added rows.
Thus the modular pivot minor is a nonzero integer minor, hence also a
nonzero rational minor.  Direct exact rational elimination gives the same
sequence.

Now enlarge the lower layers to every `d=0,...,49` and each old boundary
layer to every `d=2,...,49`.  Both exact rational elimination and the
independent modular certificate give, unchanged,

```text
376 -> 406 -> 436 -> 466 -> 472.                       (1.3)
```

Thus deficits `32,...,49` add no old rank, while the current positive
endpoint still gains exactly six ranks.

## 2. The result is uniform in the symbolic exponent

Let `N(Q,d)` be the normalized row and let `A_ell(Q,d)` restore the removed
unit `(1+tw)^ell`.  Coefficient extraction gives the identity

```text
A_ell(Q,d)
 = sum_{k=0}^d sum_{h=0}^Q
     binom(ell,k) [T^h]log(1+T)^k N(Q-h,d-k).           (2.1)
```

The term `(k,h)=(0,0)` is `N(Q,d)`.  Every other nonzero term has
`h>=k>=1`, so (2.1) is lower triangular in boundary degree.  The only
terms which might leave the retained range `d>=2` have `d-k=0` or `1`.
For each `Q=19,20,21` those six rows are identically zero on the honest
source truncation `u=0,...,18`: this is an entrywise coefficient identity,
not a rank observation modulo a prime.  Consequently (2.1) is a unipotent
lower-triangular change of the retained boundary-row span for arbitrary
symbolic `ell`.

It follows that the minor certificate (1.2), computed at `ell=0`, proves
the same rank statement for every `ell`; there are no exceptional integer
values and no finite-sampling inference.

## 3. Interface with the actual clean page

The stable shift requires `B=2L+1>=19`, hence `L>=9`.  Support separation
already holds there, so the reflected negative endpoint gives another six
ranks once the positive quotient is the actual old-row quotient.

The expanded calculation (1.3) exhausts all non-tail deficits.  The
companion high-deficit recurrence shows that every `d>=50` row has enough
coefficient valuation after the memory-`19` inverse to carry a `t^3`
factor, hence all three possible boundary layers fall back to degrees at
most `B-1`.  Therefore no further old row shrinks
the quotient.  Equation (1.3) and reflection give the full rank-twelve jump
for every `L>=9`.  Note 1057 independently gives exact coupled certificates
for `L=3,...,8`; `L=2` is not a third clean page.

## 4. Verification

Run

```text
python tools/check-third-endpoint-boundary-rank.py
```

The checker uses the full forty-family convolution module, verifies the
expanded `50`-jet version of the five ranks, and checks the six omitted
gauge rows entrywise.  Note 1057's separate checker supplies the coupled
characteristic-zero certificates for `L=3,...,8`; they are not redundantly
recomputed here.
