# Note 2045. Hecke--isogeny orbits encode every branch but do not propagate the selected relation

## 1. Question and verdict

Let

\[
 a=(a_1,\ldots ,a_n),\qquad e^a=\beta\in(\overline{\mathbf Q}^*)^n,
 \qquad \tau=2\pi i,                                      \tag{1.1}
\]

and suppose that this is a least-arity, defect-one, full-torus
counterexample to algebraic-logarithm Schanuel:

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}\overline{\mathbf Q}(a)=n-1,
 \qquad I(a)=(F),\qquad F\in\overline{\mathbf Q}[X_1,\ldots ,X_n]
 \text{ irreducible}.                                    \tag{1.2}
\]

The question is whether mixed Shimura geometry, Hecke correspondences,
isogenies, or the Tate-curve boundary can manufacture one nonzero branch
return from the selected equality \(F(a)=0\).

The answer has two sharply different parts.

1. **Encoding is exact.**  Every branch \(a+\tau k\) occurs in a finite
   isogeny fibre: for a suitable \(m\), it is \(m\) times the logarithm of
   the root \(\exp((a+\tau k)/m)\) of \(\beta\).
2. **Propagation is absent.**  The algebraic correspondence remembers the
   finite set of roots, but the equation \(F\) is an equation on a chosen
   logarithm lift.  It does not descend to the torus or mixed-Shimura
   quotient, and functoriality of periods does not assert that it holds at
   another member of the fibre.

The weakest branch statement usable with Note 2036 is **OBD**: one other
branch is algebraically dependent, even for a different polynomial.  Under
\(\mathrm {TLS}_{n-1}\), OBD is equivalent to the assertion that no
full-torus counterexample exists.  Thus it is a useful interface, but not a
weaker conditional endpoint in the TLS regime.  Without TLS, the sharp
one-line interpolation packet consists of \(\deg F\) nonzero
same-polynomial returns; producing that packet is already equivalent to
closing the full-torus case.

No conjectural Zilber--Pink statement is used below.

## 2. Every branch is visible in a finite isogeny fibre

For \(m\ge2\), put

\[
 [m]:\mathbf G_m^n\longrightarrow\mathbf G_m^n,
 \qquad y\longmapsto y^m.                               \tag{2.1}
\]

Its fibre above \(\beta\) has \(m^n\) points.  On logarithm covers they may
be labelled

\[
 x_k={a+\tau k\over m},\qquad
 k\in(\mathbf Z/m\mathbf Z)^n,qquad e^{x_k}=:\gamma_k,
 \qquad \gamma_k^m=\beta.                               \tag{2.2}
\]

Consequently

\[
 F(mx_k)=F(a+\tau k).                                   \tag{2.3}
\]

Given any prescribed \(0\ne k\in\mathbf Z^n\), choose
\(m>\max_i|k_i|\).  Then its residue class is nonzero and (2.2) encodes
that exact branch in a nonprincipal point of one algebraic isogeny fibre.
So failure to obtain a return is not failure to place the branch in an
algebraic correspondence.

The lifted divisor selecting the principal relation is

\[
 \widetilde D_{F,m}=\{x\in\mathbf C^n:F(mx)=0\},
 \qquad \dim\widetilde D_{F,m}=n-1.                     \tag{2.4}
\]

It contains \(x_0=a/m\).  It contains \(x_k\) precisely when the desired
return already holds.  Translation by a deck vector gives

\[
 F(m(x+\tau\ell))=F(mx+m\tau\ell),                     \tag{2.5}
\]

which is not invariant for a general \(F\).  Hence (2.4) is not the inverse
image of an algebraic divisor on \(\mathbf G_m^n\).  The finite morphism
(2.1) permutes algebraic roots downstairs; it does not make a
non-descending analytic divisor symmetric upstairs.

This is the exact defect in the tempting argument

\[
 F(a)=0\quad\overset{\text{finite Hecke fibre}}{\Longrightarrow}\quad
 F(a+\tau k)=0.                                         \tag{2.6}
\]

