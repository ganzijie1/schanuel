# Note 1854. Canonical heights detect the toric cycle but not the exponential anchor

## 1. Verdict

Cross-degree normalization does produce one mathematically canonical
invariant, but only after projecting to the algebraic torus. For an
irreducible toric subvariety \(Z\subset\mathbf G_m^n\), its normalized
height is

\[
 \widehat h(Z)=\deg(Z)\lim_{\ell\to\infty}
       \frac{h([\ell]Z)}{\ell\,\deg([\ell]Z)}.         \tag{1.1}
\]

It has exactly the desired algebraic conclusion:

\[
 \widehat h(Z)=0
 \quad\Longleftrightarrow\quad
 Z\text{ is a torsion translate of a subtorus}.       \tag{1.2}
\]

Thus a proof that defect one plus a standard-exponential anchor forces
\(\widehat h(\overline{\pi_T(V)})=0\) would close the positive-growth
branch.

The canonical-height formalism does **not** prove that premise. It is an
invariant of the algebraic cycle and its algebraic points. The selected
point \(e^a\) is generally transcendental, so it has no Weil height and
supplies no small algebraic point of \(Z\). Even when \(e^a\) is
algebraic, standard exponentiation does not force height zero:
\(e^{\log 2}=2\) and \(\widehat h(2)=\log 2>0\).

The mixed map

\[
 F_m(x,y)=(mx,y^m)                                    \tag{1.3}
\]

has two different divisor weights,

\[
 F_m^*H_A=H_A,\qquad F_m^*H_T=mH_T,                   \tag{1.4}
\]

so it is not polarized by any ample combination of \(H_A\) and \(H_T\).
There is therefore no canonical mixed dynamical height with both the
usual positivity and torsion-coset vanishing theorem. Geometric Okounkov
bodies recover the multidegree exponent \(\kappa\) already found in Note
1847; arithmetic Okounkov bodies merely repackage the same missing
adelic-height input.

The route is consequently closed as a standalone argument. Its exact new
gate is an **exponential-to-small-points transfer**:

\[
 \text{standard-exp defect-one anchor}
 \quad\Longrightarrow\quad
 \widehat\mu_{\rm ess}(Z)=0
 \quad\text{or equivalently}\quad \widehat h(Z)=0.     \tag{1.5}
\]

No current step proves (1.5).

## 2. Why the partial-exponential cocycle is not a classical counterexample

Note 1847 used a positive real transcendental \(u>1\) and the partial
homomorphism

\[
 E((r+s\sqrt2)u)=u^r(u+1)^s.                          \tag{2.1}
\]

In particular \(E(u)=u\). If this were the restriction of the standard
complex exponential, then

\[
                         e^u=u.                       \tag{2.2}
\]

But \(u>1\) is real and \(e^u>u\). Hence (2.1) does not satisfy the new
standard-exponential input. The height cocycle from Note 1847 is not a
counterexample to a theorem that genuinely uses classical exponential
analysis.

Its toric projection is the curve

\[
                         Z_0:\ Y_2=Y_1+1.             \tag{2.3}
\]

This is not a torsion coset (indeed it has trivial torus stabilizer), so
the genuine toric detector gives \(\widehat h(Z_0)>0\). Thus the model
also fails the proposed height-zero conclusion. What it demonstrates is
exactly that this conclusion cannot be obtained before the
standard-exponential input is used.

This separation is essential. The model proves only that algebraic
geometry, defect bookkeeping, simplicity, and the semigroup identity do
not yield height compression. A successful theorem may exclude it using
(2.2), but then the proof must display where the analytic identity
\(d(e^z)/dz=e^z\), the period kernel \(2\pi i\mathbf Z\), or an
archimedean small-value estimate enters.

## 3. Why the mixed Chow cocycle has no privileged normalization

For the projected equations in Note 1847,

\[
 d_m=m,\qquad h_m=m\log m,                             \tag{3.1}
\]

and

\[
 d_{mn}=d_md_n,\qquad h_{mn}=d_nh_m+d_mh_n.           \tag{3.2}
\]

Dividing by degree gives

\[
 R_m:=\frac{h_m}{d_m}=\log m,\qquad R_{mn}=R_m+R_n.   \tag{3.3}
\]

Three natural-looking normalizations have incompatible outcomes:

\[
 \frac{h_m}{d_m}=\log m\to\infty,\qquad
 \frac{h_m}{d_m\log m}=1,\qquad
 \frac{h_m}{m d_m}=\frac{\log m}{m}\to0.              \tag{3.4}
\]

The last expression imitates the toric canonical normalization (1.1) and
vanishes on this non-coset mixed example. Thus blindly importing (1.1)
to \(F_m\) creates false zeroes. The reason is structural: if an ample
class is \(L=aH_A+bH_T\) with \(a,b>0\), a polarization
\(F_q^*L=\lambda L\) would require simultaneously

\[
                         \lambda=1\quad\text{and}\quad\lambda=q,     \tag{3.5}
\]

which is impossible for \(q>1\).

The additive scalar \(m\) also contributes coordinate-dependent
\(\log m\) terms. Subtracting a universal \(d_m\log m\) boundary term
makes (3.1) vanish, but this subtraction depends on the chosen
compactification and makes vanishing compatible with a non-coset. It is
not a positivity theorem.

## 4. What the genuine toric canonical height does prove

Put

\[
                         Z=\overline{\pi_T(V)}.        \tag{4.1}
\]

This is defined over a number field, so (1.1) is legitimate. The
David--Philippon/Philippon--Sombra normalization satisfies

