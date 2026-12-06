# Note 2005. Unbounded degree forces marked-envelope compression rather than cycle compression

## 1. The question after Note 1996

Let

\[
 P=(a,e^a),\qquad V=\operatorname {Loc}_{\overline{\mathbf Q}}(P),
 \qquad \dim V=n-1,
\]

and put (V_m=[m]V).  Note 1847 proves, in a fixed projective product
compactification (X),

\[
 \deg V_m=\Theta(m^\kappa),\qquad
 \kappa=\dim\overline{\pi_T(V)}-\dim\operatorname {Stab}_T(V). \tag{1.1}
\]

Note 1996's Chow-curve argument applies when infinitely many complete
cycles (V_m) occur in one finite-type curve family of ((n-1))-cycles.
This note treats the complementary case

\[
                              \kappa>0.                \tag{1.2}
\]

The conclusion is strict: changing from Chow to Hilbert, normalized Chow,
logarithmic or tropical compactifications, or a finite-type Rees family
cannot retain the complete supports (V_m).  The smallest surviving
interface retains only the marked orbit points ([m]P).

## 2. Finite-type component-degree bound

### Theorem 2.1

Let (X) be projective over a field (k), with a fixed ample line bundle
(L).  Let (S) be a finite-type (k)-scheme and

\[
                         \mathcal Z\subset X\times S   \tag{2.1}
\]

a closed subscheme.  Fix (d\ge0).  There is a constant
(D(\mathcal Z,L)) such that every (d)-dimensional irreducible component
of every fibre (mathcal Z_s) has (L)-degree at most (D).

### Proof

The projective morphism (mathcal Z\to S) and its structure sheaf admit
a finite flattening stratification of the noetherian base.  On each
stratum the fibre Hilbert polynomial is constant.  Since there are only
finitely many strata, the leading coefficients of all (d)-dimensional
fibre Hilbert polynomials belong to a finite set.

The leading (d)-dimensional coefficient is the sum, with positive
scheme-theoretic multiplicities, of the (L)-degrees of the
(d)-dimensional irreducible components.  Each such component degree is
therefore bounded by the maximum total degree among the finitely many
Hilbert polynomials.  This proves the theorem.  \(\square\)

The same statement holds for a finite-type algebraic stack after pulling
back to one finite-type smooth presentation.  It is independent of
flatness of the original family; flattening is part of the proof.

### Corollary 2.2 (strict cycle-compression no-go)

Assume (dim V_m=d=n-1) and (deg V_m\to\infty) on every unbounded
subsequence.  There do not exist a finite-type (S), a closed family
(mathcal Z\subset X\times S) with fibres of dimension at most (d),
and infinitely many pairs ((m,s_m)) such that

\[
                              V_m\subseteq\mathcal Z_{s_m}. \tag{2.2}
\]

Indeed, an irreducible (d)-fold contained in a fibre of dimension at
most (d) is an irreducible component of that fibre.  Theorem 2.1 bounds
its degree, contradicting (1.1).

Thus ACCC with complete cycle containment is not merely unproved in the
positive-growth branch: it is impossible for every finite-type proper
parameter space.

## 3. Consequences for the proposed replacements

### 3.1 Hilbert schemes across degrees

The full Hilbert parameter space is the disjoint union over Hilbert
polynomials.  A finite-type curve is quasi-compact, so any morphism from it
to this disjoint union meets only finitely many open-and-closed components.
It therefore sees only finitely many Hilbert polynomials and bounded
degree.  Passing to "Hilbert across all degrees" replaces the desired
finite-type curve by an infinite-type object and loses the dimension
bound needed in Note 1996.

### 3.2 Normalized Chow and numerical cycle classes

Dividing a Chow form, degree vector, current, or tropical weight by its
degree can produce a compact numerical limit.  It cannot carry a
finite-type universal support family: if it did, pulling back that family
would contradict Corollary 2.2.

The loss is visible in the elementary torus family

\[
                  C_m:\ y=x^m\subset\mathbf G_m^2.    \tag{3.1}
\]

Its closure in ((\mathbf P^1)^2) has bidegree ((m,1)), whose normalized
ray converges to one boundary point.  Nevertheless

\[
                         \overline{\bigcup_{m\ge1}C_m}^{\rm Zar}
                         =\mathbf G_m^2.               \tag{3.2}
\]

To prove (3.2), write a Laurent polynomial as
(F=\sum c_{ij}x^iy^j).  For every sufficiently large (m), the exponents
(i+mj) attached to its finite support are distinct.  Hence
(F(x,x^m)=0) forces all (c_{ij}=0).  A zero-dimensional normalized
degree limit has therefore forgotten a two-dimensional support envelope.

The same example applies to projectivized tropical slopes: convergence of
weighted fans is not an algebraic incidence statement about the original
cycles.

### 3.3 Logarithmic compactification

A fixed log compactification may make boundary intersections and scaled
tropical classes well behaved, but the closures of (V_m) are still
projective subschemes of one fixed (X).  Any finite-type log family with
their complete supports is subject to Theorem 2.1.  Allowing the fan or
log modification to grow with (m) produces an infinite tower, not one
finite-type curve whose universal incidence has dimension (n).

### 3.4 Jet and Rees degeneration

A projective finite-type Rees family is covered by Theorem 2.1; if flat,
its Hilbert polynomial is constant even before stratification.  Therefore
it cannot have the (V_m) as full equal-dimensional fibres or components.
Fixed-order jets may live in one finite-dimensional space, but they do not
recover the supports.  Growing jet order again leaves finite type.  Thus a
jet/Rees construction can help only if it proves a marked incidence lemma
of Section 5, not by silently identifying its limit with the full (V_m).

