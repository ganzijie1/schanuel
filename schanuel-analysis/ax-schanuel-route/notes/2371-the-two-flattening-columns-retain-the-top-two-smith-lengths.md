# The two flattening columns retain the top two Smith lengths

The two Legendre/flattening edges are arithmetically stronger than a single
cyclic quotient.  The correct relative invariant is the second compound
Fitting quotient.

Let `A` be the reduced `M by M` companion presentation of Notes 2366--2367,
with Smith factors
\[
 d_1\mid d_2\mid\cdots\mid d_M
\]
and determinantal divisors
\[
 \Delta_j(A)=\gcd\{\text{all }j\text{-minors of }A\}
             =d_1\cdots d_j.                     \tag{1}
\]
The full family of complementary two-column cofactors has primitive
relative content
\[
 \boxed{{|\det A|\over\Delta_{M-2}(A)}=d_{M-1}d_M.} \tag{2}
\]
Equivalently, (2) is the order of the largest two-generator quotient of
`coker(A)`.  It is represented basis-freely by the complementary compound
map
\[
 \bigwedge^{M-2}A,
\]
whose coordinates are precisely the `(M-2)`-minors appearing when two
primitive edge columns are left uncontracted.

## 1. Local intersection consequence

At a prime `p`, write the local Smith exponents in increasing order as
\[
 0\leq a_{1,p}\leq\cdots\leq a_{M,p}.
\]
Then (2) has valuation `a_{M-1,p}+a_{M,p}`.  If
\[
 r_p(M)=\#\{i:a_{i,p}>0\}\leq2,                  \tag{3}
\]
all the local resultant multiplicity is retained:
\[
 a_{M-1,p}+a_{M,p}
 =\sum_i a_{i,p}=v_p(R_M).                        \tag{4}
\]
Thus the two-column construction automatically absorbs both simple and
double vertical intersections, including arbitrarily high Wieferich lifts.
No comparison such as `a_M<=2a_{M-1}` is required.

## 2. Energy margin

The exact `M=24` intersection layers from Note 2370 give
\[
 {1\over24^3}\sum_{r_p\leq2}v_p(R_{24})\log p
 =.5558052531+.1121182428
 =.6679234959.                                    \tag{5}
\]
Even the conservative archimedean charge of two independent Cauchy
deficits is
\[
 2{\log6\over6}={\log6\over3}=.5972531564,        \tag{6}
\]
leaving the positive finite-level margin
\[
 .0706703395.                                     \tag{7}
\]
The mixed Tate-square identity of Notes 2341--2342 should reduce rather
than increase (6), but (7) does not rely on that reduction.

## 3. What remains to make (2) analytic

Formula (2) uses the **full** complementary compound family.  A fixed pair
of columns need not meet the top two Smith directions.  The rectangular
Hermite--Fitting complex must therefore prove that its two flattening edge
columns, together with the unit mixed-cell column of Note 2364, generate a
primitive Pluecker family spanning the same `(M-2)`-minor ideal.

This is now the precise chain-level role of the Ferrers shapes requested in
the construction: they range over the complementary two-column positions,
while the Tate mixed cell supplies the unit transition between adjacent
positions.  Once this primitive Pluecker-surjectivity is proved, the
arithmetic target can be weakened from simple-prime theorem (2370(8)) to
\[
 \liminf_{M\to\infty}{1\over M^3}
 \sum_{r_p(M)\leq2}v_p(R_M)\log p>{\log6\over3},  \tag{8}
\]
or to the still more direct top-two Smith bound
\[
 \liminf {\log(d_{M-1}d_M)\over M^3}>{\log6\over3}. \tag{9}
\]

Checker: `tools/check-note2371-two-column-compound-smith.py`.
