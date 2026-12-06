# Note 2048. Theta norms add branch multiplicities but do not double the selected jet

## 1. Question and verdict

Retain the least-arity, defect-one setup of Notes 2045 and 2047:

\[
 e^a=\beta\in(\overline{\mathbf Q}^{*})^n,\qquad
 \tau=2\pi i,\qquad I(a)=(F),                         \tag{1.1}
\]

where \(F\in\overline{\mathbf Q}[X_1,\ldots ,X_n]\) is irreducible.  For
\(0\ne k\in\mathbf Z^n\), put

\[
 g_k(T)=F(a+\tau Tk).                                  \tag{1.2}
\]

The selected return \(T=0\) is automatic.  Note 2047 shows that it is
simple in a least counterexample:

\[
 g_k'(0)=\tau D_kF(a)\ne0.                             \tag{1.3}
\]

Could a multilevel theta lift, theta multiplication formula, or an
isogeny trace/norm turn this selected simple zero into a double zero?

The exact answer is **no for the standard operations**.

1. A finite étale norm adds the vanishing orders at the distinct points
   of a fibre.  It does not raise the order at any one point.
2. The Tate theta multiplication formula can be written exactly.  At the
   selected Kummer point it has one, and only one, vanishing factor, and
   its derivative is nonzero.  Iterating levels preserves this simple
   zero.
3. A trace may make first derivatives cancel, but cancellation of the sum
   does not make the selected summand tangent.  A branch idempotent can
   recover the selected summand, but then the trace is the identity on
   that summand and supplies no new equation.
4. The ramification \(q\mapsto q^m\) at the Tate cusp is vertical.  The
   Kummer map \(u\mapsto u^m\) is étale at \(u=\alpha\ne0\), so cusp
   ramification cannot kill the horizontal derivative \(D_kF(a)\).

There is nevertheless a useful positive conclusion.  A double zero of a
genuine norm has only two possible sources: selected-branch tangency, or
one or more additional branch zeros.  These are exactly the two inputs in
the confluent interpolation budget of Note 2047.  Thus norms faithfully
*record* a multiplicity packet once it exists; they do not manufacture it.

## 2. The local norm formula

Let

\[
 \varphi:A\longrightarrow B                                  \tag{2.1}
\]

be a finite étale isogeny over a characteristic-zero field.  Along a
smooth curve germ \(b(t)\) through \(b\in B\), split the fibre analytically
as germs \(p_0(t),\ldots ,p_{d-1}(t)\).  For a local function or a
trivialized line-bundle section \(h\), write

\[
 h_j(t)=h(p_j(t)).                                           \tag{2.2}
\]

Up to a nowhere-zero trivializing unit, its norm is

\[
 N_\varphi(h)(b(t))=\prod_{j=0}^{d-1}h_j(t).                \tag{2.3}
\]

Consequently

\[
 \operatorname {ord}_{t=0}N_\varphi(h)
   =\sum_j\operatorname {ord}_{t=0}h_j.                    \tag{2.4}
\]

Suppose only the selected factor vanishes and it is simple:

\[
 h_0(0)=0,\quad h_0'(0)\ne0,\quad h_j(0)\ne0\ (j>0).       \tag{2.5}
\]

Then

\[
 (N_\varphi h)'(0)=h_0'(0)\prod_{j>0}h_j(0)\ne0.           \tag{2.6}
\]

Thus an étale norm preserves the selected simple zero.  More generally,
if the norm has order at least two, then either

\[
 h_0'(0)=0                                                   \tag{2.7}
\]

or at least one further \(h_j(0)\) vanishes.  In the intended application,
(2.7) is the desired \(D_kF(a)=0\), while a further vanishing factor is an
actual extra branch return.  Formula (2.4), not a vague symmetry argument,
is the complete multiplicity ledger.

The same statement holds for divisors:

\[
 \operatorname {mult}_b\varphi_*D
 =\sum_{p\in\varphi^{-1}(b)}\operatorname {mult}_pD          \tag{2.8}
\]

along an étale test curve.  Pushforward can make the image divisor
singular because several distinct branches meet downstairs, but this does
not make any one upstairs branch tangent.

## 3. Exact Tate theta multiplication

Use the Tate theta product

\[
 \Theta(u,q)=(1-u)\prod_{r\ge1}(1-q^ru)(1-q^r/u),
 \qquad 0<|q|<1.                                           \tag{3.1}
\]

Here the Kummer coordinate has been normalized by its selected algebraic
value: if the marked Tate point is \(v=\alpha\), take \(u=v/\alpha\).
Thus the selected point is \(u=1\), and under multiplication the normalized
target coordinate is \(v^m/\alpha^m=u^m\).  This normalization changes no
horizontal vanishing order.

