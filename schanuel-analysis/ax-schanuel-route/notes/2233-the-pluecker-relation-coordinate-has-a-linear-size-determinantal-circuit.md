# Note 2233. The Pluecker relation coordinate has a linear-size determinantal circuit

## 1. Why the complete Veronese packet is wasteful

The relation coordinate \(\mathcal R_N\) of Note 2232 is homogeneous of
large degree in the Pluecker variables. Embedding it in the complete
Veronese space would introduce roughly a power of \(N\) coordinates,
while its normalized analytic error improves only exponentially in
\(N\). No complete monomial packet is needed: \(\mathcal R_N\) has a
sparse arithmetic construction.

## 2. A width-two branching program for the logarithm kernel

Write

\[
 \Lambda_N(D,V)=\sum_{j=1}^Na_jD^jV^{N-j},
 \qquad a_j=\frac{(-1)^{j+1}}j.                    \tag{2.1}
\]

There is a layered algebraic branching program with two states and
\(N\) layers whose path sum is (2.1). Start with an edge of weight \(D\)
in the first state. At layer \(j+1\), either remain in that state with
weight \(D\), or move to the second state with weight \(a_jV\); once in
the second state, remain there with weight \(V\). At the final layer,
accept the first state with weight \(a_N\) and the second with weight one.

The path that changes state after \(j\) copies of \(D\) contributes
\(a_jD^jV^{N-j}\). The program has \(O(N)\) vertices and edges.

Algebraic branching programs are closed under sums and products with
additive size, by parallel composition and concatenation. Since \(P\) is
fixed, equations (3.1)--(3.3) of Note 2232 therefore give an algebraic
branching program for \(\mathcal R_{\mathbf N}\) of size

\[
 O_P\left(\sum_iN_i\right).                         \tag{2.2}
\]

The lcm and coefficient denominators may be cleared on its edges.

## 3. Exact determinantal representation and its sign

Let an acyclic algebraic branching program have weighted adjacency matrix
\(A\), ordered topologically, source \(s\), and sink \(t\). Then \(A\)
is strictly upper triangular,

\[
 (I-A)^{-1}=I+A+A^2+\cdots,qquad \det(I-A)=1,      \tag{3.1}
\]

and the \((s,t)\)-entry of the inverse is the path sum \(F\). Form

\[
 \mathcal D_F=
 \begin{pmatrix}
 I-A&e_t\\
 e_s^{\mathsf T}&0
 \end{pmatrix}.                                    \tag{3.2}
\]

The Schur complement gives the exact signed identity

\[
 \boxed{\det\mathcal D_F=-F.}                       \tag{3.3}
\]

Thus \(\mathcal R_{\mathbf N}\) has a determinant of size
\(O_P(\sum_iN_i)\), with no
uncontrolled column-order sign. Multiplying one declared row by \(-1\)
changes (3.3) to \(+F\) if desired.

This is substantially smaller than the complete Pluecker--Veronese
representation and keeps the analytic gain per auxiliary dimension at a
constant scale as \(N\) grows.

## 4. Coupling requirement

Equation (3.3) alone is not yet the global contradiction: a standalone
algebraic determinant is subject to the product-formula repayment of
Note 2223. The matrix \(\mathcal D_{\mathcal R_N}\) must be installed as
a bordered Schur-complement gadget sharing its variables \(U_i,V_i,D_i\)
with the reference center minor.

The next gate, sparse Pluecker circuit gluing (SPCG), asks for a square
bordered matrix \(\mathcal M_H\) such that:

1. its bulk block is a nonzero selected reference minor;
2. its border is the linear-size gadget (3.2), with each Pluecker input
   realized by the corresponding \(2\times2\) compound coordinate;
3. the Schur complement is the relation coordinate (3.3), without
   dividing by the bulk determinant;
4. at each embedding, the fixed-step basis of Note 2231 makes a positive
   density of the bordered rows satisfy (3.5) of Note 2232;
5. all finite-place content and the completion determinant have cost
   strictly below the combined labelled-collision and relation gains.

Items 1--3 are algebraic/determinantal. Item 4 is the all-embedding
occupancy statement. Item 5 is the remaining numerical ledger.

## 5. Verification

Run `python tools/check-note2233-abp-determinant.py`.
