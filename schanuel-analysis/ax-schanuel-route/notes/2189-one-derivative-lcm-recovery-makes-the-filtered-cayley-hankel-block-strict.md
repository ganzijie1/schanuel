# Note 2189. One derivative-lcm recovery makes the filtered Cayley Hankel block strict

## 1. The normalized filtered moment already has support ([0,1])

For (q\ge2), Note 2171 gives

\[
 T_{N,h}(q)=\int_0^1
 {v^{N-1/2}(1-v)^h\over1-v/q^2}\,dv.                 \tag{1.1}
\]

For fixed (h,q), this is the moment sequence of the positive finite
measure

\[
 d\sigma_{h,q}(v)={v^{-1/2}(1-v)^h\over1-v/q^2}\,dv \tag{1.2}
\]

supported on ([0,1]).  Hence

\[
 H_{m,n}=\det(T_{n+i+j,h}(q))_{0\le i,j<m}>0.         \tag{1.3}
\]

Unlike the unnormalized symmetric residual of Note 2170, no growing
Legendre coefficient remains in (1.1).

## 2. A uniform interval-capacity bound

Let (0\le v_1,\ldots,v_m\le1).  Replace the monomial basis by the monic
shifted-Chebyshev basis

\[
 p_0(v)=1,qquad
 p_j(v)=2^{1-2j}T_j(2v-1)quad(j\ge1).                \tag{2.1}
\]

Then (|p_j|_{[0,1]}\le2^{1-2j}), and the Vandermonde determinant is
unchanged by this unitriangular basis change.  Hadamard gives

\[
 \boxed{
 \prod_{a<b}(v_b-v_a)^2
 \le m^m,2^{-2(m-1)^2}.}                            \tag{2.2}
\]

Andreief and (v^n\le1) therefore give the all-order estimate

\[
 \boxed{
 0<H_{m,n}
 \le {\sigma_{h,q}([0,1])^m\over m!}
       m^m2^{-2(m-1)^2}.}                            \tag{2.3}
\]

Thus

\[
 \log H_{m,n}\le-(\log4)m^2+O_{h,q}(m\log m),        \tag{2.4}
\]

uniformly in the starting shift (n\ge0).  This is a pure capacity gain;
no prime number theorem and no asymptotic evaluation of the beta determinant
is required.

## 3. Exact cancellation of all column lcms by positive derivatives

Clear column (j) by the nested odd lcm

\[
 \delta_j=\operatorname {lcm}(1,3,\ldots,
          2(n+m-1+j)-1).                              \tag{3.1}
\]

Let

\[
 L=\delta_{m-1}.                                      \tag{3.2}
\]

Then every (delta_j\mid L), so

\[
 \prod_{j=0}^{m-1}\delta_j\mid L^m.                 \tag{3.3}
\]

If the (m) rows are the positive Ferrers derivative/commutator rows of
Note 2165, their cleared determinant is divisible by (L^m).  Therefore
its primitive determinant is bounded by the *uncleared* real Hankel value
up to fixed powers of (2) and fixed resolvent denominators:

\[
 \boxed{
 \log|\operatorname {prim}H_{m,n}^{\rm der}|
 \le-(\log4)m^2+O_{h,q}(m\log m).}                   \tag{3.4}
\]

The derivative divisor is stronger than the product of the individual
column lcms because all columns divide the common terminal lcm (L).

## 4. Consequence for quadratic nonlinear relations

For a standalone filtered block with one declared column-lcm layer,
Equation (3.4) supplies precisely that copy and leaves the strict capacity
margin

\[
 \boxed{-\log4=-1.386294\ldots}                       \tag{4.1}
\]

on the (m^2)-scale.

When this block is embedded in a degree-two homogenized relation there is
one additional lcm layer.  Note 2190 gives the corrected ledger: only one
universal rowwise copy is recovered, while base-denominator clearing erases
the apparent small-radius gain.  A second collective divisor or the
symmetric beta-resolvent amplification is still required.  Thus the
standalone result here has all three properties:

1. strict positivity/nonvanishing by Andreief;
2. complete odd-lcm cancellation by the positive derivative divisor;
3. a uniform negative quadratic Archimedean exponent.

This is stronger than the critical beta-cokernel baseline of Note 2172.
That baseline did not use the additional derivative divisor.

## 5. Remaining global gate

The result is local to a block in which the **same rows** simultaneously
carry the positive derivative divisor and the filtered Hankel moments.
The remaining exact statement is:

> **QKHR (quadratic kernel-Hankel realization).**  Inside the first
> saturated theta kernel of Note 2186, realize the derivative-filtered
> Cayley columns of (1.1) so that their image block is (S H_{m,n}), with
> image-lattice index (J=|\det S|=\exp(o(m^2))).

If QKHR holds, Notes 2186--2187 put (3.4) on the same algebraic determinant
line as the fixed quadratic relation.  The product formula forces exact
zeros for all large orders; Note 2184 then forces tangent vanishing and the
Ax--Schanuel/minimal-arity contradiction.

Run

    python tools/check-note2189-filtered-cayley-capacity.py
