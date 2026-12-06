# Even proper rectangles: symbols and the common z-torsion target

## 1. The even-checkerboard extra generator

Let `L=2k`.  For the parity-zero proper checkerboard, note 216 gives `k`
minimal generators of degree `L-1`; its top multiplication map is injective
with one-dimensional cokernel.  Define the degree-`L` vanishing form

```text
R_L(r,t)=product_(j=1)^L (r-2jt).                            (1.1)
```

Every parity-zero point has even `r` between `2` and `2L`, so (1.1)
vanishes on the checkerboard.

### LEMMA 1.1 -- UNIT EXTRA-GENERATOR PIVOT

Adjoin the top form `r^L` of (1.1) to

```text
mu_0:K[s,r]_1 tensor W_0 -> K[s,r]_L.                       (1.2)
```

In the pivot-normalized basis of note 216, the resulting square determinant
is

```text
(-1)^k.                                                      (1.3)
```

Hence `R_L` is the unique additional degree-`L` minimal generator.

### Proof

The top generators are

```text
s^(2h)r^(L-2h-2)
 [r+(L-2h-1)/(2h+1)s],       0<=h<k.                        (1.4)
```

Order the products by increasing `s`-exponent.  Multiplication by `r` and
`s` makes a bidiagonal coefficient matrix; adjoining `r^L` fills its only
missing endpoint.  Successive elimination uses unit diagonal pivots and
alternates the sign once per block, giving (1.3).  The cokernel dimension
is one by Theorem 3.1 of note 216, so (1.1) represents its generator. QED.

## 2. The odd-checkerboard linear syzygy

For parity one there are `k+1` degree-`L-1` generators.  Normalize their
top forms as

```text
F_0=r^(L-1),
F_h=s^(2h-1)r^(L-2h-1)[2h r+(L-2h)s],  1<=h<k,
F_k=s^(L-1).                                                 (2.1)
```

Put `a_1=-1/2` and recursively

```text
a_h=a_(h-1)(k-h+1)^2/[h(h-1)],       2<=h<k,
b_h=-a_h(k-h)/h.                                             (2.2)
```

### LEMMA 2.1 -- UNIQUE LINEAR COLUMN

There is a unique top linear syzygy, normalized by its first entry `s`,
and it is

```text
sF_0+sum_(h=1)^(k-1)(a_h r+b_h s)F_h-rF_k=0.                (2.3)
```

It lifts to the unique degree-`L` column in the homogeneous
Hilbert--Burch matrix.

### Proof

Compare in (2.3) the monomials with successive `s`-exponents.  The first
equation gives `a_1=-1/2`; the even exponent in the `h`-th block gives
`b_h=-a_h(k-h)/h`; the next odd exponent gives the recurrence (2.2).
The final equation reduces to the coefficient `-1` of `rF_k`.  Thus (2.3)
holds.  Theorem 3.1 of note 216 says that the multiplication kernel is
one-dimensional, proving uniqueness.  The Betti table (4.2) there has one
and only one degree-`L` syzygy, so homogeneous Hilbert--Burch exactness
lifts this top column. QED.

The remaining `k-1` columns are quadratic.  Their existence and shifts are
forced by (4.2); on the other parity all `k` columns are quadratic by
(4.3).  Lemmas 1.1--2.1 show that their leading complexes have no hidden
generator--syzygy cancellation.

## 3. Even boundary reduction

### REDUCTION 3.1 -- EVEN PROPER-RECTANGLE SECOND-BLOCK COMPARISON

For every even `L>=4`, the proper-rectangle comparison target of note 215
follows from the even instance of `BOUNDARY z-TORSION SATURATION` in note
219.

Indeed the parity-zero principal resolution has the unit extra-generator
pivot (1.3), while the parity-one resolution has the unique linear column
(2.3).  After cancelling common powers of `z`, both complexes are exact
modulo the modelled local Koszul fibres.  Moreover

```text
delta_L=floor((L-2)/4),
L+1+delta_L < B=2L+1,                                       (3.1)
```

so the finite-grid argument of note 219 applies and `q_L^-<2B` excludes
lower/upper overlap.  The unproved step is precisely that cancellation of
the common `z` powers remains legitimate modulo the radial cutoff.

The cases `L=1,2` are the exact certificates of notes 169 and 215.

## 4. Universal targets

### TARGET 4.1 -- MISSING-EDGE RECTANGLE SATURATION

Prove for every `L>=1` that the missing-edge Appell rectangle has full
column rank by radial order `H_L-1`.  The symbol calculations reduce all
`L>=3` to finite-cutoff boundary `z`-torsion saturation.

Once this target is proved, the terminal kernel embeds into one amplitude
edge by note 169.  A second integral statement is then still required:

```text
the embedded pointed filtration is a consecutive primary band for J_L,
and the first surviving quota row maps to a cyclic endpoint.             (4.1)
```

Thus the rank gate is reduced to boundary `z`-torsion, and the subsequent
Smith-height gate is `TERMINAL FILTRATION MONOTONICITY` from note 194.

### Later resolution

Note 225 proves the local Koszul-fibre comparison using the even augmented
maximal-rank map above, and note 224 proves shifted finite-cutoff exactness.
This closes Target 4.1 and the missing-edge rank gate.  The integral band
comparison then follows through note 221.
