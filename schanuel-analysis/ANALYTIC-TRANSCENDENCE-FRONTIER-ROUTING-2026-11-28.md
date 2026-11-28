# Analytic and transcendence frontier routing

Date: 2026-11-28

## 0. Scope and verdict

This note routes the analytic-number-theory and transcendence-theory tools in
the supplied 2026 frontier catalogue to the current Schanuel proof gates.  It
does not treat a subject as relevant merely because it concerns exponential
functions or algebraic independence.  A usable supplier must act on the same
Roy auxiliary object and must preserve an integral determinant line at every
place.

The closest existing theorem machine is the generalized Shidlovsky
multiplicity lemma for Pade systems.  It can supply analytic rank for the
coefficient vectors obtained by differentiating one exponential-polynomial
remainder.  It does not supply the missing arithmetic owner: at an algebraic
nonzero point `z`, `exp(z)` is transcendental, while at `z=log(alpha)` the
polynomial coefficients contain the transcendental number `log(alpha)`.
Thus its full-rank complex minor is not the integral T4 minor required by the
product formula.

The most useful outcome is a sharply stated possible supplier,
`GrowingSystemShidlovskySmith`, and an exclusion of several attractive but
currently mistyped transfers.

```text
GENERALIZED SHIDLOVSKY ANALYTIC RANK:             AVAILABLE
UNIFORM GROWING-SYSTEM CONSTANT AT ROY SCALE:     NOT IN THE CITED THEOREM
SHIDLOVSKY MINOR IS LITERAL T4 INTEGRAL MINOR:    FALSE WITHOUT NEW BRIDGE
AX--SCHANUEL SUPPLIES EFFECTIVE INTEGER HEIGHT:   NO
O-MINIMAL COUNTING SUPPLIES LOCAL SMITH DEPTH:    NO
MAHLER/t-MOTIVE FROBENIUS TRANSFERS TO Ga x Gm:   NO KNOWN TRANSFER
p-ADIC/IWASAWA CHARACTERISTIC IDEAL AVAILABLE:   ONLY AFTER A TOWER EXISTS
DECOUPLING/LARGE-SIEVE FIXED-ROW FRAME:           POSSIBLE ANALYTIC INPUT
ROY SHORT-SPACE ARITHMETIC TRANSVERSALITY:        OPEN
SCHANUEL PROVED:                                  FALSE
```

## 1. The Shidlovsky interface

Write one Roy auxiliary polynomial as

```text
P(Z,W)=sum_(j=0)^B P_j(Z)W^j,
F(z)=P(z,exp z)=sum_(j=0)^B P_j(z)exp(jz).          (1.1)
```

The vector `Y=(1,exp z,...,exp(Bz))` satisfies the first-order differential
system

```text
Y'=diag(0,1,...,B)Y.                                (1.2)
```

Repeated differentiation of `F` produces coefficient vectors
`P_(k,j)(z)`.  Fischler's generalized Shidlovsky lemma proves, under its
Pade-order hypotheses, that finitely many of these vectors evaluated at a
point have the expected rank.  The numerical theorem is particularly useful
because it does not require a lower bound for one selected linear form.

For the active schedule, a uniform version would be numerically affordable.
If the largest required derivative index is

```text
c_2(B)=N^(gamma+o(1)),       gamma<=6/5,             (1.3)
```

and one retains `r=N^(3/5+o(1))` rows, then the conservative differentiated
coefficient/factorial charge has exponent

```text
rho+gamma<=3/5+6/5=9/5<39/20,                       (1.4)
```

below the rank-`r` Roy gain.  The published theorem states that `c_2`
depends on the differential system and singular set.  Since the system
dimension `B+1` grows here, the fixed-system statement does not establish
(1.3).  An explicit proof for the diagonal exponential system would be
needed.

More importantly, even (1.3) would prove only a complex rank statement.  At
an algebraic `z!=0`, Lindemann--Weierstrass makes the entries `exp(jz)`
transcendental.  At a Roy point `z=m log 2+n log 3`, the exponentials are
algebraic but the coefficients `P_(k,j)(z)` are not number-field entries.
The hypothetical curve relation can place these coefficients in a curve
coordinate ring, but then the literal curve quotient, primitive content and
local Smith lengths still have to be carried through.  Shidlovsky's lemma
does not perform that descent.

The exact useful target is therefore:

```text
GrowingSystemShidlovskySmith:
  analytic_rank:
    c_2(B)=O(B^C) with C<=2 for the diagonal exponential system;
  curve_descent:
    the selected derivative coefficient minor descends to the literal
    relation/conormal/four-face T4 lattice;
  primitive_owner:
    one primitive row-labelled determinant section owns the analytic minor;
  local_depth:
    its total contact Smith length is O(AB/K polylog N);
  height:
    all derivative, clearing and metric charges obey (1.4).
```

Only the first field resembles the existing Shidlovsky theorem.  The other
fields are precisely the current same-object problem.

