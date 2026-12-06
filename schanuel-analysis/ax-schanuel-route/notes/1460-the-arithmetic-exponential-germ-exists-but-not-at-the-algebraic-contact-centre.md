# The arithmetic exponential germ exists, but not at an algebraic contact centre

## 1. A necessary correction to the specialization slogan

Note 1458 proves that the only algebraic point on the standard exponential
graph is `(0,1)^n`.  This does **not** mean that no arithmetic exponential
formal germ exists.  The standard graph itself is the horizontal leaf of
the algebraic distribution

\[
 D_i=\partial_{x_i}+y_i\partial_{y_i}                 \tag{1.1}
\]

through the algebraic point `(0,1)^n`; its Taylor coefficients `1/k!` have
the familiar arithmetic structure.  The obstruction is instead a mismatch
of centres:

\[
 \boxed{\text{the arithmetic germ is centred at }(0,1)^n,
 \quad\text{but the exceptional contact with }V\text{ is at }p.} \tag{1.2}
\]

For a nontrivial hypothetical counterexample, `p` is transcendental and is
not `(0,1)^n`.

## 2. Translating the contact point loses the given number-field model

In one coordinate write `p=(a,b)` with `b=e^a`.  Translation in
`G_a x G_m` sends

\[
                    (T,Z)\longmapsto(a+T,bZ).          \tag{2.1}
\]

If `F(X,Y)` is an algebraic equation of `V` over a number field `K`, its
standard translated representative is

\[
                    F(a+T,bZ)\in K(a,b)[T,Z^{\pm1}].  \tag{2.2}
\]

The translated horizontal leaf is `Z=e^T`, and the contact has moved to
`T=0`.  These displayed coefficients are now only **a priori** in
`K(a,b)`.  For `a\ne 0`, Lindemann--Weierstrass prevents both `a` and
`b=e^a` from being algebraic, so this ambient coefficient field is not a
number field.  Thus translation loses the given `K`-model and supplies no
canonical adelic lattice for the translated presentation.

One must not strengthen this to the unconditional claim that the
translated ideal has no number-field model.  Coefficient cancellations or
a positive-dimensional translation stabilizer can make the whole translated
variety descend even when the displayed generators involve `a,b`.  For
example, `V:y=1` and `p=(2 pi i,1)` give the translated equation `Z=1`
over `Q`.

There is a clean sufficient condition excluding this escape.  Put
`W=p^(-1)V`.  If `Stab(V)` is finite and both `V` and `W` are defined over
`Qbar`, the orbit map `tau_V:g mapsto gV` to the Hilbert scheme is defined
over `Qbar`, and its fibre over `[W]` is the finite coset
`p^(-1)Stab(V)`.  Thus that fibre is a finite `Qbar`-scheme, so `p` is
algebraic, contrary to a nontrivial exponential point.  The present
minimal-counterexample reductions do not
prove finiteness of the full mixed additive--toric stabilizer in all cases;
therefore descent of the translated ideal must remain an explicit extra
hypothesis rather than being silently ruled out.

Equivalently, with `delta=partial_X+Y partial_Y`, the leaf Taylor expansion
at `p` is

\[
 F(a+T,be^T)=\sum_{k\geq0}{(\delta^kF)(a,b)\over k!}T^k. \tag{2.3}
\]

Although `delta` and `F` are defined over `K`, the evaluated coefficients
belong a priori only to `K(a,b)`.  The algebraic connection does not by
itself make evaluation at a transcendental horizontal point arithmetic.

## 3. Keeping the arithmetic centre moves the zero away from the jet

One can instead keep the standard arithmetic germ at the origin and study

\[
                         f_F(T)=F(T,e^T).               \tag{3.1}
\]

Then `f_F(a)=0` records `p\in V\cap Gamma_exp`, but this is a zero at the
transcendental parameter `T=a`, not a Taylor-vanishing condition at the
arithmetic centre `T=0`.  Bost--Herblot evaluation maps filter Taylor
coefficients at their algebraic base point.  They do not turn a remote
zero of (3.1) into high-order vanishing at the origin.

Global trajectory zero estimates can count or bound remote zeros under
their D-property hypotheses, but the existing lower bounds allow
exceptional disks and do not give a product-formula lower bound at the
prescribed zero `a`.  Hence moving from local slopes to global trajectory
theory does not presently close (1.2).

## 4. Exact transport theorem that would be sufficient

The missing result is not merely an arithmetic formal-germ theorem; that
object already exists at `(0,1)^n`.  What is needed is one of:

1. a parallel-transport theorem carrying the normed conormal/contact class
   from `p` to the algebraic origin with cost `o(W_T)`;
2. a global arithmetic zero estimate for `F(T,e^T)` at its prescribed
   transcendental zero, strong enough to replace centre-based slopes; or
3. a rigidity theorem forcing the exceptional contact to extend along the
   leaf until it reaches an algebraic centre, at which point Ax--Schanuel
   would classify it; or
4. a controlled number-field descent of the translated ideal/formal
   contact, together with its integral lattice and comparison height.

Ordinary algebraic parallel transport gives (2.3), whose coefficients are
evaluations at `p`; ordinary analytic continuation gives no finite-place
lattice.  Therefore neither supplies item 1.

## 5. Consequence

This closes a possible ambiguity in Notes 1455 and 1458.  The formal
exponential leaf is arithmetic at algebraic centres, including the origin.
What is not supplied is the simultaneous arithmeticity of the **centre,
translated variety, and exceptional contact**.  In the finite-stabilizer
case it genuinely fails by the Hilbert-orbit argument above; without that
hypothesis it is an unresolved descent alternative.  Any future slope
argument must account for this three-way compatibility rather than merely
construct the exponential formal series again.

`tools/check-translated-exponential-germ.py` verifies the polynomial
translation and the first Taylor coefficients in (2.3).
