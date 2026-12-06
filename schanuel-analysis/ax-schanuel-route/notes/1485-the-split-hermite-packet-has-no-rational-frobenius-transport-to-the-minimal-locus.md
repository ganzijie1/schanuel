# The split Hermite packet has no rational Frobenius transport to the minimal locus

## 1. What is being audited

Let

\[
 G=\mathbf G_a^n\times\mathbf G_m^n,
 \qquad
 \delta_i=\partial_{x_i}+y_i\partial_{y_i}.
\]

For a hypothetical minimal counterexample, the reductions used in Notes
1366, 1368, and 1453 give, on a smooth open of its
\(\overline{\mathbf Q}\)-locus \(V\),

\[
 \dim V=n-1,
 \qquad T_V\cap\mathcal D=0,
 \qquad \mathcal D=\langle\delta_1,\ldots,\delta_n\rangle .
\]

Note 1470 consequently gives the completed local normal form

\[
 \widehat J_T=(s)+(a_1,\ldots,a_n)^T.                 \tag{1.1}
\]

The Hermite--Ferrers calculation of Notes 1476--1482 concerns a split
model of this formal expression.  Even if a future arithmetic lift supplies
the presently missing positive Smith slopes at primes \(p>D\), that is not
yet a packet to which Massold's theorem can be applied on \(V\).  This note
lists the intervening interfaces and closes one of them negatively: the
formal Frobenius chart in (1.1) cannot be replaced by a rational algebraic
flow box on any open subset of \(G\).

## 2. The exact interfaces from the split packet to Massold

The required chain is the following.

1. **Filtered algebraic transport.**  One needs algebraic sections on a
   fixed model of \(V\), not merely an isomorphism of completed local rings.
   The transport must intertwine the restricted derivatives through order
   \(T_D\asymp D^2\), including their divided integral lattices.
2. **Degree and adelic height.**  A degree-\(D\) split vector must become
   sections of degree \(O(D)\) and total primitive coefficient plus divided
   first-jet height \(O(D^2)\).  Poles of the chart, its inverse, the
   compactification, and the tangent frame all count.
3. **A global first-symbol packet.**  The first surviving restricted symbol
   must give nonzero scalar sections on \(V\).  The globally framed
   exponential distribution makes its monomial divided derivatives
   \(\delta^\alpha F/\alpha!\) legitimate scalar components, but a formal
   coordinate coefficient depending on the transcendental centre is not an
   arithmetic section.
4. **Whole tangent smallness.**  Massold requires every tangent derivative
   through \(S_D\asymp D\) to be small.  Leaf-normal contact or smallness of
   one component does not imply this.  One needs a norm comparison on a
   complex neighbourhood after charging poles and iterated tangent-frame
   denominators.
5. **Quantitative base locus.**  The coefficient ideal of the entire first
   symbol must have no common zero in Massold's prescribed distance ball.
   Note 1454 proves that integral-grid scalarization preserves this ideal;
   it does not prove that the ideal is base-point-free.  Generic
   nonvanishing at the transcendental point is insufficient.
6. **Massold's numerical hypotheses.**  Finally one needs \(S_D\le D_M\),
   the monotonicity hypotheses, and

   \[
   {S_D^{\dim V}V_D\over
     D_M^{\dim V}(D_M+H_D)}\longrightarrow\infty .    \tag{2.1}
   \]

Items 1--5 are logically independent of finding a favorable Smith factor in
the split matrix.  Note 1478 is therefore a correct conditional closure
theorem, but its phrase "geometric transport" abbreviates all five of these
requirements.

## 3. The rational constant field of the exponential distribution

We now prove that the most direct version of Item 1 is impossible.

**Theorem 3.1.**  Let \(k\) be a characteristic-zero field and

\[
 K=k(x_1,\ldots,x_n,y_1,\ldots,y_n),
 \qquad y_i\ne0.
\]

Then

\[
 \boxed{K^{\delta_1=\cdots=\delta_n=0}=k.}             \tag{3.1}
\]

**Proof.**  It is enough to treat one pair over an arbitrary
characteristic-zero coefficient field \(L\).  Put

\[
 R=L[x,y,y^{-1}],\qquad \delta=\partial_x+y\partial_y.
\]

Write a rational invariant as \(f=P/Q\) with coprime Laurent polynomials.
The identity \(\delta f=0\) gives

\[
                    (\delta P)Q=P(\delta Q).           \tag{3.2}
\]

Since \(R\) is a UFD, \(P\mid\delta P\) and
\(Q\mid\delta Q\).  The derivation changes neither the upper nor lower
\(y\)-exponent and does not increase the \(x\)-degree.  Hence
\(\delta P/P\) and \(\delta Q/Q\), when nonzero, have zero \(y\)-width and
zero \(x\)-degree; they belong to \(L\).  Equation (3.2) says that they are
the same scalar \(c\).

If

\[
                         P=\sum_j p_j(x)y^j,
\]

