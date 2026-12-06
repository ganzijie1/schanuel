# The transverse--tangent bigrading has a Hilbert budget, not a product gain

## 1. The two orders that must not be identified

Let

\[
 G=\mathbf G_a^n\times\mathbf G_m^n,
 \qquad d=\dim V=n-1,
 \qquad \operatorname {codim}_G V=n+1                         \tag{1.1}
\]

be the smooth generic part of the minimal-counterexample locus.  Write

\[
 \delta_i={\partial\over\partial x_i}
             +y_i{\partial\over\partial y_i}
 \quad(1\leq i\leq n).                                  \tag{1.2}
\]

The map from the exponential distribution to the normal bundle of \(V\)
has rank \(n\).  Thus the symbols of the \(\delta_i\) give an \(n\)-plane
\(W\subset N_{V/G}\), while one normal line is left over.  It is the dual
of the excess conormal line of Notes 1366 and 1453.

There are two genuinely different filtration indices:

* \(T\) is the order in the restricted exponential, hence normal,
  operators \(\delta^\alpha\);
* \(S\) is the order in derivations \(\partial^\beta\) of \(K(V)\), hence
  tangent to \(V\), as in Massold's theorem.

The purpose of this note is to determine what their formal product counts,
what it does not count, and the asymptotic range left by a degree-\(L\)
auxiliary polynomial in the \(2n\) ambient variables.  We use \(L\) for
polynomial degree in order not to confuse it with the normal order \(T\).

## 2. Ambient and restricted Hilbert dimensions

For total affine degree at most \(L\), the coefficient space has dimension

\[
 U_L={L+2n\choose 2n}
     ={L^{2n}\over(2n)!}+O(L^{2n-1}).                  \tag{2.1}
\]

For a fixed projective compactification and polarization, the Hilbert
function of \(V\) is

\[
 h_V(L)={\deg(V)\over d!}L^d+O_V(L^{d-1}),
 \qquad d=n-1.                                        \tag{2.2}
\]

There are

\[
 B_n(T)=\#\{\alpha\in\mathbf N^n:|\alpha|<T\}
       ={T+n-1\choose n}
       ={T^n\over n!}+O(T^{n-1})                      \tag{2.3}
\]

normal symbols below order \(T\).  Consequently the target of the global
restricted-jet map

\[
 J^{\delta}_{<T}:P_{\leq L}(G)\longrightarrow
 \bigoplus_{|\alpha|<T}H^0(V,\mathcal O_V(L)),
 \qquad F\longmapsto(\delta^\alpha F|_V)_\alpha       \tag{2.4}
\]

has the upper Hilbert count

\[
 C_{L,T}\leq B_n(T)h_V(L)
 = {\deg(V)\over n!d!}T^nL^d
   +O_V(T^{n-1}L^d+T^nL^{d-1}).                       \tag{2.5}
\]

For the logarithmic/affine frame (1.2), applying \(\delta_i\) does not
increase total polynomial degree.  If another compactification gives a
pole twist \(\kappa|\alpha|\), the right side of (2.5) must instead be

\[
 \sum_{q<T}{n+q-1\choose n-1}h_V(L+\kappa q).         \tag{2.6}
\]

Thus (2.5) is the favorable ledger, not an automatic compactification-
independent fact.

The inequality \(U_L>C_{L,T}\) is a sufficient dimension condition for a
nonzero exact auxiliary polynomial.  In the favorable ledger it gives

\[
 \boxed{T^nL^{n-1}\ll L^{2n},\qquad
        T\ll L^{(n+1)/n}.}                            \tag{2.7}
\]

Maximal rank is not asserted in (2.5).  Unexpected rank loss can allow a
larger \(T\), but such loss is precisely a differential-ideal or formal-leaf
phenomenon and must be proved geometrically; it cannot be credited as free
Hilbert surplus.

## 3. Why exact tangent jets do not multiply the generic-point count

Let \(p\in V(\mathbf C)\) be the \(\overline{\mathbf Q}\)-generic point
under study and put

\[
 g_\alpha=\delta^\alpha F|_V\in\overline{\mathbf Q}(V).
\]

Genericity gives the elementary but decisive implication

\[
 g_\alpha(p)=0\quad\Longrightarrow\quad g_\alpha=0
 \text{ in }\overline{\mathbf Q}(V).                  \tag{3.1}
\]

