# Note 1763. Cross-row ECT gives economic pivots but not a global coefficient minor

## 1. Verdict

Notes 1760--1761 suffice to construct a disjoint cross-row pivot schedule
of depth `Theta(r^2)`.  Thus the linear-depth obstruction of Note 1757 is
removed at the level of labels and legal Schur elimination.

They do not, however, give the requested global associated-graded square
minor.  The natural scalar `Theta`-degree filtration fails at the first two
positive layers:

\[
 2\cdot1=1\cdot2.                              \tag{1.1}
\]

The quadratic channel from layer one and the linear channel from layer two
both enter coefficient degree two.  Hence there is no system of disjoint
scalar coefficient windows and no unique lowest Cauchy--Binet allocation.
The two tied allocations can have opposite signs and cancel exactly.

The minimal cancellation is

\[
 \det\begin{pmatrix}1&U^2\\1&V\end{pmatrix}
 =V-U^2\ne0,
 \qquad
 (U,V)=(\Theta,\Theta^2)\Longrightarrow0.       \tag{1.2}
\]

Multiplying the two rows by arbitrary nonzero local Casoratian factors
does not change the failure.  Thus nonzero row quotients `R_s`, legal ECT
pivots, and nonzero terminal wedges do not logically exclude it.

Equation (1.2) is a minimal counterexample to the proposed
associated-graded/Cauchy--Binet inference, not a proof that the full
Hermite coefficient matrix is singular.  Proving the latter matrix
nonsingular now requires one genuinely new ingredient: a carry-resolved
multigrading retained until the final step, or an oriented same-sign
theorem for all tied Hermite allocations.

## 2. An economic disjoint pivot schedule does exist

Use alternating pivot and interface rows.  In every even-numbered row
`j=0,2,4,...`, process the interval `0<=i<r` when `r` is even and
`0<=i<r-1` when `r` is odd.  Pair its columns consecutively.  Note 1761
says every pair is a legal next pivot pair at the true specialization,
independently of all earlier choices.

After processing the `s`-th such interval, use the following odd-numbered
row only for its terminal interface.  Note 1760 gives at least `r-s`
nonzero adjacent starts there.  Since at most `floor(r/2)` pivot intervals
are processed, this number remains positive.  Choose one such pair and
never use any column of that odd row as a pivot.  Pivot labels and all
reserved interface labels are therefore literally disjoint.

This schedule eliminates

\[
 \left\lfloor{r\over2}\right\rfloor
 \bigl(r-(r\bmod2)\bigr)=\Theta(r^2)             \tag{2.1}
\]

columns, hence `Theta(r^2)` paired-jet depth.  All labels belong to the
one prescribed `r by r` grid.  The starts in the reserved rows are
adaptive because the roots of `R_s` decide which pairs are nonzero, but
the ambient universe and the pivot rows are fixed in advance.

Therefore the remaining obstruction is not ECT legality, column count, or
row width.  It is coefficient gluing after layer specialization.

## 3. The first unavoidable coefficient collision

A terminal high wedge in row `j`, before identifying layer variables, has
three channels

\[
 1,\quad U_j,\quad U_j^2.                      \tag{3.1}
\]

On the actual grid

\[
 U_j=\Theta^j,                                  \tag{3.2}
\]

so the channel digits `e_j=0,1,2` have scalar weight `j e_j`.  For rows
one and two, total scalar weight two already has two distinct allocations:

\[
 (e_1,e_2)=(2,0),\qquad(0,1).                  \tag{3.3}
\]

This collision is structural and independent of the selected starts,
the roots of `R_s`, and pivot legality.  Consequently no ordering by
ordinary `Theta` valuation can put the cross-row coefficient map into
strict block lower-triangular form.

In the alternating schedule of Section 2, layer two is a pivot row rather
than a reserved terminal row.  This does not remove (3.3): its degree-one
channel enters the next Schur transform, while the degree-two channel from
the retained layer-one interface is still present.  The collision concerns
the composed coefficient map, not only the list of terminal rows.

The two-allocation determinant (1.2) is the smallest possible
Cauchy--Binet cancellation.  With arbitrary nonzero local factors
`rho_1,rho_2`, it becomes

\[
 \det\begin{pmatrix}
 \rho_1&\rho_1U^2\\
 \rho_2&\rho_2V
 \end{pmatrix}
 =\rho_1\rho_2(V-U^2),                         \tag{3.4}
\]

so local nonvanishing does not help.  The two terms are individually
nonzero, have equal actual weight, and carry opposite determinant signs.
ECT controls evaluation at `Theta=b^alpha`; it does not control these
oriented coefficient slices.

## 4. Why `R_s` is not the missing state

The quotient polynomial of Note 1760,

\[
 F_S(x)=R_s(x)\prod_{\text{internal row edges}}(x-x_e),
 \qquad\deg R_s\le s-1,                         \tag{4.1}
\]

records which adjacent starts can kill the next terminal wedge.  It is an
`x`-boundary state.  It contains no label distinguishing the allocations
`(2,0)` and `(0,1)` in (3.3).  Multiplication by its nonzero values merely
changes `rho_1,rho_2` in (3.4).

Thus the bounded-degree Casoratian boundary state solves chart selection
but not diagonal coefficient specialization.  These are genuinely
different interfaces.

## 5. Audit of the adjacent bilinear-state proposal

There is a useful finite-state refinement.  Put

\[
 J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 M_S(x)=S(x)^tJ S(x+1)\operatorname {diag}(1,b). \tag{5.1}
\]

