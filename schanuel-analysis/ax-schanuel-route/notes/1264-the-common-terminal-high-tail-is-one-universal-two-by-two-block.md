# The common terminal high tail is one universal two-by-two block

The support correction to Note 1261 is rank two and has a closed matrix.
It is concentrated at the very top of the final radial fibre.

## 1. Rows and sources

Put

\[
                         B=s^2+3s+1.
\]

In the normalized terminal common-image basis of Note 1256, the high-tail
map has rank two.  Its pivot sources are precisely the first two deepest
lower-arm sources

\[
 (s^2-1,s,s,0),\qquad(s^2,s,s,0),                  \tag{1}
\]

and its pivot rows are

\[
                         (B-1,4s),\qquad(B-1,4s+1). \tag{2}
\]

It vanishes on every high row of fibre `Q=B-2` and on every other high row
of `Q=B-1` after the supported common directions are eliminated.

## 2. Closed boundary matrix

On (1)--(2), the exact rational matrix is

\[
 \boxed{
 H_s=
 \begin{pmatrix}
 \displaystyle {4\over3}-{2\over3s(3s-1)}
   &\displaystyle-{1\over3s-1}\\[2mm]
 \displaystyle-{1\over3s}&0
 \end{pmatrix}.}                                    \tag{3}
\]

Consequently

\[
 \boxed{\det H_s=-{1\over3s(3s-1)}\ne0.}           \tag{4}
\]

Formula (3) is verified by exact common-image elimination over `Q` for
`s=2,3,4,5`.  The respective matrices begin

\[
 \begin{pmatrix}19/15&-1/5\\-1/6&0\end{pmatrix},
 \quad
 \begin{pmatrix}47/36&-1/8\\-1/9&0\end{pmatrix},
 \quad
 \begin{pmatrix}29/22&-1/11\\-1/12&0\end{pmatrix}.
\]

## 3. All-order proof target

Only three entries need to be derived.  The lower-left and upper-right
entries are the top monic coefficients of the two consecutive translated
deepest-arm Pad\'e relations.  Their source intervals have lengths `3s`
and `3s-1`, giving

\[
                         -1/(3s),\qquad-1/(3s-1).   \tag{5}
\]

The upper-left entry is the next coefficient.  The quadratic arm symbol
`Y=(1+z)(2+z)=z^2+3z+2` of Note 1210 and the consecutive-chain
normalization give

\[
 {4\over3}-{2\over3s(3s-1)}.                       \tag{6}
\]

The lower-right entry is zero by degree: the second translated source
cannot reach deficit `4s+1` on the chosen normalized branch.

Equations (5)--(6) must still be written as a direct coefficient induction
from the rational Popov recurrence; finite exact agreement is not a proof
for all `s`.  Once this short induction is supplied, (4) proves the two
leaking boundary directions.  Together with the `8s-6` supported directions
of Note 1261, it completes the `8s-4` base terminal injection.

## 4. Verification

```text
python tools/check-terminal-high-tail-rank-two.py 2 3 4 5
```

The checker performs the full exact low-row Schur elimination, locates the
pivot rows and sources, and compares every entry with (3).