Hence, if a tangent packet includes order zero as Massold's packet does,

\[
 \partial^\beta g_\alpha(p)=0
 \quad(|\beta|\leq S)                                 \tag{3.2}
\]

imposes no exact algebraic conditions beyond \(g_\alpha|_V=0\).  Once the
order-zero condition holds, every tangent derivative vanishes identically.
The exact global Hilbert count is therefore (2.5), not
\(B_n(T)B_d(S)\).

At an algebraic smooth closed point, a *local* rectangular mixed jet has
associated-graded length

\[
 B_n(T)B_d(S+1)
 ={T^nS^d\over n!d!}(1+o(1)),
 \qquad B_d(S+1)={S+d\choose d}.                       \tag{3.3}
\]

This is useful as a symbol count, but it is not the present arithmetic
problem: replacing the generic point by an algebraic point loses the
generic-point hypothesis and incurs the specialization-height cost audited
in Note 1458.

Even locally, (3.3) is only an associated-graded statement.  Tangent lifts
and the \(\delta_i\) need not commute; changing a normal frame produces
lower-normal-order connection terms.  A genuine mixed observation matrix
is block triangular with these lower terms, not a formal tensor product
unless a flat filtered splitting has been proved.

## 4. The first surviving normal symbol and tangent smallness

Suppose all orders below \(T\) vanish and the first surviving class is

\[
 \xi_T(F)\in H^0\!\left(V,\mathcal O_V(L)\otimes
                         \operatorname {Sym}^T W^*\right).       \tag{4.1}
\]

The rank of its raw coefficient packet is

\[
 M_n(T)={T+n-1\choose n-1}=\Theta(T^{n-1}),            \tag{4.2}
\]

not \(B_n(T)\).  Scalarization by the integral grid of Note 1454 has
logarithmic loss

\[
 B_{T,c}=T\log T+O_c(\log T),                          \tag{4.3}
\]

plus the fixed-frame clearing cost \(A_T\).  If the original auxiliary
section has degree \(L\) and height \(H\), the resulting scalar sections
still have degree at most \(L\) and have height

\[
 H'=H+A_T+B_{T,c}.                                     \tag{4.4}
\]

Massold requires the nonzero scalar coefficient functions, together with
all their tangent derivatives through order \(S\), to be **small**:

\[
 \max_{|\beta|\leq S,a}
 \log|\partial^\beta f_a(p)|\leq -V_{\rm eff}.        \tag{4.5}
\]

They cannot be made exactly zero: order zero would force every \(f_a\) to
vanish in \(K(V)\), hence \(\xi_T(F)=0\), contradicting that (4.1) is the
first surviving symbol.  Thus the \(S\)-packet belongs to the analytic
small-value ledger, not the Siegel-kernel ledger of Section 2.

A rational tangent frame with denominator \(\Delta\) also introduces a
comparison cost under iteration.  After Hasse normalization its schematic
size is

\[
 A_{\rm tan}(S)=O_V(S\log(S+1)+S\,h(\Delta)),          \tag{4.6}
\]

unless a better integral connection is supplied.  This cost subtracts
from the smallness in (4.5); it is not compensated merely by counting
\(B_d(S+1)\) derivatives.

## 5. The Massold scale in the defect-one dimension

Let \(D_M\) denote the degree bound declared for the scalar sections in
Massold's theorem.  It is at least their effective degree (hence at least
\(L\) in the present construction).  Massold's Theorem 1.2 explicitly
assumes

\[
                         \boxed{S\leq D_M}.             \tag{5.1}
\]

This constraint cannot be removed by regarding a degree-\(L\) section as a
section of a larger line bundle: then the enlarged bound is precisely the
new \(D_M\) in the denominator below.  With the target integer chosen as
\(s=\dim V=d=n-1\), the theorem requires

