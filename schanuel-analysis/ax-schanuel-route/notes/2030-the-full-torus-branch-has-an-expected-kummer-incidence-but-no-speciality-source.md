# Note 2030. The full-torus branch has an expected Kummer incidence but no speciality source

## 1. Scope and verdict

Let

\[
 a=(a_1,\ldots,a_n),\qquad \beta=e^a\in(\overline{\mathbf Q}^{*})^n,
 \qquad \operatorname {ldim}_{\mathbf Q}(a)=n,           \tag{1.1}
\]

and suppose that a nonzero irreducible polynomial
\(F\in\overline{\mathbf Q}[X_1,\ldots,X_n]\) satisfies

\[
 F(a)=0.                                                  \tag{1.2}
\]

This note treats the full-torus branch

\[
 \rho=\dim\overline{\langle\beta\rangle}^{\rm Zar}=n.   \tag{1.3}
\]

Equivalently, \(\beta^u\) is not a root of unity for every nonzero
\(u\in\mathbf Z^n\).  In particular the numbers

\[
 a_1,\ldots,a_n,\tau,\qquad \tau=2\pi i,                \tag{1.4}
\]

are rationally independent: a rational relation, after clearing
denominators and exponentiating, would give a torsion character of
\(\beta\).

There is a natural branch-sensitive incidence in the universal Kummer
period space.  It does not use the cyclic power orbit.  Nevertheless its
positive-dimensional part has exactly the expected Ax--Schanuel dimension,
and its branch-return fibre is defined over the unknown period field rather
than over \(\overline{\mathbf Q}\).  No BMZ/Zilber--Pink, mixed Shimura, or
known bi-algebraic theorem makes that fibre special.

The strongest clean conditional closure is period-torsor genericity for
the Kummer (1)-motive.  A weaker statement tailored only to divisors
\(F(a)=0\) is exactly the full-torus restriction of ALS.  Thus a proposed
"exceptional-intersection theorem" must exhibit a new speciality source;
if it merely says that (1.2) forces a character, it has renamed the target.

## 2. The universal Kummer incidence

Let

\[
 S=\mathbf G_m^n,qquad
 \exp:\mathbf C^n\longrightarrow S(\mathbf C).          \tag{2.1}
\]

On a simply connected analytic open set \(U\subset S(\mathbf C)\), choose
a logarithm section \(z=(z_1,\ldots,z_n)\).  The Kummer period coordinates
are

\[
 (z,\tau),\qquad \tau=2\pi i,                           \tag{2.2}
\]

and a change of Betti lift acts by

\[
 z\longmapsto z+\tau k,qquad k\in\mathbf Z^n.           \tag{2.3}
\]

The first incidence is simply the analytic graph over the additive
hypersurface \(B=Z(F)\):

\[
 \mathcal A_F={(z,e^z):F(z)=0\}
 \subset \mathbf A^n\times\mathbf G_m^n.                \tag{2.4}
\]

It has dimension \(n-1\).  Its containing algebraic variety

\[
 V_F=B\times\mathbf G_m^n                              \tag{2.5}
\]

has dimension \(2n-1\), while the exponential graph has dimension \(n\)
in an ambient variety of dimension \(2n\).  Therefore the expected
intersection dimension is

\[
 (2n-1)+n-2n=n-1,                                      \tag{2.6}
\]

exactly the actual dimension.  Allowing the torus coordinate to vary has
created a genuine family, but not an atypical one.

Fixing the algebraic value \(e^z=\beta\) changes the formal count:

\[
 V_{F,\beta}=B\times\{\beta\},qquad \dim V_{F,\beta}=n-1,            \tag{2.7}
\]

so the naive expected graph intersection dimension is \(-1\), whereas
\((a,\beta)\) is a zero-dimensional intersection point.  This does not
turn Ax's functional theorem into an arithmetic theorem.  At a constant
point every derivative has rank zero; geometrically, an arbitrary point is
contained in a zero-dimensional weakly special set with arbitrary complex
constant.  No rational character follows.

Thus the two versions miss in opposite ways:

