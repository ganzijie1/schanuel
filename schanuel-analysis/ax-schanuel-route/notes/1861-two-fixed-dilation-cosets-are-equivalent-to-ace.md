# Note 1861. Two fixed dilation cosets are equivalent to ACE

## 1. Verdict

Retain the algebraic-direction branch

\[
 a=\lambda\alpha,\qquad
 \alpha\in\overline{\mathbf Q}^{,n},\qquad
 b=e^a\in\mathbf G_m^n(\mathbf C),                 \tag{1.1}
\]

where the coordinates of \(\alpha\) are linearly independent over
\(\mathbf Q\), and let

\[
 B=\operatorname {Zcl}_{\overline{\mathbf Q}}(b),
 \qquad d=\dim B<n.                                  \tag{1.2}
\]

The ACE/G6 target is the existence of

\[
 0\ne m\in\mathbf Z^n,qquad b^m\in\overline{\mathbf Q}^{*}. \tag{1.3}
\]

There is a natural positive-dimensional atypical component for every
integer dilation.  For \(r\ge2\), put

\[
 B_r=[r]B,qquad
 H_r=\{(x,y)\in\mathbf G_m^{2n}:y=x^r\}.             \tag{1.4}
\]

Then

\[
 (B\times B_r)\cap H_r
   =\Gamma_r(B):=\{(x,x^r):x\in B\},                \tag{1.5}
\]

an irreducible component of dimension \(d\), whereas its expected
dimension is \(2d-n\).  Its excess is therefore \(n-d>0\).  This does
**not** force a character: it occurs for every proper torus subvariety,
including the free curve \((t,t+1,t+2)\) of Notes 1614 and 1727.  The
subgroup supplied by the construction is the varying graph \(H_r\), and
its character lattice annihilates \((b,b^r)\) tautologically.

The exact non-tautological replacement is the following equivalence.

> **Two fixed dilation cosets (TFDC).**  There are distinct integers
> \(r\ne s\), one fixed proper subtorus
> \(H\subsetneq\mathbf G_m^{2n}\) defined over
> \(\overline{\mathbf Q}\), and algebraic points \(c_r,c_s\) such that
> \[
>   (b,b^r)\in c_rH,\qquad (b,b^s)\in c_sH.           \tag{1.6}
> \]

**TFDC is equivalent to ACE.**  Thus a weak-CIT/Zilber--Pink strategy has
been reduced to a precise task: make the subgroup direction repeat for two
dilations and make both translates algebraic.  Producing the tautological
family \(H_r\), or merely a positive-dimensional atypical component, is
insufficient.

This also explains why Kirby's countability of essential counterexamples
does not create an uncountable deformation contradiction.  Rational
dilations give only a countable orbit, and the algebraic relation locus is
allowed to change at every rational parameter.

## 2. Every dilation gives a tautological atypical component

The power map \([r]:\mathbf G_m^n\to\mathbf G_m^n\) is finite.  Hence
\(B_r=[r]B\) is irreducible and has dimension \(d\).  The graph subgroup
\(H_r\) has dimension \(n\).  Equation (1.5) follows set-theoretically:
membership in \(H_r\) forces \(y=x^r\), and if \(x\in B\) then
\(x^r\in B_r\).  Therefore

\[
 \dim\Gamma_r(B)=d,
 \qquad
 \dim(B\times B_r)+\dim H_r-2n=2d-n.                \tag{2.1}
\]

The excess is

\[
 d-(2d-n)=n-d>0.                                     \tag{2.2}
\]

When \(2d-n<0\), this is an even stronger failure of the untruncated
expected-dimension count; in the convention truncating at zero,
\(\Gamma_r(B)\) is still positive-dimensional when \(d>0\).

For \(v\in\mathbf Z^n\), the character

\[
 (x,y)\longmapsto x^{-rv}y^v                         \tag{2.3}
\]

is identically one on \(H_r\).  At \((b,b^r)\) its exponent on \(b\) is

\[
 -rv+rv=0.                                           \tag{2.4}
\]

Thus the subgroup certificate says only \(b^0=1\).  The direction changes
with \(r\): if \(r\ne s\), then \(H_r\ne H_s\).  Weak CIT may classify
this already-present atypical component by \(H_r\), but that classification
does not produce a constant character of \(B\).

This is not merely a dimension-count objection.  For

\[
 C:t\longmapsto(t,t+1,t+2)\subset\mathbf G_m^3,      \tag{2.5}
\]

