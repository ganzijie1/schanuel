# Algebraic base-point approximation must be transversely superclose

## 1. Why replacing the moving base point is tempting

Notes 1380 and 1385 give a `K`-defined joint auxiliary `H(q,x)` whose
restriction to the exponential leaf through `q` has order at least `T` at
`x=q`.  At the selected `K`-generic point `p`, freezing `q=p` makes the
coefficients generally transcendental.  A tempting repair is to choose an
algebraic point `q_0` close to `p` and use the number-field polynomial
`H(q_0,x)`.

The following local calculation shows the missing quantitative condition.

## 2. Flow-box estimate

Work in a complex analytic flow box near a clean point.  Write `u` for the
`n` leaf coordinates and `v` for transverse coordinates.  For fixed `q`,
the leaf through `q` is `v=0` after centering the box at `q`.  If

\[
 \operatorname {ord}_{u=0}H(q,u,0)\ge T,                         \tag{2.1}
\]

then Taylor expansion gives, on a fixed smaller polydisc,

\[
 |H(q,u,v)|\le C_q\bigl(\|u\|^T+\|v\|\bigr).                    \tag{2.2}
\]

More generally the transverse term begins at its actual transverse order,
but the construction of Notes 1379--1380 gives no reason for that order to
exceed one.  Formula (2.2) follows by separating the terms with transverse
multi-index zero, which start in leaf degree `T`, from all terms containing
at least one transverse coordinate.

Let `(u(q_0,p),v(q_0,p))` be the flow-box displacement from `q_0` to `p`.
Then

\[
 |H(q_0,p)|\le C_{q_0}
 \left(\|u(q_0,p)\|^T+\|v(q_0,p)\|\right).                       \tag{2.3}
\]

Thus the order-`T` gain survives only if

\[
                    \|v(q_0,p)\|\ll\|u(q_0,p)\|^T.              \tag{2.4}
\]

Ordinary simultaneous algebraic or rational approximation is isotropic
and does not imply (2.4).

## 3. Sharp toy model

Take `X=A^2` with horizontal leaves and coordinates `(u,v)`.  Put

\[
                         H(q,x)=v_x-v_q.                            \tag{3.1}
\]

The restriction of (3.1) to the leaf through `q` is identically zero, so it
has order `T` for every `T`, even infinite order.  For
`p=(xi,eta)` and an algebraic approximation `q_0=(a,b)`, however,

\[
                         H(q_0,p)=eta-b.                            \tag{3.2}
\]

The tangential approximation `|xi-a|` is irrelevant; only the transverse
error remains.  Hence no conclusion of the form

\[
 |H(q_0,p)|\ll\|p-q_0\|^T
\]

can follow from leafwise order alone.

The same failure persists with a finite nonzero leading leaf remainder,
for example

\[
 H_T(q,x)=(u_x-u_q)^T+(v_x-v_q),                                  \tag{3.3}
\]

where evaluation gives exactly `(xi-a)^T+(eta-b)`.

## 4. Arithmetic consequence

Specializing `q` to an algebraic approximant can produce a genuine
number-field-coefficient polynomial, but it transfers the problem to an
anisotropic approximation theorem.  To enter Philippon's criterion one
would need, in one common height parameter,

1. algebraic `q_0` of controlled degree and height;
2. transverse error satisfying (2.4), with enough extra decay to beat the
   `delta^k` defect factor;
3. control of all conjugates and denominators of `H(q_0,x)`; and
4. a nonzero value and a locally zero-dimensional family of generators.

No result proved so far supplies item 2.  Ax--Schanuel classifies exact or
positive-dimensional atypical intersections; it does not by itself give
such Diophantine approximation to one numerical generic point.  Conversely,
an algebraic correspondence placing `q_0` on the same leaf as `p` would
remove the transverse term, but that is precisely a numerical
specialization statement not furnished by functional Ax--Schanuel.

Therefore algebraic base-point approximation is not yet the missing
arithmetic descent.  Its exact new target is the superclose transverse
estimate (2.4), rather than ordinary proximity in the ambient variety.

## 5. Verification

`tools/check-transverse-basepoint-obstruction.py` verifies the horizontal
flow-box models (3.1)--(3.3) symbolically for arbitrary tested orders and
exhibits transverse errors that dominate the leaf term despite arbitrarily
high leafwise vanishing.
