# The odd-order missing prefix has an explicit all-order matching

For every odd order `s`, the terminal formulas of Note 1245 and a descending
top-row assignment give an all-order matching for every normalized missing
column.  The remaining Hall calculation is therefore closed in odd order.

## 1. Slice coordinates

Write

\[
 s=2a+1,
 \qquad B=s^2+3s+1,
 \qquad M=2s(s+2)+1,
 \qquad H_*=2L-2s-2.
\]

A normalized column in the slice `lambda` has a unique least polynomial
degree `mu`, and its bottom label is

\[
                         H=2\lambda-2+\mu.           \tag{1}
\]

The slice flag of Note 1239 gives

\[
                         0\leq\mu\leq2s-1.           \tag{2}
\]

At fixed `H`, distinct columns have distinct integer values of `lambda`.
Since increasing `lambda` by one decreases `mu` by two in (1), there are at
most `s` columns at any fixed bottom label.

Near the right boundary put `x=(L-s)-lambda`.  For `0<=x<=s-1`, the slice
has exactly

\[
                              2x+1                  \tag{3}

\]

columns, with `mu=0,...,2x`.  Hence, if `h=H_*-H<2a`, deleting the terminal
face of Note 1245 leaves at most `a` columns at label `H`.  If `h>=2a`, the
general bound `s=2a+1` suffices.

## 2. The terminal rows visible below the top label

Inspecting (2)--(3) of Note 1245, the only displaced terminal rows whose
target label is at most `H_*` come from the first upper arm.  There is one at

\[
                    H=H_*,H_*-2,\ldots,H_*-2(a-1),  \tag{4}

\]

and none at the other labels below `H_*`.  All remaining terminal rows land
strictly above `H_*`, where there are no bottom-label columns.

## 3. Descending top-row assignment

Fix `H` and order its nonterminal columns by increasing `lambda`.  Set

\[
 U(H)=\min\left(B-1,
        \left\lfloor{M+2s+H\over2}\right\rfloor\right).              \tag{5}

\]

Starting from `U(H)`, assign decreasing `q` values, skipping the row in (4)
when it occurs.  Let `r` be the total number of downward steps, including a
skipped terminal row.  The counts above give

\[
                         H+2r\leq H_*+2a.             \tag{6}

\]

Indeed, for `h<2a` there are at most `a` remaining columns and at most one
skip; for `h>=2a` there are at most `2a+1` columns and no skip.  These are
exactly the two inequalities in (6).

The assigned high-tail row is

\[
                         q=U(H)-r,
 \qquad                  d=2q-2s-H.                  \tag{7}

\]

Rows belonging to different `H` are distinct.  At fixed `H`, they are
distinct by construction.

## 4. Row admissibility

There are two cases in (5).

If `U(H)=B-1`, substitution of the odd-order formulas into (6) gives

\[
 d=2(B-1-r)-2s-H\geq6s.                              \tag{8}

\]

If the second term in (5) is active, then `r<=2a=s-1` and

\[
 2U(H)\geq M+2s+H-1
\]

give

\[
 d\geq M-1-2(s-1)\geq6s.                            \tag{9}

\]

Thus every selected row lies above the reserved interior degree interval
`[4s+2,6s)`.  It also satisfies `d<=M` by (5).  Finally, writing the
factorial threshold as

\[
 q_{\min}=2s+H-\lambda+1,
\]

equations (1), (2), (8), and (9) imply `q>=q_min`.  Hence the required
reciprocal-factorial entry exists and the row lies in the column's label
interval.  This proves that (7) is an admissible injective matching.

## 5. Odd-order nonvanishing theorem

Combine:

1. the explicit displaced terminal matching of Note 1245;
2. the nonterminal matching (5)--(7);
3. the composed Pascal-network lemma of Note 1243; and
4. the Schur determinant identity of Note 1242.

Then, for every odd `s>=3`, the first `L` missing packets are independent
after the interior pivot family is removed.  Equivalently, the corresponding
combined interior--missing Schur minor is nonzero over the rationals.

The integer construction is independently audited through `s=51` by

```text
python tools/analyze-odd-bottom-hall.py 3 5 7 9 11 21 51
```

which reports `top_skip_terminal_matching: True` and boundary margin zero in
the sharp cases.  The audit checks the formulas; the proof is the slice count
(3) and inequalities (6)--(9).

As an independent matrix-level check, the exact rows (2)--(7), rather than
the earlier RREF or earliest-deadline rows, were substituted into the actual
Schur complement.  Their determinants are nonzero modulo `1009` for
`s=3,5,7`; the checker reports `odd_closed_determinant_nonzero: True`.

Even order is not included: its terminal target rows interlace with the
right-suffix columns differently, so its analogue of (4) requires a separate
count.
