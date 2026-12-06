# Note 1739. A Newton--alternant filtration proves the sharp `q` degree

## 1. Result

Retain the clean-family notation of Notes 1732 and 1736--1738, and put
`q=m alpha`.  Then

\[
 \boxed{\deg_q\Phi_m\le
 N_m={m(m-1)(2m+5)\over6}.}                              \tag{1.1}
\]

In fact `Phi_m` is not the zero polynomial and equality holds in (1.1).
Combined with the collision divisor of Note 1738, this proves

\[
 \Phi_m(q,b)=C_m(b)\Delta_m(q),
 \qquad 0\ne C_m(b)\in\mathbf Q(b).                      \tag{1.2}
\]

The proof is an all-`m` determinant filtration.  No economic-window claim
is involved.

There is one specialization caveat internal to this note.  Equation (1.2)
proves generic nonvanishing and proves nonvanishing at a fixed `b` whenever
`C_m(b) != 0`; by itself it does not determine the roots of `C_m`.  Note
1740 subsequently proves the exact `b^A(b-1)^B` factor and closes that
fixed-anchor caveat.

## 2. Expansion by high interpolation nodes

Use `v(t)=(1,t,...,t^(m-1))^t`, let `I={1,...,m-1}`, and write

\[
 R(a)=\sum_{h=0}^m L_h(a;q)b^h v(q+h),
 \qquad
 L_h(a;q)=\prod_{\substack{0\le l\le m\\l\ne h}}
 {a-q-l\over h-l}.                                      \tag{2.1}
\]

In

\[
 A(z,u)=\det(b^av(a)-uR(a))_{a\in I},v(z)
         =\sum_{k=0}^{m-1}A_k(z;q,b)u^k,                 \tag{2.2}
\]

fix a set `K subset I`, `|K|=k`, of columns from which `R(a)` is selected.
Expanding those columns by (2.1), repeated high nodes vanish.  Grouping the
surviving terms by a `k`-set `H subset {0,...,m}` gives, up to ordering
signs,

\[
 b^{\sum_{a\in I\setminus K}a+\sum_{h\in H}h}
 \det(L_h(a;q))_{a\in K,h\in H}
 \det(v(q+h)_{h\in H},v(a)_{a\in I\setminus K},v(z)).   \tag{2.3}
\]

All degree estimates below apply term by term to this exact expansion.

## 3. Common-shift alternant lemma

If `p_1,...,p_k` have degree at most `m` and `a_1,...,a_k` are fixed, then

\[
 \deg_q\det(p_j(a_i-q))_{i,j=1}^k\le k(m-k+1).           \tag{3.1}
\]

Indeed, expand the determinant by monomial exponents
`0<=t_1<...<t_k<=m`.  The common-shift alternant

\[
 \det((a_i-q)^{t_j})
\]

has `q` degree at most
`\sum_j t_j-\binom{k}{2}`: it is divisible by the constant Vandermonde in
the `a_i`, and after that division its total degree is the displayed
number.  This is maximized by
`(t_1,...,t_k)=(m-k+1,...,m)`, yielding (3.1).

Taking

\[
 p_h(x)={\prod_{l\ne h}(x-l)\over\prod_{l\ne h}(h-l)}
\]

proves

\[
 \deg_q\det(L_h(a;q))_{a\in K,h\in H}\le k(m-k+1).   \tag{3.2}
\]

This is the shifted falling-factorial/Newton filtration that is invisible
in an entrywise degree bound.

## 4. The Vandermonde contribution

The second determinant in (2.3) is a Vandermonde on `k` moving nodes
`q+h`, `m-1-k` fixed bottom nodes, and `z`.  Its coefficient of `z^ell`
has `q` degree at most

\[
 k(m-1-k)+\min(k,m-1-ell).                               \tag{4.1}
\]

The first term counts high--bottom cross differences.  In the factor
`prod_h(z-q-h)prod_a(z-a)`, the coefficient of `z^ell` can use at most
`min(k,m-1-ell)` moving roots.

Combining (3.2) and (4.1), every coefficient of `A_k` has degree at most

\[
 e_k=k(m-k+1)+k(m-k)=k(2m+1-2k).                        \tag{4.2}
\]

Moreover the coefficient polynomial

\[
 \Gamma_k(z;b)=[q^{e_k}]A_k(z;q,b)                      \tag{4.3}
\]

has `z` degree at most `m-1-k`.

## 5. The top term cannot cancel

It remains to prove that `Gamma_k` has degree exactly `m-1-k`.  In (2.3),
the largest possible `b` exponent is attained uniquely by

\[
 K=\{1,...,k\},
 \qquad H=\{m-k+1,...,m\}.                              \tag{5.1}

Indeed `H` must contain the `k` largest high indices, while
`I\setminus K` must contain the `m-1-k` largest bottom indices.

For these sets, equality holds in the alternant bound (3.2).  To see this,
consider the coefficients of degrees `m-k+1,...,m` in
`P_h(x)=prod_(l ne h)(x-l)`.  The coefficient of `x^(m-s)` is
`(-1)^s e_s({0,...,m}\setminus{h})`.  As a polynomial in `h` it has degree
`s` with nonzero leading coefficient, so its evaluation determinant at
the distinct `h` in (5.1) is a nonzero Vandermonde.  The common-shift
alternant at the distinct `a=1,...,k` is also nonzero.

The coefficient of `q^(k(m-k))z^(m-1-k)` in the remaining Vandermonde is
nonzero: take the leading term from every high--bottom difference, the
constant term from every `z-(q+h)`, and the `z` term from every fixed
`z-a`.  Hence the unique largest `b` monomial in
`[q^e_k z^(m-1-k)]A_k` has nonzero coefficient.  Therefore

\[
 \deg_z\Gamma_k=m-1-k.                                  \tag{5.2}
\]

This also covers `k=0`, where `A_0` is the bottom Vandermonde polynomial
of degree `m-1`.

## 6. Summing the row filtration

`Phi_m` is the determinant of the `z`-coefficient rows of
`A_0,...,A_(m-1)`.  By (4.2),

\[
 \deg_q\Phi_m\le\sum_{k=0}^{m-1}e_k
 =\sum_{k=1}^{m-1}k(2m+1-2k)
 ={m(m-1)(2m+5)\over6}.                                 \tag{6.1}
\]

At the top possible degree, the rows are the coefficient rows of
`Gamma_k`.  Their degrees are respectively
`m-1,m-2,...,0` by (5.2), so their coefficient matrix is triangular after
reversing columns and has nonzero diagonal.  Its determinant is nonzero.
Thus equality holds in (6.1), `Phi_m` is nonzero, and (1.2) follows from
Note 1738.

## 7. What is and is not closed

Closed here: the sharp collision-degree lemma over `Q(b)`, including
nonzero leading coefficient.  Consequently the only `q` zeros of the
generic polynomial are the collision points in `Delta_m`.

At the stage of this note, the scalar `C_m(b)` and the additive
inverse-height estimate remain open.  Note 1740 proves that `C_m(b)` is a
nonzero rational constant times the predicted monomial and power of `b-1`.
The inverse-height estimate remains open.

No Schanuel consequence is claimed.

## 8. Exact checker

`tools/check-sharp-phi-q-degree.py` checks the filtration numbers, the unique
top-`b` choice, the common-shift alternant degree, and the exact row-degree
profile in symbolic packets.  These checks audit the proof; the all-`m`
argument is Sections 2--6.
