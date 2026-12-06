# The same-grade endpoint block is negative-binomial

Status: the associated-grade old image of Note 1109 is computed directly
through `s=3`.  In every audited half degree it fills the entire same-grade
source space, including the endpoint diagonal `a+v=2b`.  Thus the half
leading symbol is eliminated rather than retained in the same-grade
quotient.  In the first nontrivial case `s=n=3,b=1`, eliminating the lower
`a+v<2` block leaves the explicit negative-binomial endpoint matrix

\[
 \begin{pmatrix}-2&1&0\\3&-1&1\\-4&1&0\end{pmatrix}
\]

of determinant `-2`.  Its all-`b` candidate has determinant `-2b` by
Lagrange inversion.  This identifies a weighted-Pascal elimination block,
but not the final reciprocal-factorial quotient: the genuine half survivor
begins in the next filtration grade after this invertible block has removed
its leading symbol.

## 1. Direct construction of the same-grade old image

Retain the filtration

\[
 \omega(q,d)=d-q+m,
 \qquad \kappa(u,a,r,v)=a+v-u                 \tag{1}
\]

from Note 1109.  Let `P` be the actual old-row matrix at level `m` and fix
the half degree

\[
 k=\omega_b=1+2b-B.                            \tag{2}
\]

Split its source columns into

\[
 C_{>k}=\{c:\kappa(c)>k\},\qquad
 C_k=\{c:\kappa(c)=k\}.                       \tag{3}
\]

Order the restricted matrix as

\[
 P_{>k,k}=P[:,C_{>k}\cup C_k]
\]

with all `C_(>k)` columns first, and compute RREF.  If

\[
 r_>=\operatorname {rank}P[:,C_{>k}],\qquad
 r_{\ge}=\operatorname {rank}P_{>k,k},
\]

then the last `r_(>=)-r_>` nonzero RREF rows, restricted to `C_k`, form a
basis of

\[
 \boxed{\operatorname {gr}_k O
 =(O\cap F_kV+F_{k-1}V)/F_{k-1}V.}             \tag{4}
\]

This computes the actual intersection before projection.  It does not
select rows by their physical labels and therefore includes the cancellation
from Note 1109, equation (15).

For a column in `C_k`, equation (2) gives

\[
 u=B-1-2b+(a+v).                               \tag{5}
\]

Since `0<=u<B`, only

\[
 0\le a+v\le2b                                \tag{6}
\]

can occur.  The endpoint group `a+v=2b` is concentrated at the last source
node `u=B-1`; lower groups occur at earlier source nodes.

## 2. Exact small-page ranks

The direct construction (4) gives:

\[
\begin{array}{c|c|c|c|c|c}
s&m&n&b&\dim C_k&\dim\operatorname {gr}_kO\\ \hline
1&0&1&0&1&1\\
2&0&2&0&1&1\\
2&1&1&0&1&1\\
3&0&3&0&1&1\\
3&0&3&1&6&6\\
3&1&2&0&1&1\\
3&2&1&0&1&1.
\end{array}                                                       \tag{7}
\]

For `s=n=3,b=1`, the six same-grade columns split as

\[
\begin{array}{c|c|c}
a+v&u&\text{chart types }(a,r,v)\\ \hline
0&B-3&(0,0,0)\\
1&B-2&(1,0,0),(0,0,1)\\
2&B-1&(2,0,0),(1,0,1),(0,0,2).
\end{array}                                                       \tag{8}
\]

The old associated grade has rank `1`, `2`, and `3` on these groups,
respectively.  In particular, after the lower three columns have been
eliminated, the endpoint projection still has rank three.  There is no
nonzero same-grade half quotient.

This is the first counterexample to the hoped-for statement that eliminating
the deficit-zero unit chain leaves the endpoint diagonal outside the old
image.  It leaves an invertible endpoint *old-elimination* block instead.

## 3. The first endpoint block

At `s=n=3,b=1`, put `N=2b=2`.  The equality rows and columns are

\[
\begin{aligned}
 &(16,0),(17,1),(18,2),(19,3),(20,4),(21,5),\\
 &(16,0,0,0),(17,1,0,0),(17,0,0,1),
 (18,2,0,0),(18,1,0,1),(18,0,0,2).
\end{aligned}                                                     \tag{9}
\]

On these rows and columns, the actual integer matrix is

