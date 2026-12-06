# Note 1996. The geometric frontier is a proper Chow curve, not an Ax equality case

> **Postscript (Note 2003).**  The ACCC implication proved below remains
> correct, but its proposed existence statement is not a viable frontier.
> On the no-ACE branch, the projective degrees of `[m]V` grow at least
> linearly, whereas a fixed finite-type projective family over a curve has
> uniformly bounded component degrees.  Conversely, bounded power-image
> degree forces the toric projection into a proper algebraic coset and gives
> ACE directly.  The surviving geometric target must therefore retain and
> normalize growing degree (for example through a Rees/tropical leading
> cycle), rather than place the cycles in one bounded-degree Chow component.

## 1. Scope and status

This note audits Notes 1759, 1762, 1781, 1791, 1794, 1795, 1799,
1801--1803, 1861, 1865, and 1907.  It separates three logically different
items:

1. the strongest unconditional geometric reduction currently available;
2. bridges already ruled out by exact counterexamples or closure
   classifications; and
3. one minimal geometric lemma which remains viable and has a short,
   checkable proof once its explicit hypothesis is supplied.

No existence hypothesis below is silently promoted to a theorem about a
minimal counterexample.

## 2. Strongest unconditional geometric reduction

Let

\[
 P=(a,e^a),\qquad
 V=\operatorname{Loc}_{\overline{\mathbf Q}}(P),
 \qquad \dim V=n-1,                                    \tag{2.1}
\]

be the defect-one minimal branch, with the coordinates of `a`
`Q`-linearly independent.  Put

\[
 \rho=\operatorname{trdeg}_{\overline{\mathbf Q}}[a].   \tag{2.2}
\]

The strongest unconditional geometric information is the following
classification/reduction package.

### 2.1 Exact radial closure

Notes 1762 and 1907 prove

\[
 \operatorname{Zcl}_{\overline{\mathbf Q}}
 \{(ta,e^{ta}):t\in\mathbf C\}
 =A_a\times\mathbf G_m^n,qquad
 \dim(A_a\times\mathbf G_m^n)=n+1+\rho.              \tag{2.3}
\]

Every fixed Laurent equation vanishing on an accumulating radial set is
therefore purely additive.  In particular a fixed exact toric cut is not
something the radial germ already possesses: producing one would itself
give the contradiction.

### 2.2 Integer closure dichotomy

Notes 1795 and 1799 prove that either a nonzero period character occurs,

\[
 m\cdot a\in2\pi i\mathbf Q,qquad e^{m\cdot a}\in\overline{\mathbf Q}^*, \tag{2.4}
\]

which is already an ACE character, or the positive integer orbit has the
same product closure as (2.3).  Thus replacing an analytic radial germ by
all integer dilations does not yield a smaller geometric locus.

### 2.3 The exact entrance criterion

The useful output is not a character but a dimension-`n` envelope.  If an
algebraic family of `(n-1)`-cycles over an algebraic curve contains
infinitely many dilation images `[m]V`, then its total image has dimension
at most

\[
 (n-1)+1=n.                                           \tag{2.5}
\]

The orbit-closure lower bound then forces `rho=0`.  This is G4: the
projective direction `[a]` is algebraic.  Note 1907 proves the analogous
proper definable-Chow criterion; the algebraic-curve form is isolated in
Section 4 below.

This was the strongest honest geometric reduction at the time of this
note: **compress the moving Chow orbit into one proper algebraic curve, and
G4 follows.**  Note 2003 subsequently proved that this compression cannot
exist on the no-ACE branch because the cycle degrees are unbounded.

## 3. Bridges which are no longer viable

The following are excluded, not merely unproved.

| Proposed bridge | Exact obstruction |
|---|---|
| A simple Khovanskii zero propagates to nearby rational radial points | Note 1791 gives `Phi'(1)=J_P(a)a!=0`; the unchanged system is radially isolated. |
| Rational transport stays in one fixed support | Note 1791's `Y-2` example gives the irreducible equation `Y^s-2^r`; denominators force unbounded support. |
| Finitely many integer levels create new Ax data | Note 1794 proves the simultaneous orbit map is a closed immersion with the same coordinate ring and transcendence degree as level one. |
| Ax equality plus simplicity forces a radial branch, subgroup germ, or constant character | Notes 1801 and 1802 give explicit simple branches attaining Ax equality with trivial stabilizer and no constant integral character. |
| Differential Ax equality descends a character to `Qbar` | Note 1803 shows equality is the normal full-cylinder case and the differential constants are `C`, not `Qbar`. |
| Arithmetic foliation algebraizes the radial leaf | Note 1781 computes `R^p=R+sum X_i^pY_i partial_(Y_i)` at every prime; restricted saturation is exactly the full torus cylinder. |
| Any dilation-atypical component yields ACE | Note 1861's graph component exists for every proper torus variety; the free curve `(t,t+1,t+2)` has trivial character lattice. |
| Two repeated fixed dilation cosets are a weaker geometric substitute | Note 1861 proves TFDC is equivalent to ACE, so using it as an input simply assumes the missing arithmetic conclusion. |
| The full mixed dilation orbit is exceptional | Note 1865 proves its closure is the typical cylinder `L_a times G_m^n` in the no-torsion-character branch. |
| Fixed radial jets create a toric cut | Note 1907 proves they recover exactly `A_a times G_m^n`; growing jets have the Taylor-polynomial countermodel. |
| A local definable analytic Chow path is automatically algebraic | Note 1907's `z mapsto [1:z:e^z]` on a bounded disk is definable and analytic but not closed and has two-dimensional Zariski closure. |

