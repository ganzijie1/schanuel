# Note 1541. Global difference p-block initials and Ferrers transport

## 1. Raw p-block identity

Let `p` be prime and

\[
 q=ap+b<p^2,\qquad 0\le a,b<p.
\]

Over \(\mathbf F_p\), put \(X=K^p\) and \(Y=K\).  Then

\[
 K^q=X^aY^b,qquad
 (X,Y)\mathbin{\mapsto}(X+1,Y+1)
\]

under (K\mapsto K+1).  For (0\le r<p), expansion of the `r`-th
forward difference gives the exact identity

\[
 \boxed{
 \Delta^rK^{ap+b}=
 \sum_{c=0}^a\sum_{d=0}^b
 {a\choose c}{b\choose d},r!S(c+d,r)
 K^{(a-c)p+b-d}\pmod p,}
\tag{1.1}
\]

where (S(n,r)) is a Stirling number of the second kind.  Indeed, the
coefficient in question contains

\[
 \sum_{t=0}^r(-1)^{r-t}{r\choose t}t^{c+d}
 =r!S(c+d,r).
\]

This also follows by comparing the standard monomial formula

\[
 \Delta^rK^q=
 \sum_{n\ge r}{q\choose n}r!S(n,r)K^{q-n}
\tag{1.2}
\]

with Lucas decomposition of ({q\choose n}).

## 2. The unit initial term

Assume (r\le a+b), and put

\[
 d=\min(b,r),\qquad c=r-d.
\tag{2.1}
\]

Among the terms with (c'+d'\ge r), the pair in (2.1) minimizes the
weighted loss (pc'+d'): it exhausts the cheap (Y)-degree before using
one unit of (X)-degree.  Therefore

\[
 \boxed{
 \operatorname{in}_K(\Delta^rK^{ap+b})
 =r!{a\choose c}{b\choose d}
 K^{(a-c)p+b-d}.}
\tag{2.2}
\]

The coefficient is a (p)-unit because (r,a,b<p).  If (r>a+b), the
difference is zero.  Also

\[
 \Delta^p=0\quad\text{on }mathbf F_p[K],
\tag{2.3}
\]

since ((E-1)^p=E^p-1) and (E^pf(K)=f(K+p)=f(K)).

For one difference, (2.2) says

\[
 \Delta K^{ap+b}\sim
 \begin{cases}
 bK^{ap+b-1},&b>0,\\
 aK^{(a-1)p},&b=0.
 \end{cases}
\tag{2.4}
\]

Thus the apparent zero diagonal at a multiple of (p) is followed by a
unit initial at the beginning of the preceding (p)-block.

The condition (q<p^2) is automatic in the present application:
(q<\tau_D<p^2) for (p>D).  It is also essential to the simple
two-digit formula; higher (p)-digits would give a multilevel block rule.

## 3. Transport to the global horizontal difference

Let ({\cal A}_D) be the triangular-grid polynomial quotient, and let
(d_K^r) be the `r`-fold horizontal incidence map.  Its target is the
grid

\[
 s=r,\ldots,D,qquad 0\le k\le s-r,qquad
 0\le j\le D-s,
\]

which is the (D-r) grid after translating the (S)-nodes by `r`.
Confluent evaluation gives

\[
 {\cal T}_{D,r}=E_{D-r}^{-1}d_K^rE_D,
\tag{3.1}
\]

and its column at (K^qS^v) is exactly the target Newton--Ferrers normal
form of

\[
                         (\Delta^rK^q)S^v.
\tag{3.2}
\]

All denominators of the two evaluation changes are supported on primes at
most `D`.  Consequently they are units modulo every (p>D); vertical
Newton transport introduces no additional large prime.

## 4. Conditional survival theorem

Let (K^{q'}S^v) be the raw initial from (2.2).  If it is a standard
monomial of the target Ferrers shape, then every lower (K)-power in
(3.2) is standard in the same layer.  No Ferrers reduction occurs, and

\[
 \boxed{
 [K^{q'}S^v]{\cal T}_{D,r}(K^qS^v)
 =r!{a\choose c}{b\choose d}\ne0\pmod p.}
\tag{4.1}
\]

Hence the raw unit pivot survives exactly when its predicted cell remains
inside the target order ideal.  This is an all-parameter statement, not a
finite-data inference.

If the predicted cell lies outside the target Ferrers shape, monicity no
longer protects it.  Higher nonstandard cells are reduced through several
fibres, and their contributions can relocate or cancel.  Projection to a
high window creates an additional failure mode: a standard pivot can
survive in the full target but lie below the new cutoff.  At a block
crossing the degree loss contains a multiple of `p`, so this filtration
drop is not bounded by the number `r` of differences.

Thus (4.1) is a conditional unit matching in the complete target quotient;
it is not by itself a unit matching on the high Ferrers window.

## 5. Exact small transported examples

The checker constructs (3.1) over (mathbf Q) and reduces it modulo `p`.
It audits every relevant source column in

\[
 (D,p)=(4,5),(5,7),(6,7),qquad1\le r\le\min(D,p-1).
\]

Every predicted initial which is a target standard monomial has exactly
the coefficient (4.1).  There are also many outside-shape initials.

Relocation already occurs for

\[
 D=5,\quad p=7,\quad r=1,\quad K^{10}.
\]

The raw initial is (3K^9), but (K^9) is outside the target shape.
After Newton--Ferrers normalization, the coefficient of \(K^7S^2\) is
\(6\pmod 7\).  The raw pivot is not retained as a coordinate pivot.

Complete cancellation occurs for

\[
 D=6,\quad p=7,\quad r=6,\quad K^{13}.
\]

The raw initial is (6K^7).  The sixfold target is the one-point
(D-r=0) grid, and the entire transported column is zero modulo `7`.
In the full finite audit this last transport has five outside-shape raw
initials, three of which vanish completely.

These are exact transport phenomena, not denominator effects: all Newton
changes are invertible modulo the displayed prime.

## 6. Consequence for the primitive rank problem

The useful surviving statement is local and combinatorial:

> a raw (p)-block initial supplies a unit pivot whenever its target cell
> remains in the relevant Ferrers order ideal and high window.

What is still missing is a global matching which chooses such surviving
cells simultaneously across all source rows and all horizontal
Bockstein levels.  Ferrers boundary cells which fail this condition cannot
be repaired merely by invoking unit vertical Newton transport; their
normal forms can collide or vanish.  Any all-degree proof must track those
boundary reductions, or incorporate them as higher filtered differentials
in the triangular bicomplex.

`tools/check-global-difference-p-block-transport.py` verifies (1.1)--(2.3),
the conditional survival theorem in the displayed finite box, and both
the relocation and cancellation examples.  The raw identities and the
conditional survival argument are all-parameter; the transport scan is
finite only.
