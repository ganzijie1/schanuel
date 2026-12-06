# The terminal defect has an explicit bottom-label matching

The two terminal Ferrers faces isolated in Notes 1238 and 1240 can be
removed by a uniform row assignment before the remaining interval matching
is performed.  This gives a substantially more rigid candidate minor than
an arbitrary RREF row set.

## 1. The terminal cells

Put

\[
 a=\left\lfloor {s-1\over2}\right\rfloor,
 \qquad
 L=\left\lfloor {2s^2-s+3\over2}\right\rfloor,
 \qquad
 \Lambda=L-s-a,
 \qquad
 H_*=2L-2s-2.
\]

The terminal columns are indexed by the following bottom-label cells:

\[
 (j,t),\qquad 0\leq j\leq a,
\]

where

\[
 0\leq t\leq2a-1\quad(j=0),
 \qquad
 0\leq t\leq2(a-j)\quad(1\leq j\leq a).
\]

The corresponding column has

\[
                 \lambda=\Lambda+j,
 \qquad          H_{\rm low}=H_*-t.                 \tag{1}
\]

There are exactly

\[
             2a+\sum_{j=1}^a(2a-2j+1)=a(a+2)       \tag{2}
\]

such cells, agreeing with the observed terminal defect.

## 2. Explicit rows

Let

\[
 B=s^2+3s+1,
 \qquad L_0=2s,
\]

and assign the cell `(j,t)` to

\[
 q=B-1-j,
 \qquad H=H_*-t,
 \qquad d=2q-L_0-H.                                 \tag{3}
\]

Thus every terminal column is used at its bottom label.  The pairs `(H,q)`
are distinct.  Direct substitution gives all required inequalities:

1. `4s+2 <= d <= 2s(s+2)+1`, so (3) is a high-tail row;
2. it is outside the rectangular interior pivot family;
3. `q-L_0-H+lambda >= 1`, so the reciprocal-factorial level exists;
4. (1) puts the row inside the polynomial support interval.

After cancelling common terms, the only nontrivial endpoint inequality is

\[
                         -t\leq s-\epsilon-2j,       \tag{4}
\]

where `epsilon=0` for even `s` and `epsilon=1` for odd `s`.  It follows
immediately from `j<=a` and `t>=0`.  Hence (3) is an all-order admissible
matching of the entire terminal face.

## 3. What happens after reserving these rows

Remove the terminal columns and the rows (3).  On the residual interval
system, scan columns by increasing right endpoint and take the first
available admissible row.  The pure integer checker finds a perfect matching
for every tested order through `s=100` (1,990,200 missing columns at `s=100`):

```text
python tools/check-missing-interval-greedy-fast.py 20 50 100
```

The tempting stronger assertion that every residual column stays at its
bottom label is false.  For example, at `s=3` two residual columns move by
two labels.  Thus the remaining proof must retain the interval Hall
inequalities; the terminal reservation does not eliminate them completely.

## 4. Test against the actual Schur complement

The construction was also applied to the genuine Schur matrix, rather than
only to its zero pattern.  The terminal rows (3) were fixed first, the
residual earliest-deadline rows were then selected, and the resulting square
Schur minor was evaluated.

It is nonzero modulo `1009` for every `2<=s<=8`; its largest tested combined
minor has size `1984` at `s=8`.  It is independently nonzero modulo `1000003`
for every `2<=s<=6`.  Therefore these finite cases are genuine rational
nonvanishing results, not matching-only evidence.

The checker is:

```text
python tools/check-missing-combined-explicit-minor.py 2 3 4 5 6 7 8 --prime 1009
```

and reports `terminal_first_determinant_nonzero: True`.

## 5. Remaining theorem

The terminal defect is now handled by a closed formula.  The unresolved
all-order statement is narrower:

> after deleting (1) and reserving (3), the residual interval system obeys
> the prefix and suffix Hall inequalities.

Together with the composed Pascal-network lemma of Note 1243, that integer
statement would prove nonvanishing of the missing-prefix Schur minor for
every `s`.  The computations above are evidence for that floor-function
lemma, not a substitute for its proof.
