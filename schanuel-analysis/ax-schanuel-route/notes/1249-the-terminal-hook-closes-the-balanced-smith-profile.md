# The terminal hook closes the balanced Smith profile

The missing-prefix theorem and one explicit even-order boundary hook now
determine the complete attachment quotient and its Smith lengths.

## 1. Independent ambient dimension

The `v=0` block has `4sB` columns.  The rational Padé--Popov theorem of
Note 1137 gives total kernel dimension `3s(s+1)`.  Hence

\[
 \operatorname{rank}V_0
 =4s(s^2+3s+1)-3s(s+1)
 =s(4s^2+9s+1).                                     \tag{1}
\]

The all-order interior theorem of Notes 1232--1236 gives the independent
increment

\[
                         2s(s^2-1).                  \tag{2}
\]

Therefore the Padé--interior base has rank

\[
                         s(6s^2+9s-1).               \tag{3}
\]

The finite target has dimension `2s(2s+1)^2`.  Consequently its quotient by
the base has the exact dimension

\[
 2s(2s+1)^2-s(6s^2+9s-1)
 =\boxed{s(2s^2-s+3)}=:Q_s.                          \tag{4}
\]

This is the total-length upper bound required in Note 1248; it is
independent of the missing-prefix calculation.

## 2. The even terminal hook

Let `s=2r` and

\[
 L=4r^2-r+1,
 \qquad \lambda_0=L-2s+1,
 \qquad H_*=2L-2s-2.                                \tag{5}
\]

Extend the normalized missing window from `U=L-1` to `U=L`.  In the
consecutive low-degree slice bases of Note 1239 choose the following `s`
columns:

\[
 \begin{aligned}
 &(\lambda_0+j,\mu=2s-2),&&0\leq j\leq r,\\
 &(\lambda_0+j,\mu=2s-1),&&1\leq j<r.
 \end{aligned}                                      \tag{6}
\]

Their number is `(r+1)+(r-1)=2r=s`.  Their bottom labels are

\[
                         H_*+\{0,2,3,\ldots,s\}.      \tag{7}
\]

Choose the `s` rows

\[
                         q=B-1,
 \qquad                  d=6s+i,\qquad0\leq i<s.   \tag{8}
\]

Their labels are

\[
                         H_*+s-i,\qquad0\leq i<s,  \tag{9}
\]

namely `H_*+{1,2,...,s}`.

Match the column born at `H_*` to the row `H_*+1`; match every other
column in (7) to the row with the same label.  The first column has label
width two, so this is admissible.  All other matches occur at the bottom
label.

This is an ordered boundary path family in the composed Pascal network of
Note 1243.  It lies outside the already contracted prefix family:

* the unlifted prefix rows have label at most `H_*`;
* the multilevel lifted rows of Note 1247 have `q<=B-2`;
* every row (8) has `q=B-1` and label strictly above `H_*`.

Lindström--Gessel--Viennot therefore gives a nonzero augmented minor of
size `2sL+s=Q_s`.  Thus the packet at source degree `L` contributes at
least `s` new directions.  The ambient quotient bound (4) shows that it
contributes exactly `s` and that all later packets are dependent.

## 3. Odd order

For odd `s`, `Q_s=2sL`.  Notes 1246--1247 already provide `2sL`
independent prefix columns.  Hence the prefix itself fills the entire
ambient quotient; there is no terminal increment.

## 4. Balanced Smith theorem

The attachment quotient has `2s` controllability lengths.  Prefix
independence gives `nu_i>=L` for every `i`.

For odd `s`, their sum is `Q_s=2sL`, so all lengths equal `L`.

For even `s`, their sum is `Q_s=2sL+s`, while the terminal packet has rank
`s`.  Therefore exactly `s` lengths equal `L+1` and exactly `s` equal `L`:

\[
 \boxed{
 \begin{array}{ll}
 s\text{ odd}:&\nu_1=\cdots=\nu_{2s}=L,\\[1mm]
 s\text{ even}:&
 \nu_1=\cdots=\nu_s=L+1,
 \quad\nu_{s+1}=\cdots=\nu_{2s}=L.
 \end{array}}                                       \tag{10}
\]

This proves the balanced Smith profile proposed in Note 1201.

## 5. Matrix-level checks

The high-tail Schur checker independently finds terminal increments

\[
                         2,0,4,0,6
\]

for `s=2,3,4,5,6`.  In even order it identifies exactly the hook (6) and
the rows (8).  After recomputing the Schur quotient in the closed prefix row
basis, the full augmented determinant is nonzero modulo `1009` for
`s=2,4,6`.

Run

```text
python tools/check-missing-combined-explicit-minor.py 2 3 4 5 6 \
  --prime 1009 --terminal-packet
```

The structural proof is the ordered boundary path family above; the modular
checks verify that the stated rows and columns are the actual finite Schur
minor, not only an associated-graded model.
