# Note 1579. Lower-arity Schanuel removes positive-dimensional minimal branches

## 1. Verdict

This audits root Notes 01, 02, and 627 and Notes 1365, 1368, and 1453.
For the **original minimal-arity counterexample**, the claimed reduction is
complete:

> Lower-arity Schanuel plus differential Ax--Schanuel excludes every
> positive-dimensional analytic branch in the point's own
> \(\overline{\mathbf Q}\)-Zariski locus.

The affine constants need not be algebraic.  One must not translate the
\(\overline{\mathbf Q}\)-variety by them.  They instead form a shorter
ordinary Schanuel tuple; its absolute transcendence contribution adds by a
field tower to the relative functional contribution from Ax.

Note 627 correctly disproves the shortcut

\[
 \mathbf Q\text{-linear independence of a point}
 \Longrightarrow\text{absence of rational affine relations},   \tag{1.1}
\]

but its statement that the arithmetic induction remains open is outdated.
The complete induction is the exponential case of Pila, Proposition 3.8.
It does not solve the isolated-point problem and does not automatically
apply to a longer, nonminimal QKC compression.

## 2. Full all-rank theorem

Let \(A\subset\Gamma_n\) be an irreducible positive-dimensional analytic
germ, let \(z_i\) be its additive coordinate functions, and put \(d=\dim A\).
In the field of meromorphic germs define

\[
 r=\dim_{\mathbf Q}\langle z_1,\ldots,z_n\rangle_{\mathbf Q},\qquad
 p=\dim_{\mathbf Q}
 {\langle z_1,\ldots,z_n\rangle_{\mathbf Q}\over
  \langle z_1,\ldots,z_n\rangle_{\mathbf Q}\cap\mathbf C}.       \tag{2.1}
\]

The rank \(r\) removes homogeneous rational relations; \(p\) is rank modulo
constants.  Since the additive projection is an analytic isomorphism on the
exponential graph, \(d>0\) implies \(p>0\).

### Theorem 2.1

Assume Schanuel for tuples of length at most \(r-p\).  Then

\[
 \boxed{\dim\operatorname {Zcl}_{\overline{\mathbf Q}}(A)\ge d+r.} \tag{2.2}
\]

Only arities strictly below \(r\) occur.

### Proof

Pass first through the homogeneous rational quotient.  A rational coordinate
change leaves homogeneous-independent functions
\(u_1,\ldots,u_r\).  Clearing its denominators turns the toric part into an
integral monomial map with finite kernel.  Thus old and new exponential
coordinates are algebraic over one another.  This rational isogeny preserves
transcendence degree and is the required weakly-special quotient descent.

Choose \(u_1,\ldots,u_p\) as a basis modulo constants.  For \(i>p\),

\[
 u_i=\sum_{j=1}^{p}q_{ij}u_j+c_i,\qquad
 q_{ij}\in\mathbf Q,\quad c_i\in\mathbf C.                       \tag{2.3}
\]

The \(k=r-p\) constants are \(\mathbf Q\)-linearly independent.  Indeed,
the coefficient rows

\[
                         (-q_{i1},\ldots,-q_{ip},e_i)            \tag{2.4}
\]

contain a terminal identity block.  A nonzero relation among the \(c_i\)
would therefore produce a nonzero homogeneous relation among the \(u_i\).

Set

\[
 K_0=\mathbf Q(c_{p+1},\ldots,c_r,
               e^{c_{p+1}},\ldots,e^{c_r}).
\]

Lower-arity Schanuel gives

\[
                         \operatorname {trdeg}_{\mathbf Q}K_0
                         \ge r-p.                               \tag{2.5}
\]

All additive coordinate differentials are rational combinations of
\(du_1,\ldots,du_p\), so these have rank \(d\).  Differential
Ax--Schanuel over the full constant field gives

\[
 \operatorname {trdeg}_{\mathbf C}
 \mathbf C(u_1,\ldots,u_p,e^{u_1},\ldots,e^{u_p})\ge p+d.        \tag{2.6}
\]

Algebraic independence over \(\mathbf C\) implies independence over
\(K_0\subset\mathbf C\).  The field-tower formula now gives

\[
 \operatorname {trdeg}_{\mathbf Q}
 K_0(u_1,\ldots,u_p,e^{u_1},\ldots,e^{u_p})
 \ge(r-p)+(p+d)=r+d.                                            \tag{2.7}
\]

Finally, (2.3) contains all \(u_i\).  If \(N\) clears the denominators,

