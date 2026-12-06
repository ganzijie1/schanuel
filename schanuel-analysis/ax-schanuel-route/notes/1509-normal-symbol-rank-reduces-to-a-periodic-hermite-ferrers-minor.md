# Note 1509. Normal-symbol rank reduces to a periodic Hermite--Ferrers minor

## 1. The fixed subterminal statement is false in all degrees

Put

\[
 \tau_D=\left\lfloor{(D+2)^2\over4}\right\rfloor,
 \qquad T=\tau_D-h,
\]

where (h) is the cutoff depth denoted by (s) in Note 1507.  The new
letter avoids confusing cutoff depth with the Ferrers fibre label (s)
used below.

and let (K_{D,T}) be the kernel of the split logarithmic contact
matrix.  If the central Ferrers row lengths are (\lambda_v), Note 1483
gives the exact formula

\[
 \dim K_{D,T}=N_D(h)
 =\sum_v[\lambda_v+v-T]_+ .                         \tag{1.1}
\]

For (D=2d), direct substitution of the Ferrers lengths gives

\[
 N_{2d}(h)=h+\sum_{j=1}^d
 \bigl([h-(j-1)^2]_+ +[h+1-(j-1)^2]_+\bigr).        \tag{1.2}
\]

For (D=2d+1), it gives

\[
 N_{2d+1}(h)=\sum_{j=0}^d
 \bigl([h-j(j-1)]_+ +[h+1-j(j-1)]_+\bigr).          \tag{1.3}
\]

In particular,

\[
 N_{2d}(1)=5\quad(d\ge2),\qquad
 N_{2d+1}(1)=6\quad(d\ge1).                         \tag{1.4}
\]

Let (S_R) read the source coefficients of
(a,a^2,\ldots,a^R), where

\[
 R=\left\lfloor {T-1\over D+1}\right\rfloor .       \tag{1.5}
\]

Since the rank of (S_R|_{K_{D,T}}) is at most (N_D(h)), the claim
that (h=1) works for every (D) is impossible.  The first even
dimension obstruction is

\[
 D=22,\quad \tau_D=144,\quad T=143,\quad R=6>5,      \tag{1.6}
\]

and the first odd one is

\[
 D=27,\quad \tau_D=210,\quad T=209,\quad R=7>6.      \tag{1.7}
\]

Thus the computations through (D=12) are correct finite certificates,
but fixed subterminal depth cannot be their all-degree explanation.

## 2. The (D^{2/3}) depth is forced by capacity

Equations (1.2)--(1.3) imply, uniformly while the active square-root
window stays inside the Ferrers diagram,

\[
 N_D(h)={4\over3}h^{3/2}+O(h).                        \tag{2.1}
\]

This follows simply by summing (h-m^2) for
(0\le m\le\sqrt h); replacing (j(j-1)) by the two adjacent squares
gives the same leading term in odd degree.  Since (R\asymp D), the
necessary capacity scale is

\[
                    h\asymp D^{2/3}.                  \tag{2.2}
\]

Conversely, (1.2)--(1.3) give an elementary uniform sufficient capacity
bound (h\le 3D^{2/3}+1).  Hence the capacity part of the proposed
normal-symbol theorem is proved.  Capacity alone says nothing about which
coordinates survive on the kernel.

## 3. A square Ferrers evaluation basis

Use homogeneous source coordinates

\[
 F=\sum_{s=0}^D\sum_{k=0}^s\sum_{i=0}^{D-s}
       h_{s,k,i}a^ix^{s-k}y^k .                       \tag{3.1}
\]

The coefficient of (a^r) in the original ((a,b,c)) coordinates is

\[
 [a^r]F(a,b,c)=\sum_{s,k}h_{s,k,r},                   \tag{3.2}
\]

because (x=y=1) at (b=c=0).  Thus the (r)-th symbol row is

\[
 U_r(s,k,i)=\delta_{i,r}.                              \tag{3.3}
\]

Let

