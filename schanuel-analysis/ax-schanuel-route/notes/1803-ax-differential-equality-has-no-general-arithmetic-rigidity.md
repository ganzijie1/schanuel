# Note 1803. Ax differential equality has no general arithmetic rigidity

## 1. Audit verdict

For the exponential differential equation, Ax--Schanuel gives a sharp
**lower bound** and a rigidity conclusion only below that bound.  In the
one-derivation, nonconstant case, `n` exponential pairs which are
`Q`-linearly independent modulo the differential constant field satisfy

\[
 \operatorname {trdeg}_C C(x_1,\ldots,x_n,y_1,\ldots,y_n)
 \ge n+1.                                               \tag{1.1}
\]

The equality case in (1.1) has no general proper-subgroup rigidity in the
cited theorem.  Indeed, the radial exponential family realizes equality
with full torus fibre.  Thus Ax equality cannot by itself produce an
algebraic character, and especially cannot produce a character whose value
lies in `Qbar`.

Throughout this statement, `C` means the **differential constant field**.
It is not `Qbar` unless that equality has separately been built into the
differential field.  For meromorphic functions with `d/dt`, the constant
field is the field of complex constants.

## 2. The exact theorem being used

Let `(K,D)` be a differential field of characteristic zero and

\[
 C=\ker D.
\]

Suppose `x_i in K` and `y_i in K^*`, `1<=i<=n`, satisfy the exponential differential
equation

\[
                         Dy_i=y_iDx_i.                 \tag{2.1}
\]

The form quoted as Theorem 2.1 in Aslanyan is:

> If
> \[
> \operatorname {trdeg}_C C(\bar x,\bar y)\le n,
> \]
> then there is a nonzero `m=(m_1,...,m_n) in Z^n` such that
> \[
> \sum_i m_ix_i\in C,
> \]
> equivalently
> \[
> \prod_i y_i^{m_i}\in C^*.
> \]

The equivalence follows directly from (2.1):

\[
 D\!\left(\prod_i y_i^{m_i}\right)
 =\left(\prod_i y_i^{m_i}\right)D\!\left(\sum_i m_ix_i\right). \tag{2.2}
\]

The contrapositive is exactly (1.1) when the classes of the `x_i` in the
additive quotient `K/C` are `Q`-linearly independent.

The geometric version is Aslanyan's Theorem 2.2.  If a `C`-variety

\[
 V\subseteq\mathbb G_a^n\times\mathbb G_m^n
\]

has `dim V<=n` and contains an exponential differential point, then that
point lies in a `C`-coset of the tangent bundle of a proper algebraic
subgroup of `G_m^n`.  The dimension hypothesis is `<=n`, not `<=n+1`.
Consequently it gives no proper-subgroup conclusion merely from equality in
(1.1).

Precise source:

* Vahagn Aslanyan, *Ax--Schanuel for Linear Differential Equations*,
  arXiv:1603.04712v2 (2017), Theorems 2.1 and 2.2, pp. 5--6:
  <https://arxiv.org/abs/1603.04712>.
* The result cited there is James Ax, *On Schanuel's conjectures*, Annals of
  Mathematics 93 (1971), 252--268, Theorem 3,
  <https://doi.org/10.2307/1970774>.

Aslanyan's Theorem 3.4 concerns higher-order constant-coefficient linear
differential equations.  It is not an additional equality-classification
theorem for exponentiation; its right side is again a transcendence-degree
lower bound involving linear dimension modulo `C`.

## 3. Rank-one differential base

The several-derivation form of Ax's inequality contains the rank of the
Jacobian matrix `(D_jx_i)`.  With one derivation, if at least one `x_i` is
nonconstant, that rank is one.  Hence the familiar bound is

\[
 n+\operatorname {rank}(Dx_1,\ldots,Dx_n)=n+1.        \tag{3.1}
\]

The single-derivation Theorem 2.1 above is sufficient for the present route:
`Q`-independence modulo `C` excludes the only low-transcendence alternative.

For `n=1`, this gives a complete minimal statement.  If `x notin C` and
`Dy=yDx`, then

\[
                    \operatorname {trdeg}_C C(x,y)=2. \tag{3.2}
\]

There are only two generators, so the lower bound `2` is equality.  Thus
`x` and `y` are algebraically independent over `C`.  This is functional
algebraic independence; it is not Lindemann--Weierstrass and does not say
that a specialized numerical value `y(t_0)` is transcendental over
`Qbar`.

For general `n`, the minimum permitted by Ax is `n+1`.  The next section
shows that this minimum is actually attained without a toric relation.

## 4. A sharp equality example with full torus fibre

Let `C` be an algebraically closed field of characteristic zero, choose
constants

\[
 \alpha_1,\ldots,\alpha_n\in C
\]

which are `Q`-linearly independent, and take a differential extension with
`Dt=1` and

