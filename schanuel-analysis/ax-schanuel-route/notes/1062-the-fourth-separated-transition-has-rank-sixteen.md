# The fourth separated transition has rank sixteen

This note closes the five pre-stable but support-separated cases on the
fourth clean endpoint page.  Together with Note 1060 and the stable boundary
calculation, it removes every fixed-`L` gap at `s=4`.  It does not assert an
all-page theorem or Schanuel's conjecture.

Put

\[
 s=4,\qquad B=2L+1,\qquad q=B+4.
\]

The transition in question is

\[
 9\le L\le13,\qquad 19\le B\le27.
\]

At these values Note 1054 applies twice: all 70 positive fan types and their
honest shifts `1,T,...,T^(B-1)` are actual staircase columns, and the positive
and negative endpoint fans have disjoint column support.  It is therefore
enough to prove that the eight positive current rows, of deficits
`d=2,...,9`, gain rank eight.  Reflection then gives an independent gain of
eight on the negative support.

## The complete finite interface

Use the exact positive endpoint generators

\[
 g_{a,r,v}=t^r w^{a+r}(2+tw)^r(1+tw)^{-a}
             (\exp(tw^2)-1)^v,
 \qquad 0\le r\le a,\quad a+r+2v\le9.
\]

Note 1059 proves in characteristic zero that their saturated rank-50 chart
has maximum Smith exponent 29.  Applying the finite-interface theorem of
Note 1061 with `s=4`, `M=29` gives the rigorous cutoff

\[
 d_0=9+2(29+4)-1=74.
\]

Consequently every old positive constraint is represented by the finite
row set

\[
 \begin{array}{ll}
 0\le q<B:      &0\le d\le73,\\
 B\le q<B+4:    &2\le d\le73.
 \end{array}                                      \tag{1}
\]

Rows with `d>=74` recur with coefficients divisible by `t^4` and hence land
in `q<B`; the omitted boundary rows `d=0,1` vanish in the normalized model
and introduce no row after restoring the exact unit gauge.  Thus (1) is the
complete old interface, not a heuristic truncation.  Its row count is
`74B+4*72`, while the source has `70B` columns.

## Modular maximal-minor certificates

The checker forms (1) over `Q`, reduces it modulo

\[
 p=1000003,
\]

and deterministically extracts independent old rows.  It appends all eight
current rows, performs deterministic column pivoting, and takes the square
minor on those rows and columns.  Every denominator in the coefficient
formula is nonzero modulo `p`.  Therefore a nonzero displayed determinant
modulo `p` is the reduction of a nonzero cleared integer minor and proves the
same rank statement over `Q`.

The certificates are:

| `L` | `B` | source columns | old interface rows | old rank | new rank | square-minor order | determinant mod `p` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 9  | 19 | 1330 | 1694 | 581 | 589 | 589 | 527224 |
| 10 | 21 | 1470 | 1842 | 670 | 678 | 678 | 690656 |
| 11 | 23 | 1610 | 1990 | 764 | 772 | 772 | 531103 |
| 12 | 25 | 1750 | 2138 | 862 | 870 | 870 | 753935 |
| 13 | 27 | 1890 | 2286 | 962 | 970 | 970 | 953286 |

Thus the positive rank jump is eight in every separated transition case.
The reflected negative support gives another eight, so the complete fourth
page jump is sixteen for `L=9,...,13`.

For `L=9,10` there is also an independent full global reflection-block
cross-check: its parity ranks are respectively

\[
 (475\to483,\ 452\to460),\qquad
 (567\to575,\ 542\to550).
\]

These checks use the complete staircase rather than the local interface and
agree with the rank-sixteen conclusion.

## Consequence and exact scope

Note 1060 covers the coupled range `L=3,...,8`; this note covers the
separated transition `L=9,...,13`; the stable boundary calculation starts at
`L=14`.  Hence the fourth clean endpoint page contributes its expected
sixteen endpoint directions for every legal `L>=3`.

This closes one fixed page only.  The remaining global obstruction is the
uniform arbitrary-`s` clean-page and terminal-page argument, followed by the
central minor and arithmetic bridge.

Run the transition certificates with:

```text
python tools/check-fourth-endpoint-stable-boundary.py --transition
```

The stable `B=29` audit remains the default invocation of the same checker.
