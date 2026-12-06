# Note 1864. No ACE forces natural-scale Chow-height escape along a dense power envelope

## 1. The combined theorem

Retain the algebraic-direction branch of Note 1861:

\[
 b=e^{\lambda\alpha}\in\mathbf G_m^n(\mathbf C),\qquad
 B=\operatorname {Zcl}_{\overline{\mathbf Q}}(b)
       \subsetneq\mathbf G_m^n.                                      \tag{1.1}
\]

Put

\[
 d=\dim B,\qquad s=\dim\operatorname {Stab}(B),\qquad
 \kappa=d-s.                                                         \tag{1.2}
\]

Use the standard toric projective point height, the corresponding Chow
height \(h\), normalized height \(\widehat h\), and essential minimum
\(\widehat\mu_{\rm ess}\).  If ACE fails, then

\[
 \begin{aligned}
 B&\text{ is transverse (it lies in no proper algebraic torus coset)},\tag{1.3}\\
 W&:=\operatorname {Zcl}\bigcup_{r\ge1}[r]B=\mathbf G_m^n,            \tag{1.4}\\
 \widehat\mu_{\rm ess}(B)&>0,\qquad \widehat h(B)>0,                 \tag{1.5}\\
 \widehat\mu_{\rm ess}([r]B)&=r\widehat\mu_{\rm ess}(B),           \tag{1.6}\\
 \deg([r]B)&=\Theta(r^\kappa),                                       \tag{1.7}\\
 \frac{h([r]B)}{r\deg([r]B)}
   &\longrightarrow
     c_B:=\frac{\widehat h(B)}{\deg B}>0.                            \tag{1.8}
 \end{aligned}
\]

Consequently, for all sufficiently large \(r\),

\[
 h([r]B)\ge \frac{c_B}{2}\,r\deg([r]B),
 \qquad
 h([r]B)=\Theta(r^{\kappa+1}).                                      \tag{1.9}
\]

Thus the proposed natural-scale lower bound does exist.  It is not a
contradiction: a union of cycles can be Zariski dense while their degrees,
essential minima, and Chow heights all escape to infinity.  Zariski
closure forgets arithmetic height.

This also joins the height route exactly to the TFDC theorem of Note 1861:

\[
 \begin{array}{c}
 \neg\mathrm{ACE}\iff\neg\mathrm{TFDC}
 \Longrightarrow B\text{ transverse}
 \Longrightarrow c_B>0,                                             \tag{1.10}\\[2mm]
 h([r]B)=o(r\deg([r]B))\text{ on an unbounded subsequence}
 \Longrightarrow \widehat h(B)=0
 \Longrightarrow B\text{ torsion coset}
 \Longrightarrow\mathrm{ACE}\iff\mathrm{TFDC}.                    \tag{1.11}
 \end{array}
\]

The first implication in (1.10) is not reversible: a non-torsion
algebraic translate can have ACE and positive normalized height.  Target B
therefore proves a torsion form of ACE, which is stronger than arbitrary
ACE.

The lower side of the height squeeze is now complete.  The sole missing
side remains a specifically standard-exponential proof of the little-\(o\)
upper bound in (1.11), or an equivalent dense-small-points construction.

## 2. No ACE implies transversality and positive height

If \(B\subset cH\) for a proper subtorus \(H\subsetneq\mathbf G_m^n\)
and an algebraic point \(c\), choose a nonzero character
\(m\in\mathbf Z^n\) trivial on \(H\).  On \(B\),

\[
                             x^m=c^m\in\overline{\mathbf Q}^{*}.     \tag{2.1}
\]

In particular \(b^m\) is algebraic, which is ACE.  Hence no ACE implies
(1.3), not merely that \(B\) is non-torsion.  In particular \(B\) is not a
torsion translate.

The toric Bogomolov theorem and the normalized-height zero criterion give

\[
 B\text{ not torsion}
 \quad\Longrightarrow\quad
 \widehat\mu_{\rm ess}(B)>0,
 \quad \widehat h(B)>0.                                              \tag{2.2}
\]

Note 1861 proves both

\[
 \mathrm{ACE}\iff\mathrm{TFDC},
 \qquad
 W\ne\mathbf G_m^n
 \iff B\subseteq\{Y^m=1\}\text{ for some }m\ne0.                   \tag{2.3}
\]

Taking contrapositives supplies the first two arrows in (1.10) and the
density statement (1.4).

## 3. Essential minimum scales exactly

For the standard embedding

\[
 \iota(x)=(1:x_1:\cdots:x_n),                                       \tag{3.1}
\]

the absolute logarithmic point height satisfies

\[
                             h(x^r)=r h(x).                           \tag{3.2}
\]

At each place this follows by raising
\(\max(1,|x_1|_v,\ldots,|x_n|_v)\) to the \(r\)-th power.

The restriction

\[
                         [r]:B\longrightarrow B_r:=[r]B              \tag{3.3}
\]

is finite and surjective.  Its geometric fibres differ coordinatewise by
roots of unity, so all preimages have the same height.  Therefore

\[
 [r]\{x\in B(\overline{\mathbf Q}):h(x)\le T/r\}
 =\{z\in B_r(\overline{\mathbf Q}):h(z)\le T\}.                      \tag{3.4}
\]

Finite dominant maps preserve Zariski density after taking full inverse
images.  Passing to the density threshold in (3.4) proves (1.6).

For any fixed \(T\), points of height at most \(T\) are therefore not
Zariski dense in \(B_r\) once
\(r>T/\widehat\mu_{\rm ess}(B)\).  This does not put those small points,
as \(r\) varies, inside one common proper closed subset.  In particular it
does not contradict (1.4), nor does it create a Northcott argument because
the algebraic degrees of the points are unbounded.

