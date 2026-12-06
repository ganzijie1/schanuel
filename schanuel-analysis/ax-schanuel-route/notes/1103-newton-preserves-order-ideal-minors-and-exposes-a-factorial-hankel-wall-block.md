# Newton preserves order-ideal minors and exposes a factorial Hankel wall block

Status: the effect of `T=e^t-1` on a prescribed two-dimensional cascade
minor is determined exactly. Complete filtered row prefixes and source
suffixes are protected by unitriangular actions, so their determinants are
unchanged. Sparse wall paths are not protected. For the exact `A_d/B_d`
cascade, `(1+x)^2` is likewise removable on an `X`-successor-closed block.
The remaining factor `(e^y-1)/y` gives a reciprocal-factorial Hankel wall
block with a closed nonzero determinant. This proves the isolated half-wall
block, but `AWT(s)` still requires old-row Schur elimination to preserve
the required closure.

## 1. The two Newton matrices

On a finite jet space of width `M`,

\[
 T^u=(e^t-1)^u
 =\sum_{m=u}^{M-1}{u!S(m,u)\over m!}t^m\pmod {t^M},             \tag{1}
\]

\[
 t^q=\log(1+T)^q
 =\sum_{m=q}^{M-1}{q!s(m,q)\over m!}T^m\pmod {T^M}.             \tag{2}
\]

Here `S` and `s` are Stirling numbers of the second kind and signed first
kind. Define

\[
 \mathsf S_{m,u}={u!S(m,u)\over m!},\qquad
 \mathsf L_{m,q}={q!s(m,q)\over m!}.                            \tag{3}
\]

Both matrices are lower triangular with diagonal one, and

\[
 \boxed{\mathsf L\mathsf S=I_M.}                                \tag{4}
\]

If `A_t` is a coefficient matrix in the `t` source and output bases, the
same finite jet map in the `T` bases is

\[
 \boxed{A_T=\mathsf L_{out}A_t\mathsf S_{in}.}                  \tag{5}
\]

For several deficits or chart types, these are direct sums of (3); neither
Newton matrix changes the other label.

## 2. Exact order-ideal minor invariance

Index output rows by `(q,d)` and source columns by `(u,c)`. Give rows and
columns the fiber orders

