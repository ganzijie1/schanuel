# The minimal circuit forces the final Fitting system to remain adelic

## Status

- **THEOREM:** if `I_exp=m` in the complex completed circuit ring and
  `I_exp subset sqrt(J)`, then `J` is `m`-primary and all Hilbert--Samuel
  truncation lengths are bounded.
- **CORRECTION:** a fixed completed complex bordered presentation cannot
  itself simultaneously realize radical containment and unbounded Fitting
  length.  Note 813's finite-presentation target must therefore be read as
  an adelic/integral presentation whose complex fibre is only one component.
- **REDUCTION:** the contradiction must compare finite-place Fitting lengths
  with the complex residual support before specializing to the complex
  completed ring.  Passing to the complex fibre too early erases the
  arithmetic length that is supposed to contradict it.
- **OPEN:** construct one coherent adelic Fitting module with a complex
  residual coefficient and finite-place growing elementary divisors.

## 1. The local algebra obstruction

Let

\[
 R=\mathbf C[[z_1,\ldots,z_d]],\qquad \mathfrak m=(z_1,\ldots,z_d),
\]

and suppose the selected minimal circuit has residual ideal

\[
 I_{\exp}=\mathfrak m.                                     \tag{1.1}
\]

If a closed ideal `J` satisfies

\[
 I_{\exp}\subset\sqrt J,                                  \tag{1.2}
\]

then `m subset sqrt(J)`. Since `J subset m` for a nontrivial residual
system, maximality of `m` gives

\[
 \sqrt J=\mathfrak m.                                      \tag{1.3}
\]

Thus `J` is `m`-primary. The quotient `R/J` has dimension zero, and its
Hilbert--Samuel function is eventually constant:

\[
 \operatorname{length}_R R/(J+\mathfrak m^{N+1})
 =\operatorname{length}_R R/J
 \quad (N\gg0).                                             \tag{1.4}
\]

This is the commutative-algebra form of the full-rank residual Jacobian
obstruction. It proves that a complex fixed ideal satisfying (1.2) can never
have unbounded truncation length.

## 2. Why this is not a contradiction in the route

The intended proof is by contradiction. An arithmetic construction is
supposed to produce finite-place Fitting lengths which grow with the
interpolation/Frobenius level, while the complex realization of the same
system is forced onto the residual leaf. The product formula would then
claim that one common object has both:

\[
 \text{unbounded finite-place length},
 \qquad
 \sqrt{J_\mathbf C}\supset\mathfrak m.                     \tag{2.1}
\]

Equation (1.4) says that the second condition forbids the first after
specialization to `C`. That is the desired contradiction, not an assumption
which can be built into a complex presentation from the start.

Therefore the arithmetic object must be kept over an integral/adelic base
`A` with a complex comparison map and finite-place lattices. Its finite-level
Fitting ideals are ideals of `A`, and only their complex support is compared
with `I_exp`. One must not replace `A` by `A tensor C` before measuring the
finite-place valuation.

## 3. Corrected form of the coherent-system target

The proper target is a diagram

\[
\begin{array}{ccc}
 A &\longrightarrow& R_{\mathbf C} \\
 \downarrow&&\downarrow\\
 A/\mathfrak p_v^{e_N}&\longrightarrow& R_{v,N}
\end{array}                                                 \tag{3.1}
\]

with one finitely presented bordered complex `B_A` over `A`, together with:

1. a complex coefficient whose support contains the exponential residual
   leaf;
2. a finite-place primitive Yoneda class whose elementary divisor grows;
3. base-change-compatible Fitting ideals in `A`; and
4. an adelic norm/product-formula inequality comparing the finite divisor of
   `Fitt(B_A)` with the complex size of its selected coefficient.

Only after the product formula has produced the impossible inequality may one
pass to the complex completion and invoke (1.4).  The complex ideal is then
the *contradiction output*, not the source of the growing length.

## 4. Consequence for the Airy construction

Notes 802--811 construct the finite-place side after choosing a good
Teichmueller fibre.  They do not yet construct `B_A` over one arithmetic
base `A`; each fixed fibre permits a lattice rescaling whose denominator is
constant for that fibre but need not be compatible across all levels and
places.

Thus the next required statement is stronger than local Airy Yoneda
nonvanishing:

\[
 \boxed{
 \text{the Airy primitive row must descend to one adelic bordered complex
 over }A.}
\]

The descent must retain the row's primitive class while allowing its local
elementary divisors to grow. A single complex finite matrix cannot encode
this growth without violating (1.4).

## 5. Relation to Ax--Schanuel

Once the adelic product formula yields a common Fitting section with
unbounded finite-place length and complex radical containment, the passage to
the completed complex ring gives a fixed `m`-primary ideal with the same
unbounded lower bound, contradicting (1.4). Equivalently, the arithmetic
construction would produce the nonconstant residual arc of Note 503, which
the full-rank Jacobian excludes.

The contradiction is therefore an *adelic-to-complex incompatibility*. It
is not a purely complex construction and not a purely local p-adic one.

## 6. Verdict

`PROVED`: minimal-circuit radical containment forces bounded complex
Hilbert--Samuel length.

`CORRECTED`: the final Yoneda/Fitting object must remain adelic until after
the product-formula comparison; Note 813's presentation target cannot be
interpreted as an ordinary finite complex presentation over `C[[z]]`.

`OPEN`: construct the coherent adelic bordered complex carrying both the
complex exponential coefficient and the growing finite Airy/theta divisor.
