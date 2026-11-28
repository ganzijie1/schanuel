# T4 six-term fixed-relation quotient curve-observability audit

Date: 2026-11-27

## 0. Verdict

This note tests the quotient-specific alternative left open in
`T4-SIXTERM-EULER-PACKET-SUPPLIER-EXHAUSTION-AUDIT.md`.  The test is made
only on a predeclared fixed relation and never uses full ambient coefficient
interpolation as a proposed construction.

There is a genuine positive toy result.  On the linear curve quotient

```text
Q[T]_(<=A),
```

the top coefficient is recovered from the first `A+1` Hasse samples with
unit Smith form.  With ordinary derivatives the only denominator is `A!`.
Thus its logarithmic cost is

```text
O(A log A)=N^(6/5+o(1))<N^(27/20),                  (0.1)
```

and the same statement holds, up to a fixed constant number of channels,
for a fixed monic degree-`d` curve presentation.  A genuinely reduced,
coefficient-valued curve quotient would therefore have a subcritical right
inverse.

It is not the quotient currently attached to the Roy polynomial.  A fixed
relation `G(log 2,log 3)=0` acts on the logarithmic base variables; it does
not identify the `B+1` auxiliary `W`-modes.  The section-valued map

```text
P -> ((D^kP)(Z,c))_(0<=k<=B),
D=partial_Z+W partial_W,                              (0.2)
```

is injective before and after substitution into any nonconstant Roy axis on
the relation curve.  Its rank remains `(A+1)(B+1)`.  Equivalently, the
literal relative-Rees endpoint retains `H=B+1` normal layers.  A monic
degree-`d` presentation has truncated rank

```text
d H (A+1)=Theta_G(A(B+1)),                            (0.3)
```

not `O_G(A)`.  The mapping-cylinder unit collars preserve these layers;
they do not quotient them away.

Consequently the favorable reduced-curve inverse in (0.1) cannot be used as
an inverse for the actual Euler/Rees target.  Scalar curve observations need
depth `Theta_G(AB)` in the worst case, and the sharp one-point selector has
logarithmic height `Theta(AB log B)`.  Both have exponent `9/5`, beyond the
Roy depth exponent `6/5` and the negative budget `27/20`.

This is stronger than a conditioning warning.  For every fixed prime curve,
Noether-coordinate Hermite sampling below the curve degree cutoff has an
explicit exact kernel with nonzero top coefficient.  At one exponential
curve point there is also a rational polynomial whose first `K` tangent
jets vanish while its Euler value is nonzero.  Thus a right inverse to a
top coefficient or Euler value exists only after an explicit certificate
quotient is proved to annihilate these kernels.  No current relation/Rees
map does so.

```text
LINEAR_REDUCED_QUOTIENT_HAS_SUBCRITICAL_TOP_INVERSE:       TRUE
FIXED_DEGREE_COEFFICIENT_VALUED_QUOTIENT:                  TRUE_O_G(1)_CHANNELS
ONE_SCALAR_BRANCH_AUTOMATICALLY_OBSERVABLE:                FALSE
FIXED_RELATION_COMPRESSES_RAW_W_MODES:                     FALSE
SECTION_VALUED_FIRST_B_PLUS_1_D_JETS:                      INJECTIVE
RELATIVE_REES_H_EQUALS_B_PLUS_1_LAYERS:                    ALL_RETAINED
ACTUAL_QUOTIENT_HILBERT_RANK:                              THETA_G(A_TIMES_B)
SCALAR_POINT_SAMPLE_SIGMA_MIN_BELOW_RETAINED_RANK:         ZERO
EXACT_FIXED_CURVE_TOP_COEFFICIENT_KERNEL_BELOW_CUTOFF:     PRESENT
EXACT_TANGENT_JET_KERNEL_WITH_NONZERO_EULER_VALUE:         PRESENT
SUBCRITICAL_RIGHT_INVERSE_FOR_CURRENT_EULER_QUOTIENT:      NOT_CONSTRUCTED
USE_OF_ONE_FIXED_Q_RELATION_FROM_THE_NEGATED_CONJECTURE:    NONCIRCULAR
POSTSELECTION_QUOTIENT_BY_THE_OBSERVED_KERNEL:              CIRCULAR
SCHANUEL_PROVED:                                           FALSE
```

## 1. The exact observability criterion

Let `S:V->Y` be the declared sample map and let `ell:V->K` be the one
coefficient or quotient value requested by the consumer.  A linear recovery
row `lambda:Y->K` with

```text
ell=lambda S                                             (1.1)
```

