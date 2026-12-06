# A causal unimodular chart change has zero wall connecting map

Status: the filtered-prefix theorem of Note 1079 makes the weighted
chart-to-monomial transformation causal and unimodular over `k[[t]]`.
Consequently it remains an automorphism modulo every finite source wall,
and the connecting map of the plain truncation short exact sequence is
zero.  It therefore cannot by itself compute `L_old`.  A nonzero wall spill
appears only after choosing polynomial representatives or imposing an old-row
subspace not preserved by the transformation.  Minimal scalar and
two-dimensional counterexamples are given.

## 1. Filtered bases give a causal unimodular matrix

Fix one chart block and let `V_A` be the decreasing-`a` filtration of Note
1079:

\[
 V_A=\operatorname {span}\{P_{a,r}:a\ge A\}.                   \tag{1}
\]

Equation (8) there proves that the closed chart elements of weights at
least `A` form a basis of `V_A` for every `A`.  Thus the chart is an adapted
basis of this finite filtration.  Choose any second adapted basis, for
example a monomial basis obtained successively from bases of
`V_A/V_(A+1)`.

Restore Rees weights by replacing a vector of weight `a` by `t^(-a)` times
that vector.  A basis vector of weight `a` can involve only second-basis
vectors of weights `b>=a`; its weighted coefficient is then multiplied by
`t^(b-a)`.  Hence the transition matrix has the form

\[
 U(t)=U_0+tU_1+t^2U_2+\cdots.                                  \tag{2}
\]

On each associated-graded piece `V_A/V_(A+1)`, the two adapted bases are
bases, so the corresponding diagonal block of `U_0` is invertible.  Thus

\[
 \det U_0\ne0,
 \qquad U(t)\in GL_R(k[[t]]).                                  \tag{3}
\]

This is the precise causal/unimodular consequence of Note 1079.  It is
stronger than unfiltered polynomial invertibility, but it does not say that
individual finite boundary-row subspaces are invariant.

## 2. Plain finite-source truncation has no connecting class

Let

\[
 M=k[[t]]^R,
 \qquad M_B=M/t^BM.                                               \tag{4}
\]

Since `U` is `k[[t]]`-linear,

\[
 U(t^BM)=t^BM.                                                     \tag{5}
\]

It therefore gives a commutative diagram with exact rows

\[
\begin{array}{ccccccccc}
0&\to&t^BM&\to&M&\to&M_B&\to&0\\
 &&\downarrow U&&\downarrow U&&\downarrow U_B\\
0&\to&t^BM&\to&M&\to&M_B&\to&0 .
\end{array}                                                        \tag{6}
\]

All three vertical arrows are isomorphisms.  The snake lemma consequently
has zero kernels, zero cokernels, and zero connecting homomorphism.  In
particular

\[
 \boxed{U_B\in GL_R(k[t]/(t^B))}                                 \tag{7}
\]

for every `B`.  No nonzero wall module can be extracted functorially from
the short exact sequence (6).

## 3. Spill is a section-dependent off-diagonal block

There is nevertheless a useful computational spill.  Choose the standard
polynomial section

\[
 s_B:M_B\longrightarrow M/t^{B+1}M
\]

which uses representatives of degree below `B`, and read the coefficient
of `t^B` after applying `U`.  If

\[
 v=\sum_{j=0}^{B-1}t^jv_j,
\]

then this spill is

\[
 \sigma_B(v)=[t^B]U(t)s_B(v)
 =\sum_{h=1}^{B}U_hv_{B-h}.                    \tag{8}
\]

It is the upper-right/off-wall block of a chosen truncated Toeplitz matrix.
It is not the connecting homomorphism of (6): changing the section changes
`sigma_B`, and applying `U^(-1)` cancels it.

The smallest example is scalar:

\[
 U(t)=1+t,qquad B=1.                            \tag{9}
\]

Modulo `t`, `U_1` is the identity automorphism.  But the chosen representative
`1` satisfies

\[
 (1+t)\cdot1=1+t,                               \tag{10}
\]

so its wall spill is one.  Thus identical finite quotients can carry a
nonzero representative spill.  The quotient alone cannot recover it.

## 4. Why old rows make the wall nontrivial

Let `O\subset M` denote the source-coordinate image of all old rows.  To
descend to the relative quotient `M/O`, one needs

\[
 U(O)=O.                                        \tag{11}
\]

Full causal unimodularity does not imply (11).  The actual old rectangle
has different radial windows at different deficits and omits deficits zero
and one on the positive boundary layers.  A chart transformation may shift
one component by a positive power of `t` into a component with a different
row window.  This is exactly where a boundary term can survive.

The minimal linear example is

\[
 M=k[[t]]e_1\oplus k[[t]]e_2,
 \qquad
 U=\begin{pmatrix}1&t\\0&1\end{pmatrix},
 \qquad O=k[[t]]e_2.                            \tag{12}
\]

The matrix is causal and unimodular, and modulo `t` it is the identity.
However

\[
 U(e_2)=e_2+te_1\notin O.                       \tag{13}
\]

At the first wall the relative spill is the nonzero class `te_1`.  Thus
the obstruction is not source truncation; it is the commutator of the
causal transformation with the old-row projection.

If `Pi_O` denotes any chosen projection onto a complement of `O`, the
relevant block is

\[
 \Pi_OU|_O,                                     \tag{14}
\]

or, in pivot coordinates, precisely the Schur correction of Note 1093.
Computing (14) requires the embedded old row image.  It is not fixed by
the filtered chart theorem.

## 5. Short exact sequence for the pair

The correct relative sequence is

\[
 0\to O\cap t^BM\to O\to (O+t^BM)/t^BM\to0,   \tag{15}
\]

together with its embedding into (6).  Unless (11) holds, `U` does not
define a vertical endomorphism of (15), so there is no natural snake-lemma
connecting map to calculate.  Choosing a correction that forces a map of
pairs is equivalent to choosing the old-row Schur complement.  Its boundary
class is (14).

Consequently a short exact sequence computes `L_old` only after one has
already supplied one of the following genuinely new inputs:

1. an explicit `U`-stable description of the old row image;
2. an explicit old pivot basis and its Schur correction;
3. the initial module of `O` in the toric normal-vertex space.

Without such input, declaring the chart change causal merely proves (7),
whose wall connecting map is trivial.

## 6. Consequence for the wall-injection strategy

The filtered chart change may safely be performed on the complete infinite
source module or on `M_B`: it cannot change rank there.  But the stable
boundary problem uses the pair `(M,O)`, not `M` alone.  In the notation of
Notes 1092--1093, the remaining condition is still

\[
 (T_n\oplus W_n)\cap L_{old}=0,                 \tag{16}
\]

and the only possible contribution of the chart change is the relative
off-diagonal block (14).  Formula (8) can compute that block once the old
row pivot projection is known; it cannot determine the projection.

Therefore the causal/unimodular theorem removes one possible source of
pathology--the chart change itself has no finite-wall kernel or cokernel--
but it does not determine `L_old`.  The finite wall remains nontrivial
because the boundary-row subspace is not known to be invariant under that
automorphism.
