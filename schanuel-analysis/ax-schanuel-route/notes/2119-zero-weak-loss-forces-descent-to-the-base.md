# Note 2119. Zero weak loss forces descent to the base

## 1. Period torsor input

For an admissible graded-polarizable integral VMHS on an algebraic base
\(S\), Bakker--Tsimerman construct an algebraic flat torsor

\[
 \pi:\Omega_{\mathbb V}\longrightarrow S             \tag{1.1}
\]

for the full algebraic monodromy group \(G_{\rm full}\).  Their Lemma 2.7
states that the group acts simply transitively on the fibers, and
Corollary 2.9 identifies containment in a proper weak Mumford--Tate
subvariety with a strict drop of algebraic monodromy after restriction.

This makes the case \(w=0\) more rigid than the earlier dimension ledger
alone suggests.

## 2. Zero-loss descent lemma

Let \(D\subset S\) be an irreducible divisor and let
\(U\) be an analytic subset of the horizontal leaf \(\Sigma_{\mathbb V}\)
which projects dominantly to \(D\).  Let \(W\subset\Omega_{\mathbb V}\) be
an irreducible algebraic subvariety containing \(U\).

Assume that the connected algebraic monodromy group of
\(\mathbb V|_D\) is the full connected group \(G\).  Analytic continuation
of \(U\) around loops in a dense open of \(D\) preserves \(W\), up to
permuting finitely many irreducible components.  A finite-index subgroup
therefore stabilizes \(W\).  Its Zariski closure still contains \(G\), so

\[
 G\cdot W=W                                           \tag{2.1}
\]

over the generic point of \(D\).

A \(G\)-invariant closed subvariety of a \(G\)-torsor descends by fpqc
descent.  Hence, near the generic point of \(D\),

\[
 W=\pi^{-1}(B)                                       \tag{2.2}
\]

for an algebraic subvariety \(B\subset S\).  Since \(U\) dominates \(D\),
\(B\) contains \(D\).  Therefore

\[
\boxed{\operatorname{codim}_{\Omega_{\mathbb V},\,\eta_D}W\le1.} \tag{2.3}
\]

In particular, a codimension-two incidence sharing exactly the divisor
\(D\) cannot have zero weak-orbit loss.

## 3. Local conormal form

At a smooth generic point of \(D=(F=0)\), every base equation vanishing on
\(D\) is divisible by \(F\).  If two descended equations are

\[
 q_1=Fh_1,\qquad q_2=Fh_2,                            \tag{3.1}
\]

then on \(D\)

\[
 dq_1=h_1\,dF,\qquad dq_2=h_2\,dF.                   \tag{3.2}
\]

Their conormals have rank at most one.  Counting the two displayed
equations as ambient codimension two would ignore the component and the
scheme-theoretic local height; the actual local codimension is one.

This is the torsor-level version of the principal-ideal obstruction from
Note 2107.

## 4. Consequence for the defect ledger

The minimal TAGPRE ledger

\[
 (a,r,w)=(2,1,0)                                     \tag{4.1}
\]

is therefore impossible for a Hodge-generic divisor for a purely
algebraic reason once full restricted monodromy is assumed.  This is
consistent with, but more elementary than, invoking Proposition 5.5 in
this zero-loss special case.

The search must allow a controlled monodromy drop.  The next numerical
ledger capable of one positive unit is

\[
\boxed{(a,r,w)=(3,1,1),\qquad a-r-w=1.}              \tag{4.2}
\]

More generally one needs

\[
 a\ge r+w+1.                                         \tag{4.3}
\]

Ordinary normal-function zeros fail because each independent equation
costs at least one weak direction.  A viable construction must instead
produce more algebraic conormals than the monodromy codimension they force.
This is the revised target:

> **Amplified transverse period propagation (ATPP).**  
> Construct, from the hypothetical logarithm relation, an incidence with
> \(a-r-w\ge1\), allowing \(w>0\), such that the projection is not contained
> in any weak Mumford--Tate locus of codimension \(w+1\) or larger.

The smallest unexplored case is three ambient equations sharing one
analytic divisor while losing exactly one monodromy direction.

## 5. Source boundary

The torsor and monodromy statements used above are Lemma 2.7 and
Corollary 2.9 of Bakker--Tsimerman, *Functional Transcendence of Periods
and the Geometric André--Grothendieck Period Conjecture*.  Proposition 5.5
is the balanced-twisting closure theorem to be applied once ATPP is
constructed.

Run: python tools/check-note2119-zero-loss-descent.py
