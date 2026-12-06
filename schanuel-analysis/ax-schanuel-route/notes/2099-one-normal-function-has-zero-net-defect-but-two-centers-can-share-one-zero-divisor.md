# Note 2099. One normal function has zero net defect, but two centers can share one zero divisor

## 1. The single-twist proposal has \(a=r=1\)

Start from a Kummer pair on a local analytic base \(U\),

\[
 Z=e^{T_0},                                           \tag{1.1}
\]

and an admissible scalar normal function \(\nu\) with

\[
 \nu(h)=0,\qquad d\nu_h\ne0.                         \tag{1.2}
\]

The marked twist is

\[
 T=T_0+\nu.                                           \tag{1.3}
\]

The old algebraic toric coordinate \(Z\) is retained.  Inside the combined
exponential/period graph, matching the twisted additive lift to the old
toric coordinate is equivalent to

\[
 e^T=Z
 \quad\Longleftrightarrow\quad
 e^\nu=1.                                             \tag{1.4}
\]

After shrinking \(U\) around \(h\), the exponential is injective near
\(\nu=0\), so (1.4) is exactly

\[
 \nu=0.                                               \tag{1.5}
\]

Because \(d\nu_h\ne0\), the holomorphic implicit-function theorem makes
this a smooth analytic divisor.  The toric matching is one algebraic
equation and it cuts one analytic dimension:

\[
 a=1,\qquad r=1.                                      \tag{1.6}
\]

With no weak-special loss, \(w=0\), Note 2098 gives

\[
 \boxed{\kappa=a-r-w=0.}                              \tag{1.7}
\]

Thus the two conditions formerly viewed as favorable,
\(\nu(h)=0\) and \(d\nu_h\ne0\), prove that the single twist consumes its
only algebraic equation by cutting the analytic germ.  Mixed
Ax--Schanuel does not rescue Note 2091's single-normal-function mechanism.

If \(d\nu_h=0\), the analytic cut can have higher multiplicity but still
has codimension one unless \(\nu\) vanishes identically.  If \(\nu\)
vanishes identically, the residual is zero.  Neither case gives a positive
net coupling.

## 2. The minimal winning ledger has two equations and one analytic cut

Now suppose the mixed variation has two rational Tate centers and two
toric matching equations.  Let their scalar normal coordinates be
\(\nu_1,\nu_2\).  Assume locally

\[
 \nu_1=u f_1,\qquad \nu_2=u f_2,\qquad
 f_1(h)f_2(h)\ne0,                                   \tag{2.1}
\]

for one smooth local parameter \(u\).  The two matching equations restrict
on the analytic period graph to

\[
 e^{\nu_1}=1,\qquad e^{\nu_2}=1,                     \tag{2.2}
\]

and hence, near \(h\), to the single reduced analytic divisor

\[
 u=0.                                                 \tag{2.3}
\]

If the two toric equations are algebraically independent in the ambient
Zariski closure, but their pullbacks share (2.3), then

\[
 a=2,\qquad r=1.                                      \tag{2.4}
\]

If the connected algebraic monodromy still moves both Tate centers, the
weak Mumford--Tate orbit loses no dimension:

\[
 w=0.                                                 \tag{2.5}
\]

Therefore

\[
 \boxed{\kappa=2-1-0=1.}                             \tag{2.6}
\]

When the uncoupled factors have zero Ax--Schanuel slack, Note 2098 gives

\[
 \delta_{\rm coupled}=-1,
\]

which is impossible.  This is the first dimensionally viable mixed-period
architecture found in the route.

## 3. All three conditions are necessary

The one-unit gain disappears in each of the following cases.

### 3.1 Transverse zero divisors

If \(d\nu_1,d\nu_2\) are independent on the base, the common zero locus has
analytic codimension two:

\[
 (a,r,w)=(2,2,0),\qquad\kappa=0.                     \tag{3.1}
\]

### 3.2 Algebraically dependent matching equations

If the second ambient matching equation follows algebraically from the
first, then \(a=1\) although the common zero divisor has \(r=1\):

\[
 (a,r,w)=(1,1,0),\qquad\kappa=0.                     \tag{3.2}
\]

### 3.3 Monodromy collapses to one central direction

If the two equations are ambient-independent and share one divisor, but
the connected monodromy orbit retains only their diagonal combination,
then \(w=1\):

\[
 (a,r,w)=(2,1,1),\qquad\kappa=0.                     \tag{3.3}
\]

Hence a pair \(\nu_2=c\nu_1\) with a globally fixed rational scalar does
not work: it normally collapses either the algebraic incidence or the weak
orbit.

## 4. Geometric interpretation

The two-center construction requires a deliberate mismatch:

* locally on the base, both normal functions have the same reduced zero
  divisor, so only one analytic parameter is lost;
* algebraically in the ambient mixed-period space, the two toric matching
  equations remain independent;
* globally in monodromy, two independent central commutators survive.

This is possible only if the local proportionality of the two first jets
does not extend to a global rational relation between the two extension
classes.  A second loop or a second degeneration level can keep the global
monodromy rank two even though the selected boundary divisor supplies only
one local normal parameter.

This explains the precise role of the earlier constructions:

1. Note 2087's two-loop Heisenberg degeneration is needed for two central
   monodromy directions;
2. Note 2092's split genus-three Jacobian supplies two rational Tate target
   lines;
3. the selected one-parameter boundary must make their two normal sections
   vanish on the same divisor;
4. Note 2085 guarantees that the surviving quotient center enters the
   second excess conormal with nonzero coefficient.

## 5. Paired residual incidence

The new minimal sufficient input is the following.

> **Paired residual incidence (PRI).** On one admissible same-base mixed
> variation, construct two algebraically independent Tate matching
> equations whose pullbacks to the period graph have the same smooth
> reduced zero divisor, while the connected algebraic monodromy acts in two
> independent central directions.  The quotient of their ambient conormals
> modulo the old excess line must map nontrivially to \(E/L\).

PRI gives \((a,r,w)=(2,1,0)\), hence one unit of negative
Ax--Schanuel slack.  It is strictly stronger than producing one normal
function with a nonzero infinitesimal invariant, but it is also much more
concrete than the previous RAP formulation: one must verify two ambient
equations, one common reduced divisor, and a rank-two monodromy matrix.

## 6. Next explicit model

The first model to test is a two-level degeneration of a genus-three curve
whose Jacobian is isogenous to \(E_1\times E_2\times E_3\).  Project two
path-biextension classes to the two Tate lines

\[
 \mathbf Q(\omega_1-\omega_3),\qquad
 \mathbf Q(\omega_2-\omega_3).                       \tag{6.1}
\]

Choose one collision parameter \(u=p-q\) so both projected path classes
vanish at \(u=0\).  A second vanishing-cycle loop must then be shown to give
rank two on the two projected central residues.  The exact test is the
nonvanishing of the \(2\times2\) residue determinant, together with
equality of the two local zero ideals.

## 7. Verification

Run:

    python tools/check-note2099-paired-residual-incidence.py

The checker verifies the net-defect cases and a local formal model with two
ambient equations sharing one reduced divisor but carrying a rank-two
global residue matrix.