\[
 {\cal O}_D=\{K^qS^v:0\le v\le D,\ 0\le q<\lambda_v\}
\]

be the standard monomial basis of Note 1483.  Its square evaluation
matrix is

\[
 B_D((q,v),(s,k,i))
 =s^v{q!\over(q-i)!}k^{q-i},                           \tag{3.4}
\]

with the entry zero for (q<i).  The Ferrers alternant theorem says that
(B_D) is invertible over (\mathbf Q), and even over
(\mathbf Z[1/D!]).

Let

\[
 H_{D,T}=\{(q,v):q<\lambda_v,\ q+v\ge T\}.            \tag{3.5}
\]

Its cardinality is exactly (N_D(h)).  Since the contact row space is
spanned by the rows with (q+v<T), elementary row reduction gives the
exact identity

\[
 \boxed{
 \operatorname {rank}(S_R|_{K_{D,T}})
 =\operatorname {rank}
 \left((U_1,\ldots,U_R)B_D^{-1}\big|_{H_{D,T}}\right).} \tag{3.6}
\]

Thus the all-degree problem is an explicit matrix of size

\[
                  R\times N_D(h)=O(D)\times O(D),       \tag{3.7}
\]

not the original quadratic-by-cubic contact matrix.

## 4. An inductive construction without forming the inverse

Formula (3.6) has a degree-compatible Newton recursion.  Use the central
ordering (\sigma_0,\ldots,\sigma_D) and put

\[
 Q_s(K)=\prod_{k=0}^s(K-k)^{D-s+1},\qquad
 C_v(S)=\prod_{u<v}(S-\sigma_u).                       \tag{4.1}
\]

For every (r), let (H_{s,r}(K)), of degree less than
((s+1)(D-s+1)), be the unique periodic Hermite interpolant satisfying

\[
 H_{s,r}(k+z)\equiv {z^r\over r!}
       \pmod {z^{D-s+1}}\qquad(0\le k\le s).           \tag{4.2}
\]

Starting with (P_{r,<0}=0), recursively define

\[
 c_{v,r}(K)\equiv
 {H_{\sigma_v,r}(K)-P_{r,<v}(K,\sigma_v)
  \over C_v(\sigma_v)}\pmod {Q_{\sigma_v}(K)},         \tag{4.3}
\]

using the representative of degree (<\lambda_v), and set

\[
 P_{r,<v+1}=P_{r,<v}+c_{v,r}(K)C_v(S).                 \tag{4.4}
\]

All denominators in (4.3) are products of nonzero differences of integers
between (0) and (D).  The final (P_r) represents the row (U_r) in
the Ferrers basis.  Expanding (4.4) and retaining only monomials in
(H_{D,T}) produces exactly the small matrix in (3.6).  Equations
(4.2)--(4.4) are therefore a fully explicit all-(D) induction for the
candidate leading minor.

## 5. What remains unproved

The desired theorem is now precisely

\[
 \operatorname {rank}
 \left([K^qS^v]P_r\right)_
 {1\le r\le R,\ (q,v)\in H_{D,T}}=R                  \tag{5.1}
\]

for (h=CD^{2/3}) and some absolute (C).

The ordinary Ferrers alternant determinant does not prove (5.1): it proves
that the full (B_D) is invertible, whereas (5.1) is a selected minor of
its inverse after the non-coordinate sums (3.3).  Jacobi's complementary
minor identity turns each term into a nonzero complementary Ferrers minor,
but the sum in (3.3) can still cancel.  What is missing is one of:

1. strict sign regularity for these periodic Hermite inverse minors;
2. an LGV model in which all contributions to one selected minor have the
   same sign; or
3. a triangular statement for the top coefficients generated by
   (4.2)--(4.4).

Consequently this note proves the capacity theorem, disproves the former
fixed-depth all-(D) claim, and reduces the corrected rank theorem to an
explicit inductive (O(D)\)-sized minor.  It does **not** claim (5.1) in
all degrees.  The modular ranks through (D=12) remain finite evidence for
that final periodic-Hermite noncancellation statement.