the divisor of
\(t^{m_1}(t+1)^{m_2}(t+2)^{m_3}\) at \(0,-1,-2\)
forces \(m_1=m_2=m_3=0\) whenever the character is constant.  Hence
\(C\) has no character and trivial stabilizer, but (1.5)--(2.2) hold for
every \(r\).  Any inference

\[
 \text{positive-dimensional dilation-atypical component}
 \Longrightarrow\text{ACE}                           \tag{2.6}
\]

is therefore false even in ordinary algebraic geometry.

## 3. The two-fixed-coset theorem

### Theorem 3.1

For any \(b\in\mathbf G_m^n(\mathbf C)\), ACE (1.3) holds if and only if
TFDC (1.6) holds.

### Proof: TFDC implies ACE

Because \(H\) is proper, its annihilator lattice contains

\[
 0\ne(u,v)\in\mathbf Z^n\oplus\mathbf Z^n.           \tag{3.1}
\]

Applying this character to (1.6) gives

\[
 b^{u+rv}\in\overline{\mathbf Q}^{*},
 \qquad
 b^{u+sv}\in\overline{\mathbf Q}^{*}.               \tag{3.2}
\]

If \(u+rv\ne0\), the first relation is ACE.  Otherwise \(u=-rv\).
Since \((u,v)\ne0\), this forces \(v\ne0\), and

\[
 u+sv=(s-r)v\ne0.                                    \tag{3.3}
\]

The second relation is ACE.

### Proof: ACE implies TFDC

Suppose \(b^m=\eta\in\overline{\mathbf Q}^{*}\) with \(m\ne0\).  Let
\(m=k m_0\), where \(m_0\) is primitive.  Then \(b^{m_0}\) is algebraic,
since its \(k\)-th power is \(\eta\).  Let

\[
 H=\{(x,y):x^{m_0}=1\}\subsetneq\mathbf G_m^{2n}.    \tag{3.4}
\]

Primitivity makes this kernel a connected subtorus.  For every integer
\(r\), the point \((b,b^r)\) lies in the algebraic translate of \(H\)
given by \(x^{m_0}=b^{m_0}\).  Choosing any two distinct integers proves
TFDC. \(\square\)

The theorem is deliberately pointwise.  It does not require a whole
component to lie in the fixed translate.  Consequently it is the weakest
fixed-subgroup output that a CIT argument could aim for.  Requiring
positive-dimensional components would be stronger than necessary.

### Corollary 3.2 -- the finite-direction form needed from weak CIT

ACE is also equivalent to the following statement: there are a finite set
of fixed proper subtori

\[
 H_1,\ldots,H_N\subsetneq\mathbf G_m^{2n}
\]

and an infinite set \(R\subset\mathbf Z\) such that, for every \(r\in R\),
the point \((b,b^r)\) belongs to an algebraic translate of at least one
\(H_i\).  Indeed, infinite pigeonhole gives two distinct \(r,s\) assigned
to the same \(H_i\), and Theorem 3.1 applies.  Conversely, an ACE character
gives the single subgroup (3.4) for every \(r\).

This is the exact shape in which a uniform weak-CIT theorem could close
G6: it must return finitely many subgroup directions **uniformly in
\(r\)**, with algebraic translates.  A separate application at each \(r\)
may return \(H_r\) and proves nothing.

There is also a useful one-character version.  If a fixed nonzero pair
\((u,v)\) and algebraic constants \(\eta_r,\eta_s\) satisfy

\[
 b^{u+rv}=\eta_r,qquad b^{u+sv}=\eta_s              \tag{3.5}
\]

for two distinct dilations, then ACE follows by exactly the same argument.
The only way one dilation can be tautological is \(u+rv=0\); it cannot be
tautological at two distinct values.

## 4. The total power envelope either gives ACE or erases atypicality

Before returning to the analytic radial germ, there is a second exact
algebraic dichotomy which closes the tempting ``one fixed envelope''
repair.

### Theorem 4.1 -- exact total-power-envelope dichotomy

Put

\[
 W=\operatorname {Zcl}_{\overline{\mathbf Q}}
       \bigcup_{r\ge1}[r]B\subseteq\mathbf G_m^n.      \tag{4.1}
\]

The envelope \(W\) is proper if and only if \(B\) is contained in a
proper torsion character kernel

\[
 Y^\ell=1\qquad(0\ne\ell\in\mathbf Z^n),             \tag{4.2}
\]

In particular, properness implies ACE.  Consequently, under the negation
of ACE,