The arrow in (2.6) is not a functoriality theorem.

## 3. Full toric rank survives every isogeny

Suppose \(\gamma^m=\beta\).  If a character of \(\gamma\) were torsion,
say \(\gamma^u\) were a root of unity for
\(0\ne u\in\mathbf Z^n\), then

\[
 \beta^u=(\gamma^u)^m                                  \tag{3.1}
\]

would be torsion.  This contradicts full toric rank.  Powers, roots, and
torsion twists therefore preserve full rank.

In particular, moving in the generalized Hecke/isogeny orbit does not
create a proper toric special subvariety.  The algebraic closure of the
power orbit is already all of \(\mathbf G_m^n\), of dimension \(n\); a
finite isogeny has the same-dimensional source and target and zero-
dimensional fibres.  There is no dimension excess:

\[
 \dim\mathbf G_m^n=n,qquad
 \dim [m]^{-1}(\beta)=0,qquad
 \dim\Gamma_{[m]}=n.                                   \tag{3.2}
\]

A proper toric special locus would supply a character equation
\(y^u=\zeta\), which (3.1) excludes.  In a Kummer or framed mixed-period
space, a further proper special locus would require rational subgroup data
or an extra rational Hodge tensor.  The nonlinear numerical equality
\(F(a)=0\) supplies neither.  Calling its selected lift special is exactly
the missing period-specialization assertion.

## 4. Why Hecke orbit closure does not help

Hecke correspondences are algebraic correspondences on the quotient.
Branch translations are elements of the uniformizing arithmetic group:

\[
 a\longmapsto a+\tau k,qquad e^{a+\tau k}=e^a=\beta.    \tag{4.1}
\]

Thus all branches in (4.1) are one quotient point, not a collection of
distinct Hecke points whose Zariski closure can be cut by \(F\).  Passing to
the finite cover (2.1) separates residues modulo \(m\), but it does not
descend \(F\).

This distinction survives even if a generalized Hecke orbit is Zariski
dense.  Density concerns algebraic functions on the Shimura or
semi-abelian quotient.  The function

\[
 x\longmapsto F(mx)                                     \tag{4.2}
\]

is not a single-valued algebraic function there.  Therefore neither orbit
closure nor a Mordell--Lang theorem on that orbit can propagate its zero.
One must first prove the very descent that is in question.

The same issue blocks an appeal to Zilber--Pink.  Its input is an algebraic
subvariety of the relevant algebraic Shimura space and an atypical
intersection with special subvarieties.  Here:

- the branch equation lives on the logarithm cover and does not descend;
- the universal Kummer incidence of Note 2030 has exactly its expected
  dimension;
- the selected algebraic fibre is zero-dimensional and has differential
  rank zero;
- full toric rank excludes the available character special loci.

Hence even a conjectural Zilber--Pink theorem cannot be inserted before a
new descent/speciality input.  We do not treat conjectural Zilber--Pink as
that input.

## 5. The Tate-curve boundary gives the same ledger

For

\[
 E_q(\mathbf C)=\mathbf C^*/q^{\mathbf Z},qquad
 \Lambda_q=\tau\mathbf Z+(\log q)\mathbf Z,             \tag{5.1}
\]

the multiplication isogeny is

\[
 [m]:[u]\longmapsto[u^m],qquad
 b=\log u\longmapsto mb\pmod {\Lambda_q}.               \tag{5.2}
\]

There are also the two standard cyclic Tate isogenies

\[
 \phi_m:E_q\to E_{q^m},\ [u]\mapsto[u^m],qquad
 \psi_m:E_{q^m}\to E_q,\ [u]\mapsto[u],                \tag{5.3}
\]

with \(\psi_m\phi_m=[m]\).  If \(\omega=du/u\), then

\[
 \phi_m^*\omega=m\omega,qquad \psi_m^*\omega=\omega.  \tag{5.4}
\]

