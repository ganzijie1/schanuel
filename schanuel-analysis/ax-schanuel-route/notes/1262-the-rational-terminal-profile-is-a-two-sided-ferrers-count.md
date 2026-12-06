# The rational terminal profile is a two-sided Ferrers count

The `v=0` half of Note 1261 follows directly from the two-sided rational
Ferrers theorem of Note 1210.  No new determinant is required.

## 1. Slope sectors

Put `D=2s+1` and, as in Note 1210, clear the common rational denominator:

\[
 F_{a,r}(z)=z^{a+r}(2+z)^r(1+z)^{D-a}.              \tag{1}
\]

The active rational chart consists of

\[
 F_{a,0},\quad2\le a\le D,
\]

and the arm pairs

\[
 F_{D-r,r},\quad F_{D-r-1,r},qquad1\le r\le s.    \tag{2}
\]

For the terminal minor one may omit the deepest pair `r=s`; the remaining
`4s-2` types still give every pivot in (6).  This is the subset identified
with the unpunctured order-`s-1` chart in Note 1263.

Fix the slope `alpha=d-Q` and put

\[
                         A=\alpha+B-1.              \tag{3}
\]

The two terminal fibres `Q=B-2,B-1` become the consecutive coefficient
rows

\[
                         d=A-1,A.                   \tag{4}
\]

Restricting sources to the last `w` positions is exactly the two-sided
column cut

\[
                         A-w+1\le a\le A.           \tag{5}
\]

Multiplication by the common denominator is lower unitriangular in
coefficient degree.  Therefore it preserves the rank gained by adjoining
the final rows (4) after all lower rows have been killed.

## 2. Use of the two-sided theorem

Note 1210 proves that every coefficient block (1) on an interval (5) and
its corresponding consecutive row interval has full possible rank.  Its
explicit witnesses are:

* the unit spine triangle below degree `D`;
* the transformed arm pair `(L_r-U_r,U_r)` above `D`;
* determinant `(-1)^k` on an even arm prefix;
* determinant `(-1)^k 3(k+1)` on an odd arm prefix.

Thus the terminal rank increment is obtained only by counting which of
these pivots enters when `w` increases.  The result is

\[
 \Delta_w=
 \begin{cases}
 2s,&w=1,2,\\
 2,&w\equiv0\pmod3,\ 6\le w\le3s-3,\\
 1,&3\le w\le3s\text{ otherwise}.
 \end{cases}                                        \tag{6}
\]

Equivalently,

\[
 (\Delta_1,\ldots,\Delta_{3s})
 =(2s,2s,1,1,(1,2,1)^{s-2},1,1).                  \tag{7}
\]

The first two terms are the two terminal spine fibres.  Each completed
interior arm flag contributes `(1,2,1)`, and the four unmatched boundary
flags contribute the four displayed units.

Summing (7) gives

\[
                         8s-4=\dim\mathcal E_s.      \tag{8}
\]

Therefore

\[
                         T_0(3s)=\mathcal E_s.       \tag{9}
\]

This proves the rational single-level terminal surjectivity required in
Note 1261, assuming only the already proved two-sided Ferrers theorem.

## 3. Audit

`tools/check-v0-terminal-ferrers-profile.py` constructs only the small
sector polynomials (1), computes the rank gained by (4), and checks (6).
It is independent of the full Toeplitz/common-image matrix.

```text
python tools/check-v0-terminal-ferrers-profile.py 2 3 4 5 6 7 8 9 10
```