| incidence | actual dimension | Ax input |
|---|---:|---|
| \(F(z)=0\), torus coordinate varying | \(n-1\) | exactly expected |
| \(F(z)=0\), \(e^z=\beta\) fixed | (0) | derivative rank zero |

## 3. A genuinely branch-sensitive incidence

Algebraize the Betti translation group to
\(U_B=\mathbf G_a^n\), with coordinate \(t\).  Consider

\[
 \mathcal J_F={(x,\tau,t):F(x)=0,\ F(x+\tau t)=0\}
 \subset\mathbf A^n_x\times\mathbf G_{m,\tau}\times\mathbf A^n_t.  \tag{3.1}
\]

The open condition \(\tau\ne0\) is harmless.  Generically the two equations
are independent, so

\[
 \dim\mathcal J_F=(n+1+n)-2=2n-1.                       \tag{3.2}
\]

The tautological locus \(t=0\) has dimension \(n\): one equation remains
on \((x,\tau)\).  For a fixed period point \(p=(a,2\pi i)\), the return
fibre is

\[
 J_{F,p}=\{t\in\mathbf A^n:F(a+2\pi i,t)=0\},          \tag{3.3}
\]

a hypersurface of dimension \(n-1\) containing (0\).  Its integral points
are exactly the logarithm branches at which the same polynomial returns:

\[
 k\in J_{F,p}(\mathbf Z)
 \Longleftrightarrow F(a+2\pi i k)=0.                   \tag{3.4}
\]

This is a branch-sensitive construction independent of the power orbit.
It also exposes the obstruction precisely.

1. The fibre (3.3) is defined over
   \(\overline{\mathbf Q}(a,2\pi i)\), not over
   \(\overline{\mathbf Q}\).
2. The point (t=0\) is automatic.  An arbitrary hypersurface through zero
   need not contain a nonzero integral point or a rational linear subgroup.
3. Replacing \(\mathbf Z^n\) by its algebraic closure \(\mathbf A^n\)
   creates the large continuous fibre (3.3), but most of its points are not
   deck transformations and do not preserve (e^a=\beta\).
4. If (3.3) contained a rational subgroup of rank (n-1\), then one would
   recover the branch-propagation/DLL chain of Notes 2010 and 2014.  No
   period, Ax, or unlikely-intersection theorem currently creates that
   subgroup from the single point (0\).

The tangent hyperplane at zero is

\[
 \nabla F(a)\mathbin\cdot t=0.                          \tag{3.5}
\]

Its coefficients again lie in the period field.  Calling it a Betti or
Gauss direction does not make it rational.

## 4. Why the Betti orbit itself loses the equation

The integral group in (2.3) is Zariski dense in its algebraization
\(U_B=\mathbf G_a^n\).  Acting on a fixed period point gives

\[
 U_B\mathbin\cdot(a,\tau)
 =\{(a+\tau t,\tau):t\in\mathbf A^n\}
 =\mathbf A^n\times\{\tau\}.                           \tag{4.1}
\]

Thus the smallest algebraic carrier of all branches has forgotten
\(F(a)=0\).  Cutting (4.1) by (F=0\) recovers (3.3), but only over the
period field and with no integral-density statement.  This is the exact
branch analogue of Note 2026's all-or-nothing power-orbit result.

One may instead form the incidence of group elements carrying the period
point into (B\):

\[
 \Sigma_F(p)=\{g\in U_B:g\mathbin\cdot p\in B\}=J_{F,p}.             \tag{4.2}
\]

This is a perfectly legitimate incidence variety, but it is not a special
subvariety merely because it contains the identity.  A theorem asserting
that \(\Sigma_F(p)\) contains a positive-dimensional rational subgroup
would be a new arithmetic specialization theorem, not a consequence of
the group action.

## 5. The special-subvariety audit

There are only three evident sources of specialness in this toric/Kummer
setting.

### 5.1 Toric characters

A proper algebraic subgroup or torsion coset in \(\mathbf G_m^n\) gives

