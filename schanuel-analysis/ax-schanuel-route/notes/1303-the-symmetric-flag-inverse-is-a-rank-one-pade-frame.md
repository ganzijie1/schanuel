# The symmetric flag inverse is a rank-one Pade frame

## 1. Explicit inverse on diagonal boundary data

Assume the leading principal minors of `M` are nonzero. For
`k=0,...,n-1`, let `x_k` be the unique vector such that

\[
 \operatorname{supp}x_k\subseteq\{0,\ldots,k\},\qquad
 (x_k)_k=1,\qquad
 (Mx_k)_i=0\quad(0\le i<k).                     \tag{1.1}
\]

Put

\[
 \alpha_k=(Mx_k)_k={\Delta_{k+1}(M)\over\Delta_k(M)},
 \qquad \Delta_0=1.                              \tag{1.2}
\]

Then the symmetric-triangularization inverse of Note 1302 is

\[
 \boxed{
 \Theta_M^{-1}(E_{kk})={x_kx_k^T\over\alpha_k}.} \tag{1.3}
\]

Indeed,

\[
 M{x_kx_k^T\over\alpha_k}
 ={(Mx_k)x_k^T\over\alpha_k}.                   \tag{1.4}
\]

Above the diagonal, an entry in (1.4) vanishes either because its row is
`<k`, hence `(Mx_k)_i=0`, or because its column is `>k`, hence
`(x_k)_j=0`. Its only upper-triangular nonzero entry is `(k,k)=1`.

Thus diagonal boundary data `d=(d_0,...,d_(n-1))` give

\[
                         S(d)=\sum_k d_k{x_kx_k^T\over\alpha_k}. \tag{1.5}

## 2. The top low-coefficient row is already a coordinate system

The first row of (1.5) is

\[
 S(d)_{0,j}=\sum_{k\ge j}
 d_k{(x_k)_0(x_k)_j\over\alpha_k}.               \tag{2.1}
\]

This is upper triangular as a map from `d_k` to the row coordinates
indexed by `j`. Its diagonal coefficient is

\[
                         {(x_j)_0\over\alpha_j}.  \tag{2.2}
\]

Cramer's rule expresses `(x_j)_0` as, up to the recorded sign,

\[
 {(x_j)_0}=(-1)^j
 {\det M_{[0,j),\{1,\ldots,j\}}\over
  \det M_{[0,j),\{0,\ldots,j-1\}}}.             \tag{2.3}
\]

Both numerator and denominator are initial-row flag minors. For the
Gregory matrix of Note 1301 they are strictly positive before the fixed
reversal signs. Hence every coefficient in (2.2) is nonzero, and

\[
\boxed{d\longmapsto(S(d)_{0,0},\ldots,S(d)_{0,n-1})
        \text{ is an isomorphism}.}               \tag{2.4}
\]

## 3. Remaining minus determinant is one terminal convolution

Under the reversal used in Note 1302, the row in (2.4) is exactly the low
coefficient row `L_s` of the top polynomial. The actual source polynomial
is

\[
                         C_s=[hL_s]_{<B},\qquad
 h(T)={T\over\log(1+T)}.                         \tag{3.1}
\]

Therefore the entire actual-minus truncation is the composite

\[
 d\ \xrightarrow{\text{rank-one frame (2.1)}}\ L_s
 \ \xrightarrow{\text{convolution by }h}\
 (c_{s,B-s},\ldots,c_{s,B-1}).                  \tag{3.2}
\]

Call this `s x s` matrix `T`, so `c=T d`. The first `a` output
coordinates are the candidate coefficients and the last `s-a` are forced
to zero. Reversal sends current source rows `i=1,...,a` to diagonal
indices `s-1,...,s-a`. Hence FACE-1 asks for

\[
 \det(T^{-1})_{\{s-a,\ldots,s-1\},\{0,\ldots,a-1\}}\ne0. \tag{3.3}
\]

Jacobi's complementary-minor identity rewrites this as

\[
 \boxed{
 \det(T^{-1})_{\mathrm{SE},\mathrm{NW}}
 =\pm{\det T_{\{a,\ldots,s-1\},\{0,\ldots,s-a-1\}}
       \over\det T}.}                            \tag{3.4}
\]

The numerator is the southwest `(s-a) x (s-a)` flag minor, not a trailing
principal minor.

Thus no full symmetric determinant remains. The next calculation concerns
only the consecutive terminal convolution (3.2), whose entries are
explicit products of Gregory flag-minor ratios and reciprocal-logarithm
coefficients. It suffices to prove `det T` and the southwest flag minor in
(3.4) nonzero. A same-sign Cauchy--Binet expansion would finish the minus
block.
