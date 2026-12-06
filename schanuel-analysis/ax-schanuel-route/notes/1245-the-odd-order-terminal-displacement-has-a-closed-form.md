# The odd-order terminal displacement has a closed form

For odd `s`, the original earliest-deadline matching is simpler than the
terminal-first construction of Note 1244: every nonterminal column remains
at its bottom label, and the complete displacement of the terminal face has
the following closed form.

## 1. Coordinates

Let

\[
 s=2a+1,
 \quad L={2s^2-s+3\over2},
 \quad \Lambda=L-s-a,
 \quad H_*=2L-2s-2,
 \quad B=s^2+3s+1.
\]

As in Note 1244, terminal cells are `(j,t)`, with column data

\[
 \lambda=\Lambda+j,
 \qquad H_{\rm low}=H_*-t.                           \tag{1}
\]

For `j=0`, the range is `0<=t<=2a-1`.  For `1<=j<=a`, put
`m=a-j`; then `0<=t<=2m`.

## 2. Closed displacement formula

For the first terminal slice `j=0`, assign

\[
 (H,q)=
 \begin{cases}
 (H_*-2(t-a),\ B-1),&a\leq t\leq2a-1,\\
 (H_*+1,\ B-1-t),&0\leq t<a.
 \end{cases}                                        \tag{2}
\]

For `1<=j<=a`, assign

\[
 (H,q)=
 \begin{cases}
 (H_*+2j,\ B-1-(t-m)),&m\leq t\leq2m,\\
 (H_*+2j+1,\ B-1-t),&0\leq t<m.
 \end{cases}                                        \tag{3}
\]

In both cases the actual high-tail row is

\[
                         d=2q-2s-H.                  \tag{4}
\]

Equations (2)--(3) reproduce the two triangular arms: one half runs along a
fixed top row and the other turns along a fixed label row.  Their boundary
values agree without duplicating a cell.

## 3. Exact computational identity

The fast checker now constructs (2)--(4) independently and asserts equality
with every displaced tuple `(H_low,H,q,d)` produced by the greedy matcher.
The equality holds for every tested odd order through `s=51`:

```text
python tools/check-missing-interval-greedy-fast.py 3 5 7 9 11 13 15 17 19 21 51
```

It reports `odd_terminal_displacement_formula_verified: True`.  This is an
exact integer comparison; no modular matrix calculation enters it.

For the same runs, the displaced set contains exactly the `a(a+2)` terminal
cells (1).  Consequently every nonterminal column is matched at its bottom
label.

## 4. Proof still required

The formulas reduce the odd-order Hall problem to two elementary tasks:

1. verify from (1)--(4) that all terminal rows are distinct, admissible, and
   lie in their column intervals;
2. count the bottom-label rows left after (2)--(3) and show that the
   earliest-deadline scan assigns them to all nonterminal columns.

The first task is a finite collection of linear inequalities in `a,j,t`.
The second is the remaining floor-count identity.  Thus (2)--(3) are an
all-order candidate construction supported by exact tests, but the note does
not yet promote the odd-order missing-prefix theorem to a proof.

Even `s` has an additional interlacing at the turn between the two arms and
is deliberately not covered by (2)--(3).

The two tasks listed above are completed in Note 1246 by the descending
top-row assignment and the sharp effective-rank inequality.
