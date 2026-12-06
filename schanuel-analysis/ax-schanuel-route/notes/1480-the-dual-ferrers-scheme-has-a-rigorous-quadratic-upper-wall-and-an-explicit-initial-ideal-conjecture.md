# The dual Ferrers scheme proves the all-degree quadratic upper wall

## 1. Statement and the one correction

For $D\geq1$, put

\[
Q_s(K)=\prod_{k=0}^{s}(K-k)^{D-s+1},\qquad
I_D=\bigcap_{s=0}^{D}(S-s,Q_s(K))\subset\mathbf Q[K,S],
\]

and filter $A_D=\mathbf Q[K,S]/I_D$ by total degree.  Write

\[
r_s=(s+1)(D-s+1),\qquad
\tau_D=\left\lfloor{(D+2)^2\over4}\right\rfloor.
\]

This note proves

\[
\operatorname{topdeg}\operatorname{gr}A_D\leq\tau_D.             \tag{1}
\]

Together with the exact-contact constructions of Notes 1477 (odd $D$) and
1479 (even $D$), this gives equality in (1) for every $D$.  Thus the
quadratic terminal order is now an all-degree theorem.

The top multiplicity is $1$ for even $D$ and $2$ for odd $D\geq3$.
There is a necessary correction: at $D=1$ it is $1$, since the Hilbert
layers are $(1,2,1)$.  The Ferrers determinant below proves multiplicity
$1$ for even $D$ (and $D=1$) and gives the upper bound $2$ in odd degree.
Note 1482 supplies two independent all-degree odd terminal classes, so the
odd upper bound is attained for every $D\geq3$.

## 2. CRT and the degree filtration

The row ideals are pairwise comaximal, hence

\[
A_D\simeq\bigoplus_{s=0}^{D}\mathbf Q[K]/(Q_s),qquad
\dim A_D=\sum_sr_s={ (D+1)(D+2)(D+3)\over6}.                    \tag{2}
\]

The filtered evaluation map is

\[
E_t:\langle K^iS^j:i+j\leq t\rangle\longrightarrow
\bigoplus_s\mathbf Q[K]/(Q_s),quad
P\longmapsto(P(K,s)\bmod Q_s)_s.                                \tag{3}
\]

In the Hasse derivative basis its entries are

\[
{1\over h!}\partial_K^h(K^iS^j)|_{(k,s)}
=\binom ih k^{i-h}s^j,quad0\leq k\leq s,quad0\leq h\leq D-s. \tag{4}
\]

This is the invariant to study.  An ordinary affine lexicographic Groebner
basis can have unrelated degrees.  Total-degree homogenization or a
degree-compatible term order is required.

## 3. The Ferrers staircase

If $D=2d+1$, put $\tau=(d+1)(d+2)$.  The proposed grlex initial ideal is

\[
J_D^{\rm odd}=\langle K^{\tau-j(j+1)}S^{2j}:0\leq j\leq d+1\rangle, \tag{5}
\]

with row lengths

\[
\lambda_{2j}=\lambda_{2j+1}=\tau-j(j+1),\quad0\leq j\leq d.     \tag{6}
\]

If $D=2d$, put $\tau=(d+1)^2$.  The proposal is

\[
J_D^{\rm even}=\langle K^\tau,
K^{\tau-j^2}S^{2j-1}:1\leq j\leq d+1\rangle,                    \tag{7}
\]

with

\[
\lambda_0=\tau,qquad
\lambda_{2j-1}=\lambda_{2j}=\tau-j^2.                            \tag{8}
\]

These lengths are exactly the decreasing rearrangement of the fibre lengths:

\[
\begin{array}{ll}
D=2d+1:&r_{d-j}=r_{d+1+j}=\tau-j(j+1),\\
D=2d:&r_d=\tau,\quad r_{d-j}=r_{d+j}=\tau-j^2.
\end{array}                                                       \tag{9}
\]

Therefore $\sum_v\lambda_v=\dim A_D$.  Their maximal standard total degree
is $\tau_D$; it occurs once in even degree, once at $D=1$, and twice for odd
$D\geq3$.

## 4. Projective residual upper bound

Let $Z_D\subset\mathbf P^2$ be the projective closure.  The homogenized row
ideal is $(S-sZ,Q_s^h(K,Z))$.  All row lines meet at
$P_\infty=[1:0:0]$, but $Q_s^h(P_\infty)=1$.  Thus no row contains the
point at infinity.  The intersection of these saturated, disjoint
zero-dimensional row schemes is the saturated projective closure; no extra
component appears at infinity.

For zero-dimensional schemes of decreasing lengths
$r_1\geq\cdots\geq r_n$ on distinct lines, repeated use of

\[
0\to I_{\operatorname{Res}_LZ}(-1)\to I_Z
\to I_{Z\cap L,L}\to0,qquad I_{Z\cap L,L}\simeq\mathcal O_L(-r),
\]