\[
 x_i=\alpha_it,\qquad y_i=\exp(\alpha_it),
 \qquad Dy_i=\alpha_i y_i.                            \tag{4.1}
\]

Then the `x_i` span the one-dimensional `C`-space `Ct`, while they remain
`Q`-linearly independent modulo `C`.  Moreover

\[
 y_1,\ldots,y_n
 \quad\hbox{are algebraically independent over }C(t). \tag{4.2}
\]

Here is an elementary proof of (4.2).  After clearing denominators, a
putative relation is an exponential-polynomial identity

\[
 \sum_{u\in S}p_u(t)\exp((u\cdot\alpha)t)=0,
 \qquad p_u\in C[t],                                  \tag{4.3}
\]

for a finite `S subset Z^n`.  The frequencies `u dot alpha` are distinct.
Fix `u` and apply

\[
 \prod_{v\ne u}
 \bigl(D-v\cdot\alpha\bigr)^{1+\deg p_v}.             \tag{4.4}
\]

All terms except the `u`-term vanish.  After its exponential factor is
removed, each remaining factor is `D+c` with `c nonzero`; this operator is
injective on `C[t]`.  Hence `p_u=0`.  Repeating for all `u` proves (4.2).

It follows that

\[
 \operatorname {trdeg}_C
 C(\alpha_1t,\ldots,\alpha_nt,
   e^{\alpha_1t},\ldots,e^{\alpha_nt})=n+1.            \tag{4.5}
\]

This is equality in Ax's rank-one bound.  Its `C`-Zariski closure is

\[
 L_\alpha\times\mathbb G_m^n,
 \qquad
 L_\alpha=\{(\alpha_1t,\ldots,\alpha_nt):t\in C\}.    \tag{4.6}
\]

There is no nonzero integral toric character constant on (4.6), since such
a character would give `(m dot alpha)t in C`, forcing `m dot alpha=0`.
Thus (4.5)--(4.6) explicitly rule out any universal claim that equality
forces a proper torus coset.

## 5. The radial germ of a proposed numerical counterexample

Given fixed complex numbers `a_1,...,a_n`, the natural differential lift is

\[
 t\longmapsto
 (ta_1,\ldots,ta_n,e^{ta_1},\ldots,e^{ta_n}).         \tag{5.1}
\]

Under `d/dt`, every `a_i` belongs to the differential constant field.  If
the `a_i` are `Q`-linearly independent, Section 4 applies with
`alpha_i=a_i`: the functional germ has transcendence degree `n+1` over the
constant field and its closure is the full torus cylinder over its additive
line.

Specializing `t=1` is not an injective operation on transcendence degree.
The functions `t,e^{a_1t},...,e^{a_nt}` may be algebraically independent
over the differential constants while the numbers
`a_i,e^{a_i}` satisfy additional algebraic relations over `Qbar`.  Ax's
theorem supplies no specialization theorem preventing this.

At a static complex tuple equipped with the zero derivation the situation is
even clearer: the differential constant field is the whole ambient field,
so conclusions of the form

\[
 \sum m_ix_i\in C,qquad \prod y_i^{m_i}\in C^*
\]

are automatic and arithmetically empty.

## 6. Minimal-counterexample ledger

For a rank-one differential base and `n` exponential functions, the exact
ledger is:

| Hypothesis or threshold | Rigorous conclusion |
|---|---|
| `td_C C(x,y)<=n` | a nonzero integer relation `sum m_i x_i in C` |
| classes of `x_i` are `Q`-independent in `K/C` | `td_C C(x,y)>=n+1` |
| equality `td_C=n+1` | no further conclusion in Ax/Aslanyan |
| `n=1`, `x notin C` | `td_C C(x,y)=2` |
| radial `x_i=alpha_i t`, `alpha_i` `Q`-independent | equality `n+1` and closure `L_alpha times G_m^n` |
| a character value lies in `C^*` | not a conclusion that it lies in `Qbar^*` |

Therefore there is no smaller differential “counterexample” to eliminate
at equality: equality is the normal sharp radial case.  The obstruction in
the classical Schanuel problem is arithmetic specialization and descent of
constants, neither of which is contained in differential Ax--Schanuel.

## 7. Consequence for this project

Ax--Schanuel may legitimately be used to exclude a functional locus of
dimension at most `n` when no integer relation modulo `C` exists.  It may
not be used to turn the critical dimension `n+1` into a proper toric cut.
For the radial construction, critical equality gives exactly the cylinder
already identified in Notes 1759 and 1762.

Any next step must add an arithmetic input not present in Ax's theorem, for
example a fixed equation defined over `Qbar` which survives specialization,
or a separate theorem descending a translating constant from `C` to
`Qbar`.  Replacing `C` by `Qbar` in Theorems 2.1--2.2 would assume that
missing input and is invalid.