Since

\[
 \prod_{\zeta^m=1}(1-c\zeta)=1-c^m,                       \tag{3.2}
\]

multiplying (3.1) over all \(m\)-th roots of unity gives the
coefficient-one identity

\[
 \boxed{\prod_{\zeta^m=1}\Theta(\zeta u,q)
       =\Theta(u^m,q^m).}                                  \tag{3.3}
\]

At \(u=1\), the factor with \(\zeta=1\) is zero.  Every other factor is
nonzero: the zeros of \(\Theta(u,q)\) are \(q^{\mathbf Z}\), and a root of
unity of modulus one can equal \(q^r\) only for \(r=0\), hence only when it
is \(1\).  Moreover

\[
 \left.u{\partial\over\partial u}\Theta(u,q)\right|_{u=1}
 =-\prod_{r\ge1}(1-q^r)^2\ne0.                            \tag{3.4}
\]

Equivalently, differentiating the right side of (3.3) gives

\[
 \left.u{\partial\over\partial u}\Theta(u^m,q^m)
 \right|_{u=1}
 =-m\prod_{r\ge1}(1-q^{mr})^2\ne0.                       \tag{3.5}
\]

Therefore theta multiplication realizes precisely the local norm formula:
one vanishing factor, all remaining factors units, and a simple norm zero.
After levels \(m_1,\ldots ,m_s\), the right side is

\[
 \Theta(u^M,q^M),\qquad M=\prod_{i=1}^s m_i,              \tag{3.6}
\]

whose derivative at \(u=1\) is again nonzero.  No number of ordinary theta
levels turns this root into a double root.

At the boundary \(q=0\), (3.1) becomes \(1-u\), and (3.5) becomes \(-m\).
The apparent ramification \(q\mapsto q^m\) is in the normal direction to
the boundary.  On the smooth torus locus,

\[
 u\longmapsto u^m,\qquad {d(u^m)\over u^m}=m\,{du\over u}, \tag{3.7}
\]

has nonzero horizontal differential.  Hence Tate degeneration does not
hide a horizontal osculation.

## 4. Why trace and branch projectors do not rescue the jet

For the same split fibre, trace gives

\[
 \operatorname {Tr}_\varphi(h)=\sum_jh_j,qquad
 d\operatorname {Tr}_\varphi(h)=\sum_jdh_j.                \tag{4.1}
\]

The last sum can vanish by cancellation while \(dh_0\ne0\).  It yields no
individual tangency.  Conversely, after a splitting field one may use the
idempotent \(e_0\) of the selected fibre point:

\[
 \operatorname {Tr}_\varphi(e_0h)=h_0.                    \tag{4.2}
\]

This isolates the branch but also removes every averaging effect.  Its
derivative is exactly \(dh_0\), so (4.2) is not a source of its vanishing.

In the Kummer fibre all algebraic roots can indeed be separated over
\(\overline{\mathbf Q}\).  The deeper obstruction is that

\[
 x\longmapsto F(mx)                                      \tag{4.3}
\]

is a function on the logarithm cover, not an algebraic function on the
finite torus cover.  Translating \(x\) by a deck period changes (4.3).
Therefore the algebraic trace/norm functor cannot be applied to (4.3) as
though it were a regular section.  Theta completion produces a section
with a prescribed automorphy law, but its divisor is a union of theta
translates; it does not turn the nonlinear logarithmic divisor \(F=0\)
into a descended divisor.

This also answers a possible local workaround.  One can analytically
interpolate a theta section whose value or first jet agrees with (4.3) at
one point.  Its interpolation coefficients depend on the selected periods
\(a\) and \(\tau\).  Without an arithmetic descent theorem, that local
matching is not an algebraic theta relation over \(\overline{\mathbf Q}\)
and cannot enter minimal-prime descent.

## 5. Singular theta divisors and artificial multiplicity

In dimension one the theta divisor is a reduced point, so Sections 2--3
are exhaustive.  In higher dimension a theta divisor can be singular, and
products of translated theta sections can have crossings.  Neither fact
by itself yields (1.3) with zero right side.

If an auxiliary section \(H\) has a double zero merely because it contains
the same selected factor twice, then locally

\[
 H=F^2S.                                                   \tag{5.1}
\]

The equality \(D_kH(a)=0\) is automatic and says nothing about
\(D_kF(a)\).  If instead two distinct theta translates vanish, the norm
multiplicity comes from two distinct fibre branches, exactly the
additional-return alternative in (2.7).  To transfer a genuine theta
osculation to \(F\), one must certify