\[
 y^u=\zeta,qquad 0\ne u\in\mathbf Z^n.                 \tag{5.1}
\]

At (y=\beta\), (1.3) excludes every such equation.  BMZ theorems concern
intersections of algebraic subvarieties of a torus with algebraic
subgroups of prescribed codimension.  The selected \(\beta\) is in no
proper subgroup, while (F(a)=0\) is an equation in a logarithmic lift and
does not define an algebraic torus subvariety.  Hence BMZ has no input to
which its height or finiteness conclusions apply.

### 5.2 Rational additive tensors

A rational linear equation

\[
 u\mathbin\cdot z=q\tau+c                              \tag{5.2}
\]

defines a bi-algebraic/weakly special direction after the appropriate
constant is fixed.  Rational independence of (1.4) excludes the homogeneous
motivic version at (a\).  Allowing an arbitrary complex constant (c\))
makes every point weakly special and gives no arithmetic conclusion.

### 5.3 Sub-(1)-motives or Hodge tensors

In mixed Shimura and enlarged mixed Shimura geometry, genuine special
loci arise from rational subgroup data, subdata, or extra Hodge tensors.
Gao's Ax--Lindemann and mixed Ax--Schanuel results [G13, G16, G18] detect
positive-dimensional bi-algebraic phenomena of this kind.  The nonlinear
equation (F(a)=0\) supplies no sub-(1)-motive and no rational tensor.
Moreover the varying incidence (2.4) is dimensionally typical.  The
arithmetic fact that one fibre value \(\beta\) is algebraic is not itself a
mixed-Shimura special-point condition: in a torus, special points are
torsion, whereas full-torus \(\beta\) is non-torsion in every character.

Consequently neither standard Zilber--Pink nor its proved BMZ torus cases
turn (1.2) into (5.1) or (5.2).  An enhanced conjecture that explicitly
declares the selected period point special because it lies on a
\(\overline{\mathbf Q}\)-divisor is already a period conjecture in disguise.

## 6. Period-torsor dimension ledger

Attach the toric Kummer (1)-motive

\[
 M_\beta=[u:\mathbf Z^n\longrightarrow\mathbf G_m],
 \qquad u(e_j)=\beta_j.                                \tag{6.1}
\]

Its comparison point has coordinates containing

\[
 p_\beta=(a_1,\ldots,a_n,2\pi i).                      \tag{6.2}
\]

In the full-torus case the expected motivic/period-torsor dimension is
\(n+1\).  The generalized period conjecture therefore predicts

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(a_1,\ldots,a_n,2\pi i)=n+1.       \tag{6.3}
\]

By contrast, (1.2) gives

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(a,2\pi i)\le(n-1)+1=n.           \tag{6.4}
\]

Thus the hypothetical counterexample places the comparison point in the
pullback of the divisor (F=0\), a subvariety of period-torsor dimension at
most (n\), one below the motivic prediction.

Huber--Wuestholz proves that no unexpected *linear* divisor contains this
period vector.  It does not prove that the comparison point is generic in
the full period torsor.  Bertolin--Philippon--Saha--Saha identify the
generalized period conjecture for toric (1)-motives with Schanuel
strength.  Equations (6.3)--(6.4) are therefore a valid conditional
contradiction, not an unconditional use of the (1)-period theorem.

## 7. The exact conditional statements

Define **FTBS\(_n\)** (full-torus branch speciality) by:

> If \(e^a=\beta\in(\overline{\mathbf Q}^{*})^n\),
> \(\rho(\beta)=n\), and a nonzero
> \(F\in\overline{\mathbf Q}[X_1,\ldots,X_n]\) satisfies (F(a)=0\),
> then there is a nonzero (u\in\mathbf Z^n\) for which \(\beta^u\) is a
> root of unity.

The conclusion contradicts the hypothesis.  Hence FTBS simply asserts
that every full-torus algebraic-logarithm tuple is algebraically
independent.  In symbols,

\[
 \boxed{\mathrm {FTBS}_n}
 \Longleftrightarrow
 \boxed{\text{ALS}_n\text{ restricted to }\rho=n}.      \tag{7.1}
\]

