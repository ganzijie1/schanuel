# Note 1931. Two reverse-particle eliminations hold at every scale

## 1. Quantitative form of the positive ensemble

Write the amplitude of Note 1929 as

\[
 \mathcal A(R)=\prod_i w(r_i)\,\Delta(R)^2S(R),
 \qquad
 w(r)={(r+7N)!\over r+59N}.                         \tag{1.1}
\]

Here \(S\) is a positive sum of factorial-Schur/LGV path polynomials.
It is positive and coordinatewise nondecreasing on positive ordered nodes.
The scalar adjacent ratio is

\[
 W(r)={w(r+1)\over w(r)}
 =(r+7N+1){r+59N\over r+59N+1}>r+7N,               \tag{1.2}
\]

because \(59N>7N\).

## 2. First elimination with a geometric margin

Fix \(R'=(r_1,\ldots,r_{g-1})\), put
\(f(t)=\mathcal A(R',t)\), and recall \(g=4N\).  Since \(t\ge g\),

\[
 {f(t+1)\over f(t)}
 =W(t)\prod_{i<g}\left({t+1-r_i\over t-r_i}\right)^2
 {S(R',t+1)\over S(R',t)}
 >W(g)>g+7N=11N.                                   \tag{2.1}
\]

Let

\[
 H(R')=\sum_{t=r_{g-1}+1}^{L}(-1)^{L-t}\mathcal A(R',t),
 \qquad L=59N.
\]

Reverse pairing proves \(H>0\).  With \(R_0=W(g)>11\), geometric
comparison also gives

\[
 f(L)(1-R_0^{-1})<H(R')
 <f(L){R_0\over R_0-1}.                             \tag{2.2}
\]

## 3. The transformed fiber is still increasing

Fix \(R''=(r_1,\ldots,r_{g-2})\) and write \(b=r_{g-1}\le L-1\).
For \(b\le L-2\), set \(y=L-b\ge2\).  At the top endpoint,

\[
\begin{aligned}
 {\mathcal A(R'',b+1,L)\over\mathcal A(R'',b,L)}
 &>W(b)\left({L-b-1\over L-b}\right)^2\\
 &>(b+7N){(y-1)^2\over y^2}
 \ge {11N-1\over4}\ge{5\over2}.                   \tag{3.1}
\end{aligned}
\]

Combining (2.2) for \(b\) and \(b+1\) yields

\[
 {H(R'',b+1)\over H(R'',b)}
 >{5\over2}\left({R_0-1\over R_0}\right)^2
 >{5\over2}\left({10\over11}\right)^2>1.          \tag{3.2}
\]

Thus the first eliminated amplitude remains strictly increasing in its
new final node, including the final one-term fiber at \(b=L-1\).
Reverse pairing can therefore be applied a second time.  The last two
node sums have fixed signs \((-1)^L\) and \((-1)^{L-1}\), respectively,
and the original \(4N\)-particle cancellation is rigorously reduced to a
positive-amplitude alternating ensemble on \(4N-2\) nodes.

## 4. What is still missing

The same two-sided-tail argument does not automatically iterate \(4N\)
times: after the second transform one needs a new lower bound for the
top-endpoint ratio, or a theorem that the signed tail operator preserves
the relevant MTP2/Neville cone.  Ordinary total positivity alone does not
handle the moving lower boundary.

The exact next lemma is therefore:

> The reverse alternating tail transform preserves an adequate
> factorial-Schur top-ratio bound under every successive elimination.

Run

    python tools/check-note1931-two-reverse-eliminations.py

