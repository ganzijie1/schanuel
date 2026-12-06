# Positive capacity cannot be taken inside an isolated exponential incidence

The all-height RGL is a local algebraic theorem, but the proposed
positive-capacity bridge in Note 1250 needs a correction.  The capacity set
cannot simultaneously lie in the defect locus and preserve the exponential
incidence when the Ax--Schanuel reduction has made that incidence isolated.

## 1. The two analytic spaces must not be conflated

Let

\[
 W\subset\mathbf G_a^m\times\mathbf G_m^m,
 \qquad
 \Gamma_{\exp}=\{(x,e^x)\},
 \qquad p=(c,e^c).
\]

The arithmetic determinant is naturally a rational section on `W`.  The
analytic annihilation identity, however, is available on the exponential
graph.  It is available on `W` only at points of

\[
                         Z=W(\mathbf C)\cap\Gamma_{\exp}.       \tag{1}
\]

After the positive-dimensional exceptional branches have been removed,
the relevant germ `Z_p` is zero-dimensional.  Hence there is a complex
neighbourhood `U` of `p` in the ambient variety with

\[
                         U\cap Z=\{p\}.                         \tag{2}
\]

Every standard logarithmic or Green capacity of a singleton is zero.
Consequently no positive-capacity subset of `U` can both lie on `W` and
preserve the exact exponential incidence used by the defect annihilation.

## 2. Why a neighbourhood in `W` does not repair this

One may choose a positive-capacity analytic set `E subset U cap W(C)`, but
for `z in E\setminus{p}` one generally has

\[
                         z\notin\Gamma_{\exp}.                  \tag{3}

Thus the infinite interpolation functional whose tail makes the selected
determinant small is not zero there.  A sup-norm estimate on `E` cannot be
deduced from its vanishing at `p`.  Doing so would silently replace a
single-point exponential relation by a family of exponential relations.

Conversely, if an analytic set of positive capacity through `p` in `W`
did satisfy the exponential incidence, its analytic closure would give a
positive-dimensional component of (1), exactly the branch already excluded
by the Ax--Schanuel/minimality step.

## 3. Why the standard slope criteria do not directly apply

Bost's arithmetic slope and algebraization criteria use evaluation maps at
formal germs based at number-field points, together with norms at all
archimedean and nonarchimedean places.  Bost--Chambert-Loir's capacitary
criteria likewise attach adelic size data to an arithmetic formal germ or
analytic curve.  Here `p` is the `K`-generic complex point of a
positive-dimensional `W`; evaluation at `p` is an embedding

\[
                         K(W)\hookrightarrow\mathbf C,          \tag{4}

not a number-field place and not a prime divisor of a function-field
model.  The geometric product formula therefore has no positive-mass term
equal to `log|f(p)|`.

This is not fixed by the local packet determinant.  RGL controls the rank
and leading coefficient of the evaluation complex; it does not create the
missing arithmetic place or spread (4) over a positive-capacity incidence
set.

## 4. Correct alternatives

After local RGL, an arithmetic completion must supply one of the following
genuinely new inputs.

1. **Defect-preserving algebraic specialization.**  Produce algebraic
   fibres that preserve the exponential incidence, the defect annihilation,
   simplicity, and packet nonvanishing, with uniform heights.
2. **A single-embedding transcendence measure.**  Bound a nonzero element
   of `K(W)` from below at the specified generic embedding (4) using more
   than its divisor degree and coefficient height.
3. **An arithmetic analytic leaf.**  Construct an adelic formal/analytic
   germ carrying the packet at all places, with the selected complex germ
   as one fibre and with a strict negative slope.

Ordinary specialization does not preserve `Y=e^X`; the function-field
product formula does not see (4); and the third alternative would require
new arithmetic-leaf data.  These are not consequences of Ax--Schanuel.

## 5. Revised global gate

The positive-capacity packet theorem of Note 1250 is valid only after it is
augmented by an **incidence-spreading hypothesis**: the analytic smallness
must hold on an adelically meaningful positive-capacity family, not merely
at the isolated point `p`.  In the present route that hypothesis is still
unproved and cannot be inferred from local RGL.

Thus the next global target is not just a sharper pole count.  It is to
construct one of the three arithmetic interfaces in Section 4 and then
show that the RGL determinant has a strict height/capacity advantage in
that interface.

## 6. References used for the audit

The relevant existing frameworks are J.-B. Bost, *Evaluation maps, slopes,
and algebraicity criteria*, and J.-B. Bost--A. Chambert-Loir, *Analytic
curves in algebraic varieties over number fields*.  Both formulate
capacity through arithmetic formal germs/evaluation maps with adelic size
data; neither turns a chosen transcendental generic complex point into a
new place of the product formula.