This is weaker in scope than all of ALS, because Note 2028 separates the
\(\rho=n-1\) branch.  It is nevertheless exactly the unresolved branch,
not a derived geometric theorem.

The strongest standard conditional chain is

\[
\boxed{\text{GPC/period-torsor genericity for }M_\beta}
\Longrightarrow
\boxed{\operatorname {trdeg}\overline{\mathbf Q}(a,2\pi i)=n+1}
\Longrightarrow
\boxed{\mathrm {FTBS}_n}
\Longrightarrow
\boxed{\text{no full-torus counterexample}}.            \tag{7.2}
\]

A genuinely intermediate new theorem would have to supply one of:

1. a nonzero integral point, or preferably a rational subgroup, in
   (J_{F,p}\) from the arithmetic nature of \(\beta\);
2. a rational Hodge tensor/sub-(1)-motive forced by the nonlinear divisor;
3. an arithmetic specialization theorem upgrading the expected family
   (2.4) at one algebraic fibre to motivic specialness.

Without one of these inputs, "the period point lies on a proper divisor,
therefore it is special" is precisely the missing period genericity claim.

## 8. Status ledger

| ingredient | status | result in this branch |
|---|---|---|
| universal Kummer incidence (2.4) | unconditional | positive-dimensional but Ax-expected |
| branch-return incidence (3.1) | unconditional | exact encoding; coefficient field is the period field |
| Ax--Schanuel for exponentiation | proved [Ax] | no arithmetic bound at the constant fibre |
| mixed/enlarged Shimura Ax results | proved in their stated settings [G13,G16,G18] | detect rational bi-algebraic data after it exists |
| BMZ torus unlikely intersections | proved in stated dimensions [BMZ] | inapplicable: full-torus \(\beta\) has no character relation |
| Huber--Wuestholz | proved [HW] | excludes linear period relations only |
| FTBS\(_n\) | open; equivalent to full-torus ALS\(_n\) | exactly closes this branch |
| toric period-torsor/GPC genericity | conjectural [BPSS] | conditionally gives the missing extra dimension |

The checker verifies every dimension count, the rational-independence
consequence of full toric rank, the continuous-versus-integral branch
ledger, and the permitted implication graph.  It does not certify GPC,
FTBS, or an unproved Zilber--Pink statement.

## 9. Primary sources

- [Ax] J. Ax,
  [*On Schanuel's conjectures*](https://annals.math.princeton.edu/1971/93-2/p03),
  Ann. of Math. 93 (1971), 252--268.
- [BMZ] E. Bombieri, D. Masser, and U. Zannier,
  [*Intersecting a curve with algebraic subgroups of multiplicative groups*](https://doi.org/10.1155/S1073792899000628),
  IMRN 1999, 1119--1140; and
  [*Intersecting a plane with algebraic subgroups of multiplicative groups*](https://www.numdam.org/item/ASNSP_2008_5_7_1_51_0/),
  Ann. SNS Pisa 7 (2008), 51--80.
- [G13] Z. Gao,
  [*Towards the Andre--Oort conjecture for mixed Shimura varieties*](https://arxiv.org/abs/1310.1302),
  arXiv:1310.1302.
- [G16] Z. Gao,
  [*Enlarged mixed Shimura varieties, bi-algebraic system and some Ax type transcendental results*](https://arxiv.org/abs/1607.07843),
  arXiv:1607.07843.
- [G18] Z. Gao,
  [*Mixed Ax--Schanuel for the universal abelian varieties and some applications*](https://arxiv.org/abs/1806.01408),
  arXiv:1806.01408.
- [HW] A. Huber and G. Wuestholz,
  [*Transcendence and linear relations of 1-periods*](https://arxiv.org/abs/1805.10104),
  arXiv:1805.10104.
- [BPSS] C. Bertolin, P. Philippon, B. Saha, and E. Saha,
  [*Semi-abelian analogues of Schanuel Conjecture and applications*](https://arxiv.org/abs/2010.15170),
  J. Algebra 596 (2022), 250--288.

