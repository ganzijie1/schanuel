# `delta_n` is a Ferrers Hilbert function, but TSK is Rees-filtered

Status: the combinatorial origin of

\[
 \delta_n=\sum_{i=1}^n\left\lceil {3i\over2}\right\rceil
\]

is proved exactly.  An explicit unimodular basis is given for the actual
odd chart polynomials

\[
 P_{a,r}(x)=x^{a+r}(x+2)^r(x+1)^{n-a}.
\]

This settles the unfiltered chart interpolation.  It does not yet prove the
two-staircase kernel lemma `TSK(s)`, because the basis change crosses the
Rees weights `a`.  A degree-zero version of that basis change is impossible
at a finite source wall.  In addition, a negative four-cycle in the natural
second compound rules out a direct signed-LGV proof before the Rees-aware
elimination.

## 1. Two literal Ferrers staircases

Let

\[
 \mathcal T_n=\{(i,j):1\le i\le n,\ 0\le j<i\},
\]

\[
 \mathcal H_n=\{(i,j):1\le i\le n,\ 0\le 2j<i\}.
\]

The `i`-th rows have lengths `i` and `ceil(i/2)`.  Hence their disjoint
union is the Ferrers diagram with row lengths

\[
 \lambda^{(n)}=
 \left(\left\lceil{3n\over2}\right\rceil,
 \left\lceil{3(n-1)\over2}\right\rceil,\ldots,2\right),             \tag{1}
\]

and

\[
 |\lambda^{(n)}|=|\mathcal T_n|+|\mathcal H_n|=\delta_n.           \tag{2}
\]

This is not just a numerical Ferrers representation.  It is a standard-
monomial Hilbert function.  Put

\[
 R=k[X,Y],\quad \deg X=\deg Y=1,
 \qquad A=k[z,w],\quad \deg z=1,\ \deg w=2,
\]

and take the graded module

\[
 \mathcal M=R(-1)\oplus A(-1).                                    \tag{3}
\]

The degree-`i` standard monomials are

\[
 X^{i-1-j}Y^j\quad(0\le j<i),                                    \tag{4}
\]

and

\[
 z^{i-1-2j}w^j\quad(0\le 2j<i).                                  \tag{5}
\]

They are indexed exactly by `T_n` and `H_n`.  Therefore

\[
 \dim_k\mathcal M_i=i+\left\lceil{i\over2}\right\rceil
 =\left\lceil{3i\over2}\right\rceil,                             \tag{6}
\]

and

\[
 H_{\mathcal M}(t)
 ={t\over(1-t)^2}+{t\over(1-t)(1-t^2)}.
                                                                    \tag{7}
\]

Equivalently, the same numerical Hilbert series is

\[
 {2t+t^2\over(1-t)(1-t^2)},                                      \tag{8}
\]

the series of `A(-1)^2+ A(-2)`.  Formula (7), however, remembers the two
staircases separately.

The filtration

\[
 \mathcal M_{\le n}=\bigoplus_{i=1}^n\mathcal M_i                 \tag{9}
\]

has length `delta_n`.  Passing from `n` to `n-1` removes exactly the outer
diagonal band

\[
 \mathcal M_n,qquad
 \dim\mathcal M_n=\left\lceil{3n\over2}\right\rceil.              \tag{10}
\]

Thus the “one polynomial jet removes one diagonal band” statement is an
exact theorem for the candidate Hilbert model.  To prove it for the actual
boundary matrix one must still construct an isomorphism between its
residual transpose-kernel filtration and (9).  Dimension agreement alone
does not supply that isomorphism.

## 2. The closed decreasing-`a` chart basis

Fix one `v` block and put `N=2q+1=2(s-v)+1`.  This `N` is the chart width;
it is not the residual-distance index `n` in `delta_n`.  In bidegrees
`(a,j)`, where `a` is the Rees
weight and `j=a+r` is the order of vanishing at `x=0` (`p=1`), the selected
chart is