\[
 H=FS,qquad S(a)\ne0,\qquad D_kH(a)=0.                   \tag{5.2}
\]

Then \(0=D_kH(a)=S(a)D_kF(a)\).  The unit/cofactor condition in (5.2) is
essential; multiplicity of an unspecified auxiliary determinant is not
enough.

Ramified reparametrization is equally artificial.  Replacing \(T\) by
\(s^r\) makes \(g_k(s^r)\) have an \(r\)-fold zero even when \(g_k'(0)\ne0\).
This is multiplicity of the map, not osculation of the original branch
line, and it cannot be entered in Note 2047's \(T\)-multiplicity budget.

## 6. The exact new theorem that would suffice

The weakest theta/isogeny-specific bridge can now be stated without hiding
the first-jet issue.

> **Branch-selective theta-jet norm descent \(\mathrm{BTJND}_n\)
> (OPEN).**  For every least-arity full-torus counterexample (1.1), there
> are \(0\ne k\in\mathbf Z^n\), a finite étale isogeny, and an algebraic
> theta-norm section whose restriction to the corresponding branch-line
> germ factors as
> \[
>       H(T)=\prod_jh_j(T),                              \tag{6.1}
> \]
> with
> \[
> h_0(T)=u(T)F(a+\tau Tk),\quad u(0)\ne0,\quad
> h_j(0)\ne0\ (j>0),\quad \operatorname {ord}_0H\ge2.  \tag{6.2}
> \]

By (2.4), (6.2) forces \(\operatorname {ord}_0h_0\ge2\), hence

\[
 D_kF(a)=0.                                               \tag{6.3}
\]

Minimal-prime divisibility and degree drop then give \(D_kF=0\), contrary
to least arity.  Thus BTJND would close the full-torus branch without TLS.

Condition \(h_j(0)\ne0\) deliberately excludes the other way a norm can
gain multiplicity.  If it is removed, the exact weaker output is not
selected tangency but a collection of additional branch returns, counted
with their orders.  It is still useful only when the total multiplicity
exceeds \(\delta_k(F)\), as in Note 2047.

There is an even more economical, theta-free certificate:

\[
 \exists\,H\in\overline{\mathbf Q}[X],\quad k\ne0:\qquad
 H(a)=D_kH(a)=0,qquad v_F(H)=1.                          \tag{6.4}
\]

Indeed \(H=FS\) and \(v_F(H)=1\) imply \(S(a)\ne0\), so (6.4) implies
\(D_kF(a)=0\).  BTJND is a geometric mechanism intended to produce (6.4),
not a known theorem.  Ordinary theta multiplication proves all the
factorization identities in Sections 2--3 but fails precisely at the two
new assertions in (6.2): identifying one local theta factor with the
selected nonlinear logarithmic divisor over \(\overline{\mathbf Q}\), and
forcing a second-order norm zero while all other factors remain units.

## 7. Decision ledger

| statement | status | exact consequence |
|---|---|---|
| finite-étale norm order is the sum of fibre orders | proved | multiplicities are recorded, not created |
| Tate theta multiplication (3.3) | proved | selected theta zero remains simple at every level |
| cusp ramification kills the horizontal Kummer jet | false | \(u\mapsto u^m\) has nonzero derivative |
| trace derivative zero implies selected derivative zero | false | summands can cancel |
| branch idempotent plus trace creates a new jet equation | false | it returns the original selected jet |
| singular/duplicated auxiliary theta zero implies \(D_kF(a)=0\) | false without \(v_F=1\) | \(F^2S\) is a countermodel |
| BTJND | open/new | would force selected tangency and arity drop |
| standard theta multiplication, Hecke, or Tate degeneration implies BTJND | not known and not formal | missing arithmetic divisor and jet descent |

The theta route therefore has a precise remaining target.  It must not
merely raise the multiplicity of an auxiliary theta product.  It must
produce a branch-selective, \(F\)-adic-order-one algebraic factor and then
prove second-order vanishing of its norm with no other vanishing fibre
factor.  Existing multiplication and norm formulas do neither.

## 8. References

1. D. Mumford, *Tata Lectures on Theta I*, especially theta groups,
   multiplication formulas, and descent of theta line bundles.
2. J. Tate, *A review of non-Archimedean elliptic functions*, for the Tate
   uniformization and product theta function.
3. D. Robert, *Efficient algorithms for abelian varieties and their moduli
   spaces*, Sections 2 and 4, for isogeny descent, translated divisors, and
   trace formulas.

Run

    python tools/check-note2048-theta-norm-jets.py
