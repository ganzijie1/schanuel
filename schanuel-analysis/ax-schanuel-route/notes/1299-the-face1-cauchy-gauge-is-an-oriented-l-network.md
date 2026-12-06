# The FACE-1 Cauchy gauge is an oriented L-network

## 1. Every column has only two arms

Continue with the exact gauge of Note 1298. In the monomial row `(p,k)`,

\[
 G_{u,v}^{\pm}(X,Y)
 =a(Y)X^uY^v\ \pm\ a(X)X^{v+1}Y^{u-1}.
\]

Using `a(T)=sum_(m>=0)(-1)^mT^m/(m+1)` gives the exact sparse entry

\[
 [G_{u,v}^{\pm}]_{p,k}=
 \mathbf1_{p=u,\ k\ge v}{(-1)^{k-v}\over k-v+1}
 \ \pm\
 \mathbf1_{k=u-1,\ p\ge v+1}{(-1)^{p-v-1}\over p-v}. \tag{1.1}
\]

Thus a source cell `(u,v)` is an L-shaped column: a vertical arm on
`p=u` beginning at `k=v`, and a horizontal arm on `k=u-1` beginning at
`p=v+1`. This is the exact matrix after invertible jet operations.

## 2. One sign change orients the whole board

Multiply row `(p,k)` by `(-1)^(p+k)` and column `(u,v)` by
`(-1)^(u+v)`. On the vertical arm the accumulated exponent is

\[
 (k-v)+(p+k)+(u+v)=2u+2k,
\]

because `p=u`. On the horizontal arm it is

\[
 (p-v-1)+(p+k)+(u+v)=2p+2u-2,
\]

because `k=u-1`. Both are even. Hence the sign-normalized entry is

\[
 \boxed{
 \mathbf1_{p=u,\ k\ge v}{1\over k-v+1}
 \ \pm\
 \mathbf1_{k=u-1,\ p\ge v+1}{1\over p-v}.}      \tag{2.1}
\]

The plus block is entrywise positive on its two arms. The minus block is
the oriented difference of the same vertical and horizontal arms. This
sign statement is uniform in `s,L` and records the exact column-order
signs requested by the Ferrers determinant problem.

## 3. Lexicographic elimination is a planar sweep

Order columns first by `u` and then by `v`, as in Note 1297. Earlier
`u`-blocks have vertical lines strictly to the left and horizontal lines
strictly below the candidate L. The earlier columns with the same `u`
are precisely the initial `v`-segment of that same L. Therefore old-row
elimination has the following forced geometry:

1. the same-`u` Cauchy tail extrapolates from `v<v_0` to
   `v=v_0,...,v_0+a-1`;
2. each extrapolation error occurs at intersections with earlier L-lines;
3. those errors are swept left/down through the earlier `u`-blocks;
4. the transfer reaching the next total-degree boundary is the FACE-1
   Schur remainder.

This proves that the coupled theorem of Note 1298 is a finite planar
network statement. It also explains why the correction basis depends on
many old columns although each gauged column has only two supports.

## 4. Precise next lemma

For the plus block, construct a planar acyclic network whose path matrix
is (2.1) on the clipped Ferrers board. The Lindstrom--Gessel--Viennot
expansion will prove the Schur determinant positive if the boundary data
admit a unique noncrossing path family, or if all admissible families have
the same sign.

For the minus block, first quotient by the shifted reflection

\[
                         (p,k)\longleftrightarrow(k+1,p-1). \tag{4.1}
\]

Equation (2.1) is then the oriented incidence matrix of the folded
network. The required statement is that the induced boundary transfer is
sign-definite. This folding is essential; entrywise total positivity does
not apply directly to a difference of the two arms.

So the next proof target is no longer an unspecified Hermite determinant:

> **ORIENTED L-NETWORK LEMMA.** The clipped L-network determined by
> `B=2L+1`, `Q=B+s`, and the FACE-1 prefix has a nonsingular boundary
> transfer in both the invariant and anti-invariant shifted-reflection
> quotients, with the sign fixed by (2.1).

Establishing this lemma completes FACE-1. FACE-2 and the rational anchor
coefficient remain separate afterward.