\[
 W=\mathbf G_m^n.                                    \tag{4.3}
\]

### Proof

Assume \(W\) is proper and choose a nonzero Laurent polynomial

\[
 F(Y)=\sum_{j=1}^{h}c_jY^{m_j}\in I(W),qquad c_j\ne0, \tag{4.4}
\]

with distinct \(m_j\in\mathbf Z^n\).  Let \(y\) be the generic point of
\(B\).  Since \([r]B\subset W\) for every \(r\ge1\),

\[
 0=F(y^r)=\sum_{j=1}^{h}c_j(y^{m_j})^r
 \quad\text{in }\overline{\mathbf Q}(B)              \tag{4.5}
\]

for \(r=1,\ldots,h\).  If the \(h\) nonzero elements \(y^{m_j}\) were
pairwise distinct, the coefficient matrix in (4.5) would have determinant

\[
 \left(\prod_j y^{m_j}\right)
 \prod_{i<j}(y^{m_j}-y^{m_i})\ne0,                   \tag{4.6}
\]

the ordinary Vandermonde determinant.  It would force every \(c_j=0\), a
contradiction.  Hence \(y^{m_i}=y^{m_j}\) for some \(i\ne j\), so
\(y^{m_i-m_j}=1\) on \(B\).  Taking \(\ell=m_i-m_j\ne0\) proves (4.2).
Conversely, if (4.2) holds on \(B\), it holds on every \([r]B\), hence on
\(W\); therefore \(W\) is proper. \(\square\)

No dynamical classification or Skolem--Mahler--Lech theorem is needed:
the first \(h\) powers already suffice.  Notice that this character is
torsion, which is stronger than ACE.  A non-torsion algebraic character can
have powers Zariski dense in its one-dimensional constant factor, so ACE
by itself need not make \(W\) proper.

Now replace the changing varieties \(B\times[r]B\) by the fixed total
envelope

\[
 X=B\times W.                                        \tag{4.7}
\]

Under ``no ACE'', Theorem 4.1 gives \(X=B\times\mathbf G_m^n\).  Its
intersection with \(H_r\) is still \(\Gamma_r(B)\), but

\[
 \dim X+\dim H_r-2n=(d+n)+n-2n=d
   =\dim\Gamma_r(B).                                 \tag{4.8}
\]

Thus the only fixed algebraic envelope containing all dilation images
that is forced by the data makes the graph intersections exactly
expected-dimensional.  The alternatives are sharp:

* retain \(B\times[r]B\), and obtain an atypical component with a subgroup
  direction \(H_r\) which changes with \(r\);
* pass to one fixed total envelope, and in the no-ACE branch lose the
  atypical excess completely.

This is a strict obstruction to extracting ACE by applying weak CIT to the
power-orbit closure.

## 5. Why the radial exponential germ cannot supply the component

Let \(F\) be any nonzero Laurent polynomial in the ideal of the proper
variety \(B\).  Write

\[
 F(Y)=\sum_{m\in M}c_mY^m.                            \tag{5.1}
\]

Along the standard exponential radial curve,

\[
 F(e^{\alpha z})=
 \sum_{m\in M}c_m e^{(m\cdot\alpha)z}.               \tag{5.2}
\]

The frequencies \(m\cdot\alpha\) are distinct because the coordinates of
\(\alpha\) are rationally independent.  Distinct exponential functions
are linearly independent, so (4.2) is not identically zero.  Its zeros are
discrete.  Therefore

\[
 \{z:e^{\alpha z}\in B\}                             \tag{5.3}
\]

has no positive-dimensional analytic germ, whether or not ACE holds.

This rules out the proposed shortcut in its strongest form: absence of a
character cannot force the selected isolated radial intersection to grow
into a positive-dimensional component, because a proper \(B\) never has
such a radial component.  If (4.2) vanished identically for every equation
of \(B\), the radial curve would be Zariski dense in \(B\); rational
independence makes its closure the full torus, contradicting \(B\ne
\mathbf G_m^n\).

One can manufacture a moving translate incidence

\[
 \mathcal I_B=
 \{(z,g):g^{-1}e^{\alpha z}\in B\},                  \tag{5.4}
\]

but it is an analytic family parametrized tautologically by
\((z,y)\mapsto(z,e^{\alpha z}y^{-1})\).  Its algebraic Zariski closure is
all of \(\mathbf A^1\times\mathbf G_m^n\): after fixing any
\(y\in B(\mathbf C)\), a polynomial relation restricts to an exponential
polynomial with polynomial coefficients, and distinct exponential
frequencies are linearly independent over \(\mathbf C[z]\).  Passing to
the algebraic closure therefore erases \(B\), rather than producing a
weak-CIT family.