exists exactly when

```text
ker S subset ker ell.                                   (1.2)
```

This elementary criterion is the correct meaning of a quotient-specific
right inverse.  A dimension drop of the coordinate ring is insufficient:
the requested row must annihilate the actual sampling kernel.  Quantitative
recovery additionally requires a based representative of `lambda` with
logarithmic height `o(N^u)`.

The criterion also separates two objects which are easily conflated:

```text
reduced curve quotient:       one normal layer modulo G;
relative-Rees endpoint:       all labelled layers 1,G,...,G^(H-1). (1.3)
```

The first can have rank `O_G(A)`.  The second was deliberately constructed
to retain the normal information needed for non-tangent differentiation and
has rank `O_G(AH)`.

### 1.1 What may be predeclared without circularity

Negating algebraic independence supplies a nonzero polynomial

```text
G in Q[U,V],       G(log 2,log 3)=0.                  (1.4)
```

Choosing one primitive irreducible factor and fixing it for the rest of the
contradiction is not circular.  The proof may depend on this fixed `G`.
The same is true after one fixed number-field extension: its denominators,
discriminant and basis index are constants independent of `N`.

The observability quotient must nevertheless be declared before the
Waldschmidt--Roy vector is selected.  Concretely it must be a `Q`- or
fixed-number-field-linear map

```text
pi_(G,N): V_(A,B) -> Q_(G,N)                          (1.5)
```

with a saturated based lattice, functorial dependence only on `G` and the
degree cutoffs, and a declared induced sample map `S_bar` satisfying
`S=S_bar pi` on the rows actually used.  Defining `Q_(G,N)` after seeing
`P_N`, quotienting by the numerical near-kernel of its samples, or taking
the one-dimensional span of the desired certificate makes (1.1)
tautological and is circular.

There is also a differential condition.  Usually `D(G)` is not in `(G)`,
so `D` does not act on `Q[U,V]/(G)`.  One may not reduce modulo `G` and then
call the resulting rows `D`-samples.  The labelled conormal/relative-Rees
totalization is the existing repair.  Precisely because it is a repair
rather than a reduction, it retains the normal layers counted in Section 5.

## 2. Linear relation: exact Smith form and sharp depth

Take the linear relation `Y-aT-b=0`; its quotient is `Q[T]`.  Center the
sample at `T=0` and use the basis `1,T,...,T^A`.  The Hasse map

```text
S_H(F)=(partial_T^[k]F(0))_(0<=k<=A)                  (2.1)
```

is the identity matrix.  Its Smith factors are all one.  The ordinary jet
map is diagonal with entries

```text
0!,1!,...,A!,                                         (2.2)
```

which are already a divisibility chain and hence its Smith factors.

Let `ell_A(F)=[T^A]F`.  If only orders `0,...,K` are sampled with `K<A`,
then `T^A` lies in `ker S_K` but `ell_A(T^A)=1`; (1.2) fails.  At `K=A`,

```text
ell_A(F)=partial_T^[A]F(0)=F^(A)(0)/A!.               (2.3)
```

Thus depth `A` is sharp.  The ordinary inverse costs `log(A!)`, while the
Hasse inverse is integral and unit.  This proves the positive assertion
(0.1), including exact depth and Smith data.

The conclusion is unchanged for finitely many sampling nodes.  If node
`tau_i` carries multiplicity `m_i` and

```text
M=sum_i m_i<=A,
F_M(T)=product_i(T-tau_i)^(m_i),                      (2.4)
```

then all declared Hasse samples kill `F_M`, while its leading coefficient is
one.  Top-coefficient observability therefore requires total multiplicity
strictly larger than the allowed univariate degree, not merely many rows
whose restrictions are dependent.

## 3. Fixed-degree principal quotient: best case and scalar failure

Let

```text
R_G=Q[T,Y]/(G),       G monic of degree d in Y.        (3.1)
```

Every class has a unique normal form

```text
sum_(r=0)^(d-1) f_r(T)Y^r.                            (3.2)
```

With `deg f_r<=A`, the truncated module has dimension `d(A+1)`.  If the
observation returns the `d` normal-form coefficient channels, applying
(2.1) to every `f_r` gives an identity matrix.  Ordinary derivatives have
Smith factors

```text
0!,...,A!, each repeated d times.                     (3.3)
```

Since `d` and `G` are fixed, the depth and height remain those of (0.1).
This is the strongest honest positive result available from the linear
Hilbert function.

