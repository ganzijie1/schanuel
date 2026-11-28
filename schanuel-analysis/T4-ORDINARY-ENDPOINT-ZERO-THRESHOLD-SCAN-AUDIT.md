# Ordinary endpoint zero thresholds: a 2-adic Bockstein scan

Date: 2026-11-28

## 0. Verdict

For fixed ordinary derivative order `q` and old-node width `M`, define

```text
tau(q,M)=max{T: delta_2(q,M,t)=0 for every t<=T}.            (0.1)
```

Here `delta_2` is the difference of the sums of 2-adic Smith exponents of
the literal ordinary-derivative jet matrices on nodes `0,...,M-1` and
`0,...,M`.  A modular Bockstein elimination, independently calibrated
against exact FLINT Smith forms, gives the following exact scanned pattern.

For `2<=q<=15`:

```text
M=2: tau=2q  (the complete full-rank range scanned),
M=3: tau=2q+1 for odd q>=3,  tau=2q+2 for even q>=4,
     with tau(2,3)=6,
M=4: tau=4q  (the complete full-rank range scanned).          (0.2)
```

For every `3<=q<=15`:

```text
M=5:  tau=4q+1,       M=6:  tau=4q+2,
M=7:  tau=4q+3,       M=8:  tau=4q+8,
M=9:  tau=4q+9,       M=10: tau=4q+10,
M=11: tau=4q+11,      M=12: tau=4q+16.              (0.3)
```

At every non-full threshold in (0.2)--(0.3), the next row `T=tau+1` has
strictly positive gain.  These are verified finite patterns, not a proved
formula for arbitrary `q,M`.  They rule out a threshold depending only on
`M+2q`, `3M`, or the redundancy ratio: the residue profile of the consecutive
node block matters.

```text
MODULAR_BOCKSTEIN_SMITH_VALUATION_ALGORITHM:         VERIFIED
ORDINARY_THRESHOLD_TABLE_M2_TO_M12:                 VERIFIED_ON_STATED_RANGE
H3_ODDNESS_Q4_TO_Q8_MQ_TO_QPLUS2:                   VERIFIED
H3_ODDNESS_WITHOUT_Q_LOWER_BOUND:                   FALSE
ORDINARY_AND_HASSE_THRESHOLDS_IDENTICAL:             FALSE
UNIFORM_CLOSED_THRESHOLD_FORMULA:                   OPEN
GENERAL_THREEFOLD_REDUNDANCY_ODDNESS_THEOREM:        OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Bockstein valuation algorithm

Work modulo `2^K`.  In the current matrix block, eliminate every odd entry
as a unit pivot using row and column operations over `Z/2^K`.  Once the
remaining block is even, divide it by 2 and repeat modulo `2^(K-1)`.  A pivot
found after `a` divisions contributes Smith exponent `a`.  The sum of the
pivot layers is therefore the valuation of the full-rank determinantal
divisor.

The implementation uses 63-bit unsigned arithmetic.  Multiplication overflow
is harmless because it occurs modulo `2^64`, followed by the mask for the
current smaller power of two.  Every threshold calculation stays below the
precision ceiling.  On all literal matrices with
`2<=q,M<=6` and `T<=min(qM,15)`, the modular result is checked against the
complete exact Smith form.

This is a full multilevel Bockstein calculation, not mod-2 rank alone.
Ordinary derivative columns of order at least two can vanish modulo 2 and
reappear in later layers.

## 2. The scanned threshold pattern

The rows of (0.3), listed for `q=3,...,15`, are:

```text
M=5:   13,17,21,25,29,33,37,41,45,49,53,57,61
M=6:   14,18,22,26,30,34,38,42,46,50,54,58,62
M=7:   15,19,23,27,31,35,39,43,47,51,55,59,63
M=8:   20,24,28,32,36,40,44,48,52,56,60,64,68
M=9:   21,25,29,33,37,41,45,49,53,57,61,65,69
M=10:  22,26,30,34,38,42,46,50,54,58,62,66,70
M=11:  23,27,31,35,39,43,47,51,55,59,63,67,71
M=12:  28,32,36,40,44,48,52,56,60,64,68,72,76.     (2.1)
```

The slope four is stable in this rectangle, but the intercept jumps at
`M=8` and `M=12`.  For example,

```text
tau(6,6)=26,     whereas M+2q=18 and 3M=18;
tau(10,10)=50;
tau(12,12)=64.                                      (2.2)
```

Thus the first nonzero endpoint layer can be much later than either proposed
scale.  Conversely, at the square boundary positive gain is known for many
odd widths, so the full-rank range is not uniformly odd.

The complete-range equalities for `M=2` and `M=4` are especially sensitive
to the 2-adic geometry of the node block.  They are observations on the
stated `q` range and are not extrapolated to all powers of two.

## 3. The fourth-overrun layer

The previous Hermite-Pade audit checked

```text
T=M+q+3,   4<=q<=8,   q<=M<=q+2                     (3.1)
```

and found equality of the complete ordinary Smith lists in all fifteen
cases.  The lower bound on `q` is real: at

```text
(q,M,T)=(3,3,9),       delta_2=2.                   (3.2)
```

Therefore the `h=3` positive family must not be stated without its parameter
conditions.  The explicit `(6,6,15)` global staircase certificate remains a
valid member of (3.1).

## 4. Ordinary versus Hasse derivatives

The ordinary column is

```text
(h)_i j^(h-i),                                      (4.1)
```

whereas the Hasse column is

```text
binom(h,i)j^(h-i)=(h)_i j^(h-i)/i!.                 (4.2)
```

The factor `i!` is not a 2-adic unit.  Hence these define different integral
lattices and their endpoint thresholds cannot be interchanged.  Direct
Bockstein scans give, for example,

```text
(q,M)=(5,4): ordinary tau=20, Hasse tau=12.          (4.3)
```

At `T=13`, the ordinary endpoint gain is zero while the Hasse endpoint gain
is already positive.  Any argument using divided powers must restore the
factorial lattice before claiming an ordinary-derivative result.

## 5. Integer-valued-polynomial dual

Let `P_<T` be the polynomials of degree below `T` over `Q_2`.  Ordinary
endpoint oddness is equivalent to the extension statement

> If `f^(i)(j)` lies in `Z_2` for every `0<=i<q` and every
> `j=0,...,M-1`, then the same is true at `j=M`.

The threshold `tau(q,M)` is the largest degree cutoff for which this holds
for every `f`.  At `T=tau+1`, positive Smith gain supplies a dual polynomial
witness violating the extension.  The jumps in (2.1) therefore measure the
2-ordering and derivative-order structure of the consecutive-node set, not
only its cardinality or total number `qM` of conditions.

For Hasse derivatives the dual integrality condition uses divided
derivatives instead.  Equation (4.3) shows why that apparently similar
integer-valued-polynomial problem has a different answer.

## 6. Reproduction

Run

```powershell
python computations/check_t4_ordinary_endpoint_zero_threshold_scan.py
```

