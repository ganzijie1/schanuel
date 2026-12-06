# Note 2007. Ideal--power functoriality cannot produce a marked envelope

## 1. What has to be constructed

Put (k=\overline{\mathbf Q}) and

\[
 X=\mathbf G_a^n\times\mathbf G_m^n.
\]

A useful bounded-degree packet is not one hypersurface through one point.
Such a hypersurface has dimension (2n-1), whereas marked-envelope
compression (MEC) requires fibres of dimension at most (n-1).  In
coordinates, the relevant object is a fixed finite tuple

\[
 F_1(c;Z),\ldots,F_r(c;Z),\qquad c\in C,
 \tag{1.1}
\]

over a (k)-curve (C), of uniformly bounded (Z)-degree, whose common
zero fibres have dimension at most (n-1), and for which

\[
 F_j(c_m;[m]P)=0\quad(1\le j\le r)                         \tag{1.2}
\]

for infinitely many (m).  The coefficient points of the complete tuple,
not those of one harmless equation, must lie on one algebraic curve.

This note tests whether (1.1) can be extracted functorially from the defining
ideal of (V=\operatorname {Loc}_k(P)) and the power-map semigroup alone.
The answer is no.

## 2. Exact coefficient-closure criterion

Here is the general test, including constructions from a point or any fixed
finite jet.  Fix a degree bound (D), a number (r) of equations, and let
(A) be the finite-dimensional coefficient space for ordered tuples
({\bf F}=(F_1,\ldots,F_r)) of (Z)-degree at most (D).  Suppose an
algebraic rule applied to the marked point or its (s)-jet produces tuples
(c_m\in A(\mathbf C)).  Put

\[
 C_0=\operatorname {Zcl}_k\{c_m:m\in M\},\qquad
 \delta=\dim C_0,                                         \tag{2.1}
\]

and let

\[
 \mathcal Z=\{(c,z)\in C_0\times X:F_j(c;z)=0\ (1\le j\le r)\}.
                                                               \tag{2.2}
\]

Write (f=\sup_{c\in C_0}\dim\mathcal Z_c), after deleting coefficient
components which contain only finitely many (c_m).

### Criterion 2.1 (point/jet packet criterion)

The packet itself is an MEC precisely when

\[
 \delta\le1,\qquad f\le n-1,\qquad [m]P\in\mathcal Z_{c_m}
 \text{ for infinitely many }m.                            \tag{2.3}
\]

If (delta=0), use any constant map from a (k)-curve to (C_0).  If
(delta=1), normalize an irreducible curve component containing infinitely
many (c_m).  Conversely, every bounded-degree equation presentation of an
MEC gives (2.3).

More generally, without requiring a curve presentation, the packet gives a
closed orbit envelope of dimension at most

\[
                         \delta+f.                          \tag{2.4}
\]

Consequently the exact no-go test is

\[
 \dim\operatorname {Zcl}\{[m]P:m\in M\}>\delta+f.          \tag{2.5}
\]

When (2.5) holds, no packet with that coefficient closure and fibre bound
can contain the marked subsequence.  For a transverse tuple of (r)
hypersurfaces in the (2n)-fold (X), (f=2n-r); hence MEC needs at least
(r=n+1) simultaneous independent equations.  This is why auditing one
hypersurface is never enough.

This criterion is insensitive to whether the coefficients were computed
from values, derivatives, or a fixed finite jet: those choices only define
the algebraic map into (A).  Once the coefficient points are formed,
(delta), (f), and the incidence (2.2) are the complete ledger.  In
particular, if a point/jet construction retains enough information that the
marked orbit is algebraically recoverable from (c_m), then
(delta\ge\dim\operatorname {Zcl}\{[m]P}); it cannot be a curve in the
nonperiodic high-dimensional branch.  Forgetting that information helps
only if the remaining equations still satisfy the codimension bound in
(2.3).

## 3. The generic-point obstruction