A scalar branch evaluation need not provide these channels.  For the toy
`G=Y^d-1` with derivation `partial_T`, evaluation at the branch `Y=1`
sends every `T^aY^r` to the same `T^a`.  Its rank is only `A+1`, and

```text
T^a(Y-1)                                               (3.4)
```

is an exact kernel for every tangent derivative order.  Recovering all
normal coefficients needs `d` branch/Fourier outputs, or a separately
proved cyclic/PBH condition coupling the residue directions.  Fixed Hilbert
degree makes that transverse cost constant, but does not create the outputs.

For a general scalar observation `v` and induced connection matrix `C(T)`,
the finite truncation is observable precisely when its block Krylov matrix

```text
v, vC, vC^[2], ...                                    (3.5)
```

has full rank.  Monicity or squarefreeness of `G` alone does not imply this
condition at the selected branch.

## 4. Why the logarithmic relation does not remove `W` modes

Write

```text
P(Z,W)=sum_(j=0)^B p_j(Z)W^j,
q_k(Z)=(D^kP)(Z,c),       c!=0.                       (4.1)
```

Then

```text
q_k(Z)=sum_(j=0)^B c^j(partial_Z+j)^k p_j(Z).         (4.2)
```

For `0<=k<=B`, the operator matrix in (4.2) has determinant

```text
product_(0<=i<j<=B)(j-i),                             (4.3)
```

a nonzero constant.  Hence (0.2) is injective on the complete bidegree box.
On coefficient spaces of `Z`-degree at most `A`, its determinant is

```text
c^((A+1)B(B+1)/2)
[product_(0<=i<j<=B)(j-i)]^(A+1).                    (4.4)
```

There is also an exact integral Smith calculation.  At `c=1`, factor

```text
((partial_Z+j)^k)_(k,j)
 =L(partial_Z) (j^ell)_(ell,j),                       (4.5)
```

where `L(partial_Z)` is block lower unitriangular over the integral
truncated coefficient lattice.  The consecutive-node Vandermonde has Smith
form `diag(0!,1!,...,B!)`.  Hence the section-valued `D` observation has

```text
SNF = diag(0!,1!,...,B!) tensor I_(A+1).              (4.6)
```

Thus the fixed relation does not remove `B` at the finite places: the
factorial ladder through `B!` occurs, each factor repeated `A+1` times.  At
an integer `c`, the column factors `c^j` can only add content.  The index is

```text
product_(j=0)^B (j!)^(A+1),                           (4.7)
```

whose logarithm is `Theta(AB^2 log B)`.  This total determinant is not the
cost of one spectral inverse row; the fixed-node inverse itself has height
`O(B log A+B log B)`.  It does prove that quotienting the logarithmic base
has not erased the `B`-dependent arithmetic directions.

Now assume one fixed irreducible relation `G(U,V)=0` and substitute
`Z=mU+nV`.  For a nonzero Roy direction, this element is transcendental in
the curve function field; the componentwise substitution `Q[Z]->Q(U,V)/(G)`
is injective.  Therefore (4.2) remains injective after passing to the
relation curve.  The tuple of `B+1` curve sections has rank

```text
(A+1)(B+1),                                           (4.8)
```

not `O_G(A)`.

This section-valued injectivity must not be confused with archimedean
observability from Roy's scalar small values.  Roy controls evaluation at
the selected complex point, not the normal-form coefficients of the
sections or a curve sup norm.  Recovering those coefficients from point
values is again a curve Hermite problem.  Below its Hilbert length the
sampling matrix has zero least singular value by Section 6; at the square
threshold its inverse has the corresponding confluent/factorial loss.

This does not say that the existing same-column Wronskian is invalid.  That
Wronskian only needs one nonzero section among the first `B+1` entries and
never inverts (4.2).  It says that using the relation curve to recover a
specified `W` coefficient or Euler component still requires a quotient
which genuinely kills spectral modes.  The raw relation `G` does not.

At one numerical point the sharper confluent calculation gives

```text
rank(D^kP(z_0))_(0<=k<=K)
 =min(K+1,(A+1)(B+1)).                                (4.9)
```

A specified top `(Z,W)` coefficient has sharp depth
`(A+1)(B+1)-1`, and the endpoint Hermite selector has logarithmic height
`Theta(AB log B)`.  Passing to the fixed logarithmic relation does not alter
this point-sampling matrix because the relation is on the base parameters,
not on the auxiliary spectral label `j`.

## 5. Relative Rees restores the allegedly removed factor

For a fixed monic degree-`d` presentation, the literal depth-`H` object is