## 4. Degree and ordinary Chow-height escape

For the toric variety \(B\), the parameter \(t\) of Note 1847 is
\(t=\dim B=d\).  Its exact multidegree formula gives

\[
                             \deg(B_r)=\Theta(r^{d-s}),               \tag{4.1}
\]

including the bounded periodic factor from the component group of the
stabilizer.  This proves (1.7).

The Tate-limit definition of normalized toric height is

\[
 \widehat h(B)
   =\deg(B)\lim_{r\to\infty}
        \frac{h(B_r)}{r\deg(B_r)}.                                   \tag{4.2}
\]

Thus (2.2) and (4.2) prove the positive full-sequence limit (1.8).  Its
eventual lower and upper bounds, combined with (4.1), prove (1.9).

This is more precise than merely observing positivity of canonical
height.  It identifies the asymptotic of the **ordinary, cross-degree
Chow heights**:

\[
 h(B_r)=\left(\frac{\widehat h(B)}{\deg B}+o(1)\right)
             r\deg(B_r).                                             \tag{4.3}
\]

There is no extra \(\log r\) in this polarized toric formula.  The
\(r\log r\) cocycle of Note 1847 belongs to a mixed additive--toric
projection and is not the toric Tate normalization.

## 5. Exact opposition to Target B

Let \(R\subset\mathbf N\) be unbounded.  If Target B holds,

\[
                         h(B_r)=o(r\deg B_r),\qquad r\in R,           \tag{5.1}
\]

then the subsequence of the quotient in (4.2) tends to zero.  Since the
full sequence has one limit, \(\widehat h(B)=0\).  The zero criterion makes
\(B\) a torsion coset; a nonzero character of its quotient is constant at
a root of unity, hence ACE.  By Note 1861 this also produces TFDC.

Conversely, no ACE gives

\[
 \liminf_{r\to\infty}\frac{h(B_r)}{r\deg B_r}=c_B>0,                 \tag{5.2}
\]

so (5.1) is impossible.  Target B and no ACE are exact asymptotic
opposites.  This proves no new upper bound: it proves that the entire
remaining burden is the upper bound.

The power-envelope density cannot help with that burden.  Under no ACE we
simultaneously have

\[
 \boxed{
   \operatorname {Zcl}\bigcup_rB_r=\mathbf G_m^n,
   \quad
   \widehat\mu_{\rm ess}(B_r)=r\widehat\mu_{\rm ess}(B),
   \quad
   h(B_r)\sim c_Br\deg(B_r).
 }                                                                  \tag{5.3}
\]

These statements concern respectively Zariski topology, algebraic point
heights, and Chow heights; none reverses either of the others.

## 6. Strict consistency models

The free curve

\[
 C:t\longmapsto(t,t+1,t+2)\subset\mathbf G_m^3                      \tag{6.1}
\]

has no constant nonzero character: valuations at \(0,-1,-2\) force the
three character exponents to vanish.  Hence its total power envelope is
the full torus by Note 1861.  It is not a torsion coset, so its normalized
height and essential minimum are positive, and (1.6)--(1.9) apply.  At a
transcendental generic \(t\), a nonconstant character value cannot be
algebraic: clearing negative exponents would give a nonzero polynomial
equation over \(\overline{\mathbf Q}\) for \(t\).  Thus the selected point
has no ACE.

This curve is not claimed to come from standard exponentiation.  It shows
strictly that transversality, no ACE, dense power envelope, positive
essential minimum, and natural-scale Chow-height escape are algebraically
compatible.

The defect-one partial-exponential model of Note 1847 gives the same
warning with the free curve \((t,t+1)\).  It has all the algebraic and
height features above but is excluded from the classical problem by
\(E(u)=u\ne e^u\) for real \(u>1\).  Therefore any contradiction must use
the standard exponential exactly where it creates the missing upper bound.

## 7. Frontier and reproducibility

For the Ax--Schanuel/exceptional-intersection route the audited ledger is

\[
 \begin{array}{c|c}
 \text{proved under no ACE}&\text{still missing}\\ \hline
 \neg\mathrm{TFDC},\ B\text{ transverse}&
 \text{an exp-compatible algebraic small-point packet}\\
 W=\mathbf G_m^n&
 \text{a bounded-height dense packet, not just a dense cycle union}\\
 \deg(B_r)=\Theta(r^\kappa)&
 h(B_r)=o(r\deg B_r)\text{ on an unbounded sequence}\\
 h(B_r)\sim c_Br\deg(B_r),\ c_B>0&
 \text{a standard-exp mechanism forcing }c_B=0
 \end{array}                                                         \tag{7.1}
\]

There is no remaining lower-bound problem.  One must not infer the missing
upper bound from the transcendental incidence \(e^{\lambda\alpha}\in B\),
defect one, Ax--Schanuel, or local Hermite smallness.

The Tate-limit normalization is described by
[Philippon--Sombra](https://arxiv.org/abs/math/0406476), and normalized
heights of torus subvarieties by
[David--Philippon](https://www.numdam.org/item/ASNSP_1999_4_28_3_489_0/).
The toric small-points criterion is recalled in
[Burgos Gil--Philippon--Sombra](https://www.maia.ub.edu/~sombra/publications/Small_points/Small_points.pdf).

Run

```text
python tools/check-note1864-power-orbit-height-escape.py
```

The checker audits the exponent ledger, positive-limit lower bound, point
height and threshold scaling on finite samples, free-curve divisor
certificate, and Target-B/no-ACE opposition.  It does not prove toric
Bogomolov, ACE, Ax--Schanuel, or Schanuel's conjecture.
