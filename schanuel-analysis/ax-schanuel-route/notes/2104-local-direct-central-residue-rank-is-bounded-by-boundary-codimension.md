# Note 2104. Local direct-central residue rank is bounded by boundary codimension

## 1. The universal local rank bound

Let \(p\) lie on \(r\) components of a normal-crossing boundary.  The
local logarithmic fundamental group is

\[
 \pi_1^{\log}\cong\mathbf Z^r.
\]

Let \(Z(\mathfrak u)\) be any central Tate quotient of the unipotent
monodromy Lie algebra.  Direct central residues define a linear map

\[
 \rho_{\rm cen}:\mathbf Q^r\longrightarrow Z(\mathfrak u),    \tag{1.1}
\]

whose matrix has the \(r\) local monodromy logarithms as columns.
Therefore

\[
 \boxed{\operatorname{rank}\rho_{\rm cen}\le r.}     \tag{1.2}
\]

This bound is independent of the dimension of the available Tate center.
A two-dimensional center does not yield two local residue directions at a
one-parameter boundary.

## 2. Direct residues are charged one-for-one

Suppose \(q\) independent quotient Tate residues are required by the
boundary incidence.  Equation (1.2) forces

\[
 q\le r.                                              \tag{2.1}
\]

Passing from the open base to the codimension-\(r\) boundary stratum costs
at least \(r\) analytic dimensions.  Hence local direct residues cannot
produce more central directions than the analytic boundary cost:

\[
 q-r\le0.                                             \tag{2.2}
\]

Even a hypothetical log-boundary Ax--Schanuel theorem cannot turn this
linear-algebra ledger into a positive net defect.  It may correctly count
the residue orbit, but the nilpotent-cone rank is already bounded by the
number of logarithmic parameters.

In particular the desired local pattern

\[
 q=2,\qquad r=1                                      \tag{2.3}
\]

is impossible for direct central monodromy.

## 3. The diagonal collision on a closed curve has zero quotient residue

Let \(C\) be a smooth projective curve and let \(q\) approach a fixed point
\(p\).  A meridian around the diagonal in the moving-point configuration
is the boundary loop of \(C\setminus\{p\}\).  In the two-step surface-group
quotient, this loop is the product of handle commutators and has class

\[
 \omega=\sum_{i=1}^g a_i\wedge b_i
 \quad\text{in }\Gamma_2/\Gamma_3.                   \tag{3.1}
\]

But the weight \(-2\) part of the closed-curve path torsor is

\[
 \operatorname{Gr}_{-2}^W\mathfrak p(C)
 =\Lambda^2H/\langle\omega\rangle.                   \tag{3.2}
\]

Therefore the diagonal meridian has class

\[
 \boxed{[\omega]=0}                                  \tag{3.3}
\]

in the relevant quotient.  This topological calculation is the monodromy
counterpart of Note 2094's vanishing holomorphic first jet at the double
origin.

## 4. Punctured curves provide Tate residues, but no surplus

For an open curve

\[
 U=C\setminus\{p_1,\ldots,p_s\},
\]

the puncture loops provide weight \(-2\) Tate classes with one relation

\[
 \delta_1+\cdots+\delta_s=0.                          \tag{4.1}
\]

Thus the boundary Tate space can have dimension \(s-1\).  A moving point
approaching one puncture \(p_j\), however, has only one local meridian and
produces only the single residue vector \(\delta_j\).

To obtain two independent puncture residues locally, two independent
boundary parameters are needed.  Then \(r\ge2\), exactly matching (1.2).
Forcing two moving points to approach two punctures along one common
parameter gives only one monodromy generator and therefore one vector in
the two-dimensional Tate space.

## 5. Combination with the Heisenberg no-go

Notes 2102 and 2104 exhaust the two ways a two-step local boundary could
create central directions.

1. A commutator of local meridians is zero because the meridians commute.
2. Direct central residues have rank at most the number of boundary
   parameters.

Hence no purely local normal-crossing degeneration of a weight
\(0,-1,-2\) path/biextension variation can create an uncharged central
direction.  Multilevel theta lifting can rearrange or repeat these
directions but cannot violate either bound.

## 6. Consequence for the Schanuel route

The surviving source must be global:

* a nonabelian moving-point/configuration-space monodromy group can have
  commutators not visible in the local abelian cone;
* the hypothetical Schanuel relation must then propagate to at least two
  independent algebraic incidences along a positive-dimensional open
  analytic family, as required by Note 2100;
* ordinary Gao--Klingler mixed Ax--Schanuel can be applied on that open
  global base, so LBAS is no longer needed if the propagation is achieved
  before taking the boundary.

This leaves a sharper target than BPR:

> **Global paired return (GPR).** On a global pointed-curve or
> configuration-space VMHS with nonabelian two-step monodromy, construct
> two algebraically independent returns of the minimal exponential
> relation along one positive-dimensional analytic branch, while the
> quotient central commutator remains nonzero modulo the old excess line.

The two returns supply the uncharged equations demanded by Note 2100; the
global commutator supplies Note 2085's quotient residual.

## 7. Verification

Run:

    python tools/check-note2104-local-central-rank.py

The checker exhausts the rank bound for finite matrices, verifies the
one-parameter two-center impossibility, and checks that the total
polarization vector vanishes in its quotient.