Primary source: S. Fischler, *Shidlovsky's multiplicity estimate and
Irrationality of zeta values*, especially Theorems 1 and 2,
https://arxiv.org/abs/1609.09770.

## 2. E-functions and effective algebraic independence

Siegel--Shidlovsky and Beukers lifting theorems control algebraic relations
among values of a fixed finite system of E-functions at algebraic points.
They are genuine algebraic-independence machines, but the current Roy family
has growing dimension and is evaluated on logarithmic points so that one of
the two coordinates is necessarily transcendental.  Effective elimination
of relations among fixed E-values therefore does not bound the adjacent
primitive Pluecker ratio or the T4 contact Smith length.

The effective algorithms remain potentially useful after a separate curve
descent has converted the endpoint to a fixed E-system.  No such conversion
is currently available.

Primary source: S. Fischler and T. Rivoal, *Effective algebraic independence
of values of E-functions*, https://arxiv.org/abs/1906.05589.

## 3. p-adic and Iwasawa routing

The local contact gate is genuinely p-adic: for a DVR matrix its cost is the
torsion length of the cokernel, equivalently the sum of the positive Smith
exponents.  Newton polygons or p-adic spectra can compute this length only
after a square endomorphism or a perfect complex with a declared integral
lattice has been constructed.  The actual T4 contact map is rectangular and
changes with the production window.  There is not yet an Iwasawa module or a
stationary characteristic power series whose mu/lambda invariants equal its
Smith lengths.

The local-Smith/eigenvalue correspondence is also conditional, not a general
identity.  It cannot replace Fitting ideals on the present rectangular map.
It suggests a valid future route: first produce a stationary mapping cone or
transfer endomorphism, then prove p-correspondence and read bounded Smith
depth from its Newton polygon.

Primary source: M. Elsheikh and M. Giesbrecht, *Relating p-adic eigenvalues
and the local Smith normal form*, https://arxiv.org/abs/1401.1773.

## 4. Ax--Schanuel and o-minimality

Ax--Schanuel identifies functional algebraic relations and special
subvarieties.  Pila--Wilkie counting detects algebraic structure from an
excess of rational points.  Neither theorem gives the effective integer
height inequality needed here:

```text
log covol(det Q_N) < r N^u.                          (4.1)
```

The missing data are primitive finite lattices, factorial clearings and
local torsion depth.  These are invisible to a complex functional
transcendence statement.  Ax--Schanuel remains useful for excluding
unexpected characteristic-zero rank drops after the same-object endpoint is
constructed; it cannot certify its integral saturation.

## 5. Mahler methods, t-motives and positive characteristic

Mahler systems and t-motives have a Frobenius/difference operator that turns
multiplicity growth into algebraic structure.  That is exactly the kind of
compression missing from the characteristic-zero exponential graph.
However, preserving `W=exp Z` forces the ordinary algebraic-group
endomorphisms

```text
(Z,W) |-> (nZ,W^n),                                  (5.1)
```

which rescale rather than amplify the origin order.  Importing the
positive-characteristic Frobenius without an integral characteristic-zero
correspondence changes the object and loses the product formula owner.

The function-field theory is therefore a design model, not a current proof
supplier.  A valid transfer would have to emit an actual correspondence on
the Roy/T4 lattice with valuation gain greater than its degree and height
cost; none is known.

## 6. Analytic number theory and harmonic analysis

Large sieve, decoupling, high-order Fourier analysis and spectral methods can
potentially prove an averaged fixed-row frame inequality.  This would help
show that the Roy-small span is not trapped in the bad Schubert locus.  Such
an estimate must be applied to the literal fixed or adaptively retained T4
labels and must control the least singular value, not only a trace or an
average moment.

Even a successful real frame theorem would not bound finite Smith depth.
The correct split interface is:

```text
analytic frame / restricted invertibility
  -> Archimedean angle and nonzero row-labelled minor;
local Fitting--Bockstein theorem
  -> primitive content and contact depth;
same row labels and one determinant section
  -> product formula.
```

This makes harmonic analysis a plausible supplier for the analytic half of
the gate, but not a replacement for the arithmetic half.

## 7. Research priority

The catalogue changes the immediate ordering as follows.

1. Test a growing-system Shidlovsky rank theorem on the diagonal exponential
   system, with explicit dependence on `B` and derivative height.
2. Use adaptive row-labelled minors rather than the gcd of the full packet;
   the latter discards the selected finite factors.
3. Attempt to realize the T4 local contact map as a stationary p-adic
   transfer endomorphism before invoking Newton/Iwasawa tools.
4. Treat Ax--Schanuel, t-motives and automorphic methods as structural
   guidance until they emit the same integral determinant line.

The literal T4 computation now rules out the unnormalized form of
`RoyShortSpaceBoundedContactLength`: fixed conormal content contributes
`r v_p(g_x)`.  The surviving targets are therefore the analytic ownership
of the truncation-boundary packet and a `PrimitiveSaturatedRoyContactComparison`
that removes this fixed content on the same metrized determinant line.