Weak CIT also stops before the needed step: it controls directions of an
already existing positive-dimensional atypical component.  The selected
minimal intersection is isolated.  The tautological graph components of
Note 1861 have directions varying with the dilation and do not repair this
mismatch.

## 4. The smallest surviving concrete lemma

The remaining target can be stated without Ax-equality rhetoric,
definability, or a hidden character.

> **Algebraic Chow-curve compression lemma (ACCC).**  Let `C/Qbar` be an
> irreducible algebraic curve and let
> \[
> \mathcal Z\subset C\times
>   (\mathbf G_a^n\times\mathbf G_m^n)                 \tag{4.1}
> \]
> be a closed algebraic family whose fibres have dimension at most `n-1`.
> Suppose there are infinitely many distinct positive integers `m` and
> points `c_m in C(Qbar)` such that
> \[
> [m]V\subseteq\mathcal Z_{c_m}.                       \tag{4.2}
> \]
> Then either ACE already holds through a period character, or `[a]` is
> algebraic.

### Proof

Let `W` be the closure of the image of `mathcal Z` in the ambient group.
The fibre-dimension theorem gives

\[
 \dim W\le(n-1)+1=n.                                  \tag{4.3}
\]

Because `P` is generic on `V`, (4.2) implies `[m]P in W` for infinitely
many `m`.  If a quotient `e^{(u-v)\cdot a}` is a root of unity, then a
nonzero multiple of `u-v` gives (2.4), hence ACE.  Otherwise the
polynomial-exponential orbit-closure theorem of Notes 1799 and 1865 gives

\[
 \dim\operatorname{Zcl}_{\overline{\mathbf Q}}
       \{[m]P:m\in M\}\ge n+\rho.                    \tag{4.4}
\]

This closure is contained in `W`.  Equations (4.3)--(4.4) force
`n+rho<=n`, hence `rho=0`.  Therefore `[a]` is algebraic.  `square`

The same proof only needs `mathcal Z_{c_m}` to contain `[m]P`; requiring
the whole `[m]V` records the natural Chow-space source of the family and
uses genericity correctly.

### Former open existence statement (ruled out by Note 2003)

**Correction (Note 2003).**  A fixed finite-type projective family has
uniformly bounded fibre degree, whereas
\(\deg([m]V)=\Theta(m^{t-s})\), with (t) the toric-projection dimension
and (s) the vertical-stabilizer dimension.  Hence the existence statement
below is impossible when (t>s).  It survives only in the zero-growth
product branch; for a minimal defect-one counterexample, lower-arity
Schanuel reduces that branch to the pure-log case
\(V=B\times\{\beta\}\).  The original wording “has not been refuted” must
therefore be read only for this residue, not for arbitrary defect-one (V).

The stronger no-ACE conclusion is now clear: the zero-growth toric
projection is a proper algebraic coset and already gives ACE.  Thus on the
no-ACE branch the proposed existence statement is impossible in every
case.

ACCC is a proved implication, not an assertion that `C` and `mathcal Z`
exist.  The former proposed geometric lemma was:

\[
 \boxed{\text{For a defect-one minimal }V,\text{ produce }(C,\mathcal Z)
 \text{ satisfying (4.1)--(4.2).}}                    \tag{4.5}
\]

Equivalently, after choosing a projective compactification and one bounded
degree Chow component, prove that infinitely many Chow points of `[m]V`
have Zariski closure of dimension at most one.  Properness is automatic in
the projective algebraic formulation.  If working in an analytic or
definable chart instead, closedness must be proved; Note 1907 shows it
cannot be omitted.

Before the degree audit, this target survived the earlier counterexamples:

- it does not propagate the original equations radially;
- it is infinite-level and therefore not the finite closed immersion of
  Note 1794;
- it asks for one proper family, not the unmarked full orbit closure;
- it does not infer rigidity from Ax equality; and
- it asks for algebraic closedness up front, avoiding the local definable
  exponential-graph counterexample.

It is also strictly before ACE.  Unlike TFDC, ACCC concludes only G4 from
geometric compression; it does not assume an algebraic toric character.

## 5. Proof obligation for the next attempt

A replacement for (4.5) must retain the growing degree and exhibit a
genuine normalized bounded-complexity mechanism.
At minimum it must establish all three items:

1. infinitely many dilation images lie in one fixed bounded-degree Chow
   space;
2. their Chow closure has dimension at most one, rather than merely being
   a countable or definable set; and
3. the resulting family is closed/proper, so its universal-cycle image has
   dimension at most `n`.

Small values, changing Newton supports, finite stacking, a formal limit,
or local definability proves none of these.  Conversely, once these three
items are proved, Section 4 finishes G4 without weak CIT, an Ax equality
classification, or formal GAGA.

Run

    python tools/check-note1996-geometric-frontier.py
