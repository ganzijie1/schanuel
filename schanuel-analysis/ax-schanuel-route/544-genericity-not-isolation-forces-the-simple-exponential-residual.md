# Genericity, not isolation, forces the simple exponential residual

## Status

`STRICT AUDIT / REPAIRED THEOREM / COUNTEREXAMPLES TO OVERSTATEMENT`.
The core conclusion of Notes 430 and 531 is correct under the full
minimal-circuit hypotheses:

\[
 \operatorname {rank}
 \left.(d\log y_i-dx_i)_{i=1}^n\right|_{T_pW}=n-1,
 \qquad I_{\exp}=\mathfrak m.                            \tag{0.1}
\]

It is not a consequence of set-theoretic isolation alone, nor of the local
intersection scheme merely having finite length.  The decisive additional
input is that `p` is a `Qbar`-generic complex point of the algebraic variety
`W`.  That condition promotes the rank at `p` to the generic rank of an
algebraic differential matrix.  The rank is then constant near `p`, and the
holomorphic constant-rank theorem produces a positive-dimensional common
level fibre if the rank is deficient.

The closed-one-form/Frobenius proof in Note 430 can be made valid, but the
constant-rank proof is shorter and exposes exactly where genericity is used.
The phrase "transverse intersection" should also be avoided in its ordinary
ambient sense: `dim W=n-1` and `dim Gamma_exp=n` inside a `2n`-fold, so their
tangent spaces can never span the whole ambient tangent space.  The verified
property is a *simple reduced residual on W*, or maximal possible tangent
separation.

## 1. Three distinct local conditions

Let

\[
 R=\mathbf C\{t_1,\ldots,t_d\}
 \quad\text{or}\quad
 \mathbf C[[t_1,\ldots,t_d]],
 \qquad \mathfrak m=(t_1,\ldots,t_d),
\]

and let `I=(f_1,...,f_s) subset m`.

The following conditions must not be conflated.

1. **Set-theoretically isolated:** the germ of `V(I)` is `{0}`.  Equivalently
   `sqrt(I)=m`.
2. **Scheme finite:** `R/I` has finite length.  In this Noetherian analytic or
   complete local setting this is equivalent to `I` being `m`-primary, hence
   equivalent to condition 1.
3. **Reduced simple point:** `R/I=C`, equivalently `I=m`.

Only the third condition forces the residual Jacobian to have rank `d`.
Indeed the Jacobian rank is the dimension of the span of the classes

\[
 [f_i]\in\mathfrak m/\mathfrak m^2.                      \tag{1.1}
\]

Therefore

\[
 \operatorname {rank}J(0)=d
 \Longleftrightarrow I+\mathfrak m^2=\mathfrak m
 \Longleftrightarrow I=\mathfrak m,                      \tag{1.2}
\]

where the last equivalence is Nakayama's lemma.  A reduced Artin local
`C`-algebra is a field, so a reduced isolated point also gives `R/I=C`.

Thus the implications are

\[
 \text{full residual rank}
 \Longleftrightarrow\text{reduced simple residual}
 \Longrightarrow\text{finite}
 \Longleftrightarrow\text{set-theoretically isolated},   \tag{1.3}
\]

and the reverse implication on the right is false.

## 2. An exponential counterexample to the false implication

The failure persists even for the exact logarithmic residual used in Note
430.  In `G_a x G_m`, take the algebraic curve

\[
 W:\quad y=1+x
\]

and the point `p=(0,1)`.  On `W`, with parameter `x`, the exponential
residual is

\[
 f(x)=y-e^x=1+x-e^x=-\frac{x^2}{2}+O(x^3).               \tag{2.1}
\]

The zero germ is set-theoretically isolated and

\[
 \mathbf C\{x\}/(f)\simeq\mathbf C\{x\}/(x^2)
\]

has length two, but `df(0)=0`.  The associated algebraic logarithmic form is

\[
 \omega=\frac {dy}{y}-dx
 =\left(\frac1{1+x}-1\right)dx
 =-\frac{x}{1+x}dx,                                     \tag{2.2}
\]

which is closed and vanishes at `p`.  Hence neither exponential form nor
closedness turns isolation into simplicity.

There is no contradiction with (0.1): `(0,1)` is not a `Qbar`-generic point
of the curve `W`.  The rank of (2.2) is one generically on `W` and drops only
at this special algebraic point.  More generally, replacing `1+x` by the
degree-`m-1` Taylor polynomial of `e^x` gives an isolated residual of order
`m`.  Arbitrarily large finite multiplicity is therefore compatible with
the same elementary exponential geometry at nongeneric points.

## 3. The corrected generic-point theorem

Let `k subset C` be an algebraically closed field, in the application
`k=Qbar`.

### Theorem 3.1 (generic isolated exponential fibre is simple)

Let `W subset G_a^n x G_m^n` be an irreducible `k`-variety of dimension
`d`, and let `p in W(C)` be `k`-generic, meaning that evaluation at `p`
embeds `k(W)` into `C`.  Suppose

\[
 y_i(p)=e^{x_i(p)}\qquad(1\le i\le n),                   \tag{3.1}
\]

and the germ at `p` of `W(C) cap Gamma_exp` is
set-theoretically isolated.  Then `W` is smooth at `p`,

\[
 \operatorname {rank}_p(\omega_1,\ldots,\omega_n)=d,
 \qquad \omega_i=\frac {dy_i}{y_i}-dx_i,                 \tag{3.2}
\]

and the residual ideal in `O_{W(C),p}` and in its completion is the maximal
ideal.  In particular the intersection scheme on `W` is reduced of length
one.

### Proof

The singular locus of the reduced irreducible `k`-variety `W` is a proper
`k`-closed subset in characteristic zero.  A `k`-generic point cannot lie in
it, so `W` is smooth at `p`.