\[
 \frac{\widehat h([m]Z)}{\deg([m]Z)}
 =m\frac{\widehat h(Z)}{\deg Z}.                      \tag{4.2}
\]

Zhang's toric Bogomolov theorem identifies zero essential minimum, or
equivalently dense algebraic points of arbitrarily small height, with a
torsion coset. The normalized-height version gives (1.2).

This is a strong *detector*, but it has no input from the chosen
exponential point:

1. If \(e^a\) is transcendental, it is a complex point of \(Z\), not an
   algebraic point to which a global Weil height applies.
2. If \(e^a\) is algebraic, being an exponential does not make it small.
   Already \(a=\log2\) gives the algebraic point \(2\) of positive height.
3. Defect one controls \(\dim V\) and transcendence degree at the anchor.
   It does not produce a Zariski-dense family in
   \(Z(\overline{\mathbf Q})\) with heights tending to zero.
4. A product formula applies to algebraic evaluations at all places.
   Evaluation at the transcendental anchor gives neither a number field
   nor nonarchimedean norms.

Hence positivity of \(\widehat h(Z)\) is fully compatible with every
currently proved algebraic consequence of the standard-exp setup.

## 5. Okounkov bodies do not add the missing bridge

A geometric Okounkov body is built from the valuation semigroup of a
graded linear series. Applied to the cycles \(V_m\), its volume and faces
encode degree and mixed-multidegree asymptotics. After anisotropic
rescaling, it can recover the active toric dimension and therefore the
exponent

\[
                         \kappa=t-s.                  \tag{5.1}
\]

This is the exact invariant already computed in Note 1847. It contains no
archimedean information about \(e^a\).

An arithmetic Okounkov body adds a concave transform coming from adelic
metrics. It can encode arithmetic volume, heights, and essential minima,
but only after those metrics over a global field have been supplied.
Choosing a flag through the transcendental anchor does not create an
adelic flag over a number field and does not restore a product formula.
Thus the arithmetic body is a visualization of \(\widehat h(Z)\) or
\(\widehat\mu_{\rm ess}(Z)\), not a proof that either vanishes.

## 6. The exact missing theorem

There are two equivalent useful targets.

### Target A: small algebraic points

Construct a Zariski-dense sequence \(z_j\in Z(\overline{\mathbf Q})\)
such that

\[
                         h(z_j)\longrightarrow0.      \tag{6.1}
\]

Zhang's theorem then makes \(Z\) a torsion coset.

### Target B: strict Chow-height surplus

Prove along an unbounded sequence \(m\) that

\[
                         h([m]Z)=o\bigl(m\deg([m]Z)\bigr).           \tag{6.2}
\]

By (1.1), this forces \(\widehat h(Z)=0\), hence the same conclusion.

Either target must use a specifically standard-exponential construction:
for example algebraic auxiliary points with controlled global heights,
or algebraic Chow-form evaluations whose archimedean smallness beats all
finite-place denominators. The current interpolation determinants provide
local analytic smallness but not the global algebraic specializations
needed for (6.1) or (6.2).

The standard-exp fact that excluded the partial model, \(e^u\ne u\) for
real \(u>1\), is not itself an arithmetic-height estimate. Until it is
amplified into Target A or B, canonical heights and Okounkov bodies do not
advance G4.

## 7. Audited conclusion

\[
\begin{array}{c|c|c}
\text{invariant}&\text{what it detects}&\text{why it stops}\\
\hline
\text{mixed multidegree/Okounkov}&\kappa=t-s&
  \text{no arithmetic or anchor data}\\
\text{mixed normalized Chow}&\text{normalization-dependent}&
  F_m\text{ is not polarized}\\
\text{toric canonical height}&\text{torsion coset iff zero}&
  \text{anchor supplies no small algebraic points}\\
\text{arithmetic Okounkov}&\text{height and essential minimum}&
  \text{requires the missing adelic metric/input}
\end{array}                                             \tag{7.1}
\]

Therefore classical canonical height is not false or too weak on the
toric cycle; it is the correct final detector. What is ruled out is using
it as an automatic consequence of defect one and one transcendental
standard-exp anchor.

## 8. Sources and reproducibility

The normalization (1.1), covariance (4.2), and comparison with ordinary
Chow height are given in the work of David--Philippon and
Philippon--Sombra on normalized heights of toric subvarieties. The
torsion-coset criterion is Zhang's toric small-points theorem. Arithmetic
Okounkov bodies encode arithmetic volumes, heights, and essential minima
through their concave transforms, but assume an adelically metrized
divisor over a global field.

Primary references:

* [Philippon--Sombra, Heights of varieties in multiprojective
  spaces](https://www.maia.ub.edu/~sombra/publications/MixedHeightsAndNss/MixedHeightsAndNss.pdf),
  especially the Tate limit defining canonical mixed heights.
* [David--Philippon, Minorations des hauteurs normalisees des
  sous-varietes des tores](https://www.numdam.org/item/ASNSP_1999_4_28_3_489_0/).
* [Zhang, Positive Line Bundles on Arithmetic
  Varieties](https://archive.ymsc.tsinghua.edu.cn/pacm_download/355/9113-plav.pdf),
  section 6 for the toric small-points/torsion-coset criterion.
* [Ballay, Arithmetic Okounkov bodies and
  positivity](https://fballay.perso.math.cnrs.fr/Okounkov_adelic_final.pdf),
  for the adelic hypotheses and the invariants encoded by the concave
  transform.

Run

    python tools/check-note1854-canonical-height-gate.py

The checker audits failure of polarization, the exact height cocycle and
its three normalizations, exclusion of the partial model by the real
standard exponential, and the positive-height standard-exp point
\(e^{\log2}=2\).
