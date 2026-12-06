# Note 2055. Kummer branch chords are not exponential-fibre jets, but monodromy-stable order-one descent would close the gap

## 1. Result

Let

\[
 \tau=2\pi i,\qquad e^a=\beta\in(\overline{\mathbf Q}^{*})^n,
 \qquad F(a)=0,
\]

where \((a,F)\) is a least-arity algebraic-logarithm counterexample and
\(F\in\overline{\mathbf Q}[X_1,\ldots ,X_n]\) is irreducible.  Note 2047
shows that

\[
 D_kF(a)\ne0\qquad(0\ne k\in\mathbf Q^n).             \tag{1.1}
\]

The marked expression

\[
 F(a+\epsilon\tau k)=0\pmod {\epsilon^2}              \tag{1.2}
\]

would contradict (1.1), and therefore finish the least-counterexample
argument.  This note identifies exactly what (1.2) is and is not.

1. It is **not** a dual-number point of the fixed exponential fibre
   \(e^x=\beta\).  That fibre has zero tangent space at every branch.
2. No finite etale Kummer level manufactures the missing tangent.
3. Normalized secants in a \(p\)-power Kummer tower recover only the
   automatic rational tangent of a one-parameter subtorus.  Fontaine's
   period thickening recovers the compatible branch more faithfully as the
   nonzero class \(t\bmod t^2\), but neither construction transports the
   selected complex equality \(F(a)=0\).
4. There is nevertheless a precise sufficient geometric statement:
   descent of the selected relation to a monodromy-stable Cartier divisor
   with order exactly one along \(F\) forces (1.2).  We call it MSOD.

Thus the next exceptional-intersection target is not an ordinary tangent
intersection in a Kummer fibre.  It is **monodromy-stable order-one divisor
descent**.  Standard Ax--Schanuel, finite etale norms, Tate theta products,
and the bare inverse Kummer tower do not currently supply this descent.

## 2. The fixed exponential fibre has no deck tangent

Use logarithmic tangent coordinates on the torus.  A dual-number point at
\((a,\beta)\) has the form

\[
 x=a+\epsilon u,\qquad
 y=\beta(1+\epsilon v),\qquad \epsilon^2=0.            \tag{2.1}
\]

The formal exponential graph imposes

\[
 v=u,                                                   \tag{2.2}
\]

whereas the fixed fibre \(y=\beta\) imposes \(v=0\).
Consequently

\[
 T_{(a,\beta)}\Gamma_{\exp}
 =\{(u,u):u\in\mathbf C^n\},\qquad
 T_{(a,\beta)}\{y=\beta\}=\{(u,0):u\in\mathbf C^n\}, \tag{2.3}
\]

and

\[
 T\Gamma_{\exp}\cap T\{y=\beta\}=0.                  \tag{2.4}
\]

In ordinary torus coordinates the first space is
\(\{(u,\operatorname {diag}(\beta)u)\}\), so the conclusion is unchanged.

For \(0\ne k\in\mathbf Z^n\), the two reduced graph points

\[
 (a,\beta),\qquad(a+\tau k,\beta)                     \tag{2.5}
\]

have horizontal chord \((\tau k,0)\).  By (2.3), that chord is not a
tangent vector to the exponential graph.  The deck transformation is a
global discrete return, not an infinitesimal return.

Adding the divisor does not repair this.  Its tangent condition is

\[
 dF_a(u)=0.                                            \tag{2.6}
\]

For the rational direction \(u=k\), (2.6) is exactly \(D_kF(a)=0\), which
is forbidden by (1.1).  Hence the desired double contact is genuinely new
arithmetic information; it is not hidden in the ordinary tangent diagram.

This sharpens the wording of Note 2049: the expression
\(a+\epsilon\tau k\) is a nonreduced thickening in the **absolute logarithm
chart**, but it is not a thickening inside \(e^x=\beta\).

## 3. Every finite Kummer fibre is equally rigid

Let \([m]:\mathbf G_m^n\to\mathbf G_m^n\), \(y\mapsto y^m\), and let
\(\gamma^m=\beta\).  In logarithmic tangent coordinates,

\[
 [m]\bigl(\gamma(1+\epsilon v)\bigr)
 =\beta(1+\epsilon m v).                              \tag{3.1}
\]

Characteristic zero and \(m\ne0\) give

\[
 m v=0\Longrightarrow v=0.                            \tag{3.2}
\]

Equivalently, \([m]\) is finite etale and
\(\Omega_{[m]^{-1}(\beta)/\overline{\mathbf Q}}=0\).  This remains true
after finite composition and base change.  Neither adjoining
\(F(mx)=0\), nor taking trace, norm, discriminant, or resultant, creates a
vertical tangent.  These operations can detect another reduced return but
cannot turn the selected return into a double one.