The full inverse image of \([\alpha]\) under (5.2) has logarithm lifts

\[
 {b+k\tau+\ell\log q\over m},qquad
 k,\ell\in\mathbf Z/m\mathbf Z.                         \tag{5.5}
\]

Thus the Tate isogeny packet contains every \(b+k\tau\) after multiplication
by \(m\), exactly as in Section 2.  But the quotient point \([\alpha]\)
does not distinguish \(b\) from \(b+k\tau\), and an isogeny transports
period vectors linearly; it does not transport an arbitrary
cross-degree polynomial relation with unchanged coefficients.

Theta multiplication formulas express (5.2)--(5.5) explicitly.  They add
no descent of a selected polynomial zero.  Note 2039's non-torsion constant
Betti arc still has analytic dimension one, bi-algebraic closure dimension
two, and graph closure dimension three: the mixed Ax--Schanuel inequality
is an equality, not an exceptional-intersection signal.

## 6. The weakest one-return condition

Define **\(\mathrm {OBD}_n\)** (one-branch dependence) as follows:

> For every tuple satisfying (1.1)--(1.2), there exist
> \(0\ne k\in\mathbf Z^n\) and
> \(0\ne P_k\in\overline{\mathbf Q}[X_1,\ldots ,X_n]\), not necessarily
> equal to \(F\), such that
> \[
> P_k(a+\tau k)=0.                                      \tag{6.1}
> \]

This is weaker than same-polynomial return and weaker than invariance of a
divisor.  Section 2 gives an equivalent finite-isogeny formulation: in
some nonprincipal point \(x_k\) of a fibre of \([m]\), the multiplied
logarithm \(mx_k\) is algebraically dependent.

By Note 2036,

\[
 \mathrm {TLS}_{n-1}+\mathrm {OBD}_n
 \quad\Longrightarrow\quad
 \text{no least-arity full-torus counterexample at arity }n.       \tag{6.2}
\]

Conversely, if there is no such counterexample, \(\mathrm {OBD}_n\) is
vacuously true.  Therefore, writing \(\mathrm {FTALS}_n\) for closure of
the least-arity full-torus case,

\[
 \boxed{\mathrm {TLS}_{n-1}\ \Longrightarrow\ 
 (\mathrm {OBD}_n\Longleftrightarrow\mathrm {FTALS}_n).}           \tag{6.3}
\]

So OBD is the weakest branch-return interface after TLS has supplied
transcendence of \(\tau\) over \(\overline{\mathbf Q}(a)\), but in that
regime it is equivalent to the target branch of ALS.  Without TLS, OBD is
formally weaker, but one return for an unrelated polynomial does not by
itself imply ALS.

There is also no arity induction hidden in (6.2): known
\(\mathrm {ALS}_{n-1}\) supplies only \(\mathrm {TLS}_{n-2}\), whereas
(6.2) asks for \(\mathrm {TLS}_{n-1}\).  Note 2037 shows that uniform TLS
is equivalent to uniform ALS.

## 7. The sharp unconditional same-polynomial packet

Put \(d=\deg F\).  Fix \(0\ne k\in\mathbf Z^n\) and suppose

\[
 F(a+r\tau k)=0\qquad(r=0,1,\ldots ,d).                \tag{7.1}
\]

The polynomial

\[
 H(R)=F(a+R\tau k)\in\overline{\mathbf Q}(a,\tau)[R]   \tag{7.2}
\]

has degree at most \(d\) and \(d+1\) distinct roots, hence is zero.
Therefore \(D_kF(a)=0\), so \(F\mid D_kF\); degree drop gives
\(D_kF=0\), and the rational coordinate reduction of Note 2036
contradicts least arity.  This argument needs no TLS.

The count is sharp for one-variable interpolation: the automatic root
\(r=0\) plus only \(d-1\) nonzero roots does not force a degree-\(d\)
polynomial to vanish.  Thus the minimal purely interpolative demand is
\(d\) nonzero collinear returns.

