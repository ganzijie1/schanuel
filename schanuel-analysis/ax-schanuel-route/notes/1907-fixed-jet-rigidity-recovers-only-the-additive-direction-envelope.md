# Note 1907. Fixed jet rigidity recovers only the additive direction envelope

## 1. Entry problem

The mixed-volume chain of Notes 1897 and 1901--1904 starts only after the
minimal counterexample has a fixed algebraic projective direction.  In the
notation of Note 1897 this is `G4`.  Before it, one would like to obtain a
fixed `Qbar`-envelope (`G3`) from Ax--Schanuel, exceptional intersections,
definable Chow, or stabilization of jets along rational scalar multiples.

This note isolates the strongest unconditional statement supplied by fixed
jets.  It is a classification, but it is a no-go for the desired entrance:

> a fixed Laurent-polynomial jet ideal on the radial exponential germ
> recovers exactly the additive direction cone times the full torus.

It cannot create a toric cut.  If the direction cone is a line, G4 was
already true; if it has larger dimension, the fixed jet envelope has that
larger dimension as well.

There is one clean positive replacement.  If the Chow orbit is contained in
a **closed** definable complex-analytic curve in a fixed bounded-degree Chow
space, Chow algebraization and descent followed by the criterion of Notes
1844 and 1850 prove G4.  In the projective Chow space, classical Chow already
algebraizes a globally closed analytic subset; definability adds content only
in a nonproper algebraic chart.  Closedness/properness is essential: a
bounded disk of the graph of the exponential is the exact counterexample
without it.

No claim that a minimal counterexample supplies this proper Chow curve is
made here.

## 2. Exact radial closure

Let

\[
 a=(a_1,\ldots,a_n)\in\mathbf C^n
\]

have `Q`-linearly independent coordinates, and put

\[
 \gamma_a(t)=(ta,e^{ta})
 \in\mathbf G_a^n\times\mathbf G_m^n.                       \tag{2.1}
\]

Let

\[
 A_a=\operatorname {Zcl}_{\overline{\mathbf Q}}(\mathbf Ca)
 \subset\mathbf G_a^n,
\]

and write

\[
 \rho=\operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(a_2/a_1,\ldots,a_n/a_1).
\]

Then

\[
                         \dim A_a=1+\rho.                    \tag{2.2}
\]

For a Laurent polynomial

\[
 F(X,Y)=\sum_{u\in U}P_u(X)Y^u,                             \tag{2.3}
\]

restriction to the radial germ gives

\[
 F(ta,e^{ta})=
 \sum_{u\in U}P_u(ta)e^{(u\cdot a)t}.                       \tag{2.4}
\]

The frequencies `u dot a` are distinct because the coordinates of `a` are
`Q`-linearly independent.  Exponential polynomials with distinct
frequencies are linearly independent over `C[t]`.  Hence

\[
 F(ta,e^{ta})\equiv0
 \quad\Longleftrightarrow\quad
 P_u(ta)\equiv0\ \text{for every }u.                        \tag{2.5}
\]

Since the latter condition is precisely `P_u in I(A_a)`, one obtains

\[
 \boxed{
 I_{\overline{\mathbf Q}}(\gamma_a)
 =I(A_a)\,
   \overline{\mathbf Q}[X,Y_1^{\pm1},\ldots,Y_n^{\pm1}],
 \qquad
 \operatorname {Zcl}_{\overline{\mathbf Q}}\gamma_a
 =A_a\times\mathbf G_m^n.}                                 \tag{2.6}
\]

This is the exact equality case behind the radial Ax--Schanuel ledger.  Its
dimension is

\[
                              n+1+\rho.                      \tag{2.7}
\]

Ax--Schanuel is compatible with every value of `rho`; it does not force
`rho=0`.  Equality at dimension `n+1` is equivalent to G4 rather than a
proof of G4.

## 3. Finite jet rigidity in a fixed coefficient space