\[
 \begin{pmatrix}
1&0&0&0&0&0\\
0&1&0&0&0&0\\
0&-1&1&1&0&0\\
0&1&0&-2&1&0\\
0&-1&0&3&-1&1\\
0&1&0&-4&1&0
\end{pmatrix}.                                  \tag{10}
\]

Taking the Schur complement of the first three rows and columns gives

\[
 E^{(1)}=
 \begin{pmatrix}
 -2&1&0\\
 3&-1&1\\
 -4&1&0
 \end{pmatrix},
 \qquad\det E^{(1)}=-2.                         \tag{11}
\]

This is exactly the determinant-two lift first seen in Notes 1099--1100,
now located as the endpoint diagonal of the same-grade old elimination.

## 4. The all-`b` negative-binomial candidate

Put `N=2b`.  On the endpoint group one has

\[
 u=B-1,qquad (a,r,v)=(N-v,0,v),quad0\le v\le N.              \tag{12}
\]

The corresponding equality rows are

\[
 (q,d)=(B+j,N+1+j),\qquad0\le j\le N.          \tag{13}
\]

They are old boundary rows because `N=2b<n<=s`.  Keeping the minimal
Hermite term `y^v`, their endpoint coefficient is

\[
 \boxed{
 E^{(b)}_{jv}
 =[x^{j+1}],x^v(1+x)^{-(N-v)}.}               \tag{14}
\]

For `N-v>0`, this is the signed negative-binomial coefficient

\[
 E^{(b)}_{jv}
 =(-1)^{j+1-v}
 {N+j-2v\choose j+1-v},                        \tag{15}
\]

with the usual zero conventions.  For `v=N`, it is one only at `j=N-1`.
Thus (14) is a weighted-Pascal matrix.

### Endpoint determinant

\[
 \boxed{\det E^{(b)}=-2b\ne0\qquad(b\ge1).}    \tag{16}
\]

To prove (16), write `z=x(1+x)`.  The endpoint functions share one
denominator:

\[
 x^v(1+x)^{-(N-v)}=(1+x)^{-N}z^v.             \tag{17}
\]

The columns `v=1,...,N` on coefficient rows `x^1,...,x^N` form a unit
lower-triangular matrix.  The determinant is therefore the coefficient of
`x^(N+1)` left when a polynomial `P(z)` of degree at most `N` matches
`(1+x)^N` through degree `N`.

Let `x=x(z)` be determined by `z=x(1+x)`.  Lagrange inversion gives, for
`k>=1`,

\[
 [z^k](1+x(z))^N
 ={N\over k}[t^{k-1}](1+t)^{N-1-k}.            \tag{18}
\]

At `k=N+1`, and with even `N=2b`, this coefficient is `N`.  The truncation
error `P(z)-(1+x(z))^N` consequently begins with `-Nz^(N+1)`, hence with
`-Nx^(N+1)`.  This proves (16).

## 5. What is and is not identified

Equations (14)--(16) give the requested weighted-Pascal endpoint diagonal,
and (7)--(11) show exactly how it occurs in the first nontrivial actual
matrix.  Its interpretation is important:

* it is invertible, so the old rows eliminate the half component's first
  same-grade symbol;
* it is not the reciprocal-factorial matrix which survives in the wall
  quotient;
* after this elimination, the next `y` grade of the half vector becomes
  the candidate survivor, producing the cascade of Notes 1101 and 1106.

For arbitrary `b`, formula (14) is the endpoint diagonal before all lower
same-grade Schur corrections.  The small `b=1` matrix shows that the lower
correction leaves (14) unchanged, but this commutation has not been proved
for every saturated chart and every `b`.  The remaining **endpoint-block
compatibility lemma** is:

> After eliminating all groups `a+v<2b` in `gr_(omega_b)O`, the Schur block
> on `a+v=2b` is diagonally/unitriangularly equivalent to `E^(b)`.

If this lemma holds, (16) proves that the same-grade leading term is removed
with no kernel.  PCL then moves to the first higher `y` grade, where the
reciprocal-factorial Ferrers determinant is expected.  This avoids the
incorrect claim that a nonzero half class already remains in the same
grade.

## 6. Verification

Run

```text
python tools/check-same-grade-endpoint-block.py --max-s 3 --max-b 6
```

The checker constructs (4) by high-column-first RREF, verifies the ranks in
(7), checks the exact matrix (10) and Schur block (11), and verifies
`det(E^(b))=-2b` for the requested symbolic range.