then \(\delta P=cP\) is

\[
                         p_j'=(c-j)p_j.                \tag{3.3}
\]

A nonzero polynomial can satisfy \(p'=\lambda p\) only when
\(\lambda=0\) and \(p\) is constant.  Thus all nonzero terms of \(P\)
have the same exponent \(j=c\), so \(P\) is a constant times \(y^c\).
The same holds for \(Q\), with the same exponent, and \(P/Q\in L\).
Applying this argument successively to the \(n\) pairs proves (3.1).
\(\square\)

The argument is unchanged after restricting to any nonempty rational open,
because its function field is still \(K\).

## 4. No rational Frobenius chart

**Corollary 4.1.**  There is no rational coordinate system on a nonempty
open of \(G\)

\[
 (u_1,\ldots,u_n,s,w_1,\ldots,w_{n-1})                \tag{4.1}
\]

in which \(\mathcal D\) is spanned by
\(\partial_{u_1},\ldots,\partial_{u_n}\).

Indeed, \(s,w_1,\ldots,w_{n-1}\) would be \(n\) algebraically independent
rational first integrals, contradicting Theorem 3.1.  The same contradiction
holds if the \(\delta_i\) are related to the \(\partial_{u_j}\) by an
invertible rational matrix.  Therefore the formal invariants

\[
                         c_i=y_i e^{-x_i}               \tag{4.2}

used in Note 1470 cannot be replaced by rational invariants.

This does not contradict formal Frobenius.  It proves that the completed
normal form is intrinsically transcendental as an ambient flow box.  A
transport theorem must consequently use finite-order algebraic
approximations, Rees/principal-parts data, or a new arithmetic comparison;
ordinary rational substitution cannot do the job.

## 5. Quantitative cost of any finite substitution

There is a simple exact ledger for a proposed finite-order replacement.
For a polynomial \(F(Z_1,\ldots,Z_m)\) and substitution polynomials
\(g_i(X)\), let \(\|\cdot\|_1\) denote the coefficient \(\ell^1\)-norm at
an archimedean place and the Gauss norm at a nonarchimedean place.  If

\[
 \deg F\le D,\quad \deg g_i\le e,
 \quad \log\max(1,\|g_i\|_1)\le B,
\]

then

\[
 \boxed{\deg F(g)\le eD,\qquad
 \log\|F(g)\|_1\le\log\|F\|_1+DB.}                  \tag{5.1}
\]

The proof is the triangle inequality and submultiplicativity, applied to
each monomial of \(F\).  Summing (5.1) over places gives the corresponding
adelic coefficient-height estimate.

Consequently a transport justified only by the general substitution bound
(5.1) can guarantee linear target degree only when \(e=O(1)\), and can
guarantee retention of quadratic height only when \(B=O(D)\).  These are
not logical necessities for one specially chosen vector: proved structured
cancellation may improve either bound.  Formal truncation by itself supplies
no such cancellation.  Already

\[
 E_N(x)y=y\sum_{r=0}^N{(-x)^r\over r!}
\]

satisfies

\[
 \delta(E_Ny)={(-1)^N\over N!}x^Ny,                  \tag{5.2}
\]

so it is an order-\(N\) approximation to (4.2), but has degree \(N+1\).
With \(N=T_D\asymp D^2\), naive substitution into a degree-\(D\) packet
has the a priori degree bound \(O(D^3)\), not \(O(D)\).  Hermite--Pade
compression can beat this bound in a specially structured model; proving
that the compression is compatible with the actual formal hypersurface of
an arbitrary \(V\) is precisely the missing transport theorem.

## 6. What has and has not been proved

The new unconditional conclusion is:

\[
 \boxed{\text{the split packet cannot be transported to }V
        \text{ by a rational Frobenius coordinate change}.}     \tag{6.1}
\]

The result removes one tempting shortcut and makes the next positive target
precise.  One needs a **finite-order arithmetic transport theorem** producing
maps through order \(T_D\) which simultaneously

* preserve the restricted divided-jet filtration and its Smith content;
* have effective degree \(O(1)\) on the selected compressed source, rather
  than on the full truncated coordinate algebra;
* cost at most \(O(D^2)\) in total adelic height;
* preserve whole tangent smallness through order \(O(D)\); and
* carry the model unit/coefficient ideal to a packet with a quantitative
  no-common-zero neighbourhood.

Neither formal Frobenius nor a hypothetical \(p>D\) positive Smith slope
proves these assertions.  Conversely, Theorem 3.1 does not rule out such a
compressed finite-order transport; it only proves that it cannot arise from
one fixed rational flow box.  Thus this note is an interface theorem and a
no-go result, not a proof of Schanuel's conjecture.

## 7. Exact checker

`tools/check-exponential-constant-field-and-transport.py` verifies exact
finite-support versions of the eigenvector argument in Theorem 3.1, the
two-pair joint-kernel statement, identity (5.2), and the degree/norm
composition bound on deterministic sample families.