The preceding classification is already finite at fixed support and degree.
Suppose `U` has size `s` and every restricted polynomial `P_u(ta)` has
degree at most `D`.  The functions

\[
                         t^k e^{(u\cdot a)t},
 \qquad u\in U,\quad0\le k\le D,                            \tag{3.1}
\]

have a nonzero confluent Vandermonde Wronskian.  Therefore a nonzero
combination of them cannot have its first

\[
                              s(D+1)                         \tag{3.2}
\]

ordinary derivatives vanish at one point.  Consequently, for a fixed
finite-dimensional Laurent coefficient space, stabilization of all jets is
not a mysterious new rigidity theorem: after at most its restricted
dimension, it is exactly the identity (2.5).

### Proposition 3.1 (fixed-jet envelope classification)

Let `E` be a fixed finite-dimensional `Qbar`-space of Laurent polynomials.
If a subspace `L subset E` consists of sections whose radial jets vanish
through the Wronskian threshold at one point, then every section in `L`
lies in the extended ideal of `A_a`.  The common zero locus of `L` contains

\[
                              A_a\times\mathbf G_m^n.        \tag{3.3}
\]

In particular:

* if `rho>0`, fixed-jet stabilization leaves an envelope of dimension at
  least `n+2` and cannot give G3 or the one-toric-cut compression of
  Note 1759;
* if `rho=0`, the additive cone is a `Qbar`-line, which is already G4;
* no fixed jet ideal supplies a nonzero Laurent equation on the generic
  toric fibre.

Thus jet rigidity can verify a proposed fixed envelope after G4, but cannot
derive G4 from the radial germ.

## 4. Why minimality does not add the missing jets

Let `P=(a,e^a)` be generic on a defect-one minimal locus `V` of dimension
`n-1`.  Minimality gives algebraic equations vanishing at `t=1`:

\[
                              F(P)=0.                         \tag{4.1}
\]

It does not give

\[
             (d/dt)^kF(ta,e^{ta})|_{t=1}=0\quad(k\ge1),      \tag{4.2}
\]

nor does it put `[q]P` in one fixed algebraic variety for accumulating
rational `q`.  A simple Khovanskii zero is transverse, so its Jacobian data
is compatible with the opposite behaviour: the first radial derivative can
be nonzero.

The varieties `[q]V` do contain `[q]P`, but their equations, supports and
Chow points move with `q`.  Applying (3.1) requires one fixed coefficient
space and one fixed section.  Supplying that recurrence is G3, not a
consequence of the isolated minimal point.

Exceptional-intersection theorems stop for the same reason.  They control
the subgroup direction of an already existing positive-dimensional
atypical component.  The minimal exponential intersection is isolated.
Neither taking jets at that point nor replacing `V` by the moving family
`[q]V` creates a positive-dimensional component in one fixed algebraic
family.

## 5. Definable Chow: the exact positive criterion

Fix a projective compactification and suppose `V` has dimension `n-1`.
Let `M` be an infinite set of positive integers such that `[m]V`, `m in M`,
have uniformly bounded degree.  Their Chow points then lie in a fixed finite
union of projective Chow varieties.

### Proposition 5.1 (proper definable-Chow G4 criterion)

Assume the Chow points of `[m]V`, `m in M`, are contained in a closed
complex-analytic subset `C` of that Chow space which

1. is definable in an o-minimal expansion of the real field, and
2. has complex dimension at most one.

Then the projective direction `[a]` is algebraic.

### Proof

Definable Chow algebraizes the closed definable complex-analytic subset
`C` (and classical Chow suffices if `C` is globally closed in the projective
Chow space).  One must also descend from `C` to `Qbar`.  If the orbit has
only finitely many distinct Chow points, its `Qbar`-closure is already
zero-dimensional.  Otherwise one irreducible curve component contains
infinitely many `Qbar`-points.  They are Zariski dense on that curve.  Every
automorphism of `C` over `Qbar` fixes these points, so the curve and each of
its conjugates have infinite intersection and hence coincide.  The curve
therefore descends to `Qbar`.

