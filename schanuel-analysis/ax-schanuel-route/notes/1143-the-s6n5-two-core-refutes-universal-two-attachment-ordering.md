# The `(s,n)=(6,5)` two-core refutes a universal two-attachment ordering

The parametric entry lemma (Note 1142) controls any branch whose rows are a
consecutive diagonal packet and whose source exponents satisfy `max A<=m`.
It does not, by itself, provide the combinatorial bordered ordering needed to
apply that lemma.  The first new page gives a sharp obstruction.

## The central packet

The corrected-WI audit at `(s,n)=(6,5)` has one central DM packet of size
`5`, with rows

\[
 (57,2),\ (59,4),\ (60,6),\ (61,6),\ (62,7)
\]

and columns

\[
 (1,2,0,0),\ (1,1,0,0),\ (1,1,0,1),
 (1,0,0,1),\ (1,0,0,2).
\]

In this packet order its zero graph is

\[
\begin{array}{c|c}
 r_0&\{c_1,c_3\}\\
 r_1&\{c_0,c_1,c_2,c_3,c_4\}\\
 r_2&\{c_3,c_4\}\\
 r_3&\{c_0,c_1,c_2\}\\
 r_4&\{c_0,c_1,c_2\}.
\end{array}
\]

The corresponding coefficient matrix modulo `1000003` is

\[
\begin{pmatrix}
0&276603&0&723400&0\\
170194&711413&276603&361700&723400\\
0&0&0&453901&723400\\
616991&711413&276603&0&0\\
659615&288590&723400&0&0
\end{pmatrix},
\]

whose determinant is `111075` modulo the audit prime.  The packet is therefore
genuinely coupled, not an artifact of zero entries.

## 2-core calculation

A recursive “two-attachment bordered ordering” would require the bipartite
support graph to be 2-degenerate: at every stage one removes a row or column
of degree at most two, records its at-most-two attachments, and continues.
The support graph above peels only as follows:

\[
 r_0,\quad r_2,\quad c_3,\quad c_4.
\]

The remaining 2-core has rows

\[
 \{r_1,r_3,r_4\}
\]

and columns

\[
 \{c_0,c_1,c_2\},
\]

with every remaining row of degree three and every remaining column of degree
three.  Hence no recursive ordering with at most two attachments exists.

The exact support certificate is in
`tools/check-central-two-attachment-obstruction.py`.

## Consequence for the recurrence proposal

The universal statement

> every corrected-WI central DM packet admits a two-attachment bordered
> ordering

is false, with minimal currently observed counterexample `(s,n)=(6,5)`.
Consequently the recurrence

\[
D=\lambda H+\mu\nu H'
\]

cannot be the all-page primitive.  The correct replacement must permit a
nontrivial 3-by-3 core (or, equivalently, a higher-order continuant) after the
outer degree-two vertices are peeled.  The parametric entry lemma still
applies to any consecutive-diagonal subbranch inside that core, but it cannot
force the entire 5-by-5 determinant to split into two terms.

## What survives

The source exponents in this packet are

\[
 A=2,1,1,0,0.
\]

The low-`A` columns can still generate exact first- or second-difference
relations when a suitable consecutive row packet is isolated.  However, the
3-core mixes them with the two `A=0` border columns, and the rows are not a
single consecutive diagonal sequence.  Thus the condition `max A<=m` is not
available for the full packet.  This is precisely why the finite-difference
entry lemma and the bordered recurrence must now be combined with a separate
core analysis.

## Reproduction

```text
python tools/check-central-two-attachment-obstruction.py
```

The support certificate is exact; the displayed determinant is an independent
finite-field check that the surviving core is not rank-degenerate.
