# Note 1999. The two-channel Catalan pencil has a forced two-power content and an exact rational threshold

## 1. The arithmetic object

Retain the two-full-functional packet of Note 1910.  Write

\[
 \Lambda_s(R)=sA(R)-B(R)
\]

and

\[
 C_{rk}(s)=\sum_{m<L}\Lambda_s(P_rt^m)V_{mk}
          +\sum_{m<L}\Lambda_s(D_rt^m)W_{mk}.          \tag{1.1}
\]

Here

\[
 V_{mk}=\frac{(m+b_0+k)!q!}{(m+b_0+k+q+1)!},\qquad
 W_{mk}=\frac{(m+b_0+1+k)!q!}{(m+b_0+1+k+q+1)!}.      \tag{1.2}
\]

The subscript on (b_0) distinguishes the beta-weight parameter from the
denominator of a hypothetical rational value of (s).

For every column put

\[
 \delta_k=\mathop{\rm lcm}_{0\le m<L}
 \bigl(\operatorname {den}V_{mk},\operatorname {den}W_{mk}\bigr),
 \qquad \mathscr D_n=\prod_{k=0}^{n-1}\delta_k.       \tag{1.3}
\]

Then

\[
 Z_n(s)=C_n(s)\operatorname {diag}(\delta_0,\ldots,\delta_{n-1})
       \in M_n(\mathbf Z[s])                           \tag{1.4}
\]

and

\[
 F_n(s)=\det Z_n(s)=\mathscr D_n\det C_n(s)\in\mathbf Z[s]. \tag{1.5}
\]

This is the exact columnwise integerization.  Note 1896's uniform bound is

\[
 \delta_k\mid\ell_D:=\operatorname {lcm}(1,\ldots,D),\qquad
 D=L+b_0+n+q-1,                                       \tag{1.6}
\]

but (1.3), rather than \(\ell_D^n\), is the correct determinant cost.

## 2. A forced all-order content divisor

Assume that the row interval contains the centre and all (g) reflected
pairs, so (n\ge2g+1).  The remaining rows, if any, are the one-sided tail.
For every (1\le d\le g), the two rows at (g-d,g+d) have the form

\[
                  P_d-D_d,\qquad P_d+D_d.              \tag{2.1}
\]

Here (P_d) and (D_d) denote the complete row vectors after applying
their own full mixed functional and beta weight.  Sum and difference of
the pair show that the original determinant is (2) times the determinant
with one pure (P_d)-row and one pure (D_d)-row.  All pairs therefore
give (2^g).

On the separated (P)-rows, the triangular Chebyshev-(T) expansion has
diagonal

\[
                   1,1,2,2^2,\ldots,2^{g-1},
\]

and hence determinant (2^{\binom g2}).  On the separated (D)-rows, the
Chebyshev-(U) expansion has diagonal

\[
                   1,2,2^2,\ldots,2^{g-1},
\]

and the same determinant (2^{\binom g2}).  These transformations use
only the reflected core and leave every tail row untouched.  After (1.3),
all entries in the remaining determinant are integral polynomials.
Consequently

\[
 \boxed{2^{g^2}\mid F_n(s)\quad\hbox{coefficientwise},\qquad
        2^{g^2}\mid\operatorname {cont}F_n.}           \tag{2.2}
\]

This is an unconditional all-order content lower bound for the actual
two-full-functional pencil, including asymmetric packets with tail rows.
It is stronger than the support-only reflection statement of Note 1909.

## 3. Exact integerization under a rationality hypothesis

Let

\[
 c_n=\operatorname {cont}F_n,\qquad F_n=c_nf_n,
 \qquad f_n\in\mathbf Z[s]\ \hbox{primitive},\qquad d_n=\deg f_n. \tag{3.1}
\]

Suppose, in lowest terms,

\[
                         s=e+\pi=\frac ab.              \tag{3.2}
\]

Then

\[
 J_n(a,b):=b^{d_n}f_n(a/b)\in\mathbf Z.                \tag{3.3}
\]