The universal cycle over this descended curve has image of dimension at most

\[
                              (n-1)+1=n.                     \tag{5.1}
\]

and contains `[m]P` for every `m in M`.  Note 1850 gives

\[
 \dim\operatorname {Zcl}_{\overline{\mathbf Q}}
       \{[m]P:m\in M\}\ge n+\rho.                           \tag{5.2}
\]

Therefore `rho=0`, which is G4.  \(\square\)

This slightly refines the Chow-curve criterion: algebraicity of the curve
need not be assumed if global closed complex analyticity is proved, and in a
nonproper algebraic chart definability supplies the corresponding
algebraization theorem.  But closedness/properness and `Qbar`-descent are the
substantial hypotheses; mere definability is not a compression principle.

### Counterexample when closedness is omitted

On a bounded complex disk, the map

\[
                              z\longmapsto[1:z:e^z]          \tag{5.3}
\]

is definable (using restricted analytic functions and the real
exponential) and complex analytic.  Its image parametrizes degree-one
zero-cycles, yet its Zariski closure in the affine chart is the whole
`A^2`, because no nonzero polynomial `P(z,e^z)` vanishes identically.
The image is not closed in the projective Chow space.  Thus

\[
 \text{bounded degree + one definable analytic parameter}
 \not\Longrightarrow
 \text{one-dimensional Zariski Chow closure}.               \tag{5.4}
\]

The closed/proper hypothesis in Proposition 5.1 cannot be replaced by
ordinary definability or local analytic continuation.

## 6. Taylor-contact countermodel to unbounded jet algebraization

Let

\[
                         T_N(z)=\sum_{k=0}^N z^k/k!.
\]

The algebraic curves

\[
                              Y=T_N(X)                       \tag{6.1}
\]

have contact order `N+1` with `Y=e^X` at the origin.  Their degrees tend to
infinity, and no fixed algebraic curve contains the exponential graph.
Hence arbitrarily deep exact jets of a sequence of algebraic cycles do not
give a fixed envelope unless one also controls degree/support and obtains
compatibility in one fixed coefficient space.

This is the jet analogue of the Chow warning in Note 1726.  Noetherianity
does not compare ideals living in coefficient spaces of increasing degree.

## 7. Combined entrance/closure chain

The geometry is now separated cleanly.

* **Entrance:** Proposition 5.1 would prove G4 from a bounded-degree proper
  definable Chow curve.  Fixed jets alone recover only
  `A_a times G_m^n`; minimality supplies no compatible higher radial jets.
* **Closure after G4:** Notes 1902 and 1904 turn an exact boundary-clean
  toric packet with mixed normalized all-place height `o(r)` into normalized
  canonical height zero, a torsion coset, and ACE/TFDC.

The missing bridge is therefore not another application of Ax--Schanuel.
It is one of the following genuinely new arithmetic statements:

1. bounded-degree integer images whose Chow orbit lies in a proper closed
   definable complex-analytic curve;
2. a fixed `Qbar`-envelope for an accumulating rational scalar set retaining
   one toric cut;
3. a direct all-place standard-exponential packet which bypasses G4.

None follows from defect-one minimality, isolated exceptional intersection,
local definability, or a tower of jets with growing support.

## 8. Verdict

The smallest proved upstream statement is Proposition 5.1.  Its properness
hypothesis is exactly where definable Chow has real content.  The exact
fixed-jet theorem goes in the opposite direction:

\[
 \boxed{
 \text{fixed radial jet stabilization}
 \Longrightarrow A_a\times\mathbf G_m^n,
 \text{ not a toric cut}.}
\]

Thus Ax--Schanuel, exceptional-intersection direction control, definability,
and jet rigidity do not presently derive G4 from a minimal counterexample.
The mixed-volume chain is ready once G4 or a direct toric packet is supplied,
but it does not solve this entrance problem.

Run

    python tools/check-note1907-g4-jet-rigidity.py
