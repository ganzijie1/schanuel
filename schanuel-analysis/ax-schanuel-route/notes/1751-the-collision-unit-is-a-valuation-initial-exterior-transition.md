# Note 1751. The collision unit is a valuation-initial exterior transition

## 1. Exact statement

Keep the clean matrix of Notes 1742--1746.  Write

\[
 W_a(q,u)=b^a v(a)-uR_q(a),\qquad 1\le a<m,
\]

so that

\[
 A(z,u;q)=\det(W_1(q,u),\ldots,W_{m-1}(q,u),v(z)).
\]

Fix a collision `q=d`, put `u_0=b^d`, and split the fixed columns into

\[
 I_d=\{a:1\le a<m,\ 0\le a-d\le m\},\qquad
 J_d=\{1,\ldots,m-1\}\setminus I_d .                 \tag{1.1}
\]

Then `|I_d|=h_d`, with the multiplicity used in Note 1742.  Define

\[
 E_a=-u_0\,\partial_qR_q(a)|_{q=d},\quad
 F_a=-R_d(a)\quad(a\in I_d),                           \tag{1.2}
\]

and

\[
 B_a=b^av(a)-u_0R_d(a),\quad G_a=-R_d(a)\quad(a\in J_d).
                                                                    \tag{1.3}
\]

Let `P_ell(z)` be the following signed sum of determinants, with every
column retained in its original `a`-position:

* if `0<=ell<=h_d`, choose exactly `ell` columns of `I_d` to be `F_a`,
  put `E_a` in the other `I_d` positions, and put `B_a` in every `J_d`
  position;
* if `h_d<=ell<=m-1`, put `F_a` in every `I_d` position, choose exactly
  `ell-h_d` columns of `J_d` to be `G_a`, and put `B_a` in the other
  `J_d` positions.

In both cases append `v(z)`, sum the determinants, and multiply by
`ell!`.  At `ell=h_d` the two definitions coincide.  Then

\[
 \boxed{
 [z^r]P_\ell(z)=(H_d(0))_{\ell r},\qquad 0\le \ell,r<m .}
                                                                    \tag{1.4}
\]

Thus the residual unit is not an arbitrary matrix.  Its first `h_d+1`
rows are one exterior transition from the error basis `E` to the orbit
basis `F`; its last `m-h_d` rows continue from the fixed basis `B` to the
orbit basis `G`.  Only the minimum-valuation choice occurs in each row.

## 2. Proof by collision blow-up

At `q=d`, high-grid interpolation is exact at every overlapping low node:

\[
 R_d(a)=b^{a-d}v(a)\qquad(a\in I_d).                   \tag{2.1}
\]

Put `q=d+epsilon` and `u=u_0+epsilon t`.  Taylor expansion gives

\[
 W_a(d+\epsilon,u_0+\epsilon t)
 =\epsilon(E_a+tF_a)+O(\epsilon^2),\qquad a\in I_d,   \tag{2.2}
\]

whereas for `a in J_d` its constant term is `B_a`.  Consequently every
term of `partial_u^ell A` is obtained by replacing `ell` fixed columns by
`-R_q(a)`.  If `ell<=h_d`, its minimum epsilon valuation is
`h_d-ell`, and equality forces all `ell` replacements to lie in `I_d`.
If `ell>=h_d`, a nonzero specialization forces every column of `I_d` to
be replaced and chooses the remaining `ell-h_d` replacements in `J_d`.
The derivative contributes the common factor `ell!`.

After division by `epsilon^max(h_d-ell,0)`, specialization at zero is
therefore exactly the determinant sum defining `P_ell`.  Taking its
`z`-coefficients proves (1.4), because the derivative row change of
Note 1742 is precisely

\[
 \partial_u^\ell A(z,u_0;q)
 =\sum_k k^{\underline\ell}u_0^{k-\ell}[u^k]A(z,u;q).
\]

## 3. Consequence for the height problem

The collision-unit wedge lemma of Note 1745 can now be attacked without
forming any generic `(m-1)`-minor.  It is enough to factor the two ordered
exterior transitions

\[
 (E_{I_d},B_{J_d})\longrightarrow(F_{I_d},B_{J_d})
 \longrightarrow(F_{I_d},G_{J_d}).                    \tag{3.1}
\]

The vectors in (3.1) come from consecutive-node interpolation.  In
falling-factorial coordinates they are explicit finite-difference and
Pascal vectors.  A factorization of (3.1) into diagonal factorial,
Pascal, and consecutive Vandermonde factors with total logarithmic height
`O(m^2(log m+h(b)))` would prove the missing constant local inverse bound.
The higher epsilon jets still require the corresponding truncated
transition, so (1.4) is a structural reduction, not yet the full
collision-unit wedge lemma.

## 4. Exact checker

`tools/check-collision-unit-exterior-transition.py` constructs the clean
interpolant, both sides of (1.4), and verifies the equality exactly for
all collision points through `m=5` at the rational anchor `b=3`.  It also
checks `|I_d|=h_d` and the invertibility of the resulting residual unit.

