# The `p*mu` transmission lemma and the correct integral incidence target

## Status

`THEOREM`: the nonsplit `41^2` elementary divisor of Note 500 is the
specialization of an exact two-dimensional transmission block
`diag(1,41*mu)`.  `COMPUTATION`: all torsion-linking pairings for the
level-five `p=41` matrices have been enumerated exactly.  `NO-GO`: the
available theta columns either restore a unit pivot, are old images, or
measure only an internal change of lattice; none is an exponential normal
function.  `REDUCTION`: the next object must be an integral derived incidence
on a framed comparison-period torsor, followed by the fixed-ideal certificate
of Note 503.

## 1. The universal two-dimensional lemma

Let `A` be a commutative ring and let `p,mu in A`.  Put

\[
 A(p,\mu)=\begin{pmatrix}p&1\\0&\mu\end{pmatrix}.              \tag{1.1}
\]

Then the two matrices

\[
 L=\begin{pmatrix}1&0\\ \mu&-1\end{pmatrix},\qquad
 R=\begin{pmatrix}0&1\\1&-p\end{pmatrix}                     \tag{1.2}
\]

have determinant `-1`, and direct multiplication gives

\[
 \boxed{L A(p,\mu)R=\operatorname {diag}(1,p\mu).}             \tag{1.3}
\]

Thus a residual parameter which occupies the second quotient of this
nonsplit block is transmitted to the same surviving line as the arithmetic
factor `p`.  This is stronger than merely observing the scalar identity
`det A=p*mu`: (1.3) identifies the actual surviving rank-one elementary
divisor after the unit pivot has been cancelled.

At `p=mu=41`, (1.3) is `diag(1,41^2)`.  It is exactly the exponent-two
summand in

\[
 S/L_C\simeq(\mathbf Z_{41}/41)^3\oplus\mathbf Z_{41}/41^2     \tag{1.4}
\]

from Note 500.  It is not the split block `diag(41,41)`.  If `mu` is a unit,
the same block retains one factor `41`; if `mu=0`, its surviving equation is
`41*mu=0`.

This proves a local transmission lemma.  It does not identify the symbol
`mu` with an exponential residual.

## 2. What the exact linking computation says

For the exact level-five packet put

\[
 C=PDB,\qquad j=PD,
\]

as in Note 500.  Round 26 computes

\[
 [\tau_T(\beta,\alpha)]
   =[\beta T^{-1}\alpha]\in\mathbf Q_{41}/\mathbf Z_{41},
 \qquad T\in\{B,C,j\},                                        \tag{2.1}
\]

for all `24^2=576` standard-basis pairs for each matrix.  The exact order
counts are

\[
\begin{array}{c|ccc}
T&1&41&41^2\\ \hline
B&24&552&0\\
C&16&376&184\\
j&568&8&0.
\end{array}                                                     \tag{2.2}
\]

For the natural Round 21--22 right-kernel cosection, the left-kernel border
and the complete Tate frequency `m=9` both give a unit double-border pivot
for `B`.  The packet trace columns lie in `im(B)` integrally.  For `C`, the
same listed columns give order `41^2` linking classes, but their
double-border numerators have valuation three.  These are later nonunit
classes caused by the raw lattice, not external exponential classes.

Consequently the arithmetic half has two sharply different behaviours:

1. after Bockstein saturation the natural complete Tate column erases the
   residual by restoring a unit pivot;
2. before saturation the nonsplit `41^2` block retains a later linking
   class, but it is internal theta lattice data.

Neither behaviour supplies the missing map from the exponential residual
line into the quotient in (1.1).

## 3. Why the proposed Toda notation is not yet available

If actual module maps

\[
 \alpha:{\cal L}_0\longrightarrow F_Q,
 \qquad\beta:E_Q\longrightarrow{\cal L}_2                    \tag{3.1}
\]

are given for `Theta_Q=[E_Q -> F_Q]`, fraction-field contraction by
`T_Q^(-1)` makes (2.1) a valid localized torsion-linking pairing.  Note 502
shows that the framed coefficient

\[
 F_i=y_i\exp(-x_i)-1                                           \tag{3.2}
\]

does not provide (3.1).  The vector `(y_i e_i,-1)` is not horizontal away
from the exponential graph, and a comparison-matrix coordinate is not a
morphism in the motive or connection category.  Filtered `D`-modules fail
by non-`D`-linearity, while the Dwork exponential and its rational lattice
do not give the required common realization.