## 6. Countability plus dilation does not yield a contradiction

Kirby proves that the standard complex exponential has at most countably
many essential counterexamples; see
[Kirby, *Exponential algebraicity in exponential fields*](https://arxiv.org/abs/0810.4285),
Theorem 1.4.  This result is compatible with the rational dilation orbit.

If \(q=r/s\in\mathbf Q^*\), coordinatewise

\[
 (e^{qa_i})^s=(e^{a_i})^r.                            \tag{6.1}
\]

Thus \(\overline{\mathbf Q}(qa,e^{qa})\) and
\(\overline{\mathbf Q}(a,e^a)\) are algebraic over one another.  Their
transcendence degrees agree, their \(\mathbf Q\)-linear spans agree, and
essentiality is unchanged.  The orbit \(\mathbf Q^*a\) is only countable.

Although rational parameters accumulate at \(1\), the defining algebraic
relation may change with every \(q\).  There are countably many rational
parameters and countably many polynomials over \(\overline{\mathbf Q}\),
so countability gives no finite pigeonhole.  A finite list of relation
supports valid on all \(q\) near \(1\) would force one exponential
polynomial to have accumulating zeros and hence vanish identically; that
is precisely an additional fixed-envelope/compression theorem, not a
consequence of countability.

Arbitrary \(c\in\mathbf C^*\) does not repair this: \(e^{ca_i}\) is not
algebraic over \(e^{a_i}\) unless extra arithmetic is supplied.  Likewise
an automorphism of \(\mathbf C/\overline{\mathbf Q}\) need not commute with
the standard exponential.  Kernel translations and rational dilations
remain countable operations.

The 2026 Bays paper
[*SEAC from EAC modulo Schanuel: reduction to algebraic exponentials*](https://arxiv.org/abs/2610.27963)
explicitly assumes Schanuel in its reduction.  It cannot be used to prove
ACE or Schanuel here.

## 7. Exact frontier for exceptional-intersection geometry

The new implication diagram is

\[
\begin{array}{c}
\text{dilation graphs }\Gamma_r(B)\text{ are atypical for every }r
\quad\text{(automatic and useless)},\\[1mm]
\text{same algebraic translate direction for two distinct }r,s
\quad\Longleftrightarrow\quad\mathrm{ACE},\\[1mm]
\mathrm{ACE}+\text{Note 1611}
\quad\Longrightarrow\quad
\operatorname {rank}\Lambda_{\rm alg}(b)=1.
\end{array}                                             \tag{7.1}
\]

Accordingly, weak CIT can contribute only after one has placed the
dilation intersections in a **single bounded algebraic family** from which
it returns a finite list of subgroup directions and algebraic translates.
The present family \(B_r=[r]B\) has changing power-map degree, and its
obvious direction \(H_r\) changes with \(r\).  Proving repetition of a
non-tautological direction is already exactly ACE by Theorem 3.1.

More explicitly, if one had a finite-type projective family over
\(\overline{\mathbf Q}\) containing all pairs \(B\times B_r\) as fibres in
a fixed torus compactification, uniform weak CIT would have the form of
Corollary 3.2 and would finish ACE.  A fixed finite-type embedded family has
bounded fibre degree after finite flattening stratification, whereas the
degrees of \([r]B\) generally grow with \(r\).  Notes 1847 and 1850
classify a bounded-degree subsequence as the exceptional product branch.
Thus the missing uniformity is not a harmless reparametrization: it is the
same bounded-complexity recurrence obstruction already visible in the Chow
route.

This is narrower than asking for isogeny invariance of \(B\), recurrence
of \(b^q\) in one fixed \(B\), or a constant rational logarithmic conormal
on all of \(B\).  It is also honest about the remaining arithmetic input:
ordinary Ax--Schanuel and weak CIT do not currently make the subgroup
direction repeat.

## 8. Reproducibility

Run

```text
python tools/check-note1861-two-fixed-dilation-cosets.py
```

The checker audits the excess ledger, the annihilator of the tautological
graph subgroup, the two-dilation exponent identity, rational-dilation
field equations, and the divisor certificate for the free curve.  It does
not prove ACE, weak CIT, Ax--Schanuel, or Schanuel's conjecture.