\[
 \boxed{
 \limsup
 {S^d V_{\rm eff}\over D_M^d(D_M+H')}=+\infty.}       \tag{5.2}
\]

Here, after normal scalarization and tangent-frame comparison, the usable
smallness is at most

\[
 V_{\rm eff}
 =W-A_T-B_{T,c}-A_{\rm tan}(S).                        \tag{5.3}
\]

Here \(W\) is the smallness actually constructed for the invariant
normal class.  Equation (5.2) is the precise place where \(S^d\) occurs.
It is the derivative-multiplicity factor in Massold's criterion.  Reusing
the same factor once as \(B_d(S+1)\) independent linear conditions in a
Siegel argument and again in (5.2) would double count it.

More decisively, (5.1) gives the universal upper bound

\[
 {S^d V_{\rm eff}\over D_M^d(D_M+H')}
 \leq {V_{\rm eff}\over D_M+H'}.                       \tag{5.4}
\]

Consequently tangent multiplicity can never rescue a merely critical
smallness-to-height ratio.  A necessary condition is already

\[
                  \boxed{{V_{\rm eff}\over D_M+H'}
                         \longrightarrow+\infty}       \tag{5.5}
\]

along a subsequence.

The regular criterion, Theorem 1.7, is stricter rather than looser.  Its
Definition 1.5 assumes \(S\leq D_M/3\), and in fact requires \(D_M/S\) to
be increasing and unbounded.  Thus in that regime

\[
 {S^d\over D_M^d}\leq 3^{-d},
 \qquad\text{and actually}\qquad
 {S^d\over D_M^d}\longrightarrow0.                    \tag{5.6}
\]

Theorem 1.7 still asks for smallness of all derivatives through order \(S\);
its geometric nonvanishing clause uses an operator of order at most
\(S/3\).  Neither feature changes the obstruction (5.4).

### 5.1 The clean restricted-power ledger is exactly critical

For the clean restricted-power plus Cauchy construction audited in Note
1390, the optimistic scalar output has only

\[
 V_{\rm clean}\ \lesssim\
 T\log^+{T\over L}+O(T).                               \tag{5.7}
\]

Under the standard divided-jet/factorial scalarization, its height contains

\[
 H'\geq \log(T!)
     =T\log T-T+O(\log T).                             \tag{5.8}
\]

Combining (5.4), (5.7), and (5.8) gives

\[
\begin{aligned}
 {S^dV_{\rm clean}\over D_M^d(D_M+H')}
 &\leq {V_{\rm clean}\over D_M+H'}\\
 &\ll {\log^+(T/L)+1\over\log T}
 \leq O(1).                                           \tag{5.9}
\end{aligned}
\]

If \(T=O(L)\), the quotient even tends to zero at the displayed scale; if
\(T/L\to\infty\), then \(\log(T/L)\leq\log T\), so it remains bounded.
It can never tend to \(+\infty\).  The regular Theorem 1.7 only multiplies
this bound by the additional vanishing factor \((S/D_M)^d\).

Thus clean restricted powers, Cauchy gain, and standard factorial
scalarization sit on a **critical no-surplus wall**.  They do not satisfy
either Massold criterion.

For completeness, the corrected power-law audit is as follows.  Put

\[
 D_M=L^{\mu+o(1)},\quad S=L^{\sigma+o(1)},\quad
 H'=L^{\eta+o(1)},\quad V_{\rm eff}=L^{\omega+o(1)}.
                                                               \tag{5.10}
\]

Massold imposes \(\sigma\leq\mu\).  A proof by a strictly positive
polynomial exponent in (5.2) would require

\[
 d\sigma+\omega>d\mu+\max(\mu,\eta).                  \tag{5.11}
\]

Therefore any such strict polynomial-exponent escape requires

\[
                         \boxed{\omega>\max(\mu,\eta).} \tag{5.12}
\]

Equality of the polynomial exponents is not excluded by (5.12), but then
an unbounded logarithmic or other subpower surplus must still prove the
exact condition (5.5); the clean logarithmic ledger (5.9) has no such
surplus.

The former apparent window obtained by allowing \(\sigma>\mu\) was
spurious.  The safe exact-normal-kernel restriction
\(T\ll L^{(n+1)/n}\) from (2.7) remains true, but it creates no Massold
surplus.  A successful route now needs a **strict** extra gain: either
smallness asymptotically larger than \(D_M+H'\) by an unbounded factor, or
a genuinely factorial-free primitive scalarization together with enough
additional analytic saving to force (5.5).  Hilbert dimension alone
supplies neither.

### 5.2 The exact computational-algebra escape test

The critical inequality (5.9) also says exactly what a finite computation
may usefully test.  Write the integral Hasse/scalarization matrix as
\(A_{L,T}\), and let \(c(A_{L,T})\) denote the primitive content removed
from the chosen nonzero output (or, invariantly, use the relevant Smith
factor/determinantal-divisor quotient).  Dividing by that content changes
the height ledger to

\[
 H'_{\rm prim}
 \leq H'_{\rm raw}-\log c(A_{L,T})+O(\log\operatorname {rank}A_{L,T}).
                                                               \tag{5.13}
\]

A Groebner basis can compute the actual restricted differential-power
module and its rank; a Smith form or exact gcd of maximal minors can compute
\(c(A_{L,T})\) at finite \(L,T\).  These are relevant experiments only if
they lead to one of the following **uniformly proved** alternatives:

1. **primitive lattice saving:** after division the output remains integral
   and nonzero, and
   \[
       {W_{\rm clean}\over D_M+H'_{\rm prim}}\longrightarrow+\infty;
                                                               \tag{5.14}
   \]
2. **structural rank-loss surplus:** an overcomplete restricted-power
   module has a genuine, generator-invariant rank defect which produces an
   additional analytic gain \(\Delta W\), with
   \[
       {W_{\rm clean}+\Delta W\over D_M+H'_{\rm prim}}
       \longrightarrow+\infty.                        \tag{5.15}
   \]

Finite gcds, unexpectedly small Smith factors, or rank defects at a few
orders are evidence, not either conclusion.  The content formula must be
uniform and compatible with all chart changes; the rank defect must survive
over the function field and must not merely say that the exponential leaf
is formally contained.  Most importantly, the saving cannot be counted
twice as both reduced height and extra smallness.

Thus computational algebra has a sharp interface here: it can search for
primitive factorial cancellation or a structured kernel, but the standard
Hasse/factorial output, for which
\(H'_{\rm raw}\asymp T\log T\) and
\(W_{\rm clean}\asymp T\log(T/L)\), is already ruled out numerically by
(5.9).

## 6. Comparison with complete Hermite state spaces

There are two relevant meanings of a complete exponential-polynomial
state.

### 6.1 The full \(n\)-variable exponential leaf

The functions

\[
 z^k e^{\langle j,z\rangle},\qquad |k|+|j|\leq L,
\]

are linearly independent, so the full leaf state has dimension \(U_L\),
namely \(\Theta(L^{2n})\).  A complete total-order \(n\)-variable
\(\delta\)-jet has \(B_n(T)=\Theta(T^n)\) entries.  Cardinality already
forces

\[
 T\gtrsim L^2.                                        \tag{6.1}
\]

For \(n>1\), (6.1) is far outside the safe global exact-vanishing range
\(T\ll L^{1+1/n}\) in (2.7).  Thus a degree-\(L\) polynomial cannot both be
obtained by the plain global Hilbert kernel and carry a complete
multivariate Hermite state window.  The boundary case \(n=1\) reproduces
the familiar quadratic window.

### 6.2 One generic exponential line

On \(z=a+tb\), with distinct frequencies
\(\langle j,b\rangle\), the total-degree-\(L\) restriction has state
dimension

\[
 R_{n,L}=\sum_{|j|\leq L}(L-|j|+1)
         ={L+n+1\choose n+1}
         =\Theta(L^{n+1}).                             \tag{6.2}
\]

For the box convention \(0\leq k_i,j_i\leq L\), it is instead
\((L+1)^n(nL+1)=\Theta(L^{n+1})\); for \(n=1\) this is the
\((L+1)^2\) state of Note 1465.  Consecutive derivatives along that one
line therefore require order \(\Theta(L^{n+1})\), not merely a normal
total order \(T=\Theta(L^2)\).

Tangent derivatives on \(V\) are not consecutive derivatives along this
exponential line.  Hence the numerical inequality

\[
 B_n(T)B_d(S+1)\geq R_{n,L}                            \tag{6.3}
\]

does not prove Hermite observability.  It would need an explicit comparison
operator of controlled inverse norm.  The geometric warning is visible in
degree one: \(T_V\) together with the \(n\) exponential normal symbols has
rank only

\[
 d+n=2n-1,                                             \tag{6.4}
\]

leaving the excess normal line unobserved.  Commutators could recover a
missing direction only after a separate bracket-generating theorem with
height and norm control; they cannot be assumed to do so.

## 7. The tempting local product is exactly the no-surplus boundary

If one temporarily ignores genericity and pretends that all mixed local
conditions in (3.3) are independent, a nonzero coefficient kernel needs

\[
 T^nS^d\lesssim L^{2n}.                                \tag{7.1}
\]

Using the same rectangular packet as a complete full-leaf observation
system would require

\[
 T^nS^d\gtrsim L^{2n}.                                \tag{7.2}
\]

At equality there is generically no nonzero auxiliary vector and no
dimension margin for a small-height Siegel solution.  Thus even the formal
product count reaches a complete state only at the no-surplus boundary.
In the actual generic-point problem Section 3 is stronger: the \(S^d\)
factor is not present in the exact kernel count at all.

This also explains why the complete bigraded Hasse frame of Note 1437 has
zero net Cauchy gain.  A square, unisolvent packet certifies coordinates;
it does not create surplus vanishing.  Surplus must come from an
overcomplete Hermite--Pade relation or from a genuinely new normed
differential certificate.

## 8. Height ledger for any proposed construction

A proposed \(T,S,L\) construction must record at least the following five
quantities separately:

| item | favorable asymptotic charge |
|---|---:|
| ambient unknown rank | \(U_L=\Theta(L^{2n})\) |
| global exact normal conditions | \(O_V(T^nL^{n-1})\) |
| normal operator/restriction matrix height | \(O_V(L+T\log(L+T))\) |
| scalarization of the first surviving normal symbol | \(A_T+T\log T+O(\log T)\) |
| tangent-frame iteration through order \(S\) | \(A_{\rm tan}(S)\), typically \(O_V(S\log S)\) |

For an arithmetic matrix with \(R<U_L\) rows and logarithmic matrix height
\(h_A\), a Siegel lemma has the schematic dependence

\[
 h(F)\ \lesssim\ {R\over U_L-R}\bigl(h_A+\log U_L\bigr). \tag{8.1}
\]

Thus approaching the square boundary \(R=U_L\) destroys the height margin
even before analytic estimates are attempted.  Formula (8.1) is included
only as a ledger: its constants and the quotient-basis height must be
proved for the chosen integral model of \(V\).

Most importantly, no row-count estimate implies the upper bound (4.5).
Exact normal annihilation constructs the zero lower layers.  Massold needs
the first **nonzero** layer and all of its tangent derivatives to be
uniformly small.  That is a norm problem, not another Hilbert-function
problem.

## 9. Verdict and the exact missing theorem

The double grading is useful, but its rigorous synthesis is

\[
 \text{normal Hilbert kernel in }T
 \quad+\quad
 \text{analytic tangent smallness in }S,
\]

not a product of two exact multiplicities.  The currently proved ledgers
give

\[
 T\ll L^{1+1/n},                                      \tag{9.1}
\]

for the safe global normal construction, while a complete multivariate
Hermite window based only on normal total order needs \(T\gtrsim L^2\).
Massold does not require that complete window, but it enforces
\(S\leq D_M\) and the strict surplus condition (5.5).  The clean
\(T\log(T/L)\) Cauchy gain against \(T\log T\) factorial height is bounded
in (5.9), so it cannot satisfy Theorem 1.2; the regular Theorem 1.7 is
strictly worse.

The exact useful new theorem would be a filtered comparison/observability
statement which:

1. starts from the nonzero order-\(T\) conormal class after the lower normal
   layers vanish;
2. controls every tangent derivative through order \(S\) without turning
   it into exact vanishing;
3. converts that packet into Massold scalar sections with \(S\leq D_M\)
   and a proved primitive integral height \(H'_{\rm prim}\);
4. supplies primitive gcd/Smith cancellation or a structural rank-loss
   gain strong enough to prove (5.14) or (5.15), rather than only a critical
   \(O(T\log T)\) balance; and
5. includes the excess normal line or proves a controlled bracket mechanism
   that makes it unnecessary.

Without this theorem, multiplying \(T^n\) by \(S^{n-1}\) is a dimension
heuristic and, if inserted both in a Siegel count and in Massold's ratio, a
double count.  This note therefore narrows the open bridge: the obstacle is
not the formal size of the mixed packet, but a **strict**, primitive
smallness-over-degree-and-height surplus at the transcendental generic
point.

Primary scalar criterion: H. Massold,
[*Diophantine Approximation on varieties V: Algebraic independence
criteria*, Theorems 1.2 and 1.7 and Definition
1.5](https://arxiv.org/abs/1001.1534).