\[
 (e^{u_i})^N=e^{Nc_i}\prod_{j=1}^{p}(e^{u_j})^{Nq_{ij}},        \tag{2.8}
\]

so the remaining exponentials are algebraic over the field in (2.7).
Conversely the constants and their exponentials are algebraic over the full
coordinate field.  This proves (2.2).  \(\square\)

### Corollary 2.2

Let \(a=(a_1,\ldots,a_n)\) be a \(\mathbf Q\)-linearly independent
counterexample of minimal arity, \(P=(a,e^a)\), and
\(V=\operatorname {Zcl}_{\overline{\mathbf Q}}(P)\).  Then the germ of
\(V\cap\Gamma_n\) at \(P\) is zero-dimensional.

Indeed, a homogeneous relation on a branch through \(P\) would specialize
to one among the \(a_i\), so \(r=n\).  A positive branch has \(p>0\), hence
Theorem 2.1 uses only Schanuel in arity \(n-p<n\).  It would give closure
dimension at least \(n+d\), while that closure lies in \(V\) and
\(\dim V=\operatorname {trdeg}_{\mathbf Q}\mathbf Q(a,e^a)<n\).

## 3. The affine counterexample has a precise scope

The point \((1,\sqrt2)\) is homogeneously \(\mathbf Q\)-independent but lies
in \(x_1=1\).  The graph branch

\[
                          t\longmapsto(1,t,e,e^t)                \tag{3.1}
\]

also shows why literal translation is invalid: it introduces the
nonalgebraic multiplicative coefficient \(e\).  Theorem 2.1 never translates
the variety.  It counts \((1,e)\) as the shorter constant tuple.  Thus the
example refutes (1.1), not Corollary 2.2.

## 4. Note-by-note audit

### Root Note 01

**Proved after expansion.**  Proposition 3.1 and Theorem 4.1 are correct.
The old proof suppressed five points: quotient homogeneous relations first;
take constants modulo the full \(\mathbf C\); clear rational exponents by a
finite isogeny; verify differential rank \(d\); and use the field tower
(2.5)--(2.7).  No algebraicity of the \(c_i\) is assumed.

### Root Note 02

**Proved.**  Its isolated-core reduction is valid for the original minimal
tuple.  Kirby/QKC/IPS is logically separate.

**Remaining gap.**  Functional Ax for a local inverse family does not bound
the arithmetic transcendence of its isolated special fibre.  Arithmetic
specialization remains open.

### Root Note 627

**Proved:** affine and homogeneous exceptions differ.  **Corrected:** its
three targets are discharged for the original minimal tuple by (2.4),
lower-arity Schanuel, and (2.5)--(2.7).  They remain open only after a
nonminimal enlargement.

### Note 1365

**Proved:** the QKC simple-zero Koszul/no-top result and its warning remain
valid.  If compression raises arity from \(n\) to \(m\), minimality at \(n\)
does not give Schanuel in all arities below \(m\), nor proper-span
predimension inequalities for new coordinates.

**Minimal gap:** an essentiality-preserving compression, or descent of every
compressed affine relation to the original minimal span.

### Note 1368

**Proved:** its constant-rank involutive-intersection theorem.  For the
original \(V\), the point is \(\overline{\mathbf Q}\)-generic and Corollary
2.2 gives isolation, so generic rank defect would force a forbidden leaf.
Its \(Y-X=0\) example correctly shows that pointwise tangency without
generic constant rank is insufficient.

### Note 1453

**Proved on its declared open locus:** minimal arity gives defect one and
\(\dim V=n-1\); Note 1368 gives full normal rank; determinants and adjunction
then give \(L_{\rm exc}\simeq\omega_U^{-1}\).

**Still open and not part of the isolation bridge:** generic finiteness of
the cofactor map, boundary bigness, and descent of positive-dimensional
cofactor fibres to weakly special quotients.  Boundary divisors remain
uncontrolled.

## 5. Exact remaining boundary

The original minimal point is isolated, and the local full-rank/excess
geometry is legitimate.  What is not proved is:

1. exclusion of that isolated point;
2. arithmetic specialization from a functional family;
3. preservation of minimality/essentiality under QKC enlargement;
4. the weakly-special/cofactor and compactification claims left open in
   Note 1453.

Thus the next genuine gap is pointwise arithmetic, not a surviving
positive-dimensional branch.

The checker tools/check-positive-dimensional-qbar-ax-induction.py audits
the affine-relation rank, strict arity drop, dimension ledger, and finite
rational-coordinate descent.

