# Note 1547. de Boor--Ron least spaces restate the prefix tail, but the constraint space is not (D)-invariant

## 1. The exact functional space

Work over (mathbf Q), since the present question is the filtered
characteristic-zero rank statement.  Put

\[
 \Lambda_D=\operatorname {span}\{\lambda_{s,k,j}:
 0\le s\le D,\ 0\le k\le s,\ 0\le j\le D-s\},
 \qquad
 \lambda_{s,k,j}(p)=\partial_K^jp(k,s).                 \tag{1.1}
\]

The de Boor--Ron representing germ of this functional is

\[
 \widehat\lambda_{s,k,j}(X,Y)=X^j e^{kX+sY},             \tag{1.2}
\]

because

\[
 p(\partial_X,\partial_Y)\widehat\lambda_{s,k,j}(0,0)
 =\partial_K^jp(k,s).                                   \tag{1.3}
\]

For a finite-dimensional space (H) of analytic germs, write
(H_\downarrow) for the span of the first nonzero homogeneous parts of
all nonzero elements of (H).  The basic filtered identity behind the
least map is

\[
 \dim(H_\downarrow\cap\Pi_{\le t})
 =\operatorname {rank}\bigl(H\longrightarrow\Pi_{\le t}^{*}\bigr).
                                                               \tag{1.4}
\]

Indeed the kernel on the right consists exactly of germs whose terms of
degrees at most (t) vanish.  Passing through the order-of-vanishing
filtration gives (1.4), degree by degree.  This is the only general
least-space fact needed below.

Let ({\cal A}_D) be the Ferrers normal-form space of Notes 1509 and
1536.  Its monomials are (K^qS^v) with (0\le q<m_v), and confluent
evaluation identifies

\[
 {\cal A}_D\simeq\Lambda_D^*.                           \tag{1.5}
\]

The degree-compatible Newton--Groebner reduction gives

\[
 \dim((\Lambda_D)_\downarrow\cap\Pi_{\le t})
 =\#\{(q,v):0\le q<m_v,\ q+v\le t\}.                   \tag{1.6}
\]

Thus the full least space and the chosen Ferrers normal form have the
same Hilbert function.  Literal equality of their displayed polynomial
bases is unnecessary for the prefix argument.

## 2. The constraint space and the exact equivalence

Let

\[
 W_{D,R}=\operatorname {span}(U_1,\ldots,U_R)\subset {\cal A}_D
\]

and take its full orthogonal constraint space

\[
 C_{D,R}=W_{D,R}^{\perp}
 =\{\lambda\in\Lambda_D:\lambda(w)=0\text{ for every }w\in W_{D,R}\}.
                                                               \tag{2.1}
\]

For (F_t={\cal A}_D\cap\Pi_{\le t}), elementary annihilator duality
gives

\[
 \operatorname {rank}(C_{D,R}\to F_t^*)
 =\dim F_t-\dim(W_{D,R}\cap F_t).                     \tag{2.2}
\]

Combining (1.4), (1.6), and (2.2) yields the exact formula

\[
 \boxed{
 \dim((\Lambda_D)_\downarrow\cap\Pi_{\le t})
 -\dim((C_{D,R})_\downarrow\cap\Pi_{\le t})
 =\dim(W_{D,R}\cap\Pi_{\le t}).}                     \tag{2.3}
\]

The least map is monotone: (C_{D,R}\subset\Lambda_D) implies
((C_{D,R})_\downarrow\subset(\Lambda_D)_\downarrow).  Consequently
equality of dimensions in (2.3) is equality of the actual filtered
subspaces.  With (t=T-1), the desired statement is therefore exactly

\[
 \boxed{
 W_{D,R}\cap\Pi_{<T}=0
 \iff
 (C_{D,R})_\downarrow\cap\Pi_{<T}
 = (\Lambda_D)_\downarrow\cap\Pi_{<T}.}               \tag{2.4}
\]

This proves the proposed equivalence.  Notice that (2.4) is not merely a
one-way sufficient criterion.

## 3. Hilbert difference equals the Forney spectrum

Let (d_1\le\cdots\le d_R) be the total-degree Forney spectrum of
(W_{D,R}).  By its defining tail-rank identity,

\[
 \dim(W_{D,R}\cap\Pi_{\le t})=\#\{i:d_i\le t\}.        \tag{3.1}
\]

