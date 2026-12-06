# Even order closes by a multilevel diagonal theta lift

The even-order interlacing left open in Note 1246 has a closed resolution.
It is exactly a multilevel lift of the second terminal triangle across the
reserved interior degree band.

## 1. Bottom terminal face and top rows

Write

\[
 s=2a+2,
 \qquad H_*=2L-2s-2.
\]

First reserve the explicit bottom-label terminal rows of Note 1244.  For
every remaining column at bottom label `H`, order columns by increasing
`lambda` and assign descending top rows

\[
 U(H)=\min\left(B-1,
        \left\lfloor{M+2s+H\over2}\right\rfloor\right),              \tag{1}
\]

skipping the reserved terminal rows.

All but `a(a+1)` of these rows are immediately admissible.  The exceptional
rows form the exact triangle

\[
 0\leq h\leq2a-1,
 \qquad 1\leq\delta\leq2a-h,
 \qquad \delta\equiv h\pmod2,                       \tag{2}
\]

where

\[
 H=H_*-h,
 \qquad d=6s-\delta.                                 \tag{3}
\]

The number of cells in (2) is `a(a+1)`.  Directly from the right-suffix
slice widths of Note 1239, the corresponding column has remaining label
width

\[
                  H_{\max}-H-\delta=2h+3.            \tag{4}
\]

## 2. Multilevel diagonal lift

For a bad cell `(h,delta)`, replace its row `(H,q)` by

\[
 (H',q')=(H+\delta+h,\ q+\delta+h).                  \tag{5}
\]

Then

\[
 H'=H_*+\delta,
 \qquad d'=2q'-2s-H'=6s+h.                           \tag{6}
\]

Thus (5) crosses the whole reserved interval `[4s+2,6s)` and lands on or
above its upper boundary.  Since `h<=2h+3`, equation (4) proves that the
lift remains inside the column's label interval.

The factorial slack is unchanged:

\[
 q'-(2s+H'-\lambda+1)
   =q-(2s+H-\lambda+1).                              \tag{7}

\]

Hence admissibility at the bottom row implies admissibility after every
level of the lift.

## 3. No multiplicity collision

Every unlifted and bottom-terminal row has label at most `H_*`, whereas
every lifted row has label `H_*+delta>H_*`.  Therefore the two families are
disjoint.

Within the lifted family, `H'` determines `delta`, and `d'=6s+h` determines
`h`.  Hence (6) makes the lifted rows pairwise distinct.  Also
`h+delta<=2a`; substitution in (6) gives `q'<=B-2`, so no row leaves the
allowed `q` range.  The upper degree bound follows immediately from
`h<=2a-1`.

This is precisely the multilevel mechanism suggested by the theta-lift
analogy: the first lift to degree `6s` has `a^2` collisions, and the extra
`h` diagonal levels separate those multiplicities.

## 4. All-order missing-prefix theorem

The bottom terminal rows, the admissible unlifted top rows, and (5) form an
injective interval matching for every even `s>=2`.  Together with Note 1246
for odd order and the composed Pascal-network lemma of Note 1243, this proves:

> **Missing-prefix theorem.** For every order `s>=2`, the first `L` missing
> packets are independent after quotienting by the explicit interior pivot
> family.  Equivalently, the combined interior--missing Schur minor is
> nonzero over the rationals.

The exact integer identities, including (2), (4), and the extra lift `h`,
are checked through `s=100` by

```text
python tools/analyze-even-bottom-top-matching.py 2 4 6 8 10 20 50 100
```

The resulting closed row set was also substituted into the actual Schur
complement.  Its determinant is nonzero modulo `1009` for
`s=2,4,6,8`; at `s=8` this is a `976` by `976` Schur minor inside the
combined minor of size `1984`.

This completes the local missing-chart nonvanishing step in both parities.
The next local task is to pass from prefix independence to the balanced
Smith lengths and the terminal relation.