\[
 (a,a)\quad(0\le a\le N),                       \tag{11}
\]

together with the two arms

\[
 (N-r,N),\qquad(N-r-1,N-1)\quad(1\le r\le q).  \tag{12}
\]

Equivalently, its `2n` polynomials are

\[
 \mathcal B_N=\{P_{a,0}:0\le a\le N\}
 \sqcup\{P_{N-r,r},P_{N-r-1,r}:1\le r\le q\}.  \tag{13}
\]

### Proposition

`B_N` is a `Z`-basis of the polynomials of degree below `2N`.  Its
coefficient determinant in `1,x,...,x^(2N-1)` is `(-1)^q`.

### Proof

The diagonal spine is

\[
 P_{a,0}=x^a(x+1)^{N-a}.                         \tag{14}
\]

Its lowest terms are `x^a`, with coefficient one, so it is a unitriangular
basis of the polynomials of degree at most `n`.

Put `C(x)=(x+1)(x+2)`.  The two arm columns have the exact forms

\[
 A_r=P_{N-r,r}=x^NC(x)^r,
 \qquad B_r=P_{N-r-1,r}=x^{N-1}(x+1)C(x)^r.      \tag{15}
\]

Replace `B_r` by

\[
 D_r=B_r-A_r=x^{N-1}C(x)^r.                     \tag{16}
\]

For increasing `r`, the pairs `(D_r,A_r)` have successive top degrees
`N+1,N+2; N+3,N+4; ...; 2N-2,2N-1`.  Modulo the diagonal spine they are
triangular.  In rows `(N+2r-1,N+2r)` and columns `(A_r,D_r)`, the diagonal
block is

\[
 \begin{pmatrix}3r&1\\1&0\end{pmatrix},
 \qquad\det=-1.                                  \tag{17}
\]

The product of these blocks is `(-1)^q`.  No genericity or finite-field
argument is used.

Thus the selected chart is exactly one Pascal diagonal spine plus two
copies of a `C`-power arm.

## 3. Rees syzygies and the two-staircase mechanism

The actual column carries weight `t^(-a)`.  The arm subtraction (16)
becomes

\[
 t^{-(N-r-1)}B_r
 -t\bigl(t^{-(N-r)}A_r\bigr)=t^{-(N-r-1)}D_r.  \tag{18}
\]

It costs one positive source shift.  Moreover

\[
 A_r=C A_{r-1},\qquad D_r=C D_{r-1}.             \tag{19}
\]

For their Rees-weighted versions this is

\[
 \widetilde A_r=tC\widetilde A_{r-1},\qquad
 \widetilde D_r=tC\widetilde D_{r-1}.           \tag{20}
\]

These are explicit first syzygies: two one-step Toeplitz chains, staggered
by the bidegrees `(N-r,N)` and `(N-r-1,N-1)`.  The Pascal reduction of the
diagonal spine (14) similarly uses shifts of lengths `b-a` when a column
of weight `a` is eliminated by one of weight `b>a`.  At a finite right
wall the formal endpoint states form triangular shift losses.  When the
residual distance is denoted by `n`, the proposed global identification is
that their aggregation over all `v` blocks is `T_n`.
The two arm chains are staggered by one in both Rees weight and vanishing
order; their proposed aggregation is the half-staircase `H_n`.

This identifies the claimed *local source* of the two Ferrers boards.  It
does not by itself prove the aggregation: `N=2(s-v)+1` varies with `v`,
whereas the index of `T_n,H_n` is the distance left after the Stirling
level.  Showing that the varying blocks assemble with no overlap or gap is
part of the exactness issue below.

What remains for `TSK(s)` is global exactness.  One must show, after the
universal lower relations and the radial row truncations are imposed, that
(18)--(20) generate every chart syzygy and acquire no extra cross-relation.
The present calculation proves the closed chart basis and its candidate
Ferrers initial module, but does not prove that final exactness assertion.