starting with the smallest row gives

\[
\operatorname{reg}I_Z\leq\max_i(r_i+i-1).                       \tag{10}
\]

For the sorted list (9),

\[
\max_i(r_i+i-2)=\tau_D.                                         \tag{11}
\]

Hence the Artinian associated graded quotient has no component above
$\tau_D$, proving (1).  Notice that (10) is a regularity argument only; it
does not by itself determine every intermediate Hilbert value.

## 5. An all-degree Ferrers block determinant

The following block alternant is useful independently of the upper bound.
Let $r_1,\ldots,r_n>0$, let $\lambda_0\geq\cdots\geq\lambda_{n-1}$
be their decreasing rearrangement, and let $y_q$ be distinct.  Suppose
$L_{q,0},\ldots,L_{q,r_q-1}$ are one-variable polynomial functionals with

\[
\Delta_q=\det(L_{q,a}(K^i))_{0\leq a,i<r_q}\ne0.
\]

For columns $(v,i)$ with $i<\lambda_v$, set
$B_{(q,a),(v,i)}=y_q^vL_{q,a}(K^i)$.  Then

\[
\det B=\pm\left(\prod_q\Delta_q\right)
\prod_{q<q'}(y_{q'}-y_q)^{\min(r_q,r_{q'})}.                     \tag{12}
\]

Proof is by induction.  Choose a maximal block $q$, so
$r_q=\lambda_0$.  Replace $K^iS^v$ by $K^i(S-y_q)^v$; the Ferrers
inequalities make this column operation unitriangular.  Only the $v=0$
columns survive on block $q$, contributing $\Delta_q$.  Every row of a
remaining block $q'$ contributes one factor $y_{q'}-y_q$.  After division,
the remaining matrix has lengths $\lambda_1,\ldots,\lambda_{n-1}$ and
translated nodes.  Induction gives exponent
$r_{q'}=\min(r_q,r_{q'})$ and proves (12).

For (4), the local minors are confluent Vandermonde determinants:

\[
\Delta_s=\pm\prod_{0\leq k<\ell\leq s}
(\ell-k)^{(D-s+1)^2}.
\]

Consequently the Ferrers evaluation determinant is

\[
|\det B_D|=
\prod_{s=0}^D\prod_{0\leq k<\ell\leq s}(\ell-k)^{(D-s+1)^2}
\prod_{0\leq s<t\leq D}(t-s)^{\min(r_s,r_t)}.                  \tag{13}
\]

Thus the Ferrers monomials form a basis of $A_D$ for every $D$.  Every
degree-truncated subset is independent.  This does **not** automatically
say that the subset spans the corresponding cutoff: the stronger
same-degree triangular statement is precisely what the grlex formula still
has to prove.

Combining this basis with exact contact gives top multiplicity $1$ in even
degree: all but the unique degree-$\tau_D$ Ferrers monomial already lie in
degree at most $\tau_D-1$, so terminal codimension is at most one and is
nonzero.  In odd degree the same argument gives terminal multiplicity at
most two.  The two independent terminal transfers in Note 1482 give the
matching lower bound, hence equality two for every odd $D\geq3$.

## 6. Integral form

Put $R=\mathbf Z[1/D!]$.  CRT holds over $R$, and every factor in (13) is a
nonzero integer of absolute value at most $D$.  Hence $\det B_D$ is a unit in
$R$.  The full Ferrers basis, and each of its column subsets, remains
independent modulo every prime $p>D$.

This proves that the full square Ferrers minor has no prime factor above
$D$.  By itself it does not prove large-prime stability of the entire
rectangular matrix at every degree cutoff, because additional same-degree
columns may enlarge its rank.  Note 1483 subsequently closes that gap by a
separate degree-compatible Newton construction over $R$.

## 7. Exact checker and the refinement proved later

`tools/check-ferrers-fat-scheme-regularity.py` checks:

1. all filtered ranks through $D=10$ modulo two large primes;
2. the two terminal ranks exactly over $\mathbf Q$ through $D=8$;
3. the determinant product (13) exactly through $D=6$;
4. the staircase colength and terminal combinatorics through $D=100$.

The all-degree finite-algebra refinement left open in the original version
of this note was

\[
J_D^{\rm parity}=\operatorname{in}_{\rm grlex}(I_D).             \tag{14}
\]

The checker here verifies it through $D=10$.  Note 1483 now proves (14) over
$\mathbf Z[1/D!]$ for every $D$, and therefore proves integral stability of
every lower cutoff.  That later proof uses central Newton interpolation;
it is not a consequence of the square determinant alone.  Independently,
Note 1482 had already finished the top-multiplicity claim by constructing
the second odd terminal class directly.

For the Schanuel route, the arithmetic height of the primitive terminal
kernel and of its normalized next Hasse jet remains a separate gate.
