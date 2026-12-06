# The row denominator and column divisibility hold at all orders

Two parts of the primitive normalization in Note 1218 admit elementary
all-order proofs.  Only the *exact* column content and determinant remain
conjectural.

## 1. Setup

For a nonzero canonical-wedge entry write

\[
 n=2s+2+r-j-a,
 \qquad k=a+2j-2r+t-2,
 \qquad N=2s+1-a.                                  \tag{1}
\]

Thus

\[
 1\le j\le s-2,qquad0\le k\le N.                 \tag{2}
\]

Write

\[
 t=2p+\varepsilon,qquad a=2q+\delta,qquad
 \varepsilon,\delta\in\{0,1\}.                   \tag{3}
\]

Put

\[
 A=3s-2-r+t,qquad B=2s+1+p,qquad L=\min(A,B),    \tag{4}
\]

and

\[
 c=s-j-2,qquad h=\min(q,c).                       \tag{5}
\]

## 2. The factorial level is below both row boundaries

The inequality `k>=0` says

\[
                         2r-t+2\le a+2j.           \tag{6}
\]

Using `j<=s-2`, (6) gives

\[
 n\le A.                                           \tag{7}
\]

Adding the nonnegative `a` to (6), and using
`t=2p+epsilon` with `epsilon<=1`, gives

\[
 n\le B.                                           \tag{8}
\]

Consequently

\[
                         n\le L.                   \tag{9}
\]

Every reduced denominator in the row therefore divides `n!`, hence divides
`L!`.

## 3. The column factorial divides every cleared entry

The same inequality (6) gives two stronger bounds.  First,

\[
 A-n=s-4-2r+t+j+a\ge s-j-2=c\ge h.                \tag{10}
\]

Second, substituting (3) into (6) and using the parity of `k` gives

\[
 B-n\ge q\ge h.                                    \tag{11}
\]

Hence

\[
                         n+h\le L.                 \tag{12}
\]

Now

\[
 {L!\over h!n!}={L\choose n}{(L-n)!\over h!}       \tag{13}
\]

is an integer by (12).  Since the remaining factor in the wedge entry is
the integer `binom(N,k)`, equation (13) proves

\[
 h!\mid L!M_{(r,t),(j,a)}                           \tag{14}
\]

for every entry and every order.

## 4. An explicit denominator witness in every row

It remains to show that the row least common multiple is not smaller than
`L!`.  There are two cases.

If `B<=A`, define

\[
 j_0=r-p-\varepsilon+1,qquad a_0=\varepsilon.      \tag{15}
\]

The inequality `B<=A` is exactly what is needed for
`1<=j_0<=s-2`.  Direct substitution gives

\[
 n=B=L,qquad k=0.                                  \tag{16}
\]

Thus this row contains the entry `1/L!`.

If `A<B`, define

\[
 j_0=s-2,qquad a_0=2r-t-2s+6.                     \tag{17}
\]

The strict reverse inequality, together with the canonical row boundary,
gives `0<=a_0<=2s-3`.  The only potentially excessive endpoint would be
the deleted top-even row, which is precisely absent from the canonical
minor.  Again direct substitution gives

\[
 n=A=L,qquad k=0.                                  \tag{18}
\]

Thus every row contains `1/L!`, proving

\[
 \operatorname{lcm}_{(j,a)}
 \operatorname{den}M_{(r,t),(j,a)}=L!.             \tag{19}
\]

## 5. Remaining normalization gap

Equations (14) and (19) are now all-order theorems.  What remains is:

1. prove that the gcd after (14) is **exactly** `h!`, rather than a larger
   multiple;
2. prove that the resulting integral matrix has determinant
   `(-1)^(floor((s-1)/2))`.

The Lean file `PrimitiveWedgeIndexCheck.lean` verifies the linear
inequalities and both witness substitutions used above.  It intentionally
does not claim the unproved gcd or determinant statements.