### 3.5 Dynamical canonical height

Canonical height is support-sensitive arithmetically but is not a
parameter space.  Note 1864 proves under no ACE

\[
 \frac{h([m]B)}{m\deg([m]B)}\longrightarrow c_B>0.    \tag{3.3}
\]

So normalization gives a nonzero scalar limit while both degree and Chow
height escape.  It provides no universal incidence.  A
standard-exponential theorem forcing (c_B=0) would imply that (B) is a
torsion coset and hence give ACE; this is precisely the still-open height
upper bound, not an alternative derivation of Chow compression.

## 4. Why changing polarization does not evade the theorem

One may choose an (m)-dependent polarization that divides the apparent
degree growth.  Such a choice no longer defines degrees in one fixed
projective target.  To feed Note 1996, all supports must map to one
finite-type incidence (mathcal Z\subset X\times S).  Pulling back any
fixed ample line bundle on that (X) restores Theorem 2.1.  If the maps
to (X), the fan, or the polarization vary with (m), an additional
finite-type bounded-complexity theorem is required; without it there is no
dimension-(n) image to compare with the orbit closure.

## 5. The smallest surviving lemma

**Correction (Note 2006).**  MEC is not a surviving existence target in
the no-character branch.  Skolem--Mahler--Lech plus the nonperiodic orbit
calculation shows that every infinite subsequence of marked points has
closure (A_a\times\mathbf G_m^n), of dimension (n+1+\rho).  Since the
total image of an MEC family has dimension at most (n), MEC forces a
period character and hence ACE.  Proposition 5.1 below remains true, but
its alternative can be sharpened to the period-character branch alone.

The proof of Note 1996 never actually uses containment of the complete
(V_m); it uses only the marked points ([m]P).  This gives the exact
replacement.

> **Marked-envelope compression (MEC).**  There are a finite-type
> irreducible algebraic curve (C/\overline{\mathbf Q}), a closed
> 
> \[
> \mathcal E\subset C\times
> (\mathbf G_a^n\times\mathbf G_m^n)                  \tag{5.1}
> \]
> 
> whose fibres have dimension at most (n-1), and infinitely many
> distinct positive integers (m) and points (c_m\in C(\mathbf C))
> such that
> 
> \[
>                              [m]P\in\mathcal E_{c_m}. \tag{5.2}
> \]

### Proposition 5.1

MEC implies either a period character (hence ACE) or
([a]\in\mathbf P^{n-1}(\overline{\mathbf Q})).

### Proof

Let \(W\) be the closure of the image of \(\mathcal E\).  Fibre dimension
gives

\[
                              \dim W\le(n-1)+1=n.       \tag{5.3}
\]

It contains ([m]P) for infinitely many (m).  Note 1850's
Skolem--Mahler--Lech orbit theorem and the no-period-character branch give

\[
 \dim\operatorname {Zcl}\{[m]P:m\in M\}\ge n+\rho,
 \qquad
 \rho=\operatorname {trdeg}_{\overline{\mathbf Q}}[a]. \tag{5.4}
\]

Thus \(n+\rho\le n\), so \(\rho=0\).  \(\square\)

MEC is strictly weaker than ACCC: it asks for bounded-complexity auxiliary
fibres through one marked transcendental point, not for a fibre containing
the degree-(\Theta(m^\kappa)) locus (V_m).  Corollary 2.2 shows that
this weakening is mandatory when \(\kappa>0\).

Equivalently, the absolute minimum is to construct one
(W/\overline{\mathbf Q}) with

\[
                 \dim W\le n,\qquad [m]P\in W
                 \quad\hbox{for infinitely many }m.   \tag{5.5}
\]

MEC records a geometric source for such a (W).  It remains an existence
lemma: none of normalized Chow, tropical convergence, a fixed jet, or
canonical-height normalization proves (5.2).

### Postscript after Note 2006

Note 2006 sharpens Proposition 5.1.  In the absence of a period character,
Skolem--Mahler--Lech and polynomial--exponential independence show that the
closure of the marked points from **every** infinite subsequence is exactly

\[
             A_a\times\mathbf G_m^n,
             \qquad \dim(A_a\times\mathbf G_m^n)=n+1+\rho. \tag{5.6}
\]

Consequently a closed \(W\) as in (5.5) cannot exist in the no-character
branch, even when \(\rho=0\).  MEC therefore implies a period character and
ACE; it is not an independent route to G4.  The discussion above records the
minimum dimension ledger, while Note 2006 supplies the decisive orbit-closure
obstruction.

## 6. Exact frontier

The positive-growth branch therefore has the following sharp split.

\[
\begin{array}{c|c}
\text{complete-cycle finite-type compression}&
\text{impossible by Theorem 2.1 and }\deg V_m\to\infty\\
\hline
\text{normalized numerical/tropical limit}&
\text{may exist, but has no support-bearing incidence}\\
\hline
\text{finite-type marked envelope through }[m]P&
\text{forces a period character / ACE by Note 2006}
\end{array}                                             \tag{6.1}
\]

Thus neither complete-cycle compression nor a low-dimensional envelope of
infinitely many marked integer multiples survives in the no-ACE branch.
A valid replacement must use information not equivalent to a closed
dimension-at-most-\(n\) incidence containing those multiples--for example an
arithmetic specialization theorem acting on one selected point, rather than
another repackaging of the same orbit.

Run

    python tools/check-note2005-unbounded-degree-compression.py