\[
 (q',d)\preceq_r(q,d)\iff q'\le q,\qquad
 (u,c)\preceq_c(u',c)\iff u\le u'.              \tag{6}
\]

Thus a row lower ideal is a radial prefix in every fixed deficit, while a
column upper ideal is a terminal source suffix in every fixed type.

### Order-ideal minor theorem

Let `R` be a row lower ideal and `I` a column upper ideal with
`|R|=|I|`. Then

\[
 \boxed{\det(A_T)_{R,I}=\det(A_t)_{R,I}.}                        \tag{7}
\]

For `m in R`, every `q` with `L_(m,q)!=0` has `q<=m`, hence belongs to
`R`. For `u in I`, every `m` with `S_(m,u)!=0` has `m>=u`, hence belongs
to `I`. Therefore

\[
 (\mathsf L A_t\mathsf S)_{R,I}
 =\mathsf L_{R,R}(A_t)_{R,I}\mathsf S_{I,I}.                    \tag{8}
\]

Both outside factors are triangular with determinant one, proving (7).
The theorem applies fiberwise to skew shapes with different cutoffs
`q_max(d)` and `u_min(c)`, as long as each fiber is a complete interval.

The closure assumptions are essential. If a selected column `u` omits a
higher column `u+h` of the same type, `T^u` contains that omitted direction.
The selected minor may then change by an arbitrary multiple of the omitted
column. A unit diagonal does not preserve arbitrary path minors.

## 3. Finite walls and the off-diagonal spill

The diffeomorphism `T=e^t-1=t+O(t^2)` preserves every radial ideal

\[
 F^a=t^ak[[t]]                                                           \tag{9}
\]

and induces the identity on `F^a/F^(a+1)`. It consequently has determinant
one on every complete interval quotient `F^a/F^b`.

Modulo the source wall `t^B`, every source suffix `F^a/F^B` is protected.
But the map from that suffix into the wall layers

\[
 F^a/F^B\longrightarrow F^B/F^{B+h}                              \tag{10}
\]

is an off-diagonal block. It is not forced to vanish or have determinant
one. The multilevel Stirling lift is exactly this block. Completing source
and wall to one filtered interval restores a unitriangular determinant;
isolating only the spill does not.

Two useful protected shapes are already present. The complete stable
boundary row set is a lower ideal in each deficit fiber. The PHF packet

\[
 ((u,(s,s,0)):B-2s\le u<B)                                      \tag{11}
\]

is an upper source ideal in one type fiber. Their internal coordinate
changes are harmless, although their wall spill is not thereby computed.

## 4. Exact factorization of the cascade

For

\[
 A_d=(d,0,0),\qquad B_d=(d-2,0,1),                              \tag{12}
\]

put `x=tw`, `y=tw^2`, and `z=w/(1+tw)`. Then

\[
 \boxed{
 t^{-1}B_d=A_dK(x,y),\qquad
 K(x,y)=(1+x)^2{e^y-1\over y}.}                                  \tag{13}
\]

This exact common ratio is independent of `d`. The factor

\[
 (1+x)^2=1+2x+x^2                                                   \tag{14}
\]

is unitriangular when multiplication by `x=tw` raises source order and
deficit together. If a finite cascade block is closed under all retained
successors

\[
 (u,d)\longmapsto(u+1,d+1),                                      \tag{15}
\]

then multiplication by (14) has triangular matrix with diagonal one on
the corresponding subquotient, and its determinant is one.

If the block has a hole on an `x` diagonal, an omitted successor enters
with coefficient `2` or `1`. This is the overlap with the honest
`A_(d+1)` column in Note 1100. Thus the word "unit" removes (14) only after
successor closure has been checked.

## 5. The reciprocal-factorial Hankel block

After (14) is removed, the nontrivial factor is

\[
 \mathcal A(y)={e^y-1\over y}
 =\sum_{j\ge0}{y^j\over(j+1)!}.                                  \tag{16}
\]

Multiplication by `y=tw^2` raises source order by one and deficit by two.
Consecutive terminal-source depths paired with consecutive wall heights
therefore give, up to the indexing origin,

\[
 \boxed{
 H_m^{(a)}=\left({1\over(a+i+j)!}\right)_{0\le i,j<m}.}          \tag{17}
\]

If the last interior source is `B-1` and the first wall row is `B`, the
required `y` power is `i+j+1`, so (16) gives `a=2`. Numbering both sides
one step earlier writes the same packet with `a=1`.

### Factorial-Hankel theorem

For every `a>=0` and `m>=1`,

\[
 \boxed{
 \det H_m^{(a)}
 =(-1)^{m(m-1)/2}
 {\displaystyle\prod_{j=0}^{m-1}j!
  \over
  \displaystyle\prod_{i=0}^{m-1}(a+m-1+i)!}\neq0.}             \tag{18}
\]

Multiply row `i` by `(a+i+m-1)!`. Column `j` becomes

\[
 {(a+i+m-1)!\over(a+i+j)!}
 =(a+i+j+1)_{m-1-j},                                               \tag{19}
\]

a monic polynomial in `i` of degree `m-1-j`. Reversing the columns gives
the evaluation matrix of monic degrees `0,...,m-1` at `0,...,m-1`, whose
determinant is

\[
 \prod_{0\le i<k<m}(k-i)=\prod_{j=0}^{m-1}j!.                    \tag{20}
\]

Undoing row scaling and column reversal proves (18).

Newton has tangent one, so it acts identically on the associated graded
of (9). It cannot change the first nonzero filtered spill block (17). On a
complete order-ideal block, all higher Newton corrections are strictly
triangular above it. Hence (18), including its declared-order sign,
survives the `t`-to-`T` change.

## 6. Coverage of the selected `AWT` paths

The result covers two pieces of the desired minor.

1. After toric contraction and removal of an `x`-successor-closed
   triangular packet, the half-wall monomials have consecutive `y`
   exponents `b=0,...,ceil(n/2)-1`. Their isolated terminal spill is (17),
   hence is nonzero by (18).
2. Complete radial boundary prefixes and terminal source suffixes can be
   transported between Newton and raw-`t` coordinates without changing
   determinant.

It does not yet cover the actual bordered `AWT` minor. A single
`Q^(n-1-2b)P^b rho` path is sparse in `(source,deficit)`; by itself it is
neither an upper source ideal nor an `x`-successor-closed block. Closing it
adds exactly the honest `A` columns which merge with lifted paths in Notes
1100--1101. Old-row Schur elimination can also send a closed packet to a
nonclosed representative. The unknown backflow of Note 1094 lives in this
failure of closure.

The remaining statement is now:

> **Filtered closure lemma `FCL(s,n)`.** In the relative old-row quotient,
> the selected triangular-plus-half-wall packet admits representatives
> closed under the Newton radial filtration and the `x` successor (15).
> After eliminating the triangular packet, the associated-graded half-wall
> Schur block is `H_(ceil(n/2))^(a)` for the boundary shift `a`.

By (7), (14), and (18), `FCL(s,n)` implies the corresponding `AWT` shell
determinant is nonzero. The factorial Hankel factor and Newton determinants
are already controlled; what remains is preservation of filtered closure
by the embedded old-row image.

## 7. Verification

Run

```text
python tools/check-newton-order-ideal-hankel.py --size 7
```

The checker verifies the inverse Stirling matrices, exact minor invariance
for a protected prefix/suffix block, failure on an unprotected block, the
common-ratio expansion, and (18) for several sizes and shifts. The all-size
proofs are (8) and the Vandermonde calculation (19)--(20).