Let `rho` be the rank in (3.2).  All coefficients of every wedge
`omega_(i_0) wedge ... wedge omega_(i_r)` are rational functions over `k` in
an algebraic local frame.  If such a coefficient vanishes at `p`, genericity
of `p` says that it is zero in `k(W)`.  Conversely, a nonzero rational
coefficient cannot vanish at `p`, since its zero locus is a proper `k`-closed
subset.  It follows that `rho` is the generic rank of the differential
matrix.  After shrinking an analytic neighborhood of `p`, one nonzero
`rho`-minor stays nonzero and every `(rho+1)`-minor remains identically zero.
Thus the rank is constant and equal to `rho` on that neighborhood.

Choose local holomorphic logarithms and define

\[
 g_i=\log\frac {y_i}{y_i(p)}-(x_i-x_i(p)).                \tag{3.3}
\]

Then `g_i(p)=0` and `dg_i=omega_i`.  The holomorphic map
`g=(g_1,...,g_n)` has constant rank `rho`.  By the holomorphic constant-rank
theorem its zero fibre through `p` is a smooth germ of dimension `d-rho`.
On this fibre,

\[
 \frac {y_i}{y_i(p)}e^{-(x_i-x_i(p))}=1.
\]

Using (3.1), this is exactly `y_i=e^{x_i}`.  Hence the fibre lies in
`W cap Gamma_exp`.  Isolation forces `d-rho=0`, proving (3.2).

At `p`,

\[
 d(y_i-e^{x_i})=y_i(p)\omega_i,                          \tag{3.4}
\]

and every `y_i(p)` is nonzero.  Thus the residual Jacobian has rank `d`.
Equation (1.2) gives `I_exp=m` in the convergent local ring, and completion
preserves the equality. `square`

For the minimal Schanuel circuit, Note 1 supplies isolation, Note 408 gives
`dim W=n-1`, and the definition `W=Zcl_Qbar(p)` gives precisely the genericity
used above.  Theorem 3.1 therefore verifies the core conclusion of Note 430.

## 4. Audit of the Frobenius proof

The original Frobenius route is also valid once its constant-rank premise is
made explicit.

1. Each `omega_i` is an algebraic regular one-form on the torus chart and is
   closed: `d(dy_i/y_i)=0` and `d(dx_i)=0`.
2. Genericity, not closedness, makes
   `D=intersection ker(omega_i)` a vector subbundle of rank `d-rho` near `p`.
3. If local vector fields `X,Y` lie in `D`, then Cartan's formula gives
   `omega_i([X,Y])=-d omega_i(X,Y)=0`.  Thus `D` is involutive.
4. Holomorphic Frobenius gives a leaf through `p`.  Each `g_i` in (3.3) has
   zero differential on the leaf and is therefore constant there.
5. Its value at `p` is zero, so the leaf lies in the exponential graph.  If
   `rho<d`, this contradicts isolation.

The gap would occur if step 2 were omitted.  Closed one-forms with a
rank-dropping singular distribution, such as (2.2), do not produce a leaf of
the dimension of the kernel at the singular point.  The generic-point argument
is exactly what rules out that rank jump in the minimal circuit.

## 5. Audit of Note 531

Once `I_exp=m` is established, the finite-level assertion of Note 531 is
correct and is actually independent of most module structure.  Put

\[
 R_N=R/\mathfrak m^{N+1},\qquad I_N=\mathfrak mR_N.
\]

For every ideal `J_N subset R_N`, not only a Fitting ideal,

\[
 R_N/(J_N+I_N)
\]

is a quotient of `R_N/I_N=C`.  Its length is therefore zero or one.  If
`J_N=Fitt_0(H_N)`, Fitting base change identifies the two cases:

\[
 (J_N+I_N)/I_N
 =Fitt_{0,C}(H_N\otimes_{R_N}C),                         \tag{5.1}
\]

which is `C` when the fibre is zero and zero when the fibre is nonzero.
Thus

\[
 \operatorname {length}_C R_N/(J_N+I_N)\le1.             \tag{5.2}
\]

No formal arc or all-level compatibility is needed for (5.2).  The real
unproved content remains the proposed strict arithmetic comparison producing
the *same* ideal in the actual circuit ring and a lower bound at least two.
Numerical `p`-adic length by itself supplies neither.

If one drops genericity and retains only finite isolation, (5.2) must be
replaced by the tautological bound

\[
 \operatorname {length}R_N/(J_N+I_N)
 \le\operatorname {length}R/I_{\exp},                    \tag{5.3}
\]

which can be any positive integer, as Section 2 shows.  Hence Note 531 cannot
be exported to arbitrary isolated exponential-algebraic points.

## 6. Terminology and final verdict

At a simple minimal circuit point,

\[
 T_pW\cap T_p\Gamma_{\exp}=0.                            \tag{6.1}
\]

But

\[
 \dim T_pW+\dim T_p\Gamma_{\exp}=(n-1)+n=2n-1<2n,       \tag{6.2}
\]

so the two tangent spaces do not span the ambient tangent space.  This is not
transversality in the standard complementary-dimension sense.  The accurate
phrases are "simple residual on `W`", "reduced isolated residual", or
"maximal possible tangent separation".

**VERDICT.**  The conclusions `rank=n-1` and `I_exp=m` in Notes 430 and 531
are certified for the actual minimal circuit, conditional only on the earlier
isolated-minimal-counterexample theorem.  Their proof must retain all three
inputs: algebraicity of the logarithmic differentials, `Qbar`-genericity of
the selected point, and analytic isolation.  Isolation or finite scheme
length without genericity does not imply simplicity; closedness of the forms
does not repair that failure.