Let (V/k) be irreducible, let (eta) be its generic point, and let
(phi:V\dashrightarrow X) be dominant onto (V').  If
(G\in k[X]) and

\[
                         G(\phi(\eta))=0,                  \tag{2.1}
\]

then (G\in I(V')).  This is just the definition of the generic point.
Consequently, any (k)-coefficient equation obtained from (I(V)) and
(phi), without additional marked-point data, which is certified by
evaluation at (P), vanishes on the whole image (V').

For (phi=[m]), this recovers exactly the complete-cycle obstruction of
Note 2005.  If (deg V_m\to\infty), bounded-degree equations from the
unmarked ideal cannot cut out the required fibres.  Allowing a
transcendental parameter (c_m) can avoid (2.1), but then the missing task
is to prove that all complete coefficient tuples (c_m) lie on one
(k)-curve and that their common fibres have the required codimension.
Neither assertion follows from ideal functoriality.

## 4. An explicit counterexample

Take (n=2), choose a transcendental complex number (t\ne0,1), and put

\[
 P=(t,2t,t,1-t)\in\mathbf G_a^2\times\mathbf G_m^2.       \tag{3.1}
\]

Its (k)-locus is the rational curve

\[
 V:\quad X_2=2X_1,\qquad Y_1=X_1,\qquad Y_2=1-X_1.        \tag{3.2}
\]

The power-map orbit is

\[
 [m]P=(mt,2mt,t^m,(1-t)^m).                               \tag{3.3}
\]

The two nonzero numbers \(t\) and \(1-t\) are multiplicatively independent,
even modulo roots of unity.  Indeed, a relation
\(t^a(1-t)^b=\zeta\) with
\(\zeta\in\overline{\mathbf Q}^{\times}\), after clearing negative
exponents, would make the transcendental number \(t\) a root of a nonzero
polynomial over \(\overline{\mathbf Q}\).

### Proposition 4.1

The orbit (3.3) is Zariski dense in

\[
 H:\quad X_2=2X_1,
 \qquad H\simeq\mathbf A^1\times\mathbf G_m^2.             \tag{3.4}
\]

In particular its closure has dimension (3).

### Proof

After substituting (X_2=2X_1), a Laurent polynomial vanishing on (3.3)
has the form

\[
 \sum_{(i,j)}p_{ij}(m)\bigl(t^i(1-t)^j\bigr)^m=0           \tag{3.5}
\]

for every positive integer (m), with (p_{ij}\in\mathbf C[M]).
Multiplicative independence makes the bases
(t^i(1-t)^j) pairwise distinct and makes no quotient of two bases a root
of unity.  Linear independence of nondegenerate exponential polynomials
(equivalently, the elementary shift-operator proof of the
Skolem--Mahler--Lech special case) forces every (p_{ij}=0).  Thus there is
no further equation.  \(\square\)

### Corollary 4.2

No MEC exists for (3.1).  Indeed an MEC for (n=2) has image closure of
dimension at most

\[
                         1+1=2,                            \tag{3.6}
\]

but it would contain infinitely many points of (3.3).  Proposition 4.1
shows that every such closed image has dimension at least (3).

This disproves any general theorem claiming to manufacture MEC solely from
(I(V)) and the power-map semigroup.

## 5. Exact degree escape in the same example

The image (V_m=[m]V) is parametrized by (3.3) with (t) variable and has
equations

\[
 X_2-2X_1=0,
 \quad m^mY_1-X_1^m=0,
 \quad m^mY_2-(m-X_1)^m=0.                                \tag{4.1}
\]

Thus the ideal retains one bounded-degree additive-direction equation, but
the two equations coupling the toric coordinates to the marked parameter
have degree (m).  The fixed equation (X_2=2X_1) cuts the ambient
fourfold only to the threefold (H); it is exactly one dimension too large
for MEC.  This exhibits why collecting isolated low-degree equations is
insufficient: the whole tuple must supply codimension at least (n+1).

## 6. ECD is an ACE criterion, not a surviving no-ACE route

The counterexample is deliberately not on the standard exponential graph:
((Y_1,Y_2)=(X_1,1-X_1)), not (Y_i=e^{X_i}).  Therefore it does not
by itself settle the standard-exponential case.  Note 2006 does: in the
absence of a period character, every infinite subsequence of

\[
 P_m=(ma,(e^a)^m)
\]

has Zariski closure

\[
 A_a\times\mathbf G_m^n,\qquad
 \dim(A_a\times\mathbf G_m^n)=n+1+\rho,
 \quad \rho=\operatorname {trdeg}_{k}[a].                 \tag{6.1}
\]

> **Exponential coefficient descent (ECD).**  For
> (P=(a,e^a)) in the target branch, there are a (k)-curve (C), a fixed
> bounded-degree tuple (F_j(c;X,Y)), and infinitely many coefficient
> points (c_m\in C(\mathbf C)) satisfying (1.2), such that the common
> fibres have dimension at most (n-1).  Moreover the construction uses
> the functional identity (e^{ma}=(e^a)^m) in a way which is not valid
> for an arbitrary algebraic correspondence between (X) and (Y).

ECD is exactly an equation-level presentation of MEC.  Its total incidence
has dimension at most

\[
                         1+(n-1)=n.                        \tag{6.2}
\]

Equations (6.1)--(6.2) are incompatible in the no-period-character branch,
even when \(\rho=0\).  Therefore

\[
 \boxed{\mathrm{ECD}\Longrightarrow
 \text{a period character}\Longrightarrow\mathrm{ACE}.}   \tag{6.3}
\]

Thus ECD is not an additional hypothesis that might remain true in the
target no-ACE branch.  Constructing it would itself prove ACE and close
that branch.  Its diagnostic use is exact: an interpolation determinant,
jet packet, theta lift, or spectral construction proves ACE through this
route only if it supplies both parts:

1. **coefficient descent:** the complete coefficient tuples have
   one-dimensional Zariski closure over (k);
2. **codimension:** their simultaneous zero loci have dimension at most
   (n-1).

A construction that merely gives one bounded-degree hypersurface, or gives
equations separately for each (m) with unbounded coefficient-parameter
closure, does not reach MEC.

There is consequently no residual MEC frontier inside the no-period
branch: every support-bearing incidence of total dimension at most \(n\)
is already ruled out by the cylinder (6.1).  Such an incidence is instead
a certificate that a period character, hence ACE, was present.  The
defining ideal of \(V\), finite jets, and the power semigroup do not produce
that certificate: retaining the mark retains the full cylinder, while
forgetting it loses the required incidence.

Run

    python tools/check-note2007-ideal-power-mec.py

The checker verifies Criterion 2.1's dimension ledger, the parametrized
image equations, multiplicative-independence ledger, finite-support
exponential bases, degree growth, and the decisive (3>2) dimension
contradiction.  It does not prove ECD or Schanuel's conjecture.