It does disprove the stronger shortcut that the chart-to-monomial change
is degree-zero in the Rees filtration: (18), already for `r=1`, necessarily
contains a factor `t` and therefore does not commute with finite source
truncation.

### Exact remaining no-backflow lemma

Let `K_n` be the actual residual transpose kernel at Stirling distance
`n`.  The local Pascal endpoint classes and the two arm-chain endpoint
classes define a natural filtered symbol map

\[
 \Phi_n:\left(R(-1)\oplus A(-1)\right)_{\le n}\longrightarrow K_n,
 \quad \deg(X,Y)=(1,1),\quad\deg(z,w)=(1,2).       \tag{21}
\]

The precise missing assertion is that, after aggregation over
`N=2(s-v)+1`, distinct `v` blocks have distinct first surviving symbols in
the lower-row quotient, so `Phi_n` is an isomorphism, and the new `u^m`
jet is unitriangular on its degree-`n` part.  This simultaneously states:

1. no endpoint class flows back into a previously eliminated `v` block;
2. no two `v` blocks identify endpoint classes;
3. there are no additional endpoint classes;
4. the outer band is removed by the next polynomial jet.

This no-backflow lemma is equivalent to the still-unproved exactness part
of `TSK(s)`.  The finite rank ledger through `s=5` supports it, but the
local identities (18)--(20) alone do not prove it.

## 4. What Schur/Jacobi--Trudi and LGV can prove

After an exponent set has been fixed, its Newton/Hermite node determinant
is a generalized confluent Vandermonde.  It factors as

\[
 \det V_{\mathbf e}(\mathbf u)
 =\det V_{0,1,\ldots,N-1}(\mathbf u)\,
   s_\lambda(\mathbf u),                         \tag{22}
\]

with repeated variables in the confluent case.  Jacobi--Trudi or the
semistandard-tableau LGV model proves nonvanishing and the controlled sign
of this fixed-exponent factor on ordered positive nodes.  Therefore the
Newton/Hermite part of `TSK` is compatible with a Schur proof.

The whole honest coefficient matrix is not a path matrix, and passing to
its most natural compound does not repair this.  At `n=3`, in the second
compound, take row pairs

\[
 I_1=(2,3),\qquad I_2=(3,4),
\]

and column-kind pairs

\[
 J_1=((0,0),(1,1)),\qquad
 J_2=((1,1),(3,0)).
\]

The four compound entries are

\[
 \begin{pmatrix}13&2\\4&-4\end{pmatrix}.        \tag{23}
\]

Their product is `-416`.  Every independent compound-row and
compound-column sign occurs twice in this product, so no signing can make
all four entries nonnegative.  This is an exact negative four-cycle.
Consequently the natural selected second compound is not even entrywise
signable nonnegative, hence cannot itself be an LGV path matrix.

There remains a narrower viable LGV route:

1. perform the Rees-aware Pascal operations, retaining their endpoint
   states;
2. identify those states with `T_n` and `H_n`;
3. apply Schur/LGV only to the fixed-exponent Newton/Hermite factor (22);
4. prove that the endpoint-state incidence has a unique outer-shell path
   family.

Step 4 is another exact formulation of `TSK(s)`.  Global total positivity
or an untransformed compound cannot replace it.

## 5. Verification

Run

```text
python tools/check-delta-ferrers-hilbert.py
python tools/check-multilevel-stirling-profile.py
```

The first command checks the two Hilbert layer counts through degree 40,
the signed-unimodular chart basis for every odd `n<=25`, and the exact
negative compound cycle (23).  The determinant and Hilbert assertions
above have uniform proofs; the finite checks guard indexing and signs.  The
second command verifies that the actual rank increments agree with the
outer-band dimensions through `s=4` (`s=5` is available with
`--include-five`).