Therefore `beta*T_Q^(-1)*alpha` is a Toda-like secondary composition only
after `alpha`, `beta`, integral lattices, and fraction-field nullhomotopies
have separately been supplied.  Calling (3.2) itself a motivic Toda bracket
would assume precisely the missing construction.

## 4. The well-typed replacement

Let `P_exp` be the framed comparison-period torsor on which the coordinates
`F_i` of (3.2) genuinely live.  The next candidate is the derived incidence

\[
 \mathfrak I_Q=
 \{(g,u):T_Qu=j(F(g)),\ \beta u=0\}^{\mathbf R}.               \tag{4.1}
\]

On a chart where `T_Q` is rationally invertible, its obstruction coordinate
is

\[
 \beta T_Q^{-1}j(F).                                           \tag{4.2}
\]

For (4.1) to globalize the transmission lemma rather than a split product,
one must construct all of the following:

1. an integral model `A_per^int` of the framed period-coordinate ring which
   receives the primitive theta/Katz ring and has compatible complex and
   finite-place comparison points;
2. a canonical interpolation map `j(F)` landing in the specific residual
   quotient of the nonsplit theta block;
3. local coordinates in which the surviving incidence block is equivalent
   to `A(p,mu_exp)` with `mu_exp=c dot H`, up to controlled unit and
   higher-order terms;
4. a primitive Yoneda extension class retaining `p*mu_exp` on one cyclic
   line after primitive saturation (nonzero excess Tor is an optional
   stronger mechanism, not a necessity); and
5. an adelic metric and product formula for that same integral line.

A plain external tensor product, or a split Koszul presentation of `p=0`
and `mu=0`, does not prove item 4.  Note 508 shows that the favourable block
is the primitive generator of `Ext^1(A/(p),A/(mu))`, even when the two
divisors are Tor-independent.  A general bordered model has determinant

\[
 \det\begin{pmatrix}p&a\\b&\mu\end{pmatrix}=p\mu-ab,           \tag{4.3}
\]

so the off-diagonal term must be identified and controlled; otherwise it
can cancel the desired product.  The observed block (1.1) is the favourable
case `a=1,b=0`, but Round 26 has not produced it with `mu=mu_exp`.

## 5. The geometric exit is now exact

Even a successful construction of (4.1) cannot use growing Rees powers as
an automatic formal arc.  Note 503 gives the counterexample `(t^m)` and the
correct output: one fixed coherent completed ideal `J` such that

\[
 \operatorname {length}R/(J+\mathfrak m^{N+1})\to\infty,
 \qquad I_{\exp}\subset\sqrt J,                                \tag{5.1}
\]

or directly a nonconstant Hasse--Schmidt map annihilating `I_exp`.  The first
condition gives a positive-dimensional branch; the second puts that branch
in the exponential residual locus.

Note 430 already proves `I_exp=m` at the selected minimal circuit.  Hence
(5.1) would contradict the full-rank residual Jacobian immediately.  No
second invocation of Ax--Schanuel is required at this final local step.

## 6. Outcome of combining multilevel theta and interpolation determinants

The combination has a real but delimited effect.

* The multilevel Hasse--Bockstein construction legalizes the four powers of
  `41` as a relative Fitting determinant and exposes a nonsplit `41^2`
  elementary divisor.
* The collected interpolation determinant excludes the apparent `163`
  cancellation at the actual matrix level, while the `41` calculation
  produces the exact local transmission block.
* The linking audit proves that existing theta borders do not perform the
  desired exponential insertion.
* The categorical and formal-arc audits remove two false shortcuts: a
  period coefficient is not automatically a Toda morphism, and arbitrarily
  deep multiplicity is not automatically a positive-dimensional arc.

Thus the method has crossed the theta multiplicity barrier at the finite
lattice level, but not the theta--exponential coupling barrier.  The next
proof obligation is precisely the integral period-torsor incidence theorem
in Section 4, together with its fixed-ideal consequence (5.1).

## Reproduction

Run

```powershell
python ax-schanuel-route\check-q5-p41-torsion-linking.py
```

The checker reconstructs `B,C,j`, verifies their Smith profiles, enumerates
all 1,728 basis pairings, checks the natural borders and old-image packet
columns, and proves (1.3) symbolically.
