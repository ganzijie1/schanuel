# Universal extraction multiplier versus simulated multiplicity

Date: 2026-11-27

## 1. Verdict

The universal extraction multiplier

```text
c_H=(H-1)!                                               (1.1)
```

is an affordable controlled-isogeny factor for one constant coordinate, and
for an `r`-fold exterior extraction when `r,H<=N^(33/50+o(1))`.  It is not,
by itself, a `SIMULATED-MULTIPLICITY-THETA-PROVIDER` for the same CommonRoy
integer.

There are two different calculations which must not be combined.

1. The selected constant-extraction row satisfies exactly

   ```text
   y_(A,H) J_(A,H)=c_H e_(0,0)^T.                       (1.2)
   ```

   On an `r`-fold block-disjoint wedge, the returned factor is `c_H^r`.
   This identity supplies no raw valuation beyond that factor.  After the
   required correction `v_p(c_H^r)`, its guaranteed gain is zero.
2. A complete coefficient block has moment determinant

   ```text
   D_H=3^(H(H-1)/2) product_(j=0)^(H-1)j!.             (1.3)
   ```

   Subtracting `v_p(c_H)` from `v_p(D_H)` leaves a large positive number,
   especially at `p=3`.  But `v_p(D_H)` is exactly the Smith index of that
   complete block.  Saturating the operator image charges the same number
   once as the global Smith cost.  The net same-object gain is therefore
   zero, not the positive difference obtained by omitting the Smith owner.

Moreover, the current actual evaluation has rank one.  Its `r`-th exterior
power vanishes for `r>=2`, so the complete-block determinant cannot be
returned to the current scalar CommonRoy certificate.

```text
UNIVERSAL_EXTRACTION_MULTIPLIER: (H-1)!
SINGLE_CONSTANT_RETURN_FACTOR: c_H
SINGLE_CONSTANT_GUARANTEED_CORRECTED_GAIN: 0
R_FOLD_CONSTANT_RETURN_FACTOR: c_H^r
R_FOLD_CONSTANT_GUARANTEED_CORRECTED_GAIN: 0
FULL_BLOCK_RAW_GAIN: v_p(D_H)
FULL_BLOCK_CORRECTED_BEFORE_SMITH: v_p(D_H)-v_p(c_H)
FULL_BLOCK_SMITH_COST: v_p(D_H)
FULL_BLOCK_NET_AFTER_SMITH_AND_RETURN: 0
P3_FORMAL_NU_THRESHOLD_FOR_R_BLOCKS: kappa>=3/100
P3_FORMAL_WINDOW_SURVIVES_SMITH: FALSE
SINGLE_BLOCK_CORRECTED_GAIN_IS_NU_SCALE: FALSE
R_LE_N_RHO_EXTRACTION_HEIGHT_SUBCRITICAL: TRUE
ALL_A_PLUS_1_BLOCK_EXTRACTION_HEIGHT_SUBCRITICAL: FALSE
CURRENT_SCALAR_EVALUATION_R_FOLD_RETURN_FOR_R_GE_2: ZERO
C_H_IS_SAME_COMMONROY_SIMULATED_MULTIPLICITY_PROVIDER: FALSE
GATE_I / SCHANUEL: OPEN
```

## 2. Exact local formulas

After an integral unitriangular row operation, `J_(A,H)` is the direct sum
of `A+1` copies of

```text
M_H[h,j]=3^j j^h,       0<=h,j<H.                       (2.1)
```

Its Smith list is

```text
1, 3*1!, 3^2*2!, ..., 3^(H-1)*(H-1)!.                  (2.2)
```

For a prime `p`, define

```text
L_p(H)=v_p((H-1)!)
      =sum_(k>=1) floor((H-1)/p^k),                     (2.3)

F_p(H)=sum_(j=0)^(H-1)v_p(j!).                          (2.4)
```

For `d=p^k`, write `H=q_d d+s_d`, `0<=s_d<d`.  Then the exact floor-sum
formula is

```text
F_p(H)=sum_(k>=1)
 [d q_d(q_d-1)/2+s_d q_d].                              (2.5)
```

The raw complete-block determinant gain, extraction correction, and formal
residual are

```text
G_p^blk = 1_(p=3) H(H-1)/2+F_p(H),                      (2.6)
C_p^blk = L_p(H),                                       (2.7)
R_p^blk = max(G_p^blk-C_p^blk,0)
        = 1_(p=3) H(H-1)/2
          +sum_(j=0)^(H-2)v_p(j!).                      (2.8)
```