If (F_n(a/b)\ne0), this integer is nonzero and (1.5) gives the exact
identity

\[
 \boxed{
 \det C_n(a/b)=\frac{c_nJ_n(a,b)}{\mathscr D_n b^{d_n}}.} \tag{3.4}
\]

In particular,

\[
 \boxed{
 |\det C_n(a/b)|\ge
 \frac{c_n}{\mathscr D_n b^{d_n}}
 \ge\frac{2^{g^2}}{\mathscr D_n b^{d_n}}.}             \tag{3.5}
\]

The familiar coarse integer (b^n\mathscr D_n\det C_n(a/b)) is valid,
but (3.3)--(3.5) remove the unnecessary factor (b^{n-d_n}) and divide by
the complete polynomial content.

Thus the exact real-place contradiction threshold is

\[
 \boxed{
 \log|\det C_n(e+\pi)|
 <\log c_n-\log\mathscr D_n-d_n\log b.}                \tag{3.6}
\]

Using only the proved divisor (2.2), it is enough to prove

\[
 \log|\det C_n(e+\pi)|+\log\mathscr D_n-g^2\log2
 <-d_n\log b.                                         \tag{3.7}
\]

Since a hypothetical (b) is fixed and (d_n\le n), any uniform negative
quadratic upper bound for the left side of (3.7) closes the rationality
contradiction on a nonvanishing infinite subsequence.

For the Catalan ratios

\[
 (n,b_0,q,g,h,L)=(48,7,4,4,2,59)N,                    \tag{3.8}
\]

the proved content gain is (16N^2\log2), while

\[
 \mathscr D_n\mid\ell_{118N-1}^{48N}.                 \tag{3.9}
\]

Hence the completely explicit, though coarse, sufficient threshold is

\[
 \log|\det C_N(e+\pi)|
 <16N^2\log2-48N\log\ell_{118N-1}-48N\log b.           \tag{3.10}
\]

The exact test should use (3.6) with the individual (delta_k), not
(3.10).

## 4. What Notes 1911--1914 do and do not supply

Note 1911 gives a factorial--Vandermonde divisor for the pure (B)-endpoint
of every reduced (D)-minor.  Notes 1913--1914 give the Chebyshev divisor,
nonvanishing, and sorting sign for the pure (A)-endpoint of every relevant
(A)-Ferrers minor.  These are the constant or leading coefficients of
the corresponding channel pencils.  They do not control the intermediate
coefficients

\[
 [s^j]\det(sA_P-B_P),\qquad [s^j]\det(sA_D-B_D),       \tag{4.1}
\]

nor their products with the beta minors after (1.3).  Therefore their
factorial divisors cannot simply be multiplied into (c_n).

After removing (2.2), define the residual content

\[
 \Gamma_n=\operatorname {cont}(2^{-g^2}F_n).           \tag{4.2}
\]

Prime by prime, the still-missing paired-divisor theorem is a lower bound
for the valuations of every coefficient sum in the Cauchy--Binet expansion
of (2^{-g^2}F_n).  A sufficient termwise version would bound uniformly

\[
 v_p\!\left(
 [s^j]\det U_{:,M}(s)\;det(H_{M,:}\operatorname {diag}\delta_k)
 \right)                                               \tag{4.3}
\]

for every supported feature set (M) and every (j).  The reflection
quota removes unsupported (M), but Notes 1911--1914 cover only the two
extreme endpoint allocations inside (4.3).  Mixed endpoint allocations,
and their coupling to the (40N-1) tail rows, are the exact missing
divisor.  Cancellation between feature sets may enlarge (Gamma_n), so
(4.3) is sufficient rather than necessary.

This ledger neither proves the required real smallness nor nonvanishing of
the full asymmetric two-channel packet.  It does isolate the correct
primitive threshold and proves one quadratic all-order content gain without
assuming either conclusion.

Run

    python tools/check-note1999-catalan-mixed-integerization.py

