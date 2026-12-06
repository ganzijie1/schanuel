# Note 2102. Normal-crossing boundary loops cannot generate the Heisenberg center by commutator

## 1. Local boundary monodromy is abelian

Let \((\bar S,D)\) be log smooth and let \(p\) lie on \(r\) components of
the normal-crossing divisor.  A small punctured neighborhood is

\[
 (\Delta^*)^r\times\Delta^{n-r}.
\]

Its local fundamental group is

\[
 \pi_1((\Delta^*)^r)=\mathbf Z^r.                    \tag{1.1}
\]

Therefore the local monodromy transformations \(T_1,\ldots,T_r\) commute.
After a finite cover they are unipotent, and their logarithms also commute:

\[
 [N_i,N_j]=0.                                        \tag{1.2}
\]

This constraint is part of the nilpotent-orbit setup; increasing the level,
taking a ramified cover, or repeating a theta lift does not remove it.

## 2. The Heisenberg determinant is forced to vanish

Consider the three-dimensional Heisenberg Lie algebra

\[
 [X,Y]=Z,\qquad [X,Z]=[Y,Z]=0.                       \tag{2.1}
\]

Write two local monodromy logarithms as

\[
 N_i=a_iX+b_iY+c_iZ.
\]

Then

\[
 \boxed{
 [N_1,N_2]=(a_1b_2-a_2b_1)Z.}                       \tag{2.2}
\]

Combining (1.2) and (2.2) gives

\[
 \boxed{
 \det\begin{pmatrix}a_1&b_1\\a_2&b_2\end{pmatrix}=0.} \tag{2.3}
\]

Thus two normal-crossing meridians cannot generate a nonzero Heisenberg
center by commutator.  Their projections to the noncentral quotient span
at most one direction.

## 3. Consequence for the proposed multilevel theta boundary

Notes 2087--2088 use the certificate

\[
 [N_{a_1},N_{a_2}]=Z_{\rm new}\ne0                  \tag{3.1}
\]

modulo the old center.  Equation (3.1) is legitimate for two global loops
in the fundamental group of a curve or moving-point configuration space.
It cannot be realized by two local meridians around components of one
normal-crossing degeneration.

Hence a “second theta level” does not create (3.1) merely by adding a
second boundary coordinate.  The local nilpotent cone is abelian, no
matter how complicated the global monodromy group is.

## 4. What remains possible

The no-go concerns commutator-generated central residue.  It does not rule
out two other sources.

### 4.1 Direct central logarithms

If the full two-step Lie algebra has a center of dimension at least two,
commuting local monodromy logarithms can have independent central
components:

\[
 N_1=X+C_1,\qquad N_2=\lambda X+C_2,\qquad
 C_1,C_2\in Z(\mathfrak u).                           \tag{4.1}
\]

They commute when the noncentral projections are proportional, while
\(C_1,C_2\) may be independent.  Such directions are direct Tate
residues, not Heisenberg commutators.  Their geometric realization and
their quotient class in \(E/L\) must be proved separately.

### 4.2 Global nonabelian loops

On a punctured curve, braid group, or moving-point configuration space,
two global loops need not commute.  Their path-torsor monodromy can have
the nonzero commutator (3.1).  Gao--Klingler's ordinary mixed
Ax--Schanuel theorem can see the connected algebraic monodromy of that
open global base.

The unresolved problem is then to propagate the marked exponential
incidence along a positive-dimensional analytic subset of the open base.
A boundary value at one cusp does not achieve this propagation.

## 5. Revised boundary target

The local LBAS strategy of Note 2101 cannot use a Heisenberg commutator of
normal-crossing meridians.  Its residue term must instead be one of:

1. a direct central logarithmic residue surviving modulo the old Tate
   line; or
2. the specialization of a global nonabelian monodromy class, together
   with a theorem transporting the global class into the boundary
   logarithmic conormal without replacing it by commuting local
   nilpotents.

The first option is algebraically simpler.  On the two-dimensional Tate
center of Note 2092, write the direct central residue matrix

\[
 C=(c_{ij})\in M_{2\times r}(\mathbf Q).              \tag{5.1}
\]

After quotienting the old line, the minimum condition is

\[
 \operatorname{rank}C=2
\quad\text{before quotient, and}\quad
 \operatorname{rank}(\bar C)=1
\quad\text{after quotient}.                          \tag{5.2}
\]

This rank must come from genuine central monodromy entries, not from a
nonzero determinant of the noncentral \((a_i,b_i)\)-matrix, which (2.3)
forbids.

## 6. Verification

Run:

    python tools/check-note2102-normal-crossing-heisenberg.py

The checker verifies the commutator determinant, the rank-one
noncentral projection forced by local commutativity, ramified-cover
invariance, and the independent direct-center exception.