Define **\(\mathrm {HBP}_n\)** to assert the packet (7.1) for every
putative counterexample, with some nonzero \(k\).  Then

\[
 \boxed{\mathrm {HBP}_n\Longleftrightarrow\mathrm {FTALS}_n}.      \tag{7.3}
\]

The forward implication is the argument above; the reverse implication is
vacuous.  A positive-dimensional special subvariety with a rational
unipotent stabilizer would produce much more than HBP, namely the complete
line.  But forcing such a stabilizer from the single point \(F(a)=0\) is
already an FTALS-strength theorem.

## 8. Exact dimension and speciality audit

| construction | dimension / orbit | what it proves |
|---|---:|---|
| graph of \([m]\) on \(\mathbf G_m^n\) | \(n\) | finite algebraic isogeny |
| fibre \([m]^{-1}(\beta)\) | \(0\), cardinality \(m^n\) | encodes all residues \(k\bmod m\) |
| lifted divisor \(F(mx)=0\) | \(n-1\) | contains only the selected root automatically |
| full-rank Hecke/isogeny orbit closure | \(n\) | no proper toric character locus |
| Kummer incidence of Note 2030 | actual \(=\) expected \(n-1\) | no Ax excess |
| nonrational Tate Betti arc | \(1\), bi-closure \(2\) | graph closure lower bound \(3\), attained |
| OBD | one dependent nonzero branch | sufficient only together with \(\mathrm {TLS}_{n-1}\) |
| HBP | \(d\) same-polynomial collinear returns | unconditionally sufficient; FTALS-equivalent |

The geometric operations in the first six rows are proved and useful for
locating the missing arrow.  None implies either of the last two rows.

## 9. What a genuinely new theorem would have to say

There are two honest targets.

1. **One-root numerical descent.**  Prove OBD by showing that a nonlinear
   numerical period relation at one root in a finite Kummer/Hecke fibre
   persists at a nonprincipal root.  This is enough only after TLS and is
   FTALS-equivalent under that hypothesis.
2. **Rational stabilizer production.**  Prove that the selected lifted
   divisor has a nonzero rational unipotent stabilizer, or at least the
   finite packet HBP.  This closes the branch without TLS, but as a uniform
   statement is already equivalent to FTALS.

Ordinary Hecke functoriality transports motives, points, tensors, and
linear comparison maps.  It does not transport arbitrary polynomial
relations between numerical matrix entries unless those relations have
first been shown to be motivic.  That preliminary assertion is the
Grothendieck-period/TLS frontier identified in Notes 2030, 2033, 2037, and
2039.

## 10. Primary references and guardrail

1. Z. Gao, [*Mixed Ax--Schanuel for the universal abelian varieties and
   some applications*](https://arxiv.org/abs/1806.01408), Compos. Math.
   **156** (2020), 2263--2297.
2. Z. Gao, [*Towards the Andre--Oort conjecture for mixed Shimura
   varieties*](https://arxiv.org/abs/1310.1302), especially the mixed
   Shimura and Hecke-translate formalism.
3. R. Richard and A. Yafaev,
   [*Height functions on Hecke orbits and the generalised
   Andre--Pink--Zannier conjecture*](https://arxiv.org/abs/2109.13718).
4. F. Barroero and G. A. Dill,
   [*Hecke orbits and the Mordell--Lang conjecture in distinguished
   categories*](https://arxiv.org/abs/2401.11193).
5. J. Tate, [*A review of non-Archimedean elliptic
   functions*](https://people.math.harvard.edu/~ctm/home/text/others/tate/tate-unif/tate-unif.pdf).

These references provide the algebraic correspondences, orbit frameworks,
special-subvariety setting, and Tate uniformization used in the audit.
They are not cited as proving OBD, HBP, TLS, or ALS.  In particular, no
unproved Zilber--Pink or Andre--Pink statement is promoted to a theorem.

Run

    python tools/check-note2045-hecke-isogeny-branch-audit.py