All quantities multiply by `r` for `r` block-disjoint complete blocks.  For
all `A+1` coefficient blocks, put `r=A+1`.

At the two important fixed primes,

```text
G_2^blk = H^2/2+O(H log H),
R_2^blk = H^2/2+O(H log H),                             (2.9)

G_3^blk = 3H^2/4+O(H log H),
R_3^blk = 3H^2/4+O(H log H).                            (2.10)
```

The extraction correction is only linear:

```text
L_p(H)=H/(p-1)+O(log H).                                (2.11)
```

Thus subtracting `c_H` does not consume the quadratic complete-block
determinant at `p=2` or `p=3`.  The obstruction is not the size of `c_H`; it
is ownership and return of that determinant gain.

Some exact one-block values `(G_p,L_p,R_p)` are:

| `H` | `p=2` | `p=3` | `p=5` | `p=7` |
|---:|---:|---:|---:|---:|
| 2 | `(0,0,0)` | `(1,0,1)` | `(0,0,0)` | `(0,0,0)` |
| 3 | `(1,1,0)` | `(3,0,3)` | `(0,0,0)` | `(0,0,0)` |
| 4 | `(2,1,1)` | `(7,1,6)` | `(0,0,0)` | `(0,0,0)` |
| 5 | `(5,3,2)` | `(12,1,11)` | `(0,0,0)` | `(0,0,0)` |
| 6 | `(8,3,5)` | `(18,1,17)` | `(1,1,0)` | `(0,0,0)` |
| 8 | `(16,4,12)` | `(35,2,33)` | `(3,1,2)` | `(1,1,0)` |
| 10 | `(30,7,23)` | `(58,4,54)` | `(5,1,4)` | `(3,1,2)` |

The weighted all-prime identities are also exact:

```text
sum_p G_p^blk log p=log D_H,
sum_p L_p(H) log p=log((H-1)!),                         (2.12)

sum_p R_p^blk log p
 =H(H-1)log(3)/2+sum_(j=0)^(H-2)log(j!).               (2.13)
```

The last expression is

```text
(1/2)H^2 log H+O(H^2),                                 (2.14)
```

whereas `log c_H=H log H+O(H)`.

## 3. Single constant extraction

The primitive row in (1.2) has exact `l1` norm

```text
L_(A,H)=sum_(h=0)^(H-1)|a_h|
          sum_(k=0)^min(A,h) h!/(h-k)!,                (3.1)
```

where

```text
(-1)^(H-1)product_(s=1)^(H-1)(X-s)=sum_h a_hX^h.
```

It obeys

```text
H! <= L_(A,H) <= H! H (H-1)!,
log L_(A,H)=Theta(H log H).                             (3.2)
```

Equation (1.2) is an extraction equality, not a determinant divisibility
statement on the constant line.  At prime `p`, the only universal factor in
the returned scalar is `p^(L_p(H))`.  If it is used as the return factor in

```text
v_p(c_H a_N)>=G_(p,N),                                  (3.3)
```

the extraction theorem alone justifies at most `G_(p,N)=L_p(H)+v_p(a_N)`;
it supplies no new lower bound on `v_p(a_N)`.  In particular one cannot put
`G_p^blk` from (2.6) into (3.3): the remaining `H-1` Smith directions do not
land on the selected constant line.

Thus for the extraction mechanism itself,

```text
max(G_(p,N)-v_p(c_H),0)
```

has no newly proved positive part.  The controlled multiplier can replace a
unit extraction only if the already fixed CommonRoy integer is proved to
absorb it by an exact based return; it does not create simulated
multiplicity.

## 4. r-fold selected wedge

Take `r` coefficient blocks and their block-disjoint extraction rows.  Their
exterior row has exact `l1` norm

```text
L_(A,H)^r,                                               (4.1)
```

and returns `c_H^r`.  Hence

```text
v_p(c_H^r)=rL_p(H),
log(c_H^r)=r log((H-1)!),
log ||wedge^r y||_1=r log L_(A,H)=Theta(rH log H).       (4.2)
```

The wedge of the extraction equalities still yields no gain after the
`c_H^r` correction.  If instead one wedges the *complete* `H`-dimensional
moment blocks, the raw and formally corrected gains are

```text
rG_p^blk,       rR_p^blk.                               (4.3)
```

These are different exterior objects.  Replacing the first by the second
silently adds `r(H-1)` complementary directions.

