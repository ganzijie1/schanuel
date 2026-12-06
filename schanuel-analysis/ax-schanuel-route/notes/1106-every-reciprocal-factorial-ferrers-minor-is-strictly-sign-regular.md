# Every reciprocal-factorial Ferrers minor is strictly sign regular

Status: the consecutive Hankel determinant of Notes 1102 and 1105 extends
to arbitrary strictly increasing row and column indices. Every such minor
of the reciprocal-factorial kernel is nonzero, and its sign depends only
on its order. Therefore nonuniform T-shifts in a Ferrers truncation do not
cause cancellation once the relative wall block has genuinely been
identified with a minor of this kernel.

## 1. The theorem

Let

\[
 0\le r_0<\cdots<r_{h-1},\qquad
 0\le c_0<\cdots<c_{h-1}
\]

be arbitrary integers. Then

\[
 \boxed{
 (-1)^{h(h-1)/2}
 \det\left({1\over(r_i+c_j)!}\right)_{0\le i,j<h}>0.}          \tag{1}
\]

In particular every rational Ferrers minor cut from the
reciprocal-factorial Hankel matrix is nonzero.

## 2. Reduction to a Pascal minor

Put \(C=c_{h-1}\) and multiply row \(i\) by \((r_i+C)!\).
Reverse the columns and define

\[
 d_j=C-c_{h-1-j}.
\]

Then

\[
 0=d_0<d_1<\cdots<d_{h-1}\le C
\]

and the transformed entry is

\[
 {(r_i+C)!\over(r_i+C-d_j)!}
 =d_j!{r_i+C\choose d_j}.                       \tag{2}
\]

Consequently

\[
 \det\left({1\over(r_i+c_j)!}\right)
 =(-1)^{h(h-1)/2}
 {\prod_jd_j!\over\prod_i(r_i+C)!}
 \det\left({r_i+C\choose d_j}\right).            \tag{3}
\]

The remaining determinant is a minor of the Pascal matrix.

## 3. Strict positivity of the Pascal minor

The entry \({n\choose d}\) counts north/east paths in the standard
Pascal network. Its minors are nonnegative by the
Lindstrom--Gessel--Viennot lemma. Here every row index satisfies

\[
 r_i+C\ge C\ge d_{h-1}.
\]

Because both index sets are strictly increasing and all endpoints lie
strictly inside the admissible Pascal region, the identity pairing admits
a vertex-disjoint path family. Hence

\[
 \det\left({r_i+C\choose d_j}\right)>0.           \tag{4}
\]

Equations (3)--(4) prove (1), including the column-sorting sign.

Equivalently, the falling-factorial polynomials of arbitrary increasing
degrees form a strict discrete Chebyshev system on these integer nodes.

## 4. Relevance to the finite wall

Note 1104 shows that the first surviving half-wall vertices have
nonuniform radial shifts depending on the half-staircase index. Therefore
the candidate exponential-tail block need not be consecutive and need not
have one common Hankel offset. Theorem (1) removes that obstacle: any
strictly ordered row/column subsequences of the reciprocal-factorial
kernel remain nonzero with a known sign.

One identification is still required. The actual relative Schur matrix
must be shown, after eliminating the triangular directions and the finite
Pascal factor, to equal such a reciprocal-factorial minor up to
unitriangular row and column operations. Theorem (1) proves nonvanishing
after that identification; it does not assume the identification.

## 5. Verification

Run

    python tools/check-reciprocal-factorial-strict-sign-regularity.py

The checker evaluates every minor through the requested finite size and
verifies the strict sign in (1). The proof for arbitrary indices is the
Pascal reduction (2)--(4).