Hence (2.3) sharpens to

\[
 H_{\Lambda_D,\le t}-H_{C_{D,R},\le t}
 =\#\{i:d_i\le t\}.                                   \tag{3.2}
\]

The checker constructs the germs (1.2), rather than importing the
Forney ranks into the least-space side.  For each degree it expands

\[
 [X^aY^b]X^je^{kX+sY}
 =\begin{cases}
 k^{a-j}s^b/((a-j)!b!),&a\ge j,\\
 0,&a<j,
 \end{cases}                                           \tag{3.3}
\]

forms (C_{D,R}) as the exact rational nullspace of the actual compatible
jets, and compares cumulative ranks.  For every (D\le8) and every
(1\le R\le D), (1.6) and (3.2) hold exactly.  The useful cancellation
sample is

\[
 (D,R)=(8,5),\qquad(d_i)=(23,24,24,24,25).             \tag{3.4}
\]

The cumulative Hilbert difference is zero through degree (22), then
(1,4,5) in degrees (23,24,25), exactly as (3.2) predicts.

## 4. The constraint space is not (D)-invariant

The full germ space is invariant under both derivatives, since

\[
 \partial_X(X^je^{kX+sY})
 =kX^je^{kX+sY}+jX^{j-1}e^{kX+sY},\qquad
 \partial_Y(X^je^{kX+sY})=sX^je^{kX+sY}.              \tag{4.1}
\]

The subspace (C_{D,R}), however, is not invariant in general.  If
(B) is the matrix whose columns are the full data vectors of
(U_1,\ldots,U_R), and (A_X,A_Y) are the coefficient matrices in
(4.1), then

\[
 C_{D,R}\text{ is }D_X\text{-invariant}
 \iff\operatorname {col}(A_XB)\subset\operatorname {col}(B),    \tag{4.2}
\]

and similarly for (Y).  Exact calculation gives

\[
 (D,R)=(1,1):\quad D_XC\subset C,\ D_YC\subset C,
\]

but already

\[
 \boxed{(D,R)=(2,1):\quad D_XC\not\subset C,
                         \ D_YC\not\subset C.}         \tag{4.3}
\]

Conceptually, (4.3) says that multiplication by (K) or (S), followed
by Hermite normal form, does not preserve the prefix
(\operatorname {span}(U_1)).  Thus the standard shortcut for a
(D)-invariant exponential-polynomial space--passing to an annihilator
ideal and its leading ideal--does not apply to (C_{D,R}).

## 5. What this does and does not prove

The least-space formulation is exact and useful: it identifies the desired
tail theorem with the assertion that removing only (R) compatible-jet
directions does not alter any least term below (T).  It also packages the
entire Forney spectrum as the Hilbert deficit (3.2).

It does **not** currently prove the all-(D) result.  Without differential
invariance, computing ((C_{D,R})_\downarrow) by segmented Gaussian
elimination is the transpose of computing the original tail ranks.  No new
monomial ideal, order ideal, or automatic de Boor--Ron monotonicity theorem
forces (2.4).  An all-(D) proof still needs extra structure, for example:

* a degree-(<T) triangular basis of (C_{D,R}) extending the full least
  basis in every low degree;
* or a parameterized Popov/subresultant certificate proving the same rank;
* or a larger (D)-invariant constraint space whose low-degree least part
  agrees with (C_{D,R}) but is accessible through an annihilator ideal.

The last option is a concrete new question, but equality of its low-degree
least part must be proved; taking the differential closure of (C_{D,R})
alone enlarges the constraint space and can make (2.4) vacuous.

The foundational sources are C. de Boor and A. Ron,
[*On multivariate polynomial interpolation*](https://ftp.cs.wisc.edu/Approx/multiint.pdf),
Constr. Approx. **6** (1990), 287--302; C. de Boor and A. Ron,
[*The least solution for the polynomial interpolation problem*](https://ftp.cs.wisc.edu/debooron/leastsol.pdf),
Math. Z. **210** (1992), 347--378; and C. de Boor and A. Ron,
*Computational aspects of polynomial interpolation in several variables*,
Math. Comp. **58** (1992), 705--727.

`tools/check-deboor-ron-prefix-tail.py` verifies (1.6), (3.2),
(3.4), and the minimal invariance failure (4.3) over (mathbf Q).