```text
Q_H=Q[T,Y]/(G^H)
```

with based normal-layer coordinates

```text
T^a Y^r G^h,
0<=a<=A, 0<=r<d, 0<=h<H.                             (5.1)
```

Its truncated rank is exactly

```text
dH(A+1).                                              (5.2)
```

Coefficient-valued Hasse observation has unit Smith form on (5.1), and
ordinary coefficient derivatives have (3.3) repeated `dH` times.  Reduction
to one geometric branch kills every positive normal layer; the returned
mapping cylinder instead gives each such layer a private unit collar and
therefore preserves all of them.  Its unit Smith factors are a preservation
statement, not a compression statement.

The synchronized endpoint uses `H=B+1`.  Consequently (5.2) is

```text
Theta_G(A(B+1))=N^(9/5+o(1)).                         (5.3)
```

This is exactly the factor found independently in (4.8).  A scalar right
inverse for arbitrary targets in this retained object needs the same order
of data in the worst case.  The ordinary factorial/selector height is then
on the `N^(9/5+o(1))` scale, not the reduced `N^(6/5+o(1))` scale.

## 6. Exact kernels that survive every fixed relation

There are two complementary witnesses.

First, let `T` be a Noether coordinate on any fixed irreducible curve.  The
inclusion `Q[T]->R_G` is injective.  For finitely many regular sample points
`p_i`, let `tau_i=T(p_i)` and give point `p_i` tangent-jet multiplicity
`m_i`.  The element (2.4) remains nonzero in `R_G`.  A regular derivation
lowers vanishing order by at most one, so all jets of order below `m_i`
vanish at `p_i`.  Whenever `M=sum m_i` fits the cutoff, this is an exact
sampling kernel with leading `T` coefficient one.  Ramification can only
increase the vanishing.  Thus no fixed `G` removes the top-coordinate
kernel below the Hilbert-length threshold.

Second, at the rational exponential-curve point `(Z,W)=(0,1)`, put

```text
P_K(Z,W)=W-sum_(r=0)^(K-1) Z^r/r!.                   (6.1)
```

Along `gamma(t)=(t,exp(t))`, its restriction has a zero of order `K`.
Therefore

```text
D^kP_K(0,1)=0,       0<=k<K,
E P_K(0,1)=1.                                         (6.2)
```

Multiplication by `(K-1)!` clears denominators.  For `K-1<=A`, (6.2) is an
exact rational-coefficient witness that tangent `D`-samples do not determine
even the first Euler value.  It is independent of the chosen fixed relation
among `log 2` and `log 3`.

For several nodes, (2.4) gives the corresponding exact curve-coordinate
kernel.  If the cutoff is exceeded and exact kernels disappear, the usual
confluent divided-difference normalization produces the factorial near-kernel
and inverse loss.  The relation changes the univariate length by a fixed
degree only; it does not change the threshold mechanism.

## 7. Budget and remaining interface

The reduced one-layer best case has

```text
depth A,              log inverse height O_G(A log A),
power 6/5 < u=27/20.                                 (7.1)
```

The actual Euler/Rees object has

```text
retained length Theta_G(A(B+1)),
depth/selector-height power 9/5,
available Roy depth power 6/5.                        (7.2)
```

Therefore the fixed-relation Hilbert shortcut succeeds only after changing
the target from the labelled relative-Rees/Euler object to a genuinely
reduced coefficient-valued quotient.  Such a change is admissible only if
one labelled map proves all three statements on the same selected Roy
polynomial:

1. the certificate survives in the reduced quotient;
2. the explicit kernels in Section 6 map to zero;
3. the requested Euler or top-coefficient row factors through the existing
   curve samples with height `o(N^u)`.

No current relation, returned-cylinder, four-face, or same-column Wronskian
map proves these three conditions.  The quotient-specific branch of
`EulerPacketExhaustion` therefore remains open, but its generic fixed-`G`
Hilbert-function version is ruled out.  What remains must be a genuinely
certificate-specific observable quotient, not the ordinary reduced curve
ring and not the full relative-Rees thickening.

## 8. Reproduction

Run

```text
python computations/check_t4_sixterm_fixed_relation_quotient_curve_observability.py
```

The checker verifies the linear ordinary/Hasse Smith forms, sharp
top-coefficient depth, fixed-degree coefficient and scalar-branch ranks,
the section-valued operator-Vandermonde determinant and Smith form, the
zero least singular value below point-observability rank, relative-Rees rank,
the Noether-coordinate Hermite kernel, the Euler witness (6.2), and every
active exponent comparison.
