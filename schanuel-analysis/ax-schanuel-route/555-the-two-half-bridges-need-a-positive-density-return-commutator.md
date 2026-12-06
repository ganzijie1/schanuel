# The two half-bridges need a positive-density return commutator

## Status

`JOINT VERDICT / SHARPENED SURVIVING TARGET / CURRENT COMBINATION DOES NOT
CLOSE`.  Notes 552--554 test the three surviving parts of Target ICI in Note
551.  They produce two genuine but complementary half-bridges and one exact
numerical threshold.

1. The Kronecker antidiagonal has, on the selected complex uniformizing
   sheet, normal differential `unit times (dlog y-dx)`.  It therefore reaches
   the same declared logarithmic minor `M_I` at level one.
2. Cubic Airy relative Dwork cohomology has an intrinsic slope gap `1/3`, so a
   higher-rank irregular pushforward can contain growth not removable by one
   scalar Tate normalization.
3. On the moving cofactor curve, the interpolation determinant crosses the
   Dirichlet endpoint if and only if the gain which remains after every
   comparison and height cost has positive asymptotic density.

The two half-bridges do not compose by tensor product or projection formula.
The Kronecker identification is nonalgebraic and nonintegral in its additive
input.  The Airy slope has no Frobenius-compatible return channel to the
circuit line.  Consequently every presently constructed combination has
undefined or zero effective theta density.

## 1. The complementary half-bridges

Let `E_circ` denote the framed rank-one circuit coefficient and `M_I` the
fixed nonzero maximal minor.

The Kronecker construction supplies an analytic map

\[
 (x,y)\longmapsto (z,w)=(-x,\log y)                         \tag{1.1}
\]

for which the antidiagonal equation has Jacobian

\[
 J_{\rm Kron}=\operatorname {diag}(u_i)J_{\log}.             \tag{1.2}
\]

Thus it passes the **shape** of Gate M.  But (1.1) is not an algebraic map.
At an ordinary prime, the multiplicative coordinate is integral through the
Igusa trivialization, while the additive coordinate requires
`lambda_E^(-1)(-x)`.  No integral homomorphism from the additive formal group
to the ordinary height-one elliptic formal group can have unit tangent.  The
construction therefore does not pass integral Gate T.

The Airy construction supplies a rank-two object `A` with two distinct
slopes.  Tensoring it with the circuit coefficient gives, by projection
formula,

\[
 P=E_{\rm circ}\otimes A.                                  \tag{1.3}
\]

Any insertion and return

\[
 E_{\rm circ}\mathbin{\mathop{\longrightarrow}^{i}}P
 \mathbin{\mathop{\longrightarrow}^{r}}E_{\rm circ}         \tag{1.4}
\]

which commute with Frobenius can use only the part of `A` having the same
slope as the source.  The distinct positive-slope part is killed by `r`.
Thus Airy passes the intrinsic-slope test but cannot feed that slope into the
same-minor Schur complement.

## 2. Why tensoring the half-bridges still gives zero

One might first use the Kronecker antidiagonal to identify the circuit row,
then tensor with Airy to obtain positive slope.  This does not work for three
independent reasons.

1. The analytic identification (1.1) is not a morphism in the integral
   category in which the Airy Frobenius lattice lives.
2. Even after choosing a rational uniformization, projection formula still
   gives (1.3), and the same-slope channel lemma applies to every
   Frobenius-compatible round trip.
3. Replacing the return by trace recovers the scalar circuit connection only
   after discarding the traceless slope-separated Airy part.

Multiplication by `[p^N]` on the Kronecker side does not help: its
`p^(Nd)` growth is the full Tate comparison factor and has zero net density.
Likewise the fixed finite `p=59` divisibility has density zero on an unbounded
interpolation scale.

Therefore the known combination has

\[
 \rho_{\rm eff}=0                                           \tag{2.1}
\]

when it is typed at all.  Note 554 proves that (2.1) cannot cross the
Dirichlet endpoint.

## 3. The only surviving return mechanism

The same-slope lemma leaves one formal possibility: the return functional is
not Frobenius-equivariant.  Let `F` denote Frobenius on a proposed higher-rank
object and let `r_N` be an integral level-dependent return.  Its defect is the
commutator

\[
 \mathcal C_N=r_NF^N-F_{\rm circ}^Nr_N.                       \tag{3.1}
\]

For a useful construction, `C_N` must detect the positive-slope quotient.
But its denominators, its failure of horizontality, and the cost of the
integral lattice all enter the comparison factor and the other-place budget.
Merely choosing a nonhorizontal fibre covector is therefore not progress.

After removing the critical confluent Vandermonde factor, define

\[
 G_N=v_p(\hbox{positive-slope contribution returned by }\mathcal C_N)
      -v_p(u_N)-D_N^{\rm ret},                              \tag{3.2}
\]

where `D_N^ret` is the complete denominator and lattice cost of insertion,
return, and commutator.  If `H_N` is the normalized residual determinant
scale, the required local condition is

\[
 \liminf_{N\to\infty}\frac{G_N}{H_N}>0.                     \tag{3.3}
\]

In the global version, (3.3) is replaced by the five-term inequality of Note
554, including every nonselected conjugate and archimedean metric.  Equation
(3.3) is not claimed for any current object; it states exactly what
"positive-density return" means.

## 4. Target EKR

The surviving combined route is the following single theorem.

### Target EKR (exponential--Kronecker return)

On the moving cofactor curve, construct one integral arithmetic object with:

1. an exponential enhancement of the Kronecker antidiagonal whose normal
   equation has differential exactly `dlog y-dx`, without an additive-to-
   elliptic unit-tangent formal-group homomorphism;
2. a higher-rank irregular subquotient with a nonzero normalized slope gap;
3. an integral insertion and a controlled non-Frobenius-equivariant return
   whose commutator detects that slope gap;
4. after removal of the confluent Vandermonde, an exact Schur complement
   `Delta_(N,I)=u_(N,I)M_I`; and
5. positive net density in (3.3), or the strict global inequality of Note
   554.

The first item must use structure outside the ordinary elliptic formal group,
because Note 553 proves the unit-tangent integral homomorphism impossible.
The third item must be genuinely non-equivariant, because Note 552 proves an
equivariant return kills the desired slope.  The fifth item prevents the
non-equivariance cost from simply absorbing the slope gain.

Target EKR is stronger and more precise than Target ICI: positive slope alone
is no longer accepted; the positive slope must return to the same circuit
minor with positive net density.

## 5. Verdict

`POSITIVE`: Jacobi geometry supplies the first exact level-one same-minor
formula, and Airy cohomology proves that normalized higher-rank slope gaps
exist.  These are substantive improvements over an external theta packet and
a rank-one Dwork line.

`NEGATIVE FOR THE PRESENT COMBINATION`: ordinary Kronecker/polylogarithm
integrality, Airy projection formula, Frobenius-equivariant insertion/return,
and the finite `p=59` packet together still have zero or undefined effective
density.  They cannot make the interpolation determinant vanish.

`NEXT THEOREM`: Target EKR.  The decisive object is not another theta level;
it is a bounded-cost return commutator which transfers a genuine slope gap
through an integral exponential--Kronecker antidiagonal to the fixed minor
`M_I`.