For a column parameter vector `v`, the adjacent transformed-column
determinant is `v^tM_S(x)v`; its symmetric part therefore contains the
three quadratic coefficients used by the terminal wedge.

Write a monic degree-one factor as

\[
 Q(x)=\begin{pmatrix}x+a&u\\v&x+d\end{pmatrix}. \tag{5.2}
\]

The exact transition kernel is

\[
 Q(x)^tJQ(x+1)=\lambda_Q(x)J+H_Q,              \tag{5.3}
\]

where

\[
 \lambda_Q=\det Q+x+{a+d\over2},\qquad
 H_Q=\begin{pmatrix}-v&(a-d)/2\\(a-d)/2&u\end{pmatrix}. \tag{5.4}
\]

Consequently, if

\[
 \Phi_S(E)=S(x)^tE S(x+1)\operatorname {diag}(1,b), \tag{5.5}
\]

then

\[
 M_{QS}=\lambda_QM_S+\Phi_S(H_Q).              \tag{5.6}
\]

In this symmetric/skew decomposition the second term is genuine leakage
and is not determined by `M_S`.
For the canonical factor annihilating adjacent effective weights `p,q`,

\[
 H_{p,q}={1\over p-q}
 \begin{pmatrix}pq&-(p+q)/2\\-(p+q)/2&1\end{pmatrix},
 \qquad \det H_{p,q}=-{1\over4},               \tag{5.7}
\]

and

\[
 (1,z)H_{p,q}(1,z)^t={(z-p)(z-q)\over p-q}.    \tag{5.8}
\]

Thus the *symmetric representative* of the leakage is full rank.  Moreover the three choices
`(p,q)=(0,1),(0,2),(1,2)` span the complete three-dimensional space of
symmetric `2 by 2` matrices.  A recurrence uniform in the pivot pair must
either retain the symmetric responses

\[
 \Phi_S(E_{11}),\quad
 \Phi_S(E_{12}+E_{21}),\quad
 \Phi_S(E_{22})                         \tag{5.9}
\]

in addition to `Phi_S(J)=M_S`, or use a more economical decomposition.
Note 1764 supplies exactly such a better decomposition: changing the
scalar multiple of `J` from `lambda_Q` to `(x-a)^2` makes the remaining
boundary matrix rank one.  Hence the full symmetric channel is not the
minimal state; the correct local enlargement is one separable boundary
tensor.  Since `Q(x)^tE Q(x+1)` is
`x`-dependent, a polynomial-in-`x` implementation must also retain its
degree filtration; the single quotient `R_s` is not enough.

Most importantly, neither (5.6) nor its rank-one regrouping removes the diagonal carry
kernel (3.3).  It keeps the two orientations available, which is necessary,
but a global proof must still show that the actual Hermite state avoids the
opposite-sign vector (5.3 below), or prove same-signness.  The bilinear
proposal therefore identifies a bounded local enlargement; it
does not yet produce the requested global scalar minor.

## 6. The precise additional state

Before diagonal specialization, after `s` positive layers, retain the
carry-resolved spaces

\[
 \mathcal C_{s,d}
 =\operatorname{span}\{e_{(e_1,\ldots,e_s)}:
 e_j\in\{0,1,2\},\ \sum_{j=1}^sje_j=d\}.       \tag{5.1}
\]

The diagonal map sends every basis vector in `C_{s,d}` to the same scalar
monomial `Theta^d`.  Its kernel on this fibre has dimension

\[
 \dim\mathcal C_{s,d}-1                         \tag{5.2}
\]

whenever the fibre is nonempty.  The first nonzero kernel is exactly

\[
 e_{(2,0)}-e_{(0,1)}.                           \tag{5.3}
\]

Across all fibres there are `3^s` refined channels but only

\[
 s(s+1)+1                                       \tag{5.4}
\]

scalar degrees `0,...,s(s+1)`.  Retaining the full tensor state is far too
large for an economic proof.  A successful theorem must therefore do one
of the following:

1. prove that the particular Hermite Cauchy--Binet vector avoids every
   carry kernel (5.2);
2. orient all tied allocations so that their nonzero contributions have
   the same sign;
3. find a smaller quotient of the carry state, of `O(r^2)` total size,
   on which diagonal specialization is injective for the selected charts.

Neither ECT nor the degree bound on `R_s` supplies any of these statements.
The exact missing state is therefore an oriented carry state, not another
scalar top cofactor.

## 7. Consequence for the proposed global minor

The rowwise construction proves the following substantial partial result:

\[
 \text{fixed grid}+\text{economic pivot depth}
 +\text{legal pivots}+\text{nonzero local wedges}.     \tag{6.1}
\]

It does not prove

\[
 \text{one scalar coefficient square minor is nonzero}. \tag{6.2}
\]

In particular, a proof cannot select disjoint ordinary degree windows,
because such windows already overlap at degree two.  It must explicitly
resolve the carry (3.3) or establish sign regularity for the actual Hermite
allocations.  Claiming a unique associated-graded main term without that
extra theorem would repeat the diagonal-specialization gap of Note 1734.

No global Schanuel consequence is claimed here.

## 8. Checker

`tools/check-cross-row-carry-obstruction.py` verifies the exact minimal
cancellation (1.2), the first carry fibre, the general refined-channel
and scalar-degree counts, the economic alternating-row ledger through
`r=80`, and the exact bilinear decomposition (5.3)--(5.8).  It also checks
that the canonical leakage matrices span the full symmetric channel.
