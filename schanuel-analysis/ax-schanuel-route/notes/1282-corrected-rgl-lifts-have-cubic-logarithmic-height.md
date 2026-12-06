# Corrected RGL lifts have cubic logarithmic height

**Update.**  This coarse bound remains valid, but is superseded by Note
1286.  Collecting repeated powers of the same Hermite--Koszul units before
series expansion removes the spurious factor `s` and gives
`O(s^2 log(s+2))`.

## 1. Result

Use the explicit normalization and back-substitution algorithm of Notes
1273--1274.  Let `Theta_(k,lambda)` be any one corrected packet lift on page
`s`, and measure rational coefficient height after writing the source in the
fixed monomial/Newton basis used by the finite endpoint symbol.

Then there is an absolute effective constant `C` such that

\[
 \boxed{
 h(\Theta_{k,\lambda})\le C s^3\log(s+2).}          \tag{1.1}
\]

The constant depends on the fixed choices of harmless powers of two and
factorial/divided-power normalization, but not on `v,k,lambda`.

This is a coarse height theorem for the **local corrected lifts**.  It does
not yet identify them with global rational Padé generators.

The Bernoulli denominator component is audited exactly through arbitrary
requested finite order by
`tools/check-rgl-unit-denominator-growth.py`; the recorded regression passes
through order `120`.

## 2. Truncation length

The exact row walls are

\[
 D=2s+1,\qquad B=s^2+3s+1,\qquad J=s^2+4s+1.       \tag{2.1}
\]

Note 1122 shows that every restored Toeplitz suffix is cut first by
`q<J`; its deficit coordinate remains below the other wall with margin
`J`.  Hence every one-variable series operation occurring in the
contraction may be truncated at

\[
 M\le J=O(s^2).                                    \tag{2.2}
\]

Powers `T^u`, `0<=u<B`, merely shift the Newton coordinate and do not
increase coefficient height.

## 3. Height of one unit operation

All units used in the contraction are products of the following basic
series and polynomials:

\[
 \frac{t}{e^t-1},\quad
 \frac{e^t-1}{t},\quad
 \frac{e^{tw^2}-1}{tw^2},\quad
 1+tw,\quad 2+tw,\quad t=\log(1+T),               \tag{3.1}
\]

together with the rational radial changes of Note 1121.

At truncation order `M`:

* factorial and logarithm denominators divide a product of logarithmic size
  `O(M log(M+2))`;
* by von Staudt--Clausen, the extra Bernoulli denominator in
  `t/(e^t-1)` divides `prod_(p<=M+1)p` after the factorial denominator is
  included;
* the explicit radial recursion has denominators of logarithmic size
  `O(M)`;
* a convolution of two length-`M` coefficient vectors adds their heights
  plus `O(log(M+1))`.

Consequently every multiplication by, or explicit inversion of, one unit
in (3.1) costs

\[
 O(M\log(M+2))=O(s^2\log(s+2))                   \tag{3.2}
\]

in logarithmic height.

## 4. Only linearly many cap steps occur

The honest cap ranges from its starting value to `D=2s+1`.  Every use of
the split row raises the activation by exactly two and raises the cap by
one.  Therefore a correction path contains at most

\[
 D+1=O(s)                                          \tag{4.1}
\]

unit operations.

Branching between the `R` and `H` Koszul generators creates at most
exponentially many formal paths in `s`, but summing them costs only `O(s)`
in logarithmic height.  Combining (3.2) and (4.1) gives

\[
 O(s)\,O(s^2\log(s+2))=O(s^3\log(s+2)).           \tag{4.2}
\]

## 5. The terminal right inverse does not add a stage factor

It is essential not to apply a separate inverse at each of the

\[
 G=\frac{s(s+1)-q(q-1)}2=O(s^2)                   \tag{5.1}
\]

Ferrers stages.  Note 1273 constructs one sparse rational-sector right
inverse on the **entire** obstruction board, with arbitrary prescribed
zeros on all earlier blocks.

In a low sector its matrix is unit triangular with binomial entries, so its
inverse is integral.  In a high sector, extend the prescribed sparse row
values by zero to all rows `2,...,4s+1` and apply the inverse of the complete
active chart.  Note 1273 identifies that chart as unimodular, so this inverse
is integral as well; no product of unrelated sector denominators occurs.
The crude entry/cofactor estimate gives

\[
 O(s^2\log(s+2))                                   \tag{5.2}
\]

height.  This is below (4.2).

After the terminal value is chosen once, the reverse activation order
preserves all earlier-block zeros.  Hence neither `G` nor the full board
size multiplies (4.2).  This proves (1.1).

## 6. Position relative to the Philippon wall

For defect dimension `k=1`, suppose the eventual global Padé generator has
degree

\[
 \delta_s=O(s).                                    \tag{6.1}
\]

Then the local lift contribution to Philippon's cost is at most

\[
 \delta_s h(\Theta)=O(s^4\log(s+2)).               \tag{6.2}
\]

The stable endpoint Smith/Ferrers order is

\[
 F_s=\frac{s(s+1)(3s^2+8s+7)}3=s^4+O(s^3).        \tag{6.3}
\]

Thus the corrected lift loses no **polynomial exponent** at the critical
dimension-one wall.  To finish, however, the analytic value must convert
the order (6.3) into a smallness exponent of size
`(constant) s^4 log s`, and its leading constant must strictly exceed the
height constant in (6.2) together with all other degree/content costs.

Neither the logarithmic conversion nor the strict constant inequality is
proved by RGL.

## 7. Remaining arithmetic statement

The local part of `PRIMITIVE-RGL-LIFT` can now be sharpened to:

> construct the global rational Padé generators with degree `O(s)` without
> increasing the local height bound (1.1), and prove that their simultaneous
> smallness has a strict `s^4 log s` surplus over the complete Philippon
> ledger.

The danger is therefore no longer uncontrolled exponential growth of the
correction algorithm.  It is the genuinely critical leading constant at
the dimension-one Philippon wall.
