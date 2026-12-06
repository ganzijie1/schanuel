# Note 2100. Zero-locus algebraicity forces normal-function centers out of the weak orbit

## 1. Correction to the conditional PRI model

Note 2099 identifies the formal winning ledger

\[
 (a,r,w)=(2,1,0).                                    \tag{1.1}
\]

The local algebra in that note is correct, but an honest admissible normal
function cannot keep \(w=0\) on a component of its zero locus.

The missing input is the zero-locus theorem of Brosnan--Pearlstein:

> If \(S\) is a smooth complex algebraic variety and \(\nu\) is an
> admissible normal function on \(S\), then its zero locus is an algebraic
> subvariety of \(S\).

Thus a common analytic zero divisor of admissible normal functions is not
Zariski dense in the original base.  Gao--Klingler's weak Mumford--Tate
domain must be computed using the connected algebraic monodromy over that
algebraic divisor itself.

## 2. Vanishing means splitting on the restricted variation

An admissible normal function is an extension

\[
 0\longrightarrow\mathbb H
 \longrightarrow\mathbb V
 \longrightarrow\mathbf Z(0)
 \longrightarrow0.                                  \tag{2.1}
\]

Its value at a point is the corresponding extension class in the
intermediate Jacobian.  If \(\nu\) vanishes identically on an irreducible
algebraic subvariety \(D\), then (2.1) restricted to \(D\) has the zero
normal section.  Equivalently, it splits as an admissible variation over
\(D\).

Consequently the connected monodromy group over \(D\) fixes the splitting.
The unipotent extension direction moved by \(\nu\) on the ambient base is
absent from its orbit over \(D\).

For \(q\) independent normal-function extension directions which all split
on \(D\), the weak-domain codimension satisfies

\[
 w\ge q.                                              \tag{2.2}
\]

Here independence means that the \(q\) extension directions are independent
in the ambient unipotent radical and that their splittings impose \(q\)
independent stabilizer conditions.

## 3. Exact net-defect bound for common zero loci

Suppose \(q\) ambient-independent zero equations have a common irreducible
component \(D\) of analytic codimension \(r\ge1\).  Their algebraic
codimension satisfies

\[
 a\le q,                                              \tag{3.1}
\]

while (2.2) gives \(w\ge q\).  Hence Note 2098's net coupling obeys

\[
 \boxed{
 \kappa=a-r-w\le q-r-q=-r<0.}                        \tag{3.2}
\]

For the two-center common-divisor proposal,

\[
 a=2,\qquad r=1,\qquad w\ge2,
\]

and therefore

\[
 \boxed{\kappa\le-1.}                                \tag{3.3}
\]

The common zero divisor makes the Ax--Schanuel slack larger rather than
smaller.  The rank-two global monodromy of the original variation is
irrelevant: the theorem uses monodromy after restriction to the Zariski
closure of the coupled base projection.

## 4. Torsion matching does not evade the argument

The matching equation may be

\[
 e^\nu=1
\]

rather than \(\nu=0\).  Locally near the identity these are the same.
More generally, on a component where \(\nu\) is a torsion section, a finite
multiplication kills that torsion.  With rational coefficients the
restricted extension again splits, and the corresponding unipotent orbit
direction is lost.  Finite level structure does not restore \(w=0\).

## 5. Cost of repairing the loss with external incidences

Suppose \(m\) additional algebraic equations come from outside the normal
functions, for example from propagated copies of the hypothetical
exponential relation.  Assume optimistically that these equations cost no
additional analytic dimension and no weak-special dimension.  Then

\[
 \kappa_{\rm total}\le m-r.                           \tag{5.1}
\]

To get a strict one-unit Ax--Schanuel violation one needs

\[
 \boxed{m\ge r+1.}                                   \tag{5.2}
\]

For a common divisor \(r=1\), at least two genuinely external, independent,
uncharged algebraic incidences are required.  One normal-function zero plus
one returned copy of the original relation only reaches the equality wall.

This recovers, from mixed-period geometry, the repeated-return obstruction
seen earlier in the finite-weight program: one algebraic return pays for
the zero-locus restriction; a second return is needed for a net defect.

## 6. Surviving boundary architecture

The zero-locus theorem does not rule out a boundary logarithmic residue.
At a boundary component, a normalized limiting value can equal the marked
identity while the logarithmic extension residue remains nonzero.  The
restricted limiting object then need not be a split admissible extension
on the open stratum.

The surviving target is therefore not PRI by ordinary zeros, but:

> **Boundary paired residue (BPR).** Construct a same-base limiting mixed
> Hodge variation with two algebraic boundary matching equations whose
> normalized values share one boundary parameter, while at least one
> quotient Tate residue remains nonzero in the connected logarithmic
> monodromy orbit.  The matching must arise from at least two external
> incidences or otherwise have net coupling \(a-r-w\ge1\).

This returns the program to the multilevel theta/Heisenberg boundary of
Notes 2087--2090.  Ordinary holomorphic normal-function zeros and diagonal
path sections are now excluded; nonzero logarithmic residues are essential.

## 7. References

* P. Brosnan and G. Pearlstein, *On the algebraicity of the zero locus of
  an admissible normal function*, Compos. Math. 149 (2013), 1913--1962,
  arXiv:0910.0628.
* Z. Gao and B. Klingler, *The Ax--Schanuel conjecture for variations of
  mixed Hodge structures*, Math. Ann. 388 (2024), 3847--3895.

## 8. Verification

Run:

    python tools/check-note2100-zero-locus-weak-orbit-loss.py

The checker audits the rank-\(q\) weak-orbit loss, the common-divisor case,
and the minimum number of external uncharged incidences.
