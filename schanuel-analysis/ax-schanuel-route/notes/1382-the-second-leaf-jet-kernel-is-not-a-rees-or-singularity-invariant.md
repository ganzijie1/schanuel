# The second leaf-jet kernel is not a Rees or singularity invariant

## 1. The exact intrinsic first-order map

Let `X` be smooth, let `V subset X` have ideal sheaf `I`, and let
`D_1,...,D_n` be the leaf derivations.  Leibniz gives

\[
                         D_j(I^2)\subset I.                 \tag{1.1}
\]

Hence restriction to `V` defines an intrinsic map

\[
 I/I^2\longrightarrow {\cal D}^{\vee}|_V,
 \qquad [g]\longmapsto (D_1g,\ldots,D_ng)|_V.              \tag{1.2}
\]

On the clean locus its kernel is the cofactor line of Notes 1375--1377.
This proves, without choosing equations, why the `D=1,T=2` member of Note
1379 is intrinsic.

The analogous map with second derivatives does **not** descend from
`I/I^2`.  For `u,v in I`,

\[
 D^2(uv)|_V=2(Du)(Dv)|_V,                                  \tag{1.3}
\]

which need not vanish.  More generally, jets of orders `<T` descend from
`O_X/I^T`, because an operator of order `<T` kills `I^T` after restriction
to `V`.  They do not in general descend from the normal symbol alone.

## 2. A minimal smooth counterexample

Work locally at the origin of `X=A^2` with

\[
 I=(x,y),\qquad D=\partial_x+(1+y)\partial_y.               \tag{2.1}
\]

The integral leaf through the origin is `x=t, y=e^t-1`.  Compare the two
regular presentations

\[
             f=(x,y),\qquad f'=(x,y'),\quad y'=(1+x)y.       \tag{2.2}
\]

They generate exactly the same local ideal because `1+x` is a unit.  In
addition, `y'-y=xy in I^2`, so they give the same conormal frame and the
identity identification on the normal cone.  Nevertheless,

\[
 Dy(0)=Dy'(0)=1,
 \qquad D^2y(0)=1,
 \qquad D^2y'(0)=3.                                        \tag{2.3}
\]

For degree at most two and jet orders `0,1,2`, use the displayed column
orders

\[
 (1,x,y,x^2,xy,y^2),\qquad
 (1,x,y',x^2,xy',(y')^2).
\]

The two Note-1379 matrices are

\[
 M=\begin{pmatrix}
 1&0&0&0&0&0\\
 0&1&1&0&0&0\\
 0&0&1&2&2&2
 \end{pmatrix},\qquad
 M'=\begin{pmatrix}
 1&0&0&0&0&0\\
 0&1&1&0&0&0\\
 0&0&3&2&2&2
 \end{pmatrix}.                                           \tag{2.4}
\]

The normal-cone identification of these columns is the identity, but

\[
 (0,-1,1,0,0,-1/2)^t\in\ker M\setminus\ker M',             \tag{2.5}
\]

and

\[
 (0,-1,1,0,0,-3/2)^t\in\ker M'\setminus\ker M.             \tag{2.6}
\]

Thus the failure is not merely a missing proof of covariance: the
presentation-level second-jet kernel is genuinely not determined by the
ideal, its normal cone, or its Rees algebra.

## 3. Audit of the proposed singularity-theoretic repairs

### 3.1 Rees algebra and deformation to the normal cone

The Rees algebra `Rees_I(O_X)=oplus I^d t^d` is intrinsic to `I`, and its
special fibre is `gr_I O_X`.  In the counterexample, both presentations
have literally the same ideal, so their Rees algebras are identical while
their kernels in (2.4) differ.  The special fibre records normal symbols;
it does not choose lifts of those symbols into `O_X/I^T`.

An intrinsic replacement exists: use the truncated formal neighbourhood
`O_X/I^T` and leaf principal parts.  But obtaining the finite
`binom(D+n+1,n+1)`-dimensional constant-coefficient column space of Note
1379 requires a splitting of the `I`-adic filtration, or equivalently
compatible lifts of normal monomials.  Such a splitting is extra data and
is precisely changed by `y -> y+xy` above.

### 3.2 Arc and jet spaces

Arc spaces and the contact loci of `I` intrinsically record the order of a
fixed function or ideal along an arc.  They can rephrase the vanishing of
an already chosen auxiliary function.  They do not canonically choose the
finite family of lifts from which that function is formed.  The pair
`(X,I)` and even the leaf derivation `D` are unchanged in (2.1)--(2.2), so
all their arc/contact data agree while (2.5)--(2.6) do not.

### 3.3 Thom--Sebastiani

Thom--Sebastiani compares vanishing cycles or Milnor data for sums of
functions on products.  The present datum is a smooth ideal plus a leaf
distribution, not an isolated hypersurface singularity.  Introducing a
master function `sum s_i f_i` does not remove the defect: a variable change
of generators also changes the `s_i` by base-dependent coefficients, and
the constant-coefficient truncated column space is still not canonical.
Since the counterexample has no singularity at all, invariants of the
singularity type cannot recover the differing kernels.

### 3.4 Microlocal V-filtration

The Kashiwara--Malgrange or multi-`V` filtration can intrinsically organize
normal order, nearby-cycle data, and filtered `D`-modules attached to the
ideal.  It should not be described as containing only first-order
information.  What it does not provide is a canonical splitting from its
graded normal pieces to the chosen leaf-principal-parts space.  Again the
ideal and its filtered `D`-module data are identical in the example, so
they cannot distinguish `M` from `M'` without remembering the presentation
or an added splitting/connection.

## 4. Sharp conclusion for Note 1379

There are two valid intrinsic routes, but neither currently preserves the
claimed finite dimension surplus automatically:

1. retain the full truncated formal neighbourhood `O_X/I^T` and define an
   intrinsic leaf-jet kernel there; or
2. choose and control an algebraic splitting/connection that lifts normal
   monomials into that neighbourhood.

The first changes the source space, while the second adds noncanonical data
whose arithmetic height must be controlled.  Therefore only the first
cofactor member of the precise Note-1379 constant-coefficient construction
is presently presentation-independent.  Higher intrinsic jet objects do
exist, but identifying their kernels with the superlinear binomial kernel
would require a new theorem and cannot follow from Rees, arc,
Thom--Sebastiani, or `V`-filtration formalism alone.

## 5. Verification

`tools/check-presentation-dependent-second-jet-kernel.py` computes (2.3)--
(2.6) exactly, verifies that the first-order matrices agree, and checks
that second jets kill `I^3` but not `I^2`.  It thereby separates the
intrinsic second infinitesimal neighbourhood from the nonintrinsic choice
of normal-symbol lifts.
