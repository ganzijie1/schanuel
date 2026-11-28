# T2 even fixed charts: all-j bordered-minor theorem

Date: 2026-11-26

## 1. Theorem

Put `B=2j`, `j>=3`.  For the recovered even central interface, the charts

```text
[K;A]   : (0,1,2,6),
[K;C]   : (0,1,2,8),
[K;A;C] : (0,1,2,6,7,8)
```

are nonzero for every admissible integer `j`, with signs `(-,+,+)`.
Therefore the stack ranks are `(4,4,6)` and the recovered even terminal map
has rank four for every even `B>=6`.  This is a characteristic-zero symbolic
theorem; it uses no interpolation and forms no symbolic local inverse.

## 2. Bordered determinant

Let `L1` be the first `20x20` selected relation, `R1` its right block, `L2`
the recovery relation and `R2` its eight-column right block.  Let `E8,E10`
select the first eight and ten solved coordinates.  For chart block `G`, set

```text
Ablk=[L1       0 ],       Bblk=[R1 G].
     [R2 E8   L2]             [  0  ]
```

The output block `O` places the two defect selectors on the first 20
coordinates and the required constant terminal inverse-frame rows on the
second 20 coordinates.  The moving frame has determinant four and its four
terminal inverse rows are constant.  Schur complementation gives

```text
det[Ablk Bblk;O 0]
 =det(L1)det(L2) det(-O Ablk^(-1) Bblk).             (2.1)
```

The last determinant is the selected stack minor.  The checker computes the
sparse `44x44`, `44x44`, and `46x46` bordered determinants fraction-free over
`Q(j)` and divides by the two known local determinant factorizations.

## 3. Exact factors

Define

```text
P=1728j^6+4968j^5+5616j^4+2880j^3+504j^2-72j-25,
Q=18j^4+36j^3+18j^2-1.
```

The `[K;A]` minor is

```text
-4(j+1)^5(2j+1)^3(8j^2-1)(8j^2-4j+1)P
--------------------------------------------------------------- .
3j^9(j-1)^2(8j^2-12j+5)(8j^2+4j+1)(24j^2+12j+1)Q
```

The `[K;C]` minor is

```text
4(j+1)^3(2j+1)^3(4j-1)(6j^2-3j+1)(24j^2+30j+7)P
------------------------------------------------------------------- .
3j^7(j-1)(4j-3)(4j+1)(6j^2-9j+4)(6j^2+3j+1)(24j^2+12j+1)Q
```

The six-row minor is

```text
4(j+1)^10(2j+1)^3(4j-1)(6j^2-3j+1)(8j^2-4j+1)
 (8j^2+12j+5)(24j^2+30j+7)P
------------------------------------------------------------------- .
3j^12(j-1)^3(4j-3)(4j+1)(6j^2-9j+4)(6j^2+3j+1)
 (8j^2-12j+5)(8j^2+4j+1)(24j^2+12j+1)Q
```

Their numerator/denominator degrees are `(18,21)`, `(17,20)`, and `(28,31)`.
Thus every minor has asymptotic degree difference `-3`.
After `j=t+3`, every numerator and denominator factor has positive
coefficients.  This proves the stated signs and strict nonvanishing for all
real `j>=3`.

## 4. Boundary and checker

Together with `T2-DEFECT-ODD-ORE-THEOREM.md`, this closes the terminal-minor
rank problem in both parities: every central terminal projection has rank
four for every `B>=5`.  Full defect-image matching, seven-layer transfer and
the weighted endpoint metric remain open.

Run `python computations/t2_defect_even_constant_frame.py`.  It reports
`all_three_even_charts_nonzero_for_every_j_ge_3=True`.