The current actual evaluation makes the distinction terminal: it has rank
one, so its exterior power is zero for every `r>=2`.  No source basis change
or filtration shear preserving that evaluation can return (4.3) to the
same scalar CommonRoy integer.

## 5. Smith ownership

For one complete block, (2.2) gives

```text
v_p([Z^H:M_H Z^H])=G_p^blk.                             (5.1)
```

For `r` blocks, the index valuation is `rG_p^blk`; for all coefficient
blocks it is `(A+1)G_p^blk`.  Therefore the global Smith/saturation owner in
the simulated-multiplicity ledger is exactly

```text
S_(p,r)=rG_p^blk.                                       (5.2)
```

If raw gain is taken only from the operator--Vandermonde determinant, the
honest local ledger is

```text
max(rG_p^blk-rL_p(H)-S_(p,r),0)=0.                      (5.3)
```

Even omitting `c_H^r`, raw operator gain minus its Smith cost is zero.  A
future theta provider must contribute a nonunit diagonal on a *saturated
associated-graded packet after* this operator Smith index has been removed.
Only that new valuation could survive as simulated multiplicity.

This is consistent with the literal actual packet `3I_r`: before scalar
evaluation it has determinant valuation `r`, while its current scalar
evaluation has Smith content only `3` and top exterior zero for `r>=2`.
There is no cumulative same-integer return.

## 6. Exact exponent audit

Use

```text
rho=33/50,       t0=6/5,       u=27/20,
H=N^(rho+o(1)),  r=N^(kappa+o(1)).                      (6.1)
```

### 6.1 Formal complete-block gain before Smith

At either fixed prime `2` or `3`, (2.9)--(2.10) give power exponent

```text
kappa+2rho=kappa+33/25.                                 (6.2)
```

It reaches `N^u` exactly when

```text
kappa>=u-2rho=3/100.                                    (6.3)
```

For a single block (`kappa=0`), the corrected gain has exponent `33/25`,
strictly below `u` by `3/100`; it is positive but `o(N^u)`.  For
`kappa=3/100`, the `p=3` residual alone is `Theta(N^u)`.  For
`r<=N^rho`, the formal raw residual can be much larger than `N^u`.

This apparent window does not survive (5.3): the Smith owner has the same
exponent and the same exact valuation, prime by prime.

### 6.2 Extraction factor and row height

The exponent of both `log(c_H^r)` and the extraction-row log height is

```text
kappa+rho.                                              (6.4)
```

It is subcritical when

```text
kappa<u-rho=69/100.                                     (6.5)
```

Thus the range `3/100<=kappa<=rho=66/100` is formally
height-affordable and would have an `N^u` raw complete-block gain.  This
numerical observation is genuine, but cannot repair the exact Smith and
rank-one-return obstructions.

### 6.3 All `A+1` coefficient blocks

Putting `r=A+1=N^(t0+o(1))` gives

```text
complete-block raw/Smith exponent: t0+2rho=63/25;
extraction-factor/row-height exponent: t0+rho=93/50.    (6.6)
```

Both exceed `u=27/20`; even the extraction row is supercritical.  Using all
coefficient blocks is therefore not an affordable return construction, quite
apart from Smith cancellation.  It is also unnecessary for extracting the
single original constant `p_(0,0)`.

## 7. Consequence for CommonRoy

The multiplier `c_H` can be admitted as a controlled isogeny only under a
new exact identity showing that the same CommonRoy quotient and evaluation
return `c_H a_N`, with its height charged once.  Such an identity would
remove the need for a unit ideal for *constant extraction*.  It would not
provide cumulative theta gain.

To become a simulated-multiplicity provider one still needs:

```text
UniversalMultiplierCommonRoyReturn:
  the actual saturated associated-graded theta packet;
  a nonunit diagonal gain computed after operator Smith saturation;
  prefix-nonzero higher-rank consumers;
  an exact based return of their cumulative determinant to c_H^r a_N;
  the current evaluation and T2 metric on that same returned object;
  corrected local gain after all Smith, c_H^r and height charges;
  a strict N^u product-formula margin.
```

No current object supplies the first four lines.  Therefore `(H-1)!` is a
useful affordable extraction factor in the restricted `r<=N^rho` range, but
not the missing CommonRoy theta-multiplicity provider.

## 8. Reproduction

Run:

```powershell
python computations/check_t4_universal_extraction_multiplier_simulated_multiplicity.py
```

The checker verifies the moment Smith forms, all local floor-sum formulas,
the displayed table, exact extraction identities and heights, and the
fractional exponent thresholds.