## 4. What the infinite Kummer tower actually limits to

Fix a prime \(p\), choose compatible roots, and put

\[
 \gamma_r=e^{a/p^r},\qquad
 \gamma'_r=e^{(a+\tau k)/p^r}
            =\gamma_r e^{\tau k/p^r}.                 \tag{4.1}
\]

Both map to \(\beta\) under \([p^r]\), and both tend to the identity.
Their normalized secants satisfy, coordinatewise,

\[
 {p^r\over\tau}\left({\gamma'_r\over\gamma_r}-1\right)
 ={p^r\over\tau}\left(e^{\tau k/p^r}-1\right)
 \longrightarrow k.                                  \tag{4.2}
\]

This is a real tangent limit, but it is the tangent \(\mathbf Ck\) of the
obvious rational subtorus

\[
 H_k=\{(z^{k_1},\ldots,z^{k_n}):z\in\mathbf G_m\}.    \tag{4.3}
\]

It has forgotten \(F\), \(a\), and the selected fibre.  It is not a
nonzero tangent kernel of any fixed \([p^r]\).

The apparent paradox is resolved by the varying differential
\(d[p^r]=p^r\).  Although the two points are \(O(p^{-r})\) apart,

\[
 \left({\gamma'_r\over\gamma_r}\right)^{p^r}
 =e^{\tau k}=1,                                       \tag{4.4}
\]

while its rescaled linear term tends to \(\tau k\ne0\).  The map varies
with \(r\), and all Taylor orders participate in the exact return (4.4).
One may not pass from (4.4) to a first-order kernel by differentiating a
fixed map.

The same point appears for ordinary Lie tangents in the inverse system.
Compatible dual-number perturbations satisfy

\[
 p v_r=v_{r-1}.                                       \tag{4.5}
\]

If the bottom value is fixed, \(v_0=0\), then (4.5) gives \(v_r=0\) at
every finite level.  The Tate module therefore records pro-etale branch
labels, not a nonzero Lie tangent of the characteristic-zero fixed fibre.
Nonreduced \(\mu_{p^r}\) in characteristic \(p\) does not by itself lift
such a Lie tangent to characteristic zero.

### 4.1 The branch does reappear in Fontaine's period thickening

There is an important positive statement which must not be conflated with
the preceding Lie-tangent no-go.  Let

\[
 \varepsilon=(1,\zeta_p,\zeta_{p^2},\ldots)\in\mathbf Z_p(1)
\]

be a compatible cyclotomic system.  In Fontaine's ring,

\[
 t=\log[\varepsilon]\in B_{\mathrm {dR}}^+              \tag{4.6}
\]

is a uniformizer, and \(t\ne0\pmod {t^2}\).  If
\(x=(\alpha,\alpha^{1/p},\ldots)\) is a compatible Kummer root system and

\[
 u_x=\log\frac{[x]}{\alpha},                            \tag{4.7}
\]

then replacing the branch by \(x'=x\varepsilon^k\) gives the exact identity

\[
 u_{x'}=u_x+k t.                                        \tag{4.8}
\]

Thus the inverse Kummer tower **does** retain a nonzero first-order branch
class in \(B_{\mathrm {dR}}^+/t^2\).  This is a deeply ramified period
class, not a tangent vector in any finite etale fibre.  Fontaine identifies
\(t\bmod t^2\) with the compatible logarithmic differentials
\((\zeta_{p^r}^{-1}d\zeta_{p^r})_r\); this explains why it survives although
every finite-level scalar \(p\)-adic logarithm of a root of unity is zero.

The exact Taylor test in this period thickening is

\[
 F(u_x+k t)
 \equiv F(u_x)+tD_kF(u_x)\pmod {t^2}.                  \tag{4.9}
\]

Equation (4.9) detects branch stability; it does not create it.  Two
separate implications are missing:

1. a complex numerical zero \(F(a)=0\) does not automatically become a
   relation \(F(u_x)=0\) in a \(p\)-adic period ring;
2. even after such a relation is present, its ideal must be stable under
   \(u_x\mapsto u_x+k t\) before one may conclude \(D_kF(u_x)=0\).

The first is a cross-realization/formal-period issue, and the second is the
order-one invariance isolated below as MSOD.  Formal-period evaluation
injectivity would bridge the first gap, but that is a Grothendieck-period
strength input, not a consequence of the Kummer tower.  See Fontaine,
*Le corps des periodes p-adiques*, Sections 1.4--1.5 and 4.2--4.3, and
Huber--Mueller-Stach, *On the relation between Nori motives and Kontsevich
periods*.

## 5. A sufficient replacement: MSOD

We now isolate an exact geometric theorem which would close the gap.

### Definition 5.1 (MSOD for a selected relation)

Let a framed semistable period chart carry an algebraic unipotent
monodromy action

\[
 T=\exp N.                                             \tag{5.1}
\]

MSOD\((F,a,k)\) consists of an algebraic Cartier divisor \(Z\), with local
equation \(H\), such that:

1. on the selected boundary logarithm chart,
   \(H_0=U F\) with \(U(a)\ne0\); in particular \(v_F(H_0)=1\);
2. \(T(Z)=Z\);
3. on that chart the horizontal component of \(N\) is \(\tau D_k\), for
   some \(0\ne k\in\mathbf Z^n\), and every remaining component annihilates
   the restriction \(H_0\) at the selected point.

The word *order-one* is essential.  If \(H_0\) contained \(F^2\), then
\(N(H_0)(a)=0\) would be automatic and would say nothing about \(D_kF(a)\).

### Theorem 5.2 (MSOD closes a least counterexample)

No least-arity counterexample admits MSOD\((F,a,k)\).

### Proof

The stabilizer of the divisor is algebraic.  Since the integer powers of
the nontrivial unipotent element \(T=\exp N\) are Zariski dense in its
one-parameter closure, \(T(Z)=Z\) implies

\[
 N(H)\in(H).                                           \tag{5.2}
\]

Restrict to the selected boundary point.  Because \(H_0(a)=0\), equations
(5.2) and Definition 5.1 give

\[
 0=N(H_0)(a)=\tau U(a)D_kF(a).                         \tag{5.3}
\]

Thus \(D_kF(a)=0\), contradicting (1.1).  Equivalently, the minimal-prime
argument gives \(F\mid D_kF\); degree drop forces \(D_kF=0\), and a rational
coordinate change drops the relation to \(n-1\) logarithms. \(\square\)

The theorem does not use TLS and therefore treats both possible toric ranks
\(n-1\) and \(n\) in the least-counterexample dichotomy.

## 6. Why standard theta and Ax input stop before MSOD

A Tate degeneration has genuine monodromy, and a vanishing cycle can
produce \(N\ne0\).  However:

1. the period of \(du/u\) around the vanishing cycle is \(2\pi i\); in the
   absolute logarithm coordinate the branches remain separated by
   \(\tau k\), rather than colliding to first order;
2. normalizing by the degenerating period can make branches collide, but
   turns \(F(x)\) into the moving cross-weight equation \(F((\log q)x)\);
3. a theta divisor is monodromy-stable, but it is not the selected divisor
   \(F=0\), and its multiplication formula preserves the simple selected
   zero rather than raising its multiplicity;
4. Gauss--Manin controls the linear period local system.  It does not turn
   one nonlinear numerical equality \(F(a)=0\) into a monodromy-stable
   algebraic Cartier divisor with \(H_0=UF\);
5. ordinary Ax--Schanuel sees the expected \((n-1)\)-dimensional varying
   incidence, while the fixed algebraic exponential fibre has the zero
   tangent intersection (2.4).

Therefore MSOD is not claimed here as a known theorem.  It is the precise
new exceptional-intersection statement needed from a degeneration:

\[
 \boxed{\text{selected nonlinear period relation}}
 \Longrightarrow
 \boxed{\text{monodromy-stable order-one divisor}}
 \Longrightarrow
 \boxed{D_kF(a)=0}
 \Longrightarrow
 \boxed{\text{arity contradiction}}.                 \tag{6.1}
\]

The first arrow is open.  Promoting a numerical zero to a formal or
motivic period identity would imply it, but that promotion is precisely the
period-injectivity boundary isolated in Notes 2024 and 2046.

## 7. Implication ledger

| input | exact output | status |
|---|---|---|
| fixed exponential fibre | zero tangent kernel | unconditional |
| finite Kummer fibre | zero tangent kernel | unconditional |
| normalized \(p^r\)-secants | tangent \(\mathbf Ck\) of \(H_k\) | unconditional but forgets \(F\) |
| pro-etale Tate-module label | compatible discrete branch | not a finite-level Lie tangent |
| \(B_{\mathrm {dR}}^+/t^2\) Kummer coordinate | exact shift \(u\mapsto u+kt\), \(t\ne0\bmod t^2\) | does not transfer or stabilize the selected complex zero |
| MSOD\((F,a,k)\) | \(D_kF(a)=0\), hence arity drop | rigorous conditional closure |
| standard Ax--Schanuel/theta/finite norms | MSOD | not known |

Run

    python tools/check-note2055-kummer-branch-jet-msod.py
