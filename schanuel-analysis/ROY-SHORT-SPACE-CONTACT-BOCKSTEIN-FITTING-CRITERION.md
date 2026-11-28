# Roy short-space contact length: Fitting and Bockstein criterion

Date: 2026-11-28

## 0. Verdict

The local part of `RoyShortSpaceBoundedContactLength` has an exact finite
certificate.  Let `R` be a DVR with uniformizer `pi`, and let

```text
M:S -> Y
```

be the literal T4 map restricted to a primitive selected lattice `S`, of
rank `r`, and injective over `Frac(R)`.  Define the higher contact kernels

```text
K_j(M)={x mod pi S : some lift x satisfies Mx in pi^j Y}.       (0.1)
```

Then

```text
length_R((coker M)_tors)=sum_(j>=1) dim_k K_j(M).                (0.2)
```

Consequently bounded residual corank and termination of the Bockstein tower
at bounded depth imply bounded contact length.  In the strongest useful
case, residual corank is one and the first Bockstein is injective; the local
Smith list is then `(0,...,0,1)` and the contact is paid exactly once.

This gives a checkable target for a filtered Groebner/Macaulay computation:
one must exhibit unit pivot minors on the zeroth page and on every residual
Bockstein page, using the literal short-space and T4 bases.  It is stronger
than a characteristic-zero rank computation and weaker than computing a
full symbolic Smith form.

There is one new positive verification and one sharp obstruction.

* Before the T4 quotient, the actual coefficient--jet map contains an
  identity minor of every size `r<=A+1`: use the `k=0,j=0` block.  Since the
  active rank is `N^(3/5+o(1))` and `A=N^(6/5+o(1))`, the raw production map
  has unit `r`th Fitting ideal.  Thus no contact torsion is forced by the raw
  confluent Hermite packet.
* Unit ambient Fitting ideal does not survive restriction automatically.
  The common-target family `[I_r | pi^e I_r]` has unit ambient Fitting ideal,
  while its restriction to the primitive coordinate plane spanned by the
  last `r` columns is `pi^e I_r`, of contact length `er`.  This preserves
  saturation of the selected plane, common target, rational injectivity and
  a complete ambient packet.

The direct desired bounded length is false for the unnormalized literal T4
endpoint.  The integral four-face reduction in
`T4-LITERAL-MULTIAUXILIARY-LOCAL-SMITH-CONTACT-AUDIT.md` identifies its
surviving matrix as `g_x Phi_q X`, where `g_x` is the common content of the
six conormal coefficients.  If `Phi_q X` has rational column rank `r`,
scalar multiplication by `g_x` raises all `r` local Smith exponents by
`v_p(g_x)`.  Hence

```text
length_p tors coker(g_x Phi_q X)>=r v_p(g_x).           (0.3)
```

At `x=3,p=3` this already costs at least `r`.  A viable replacement must
first form a primitive saturated endpoint and then prove, on the same
determinant object, how the removed factor `g_x^r` is compensated in the
Archimedean metric and product formula.  The unit raw pivot and Bockstein
criterion remain useful only inside that normalized comparison.

```text
DVR_CONTACT_FILTRATION_IDENTITY:                 PROVED
FIRST_BOCKSTEIN_SIMPLE_CONTACT_CRITERION:         PROVED
BOUNDED_CORANK_PLUS_BOUNDED_DEPTH_CRITERION:      PROVED
HORIZONTAL_FITTING_SELECTION_CRITERION:           PROVED
RAW_ROY_COEFFICIENT_JET_UNIT_r_MINOR, r<=A+1:     PROVED
ACTIVE_r<=A+1:                                    PROVED BY EXPONENTS
AMBIENT_UNIT_FITTING_IMPLIES_SHORT_RESTRICTION:   FALSE
SATURATED_SHORT_PLANE_PREVENTS_DEEP_CONTACT:      FALSE
ACTUAL_SHORT_SPACE/T4 BOCKSTEIN TERMINATION:      OPEN
UNNORMALIZED_LITERAL_T4 BOUNDED CONTACT LENGTH:    FALSE
LITERAL_COMMON_CONORMAL_CONTENT_COST:              >=r*v_p(g_x)
PRIMITIVE_SATURATED_CONTACT_COMPARISON:            OPEN
CLASSICAL_IWASAWA_MU_ZERO_SUPPLIES_TERMINATION:   FALSE
PADE_PERFECTNESS_SUPPLIES_BOUNDED_DEPTH:          FALSE
DIFFERENCE_GALOIS_IRREDUCIBILITY_BOUNDS_DEPTH:    FALSE
ROY_SHORT_SPACE_BOUNDED_CONTACT_LENGTH_LITERAL:   FALSE
SCHANUEL PROVED:                                  FALSE
```

## 1. The contact filtration theorem

Let the nonzero Smith factors of `M` be

```text
pi^alpha_1,...,pi^alpha_r,       0<=alpha_1<=...<=alpha_r.
```

Smith bases identify (0.1) with the span modulo `pi` of the coordinates for
which `alpha_i>=j`.  Hence

```text
dim_k K_j(M)=#{i:alpha_i>=j}.                            (1.1)
```

Summing the columns of the Ferrers diagram of `(alpha_i)` gives

```text
sum_(j>=1)dim K_j=sum_i alpha_i
 =v_pi(I_r(M))
 =length_R((coker M)_tors).                             (1.2)
```

This is also the correct distinction between order, exponent and radical of
the contact Fitting ideal.  Modulo `pi` sees only `K_1`; a high-order contact
is the persistence of vectors through `K_2,K_3,...`.

For a lift `x` of `bar x in ker(bar M)`, write `Mx=pi y`.  The first
Bockstein is

```text
beta_1:ker(bar M) -> coker(bar M),
beta_1(bar x)=[bar y].                                  (1.3)
```

It is well defined.  In Smith coordinates its kernel is `K_2`.  Thus, if

```text
dim ker(bar M)<=C_0,       beta_1 injective,             (1.4)
```

then all positive Smith exponents equal one and the contact length is at
most `C_0`.  More generally, the successive divided maps define Bocksteins
whose surviving spaces are exactly the `K_j`.  If

```text
dim K_1<=C_0,        K_(d+1)=0,                         (1.5)
```

then

```text
length tors(coker M)<=C_0 d.                            (1.6)
```

This is the minimal bounded-corank/bounded-depth statement needed by the
shared-contact ledger.

## 2. A finite Macaulay certificate

Equations (1.1)--(1.6) turn the local theorem into finite linear algebra.
For each contact prime or irreducible divisor `xi`:

1. reduce the literal short-space/T4 matrix modulo `xi` and row-reduce it;
2. retain a basis of the residual kernel and cokernel;
3. divide the lifted kernel image by `xi` and form the first Bockstein;
4. repeat only on the Bockstein kernel;
5. certify that the total page dimensions are bounded independently of
   `N,r`.

Every pivot certificate is a nonzero minor in a residue field.  Therefore a
symbolic proof may be given by a Groebner normal form or a Macaulay minor,
and an exact finite computation may use local Smith elimination.  Crucially,
the source basis must be a basis of the saturated actual short lattice and
the target basis must be the literal totalized T4 lattice.  Computing the
pages before restriction or before totalization proves a different claim.

An equivalent Fitting certificate is

```text
v_xi(I_r(M))<=C.                                        (2.1)
```

The Bockstein version is preferable because it locates the failed page and
can exploit the block Hasse/Macaulay grading without expanding all maximal
minors.

## 3. Horizontal concatenation and generic plane selection

Let `Phi:R^q->R^m` be the horizontal concatenation of all available
auxiliary blocks and let `r<=min(q,m)`.  The exact local availability
condition is

```text
v_pi(I_r(Phi))<=C.                                      (3.1)
```

Indeed `I_r(Phi)` is generated by its `r` by `r` minors, so (3.1) is
equivalent to the existence of a local coordinate `r`-plane whose contact
length is at most `C`.  For a general coefficient matrix `X` defining an
`r`-plane, Cauchy--Binet makes every minor of `Phi X` a polynomial in the
entries of `X`.  If the residue field is infinite, the planes retaining a
chosen leading minor form a nonempty Zariski open set.  Finitely many
contacts can therefore be met simultaneously provided (3.1) holds at each
one.  Over finite residue fields one must retain the extension/CRT cost.

This theorem is an availability theorem, not a theorem about a fixed short
space.  Applied after restriction to the actual short span `S_short`, it is
exactly useful:

```text
v_xi(I_r(Phi|S_short))<=C for every xi.                 (3.2)
```

Applied only to the ambient coefficient lattice, it is insufficient, as
Section 5 shows.

## 4. Positive raw Roy verification

For the actual coefficient--jet map from
`RESTRICTED-MULTIAUXILIARY-ROY-SURVIVAL-AUDIT.md`, write

```text
Y_k=sum_(j=0)^B c^j (partial+j)^k p_j,
c=3.                                                    (4.1)
```

Choose the output coefficient rows `(k,d)=(0,d)` and input coefficient
columns `(j,i)=(0,i)`, for `0<=d,i<r`.  Equation (4.1) gives

```text
[(p_0)_i -> (Y_0)_d]=delta_(i,d).                       (4.2)
```

Thus the raw matrix has an `r` by `r` identity minor for every

```text
r<=A+1,                                                 (4.3)
```

and consequently

```text
I_r(J_raw)=R.                                           (4.4)
```

On the active schedule `r=N^(3/5+o(1))` and
`A=N^(6/5+o(1))`, so (4.3) holds with a power margin `3/5`.  This is stronger
than rational Chebyshev injectivity at the raw coefficient--jet stage: it is
integral primitivity in the required exterior rank.

It does not prove (3.2).  The Waldschmidt short space is not known to
project surjectively to these `p_0` coefficients, and the later conormal,
relation and four-face maps can remove (4.2).  This is the exact point at
which `FixedRowsRestrictedRoyRank` and bounded contact meet: one needs a
unit or bounded-depth replacement for (4.2) on the same fixed short vectors
and prescribed T4 rows.

## 5. Structural counterexamples

### 5.1 Ambient unit ideal, primitive short plane, arbitrary depth

Over `R`, put

```text
Phi_e=[I_r | pi^e I_r]:R^(2r)->R^r.                    (5.1)
```

The first `r` columns give a unit maximal minor, so `I_r(Phi_e)=R`.  Let
`S` be the coordinate direct summand spanned by the last `r` basis vectors.
It is primitive and saturated in `R^(2r)`, but

```text
Phi_e|S=pi^e I_r,
length tors(coker(Phi_e|S))=er.                        (5.2)
```

Thus complete ambient reconstruction, a common target, a saturated selected
plane and characteristic-zero injectivity coexist with unbounded contact.

### 5.2 Corank one with arbitrary depth inside a Hermite collision

Evaluation of `a+bX` at the two nodes `0` and `pi^e` has matrix

```text
H_e=[[1,0],[1,pi^e]].                                  (5.3)
```

It has residual corank one for every `e`, but Smith exponents `(0,e)` and
contact length `e`.  For `e=1`, `beta_1` is an isomorphism and the contact is
simple.  For `e>1`, `beta_1=0` and the same residual kernel persists to depth
`e`.  Hence even a literal confluent-Hermite collision requires a
transversality/Bockstein argument; residual corank one does not supply it.

### 5.3 Full-rank associated graded is not inherited by restriction

The counterexample (5.1) can be viewed as two graded column packets.  The
complete associated graded contains a unit packet, while the selected
packet begins only in grade `e`.  Any proof using the full Macaulay complex
must therefore establish strictness of the short-space inclusion with
respect to the contact filtration.  Ordinary saturation is strictness for
the `pi`-adic lattice filtration, not for the pulled-back filtration
`Phi^{-1}(pi^jY)`; the two notions must not be conflated.

## 6. Why the actual short plane is not generic

Every vector produced by the simultaneous Waldschmidt box-difference
construction has a very small disk norm.  Integrality and Cauchy's estimate
therefore force the common exact origin conditions

```text
(D^k P)(0,1)=0,       0<=k<T,
T=N^(u-o(1)).                                           (6.1)
```

Thus `S_short` lies in a growing Hermite--Pade kernel.  The generic-plane
open-set argument of Section 3 cannot simply be applied in the full
coefficient Grassmannian: the relevant parameter space is the much smaller
Grassmannian inside (6.1).  A useful selection proof must first establish
that the contact Fitting leading form is not identically zero on this
Hermite--Pade kernel.

The known codimension estimates do not establish this.  On the active
schedule the exceptional short-space codimension has exponent `17/10`,
whereas the raw identity block has dimension exponent `6/5` and the desired
plane has dimension exponent `3/5`.  Since `17/10>6/5`, dimension counting
allows the short span to miss the entire raw identity block.  This explains
why the positive result (4.4) and the counterexample (5.1) are both directly
relevant rather than merely formal extremes.

There is nevertheless a useful rational theorem: the forced origin
filtration alone does **not** kill the raw identity block.  Let

```text
C_T[h;(j,i)]=(h)_i j^(h-i),
0<=h<T, 1<=j<=B, 0<=i<=A.                            (6.2)
```

The columns are the first `T` Taylor coefficients of the exponential
polynomials `z^i exp(jz)`.  The confluent Vandermonde theorem gives

```text
rank_Q C_T=T             whenever T<=B(A+1).           (6.3)
```

For any prescribed `j=0` coefficient vector `p_0`, its contribution to the
origin constraints is a vector in `Q^T`; by (6.3), coefficients in the
nonzero modes `j=1,...,B` cancel it.  Therefore

```text
ker_Q(origin jets <T) -> Q[Z]_(<=A),  P |-> p_0
```

is surjective under (6.3).  The active order
`T=N^(u-o(1))` has exponent `27/20`, while `B(A+1)` has exponent `9/5`, so
there is ample rational capacity.

This does not give integral bounded depth.  Already with one nonzero mode,
`A=2,T=3`, expressing the node-zero value column from the three jets at node
one uses coefficients `(1,-1,1/2)`.  Thus the rational confluent rank can
hide a nontrivial 2-primary Bockstein.  Additional nodes may cancel some
denominators, but the required uniform cancellation is exactly the local
Fitting problem.  Also, `S_short` is a particular subspace of the full
origin kernel; surjectivity of the full kernel does not imply surjectivity
of that subspace.

Hence the actual obstruction has been narrowed to:

```text
full origin Hermite--Pade kernel -> p_0 rows:       RATIONALLY SURJECTIVE;
Waldschmidt short span -> p_0 rows:                 OPEN;
local integral/Bockstein depth of that restriction: OPEN.                (6.4)
```

## 7. Strict interfaces for p-adic/Iwasawa, Pade, and difference tools

### 7.1 Iwasawa control

An Iwasawa argument would be sufficient if it constructed a perfect
two-term complex over a local Iwasawa algebra

```text
Lambda=R[[T]]
```

whose specialized differential is literally `M_N=Phi_T4|S_short`, and if
its characteristic/Fitting element `f_N` satisfied

```text
ord_xi(f_N)<=C                                        (7.1)
```

at every actual contact height-one prime `xi`, with specialization Tor and
control-kernel lengths also bounded.  Then base change for Fitting ideals
would give (2.1), hence bounded Bockstein depth.

Classical `mu=0` is not (7.1).  It excludes a power of the coefficient-ring
uniformizer from the characteristic element, but it neither bounds the
multiplicity of a different distinguished factor nor the specialization
Tor.  Moreover the Roy truncation varies with `N` and no fixed finitely
generated torsion `Lambda`-module specializing to the literal short-space
T4 cokernel has been constructed.  The finite-difference identity
`D=log(1+Delta)` organizes the pages but its denominators are exactly the
Bockstein debt; it does not contract them.

So the strict useful Iwasawa input is not a general structure theorem.  It
is a **same-object squarefree characteristic-element theorem** proving
(7.1) plus bounded control error.

### 7.2 E/G-function and exponential Hermite--Pade systems

Perfectness or normality of a Hermite--Pade system proves that its
determinant/Casoratian is nonzero over the fraction field.  For local contact
length one needs the stronger integral statement

```text
ord_xi(gcd of the relevant r-minors after restricting to S_short)<=C.
                                                               (7.2)
```

Equivalently, an explicit Pade transfer matrix must retain a distinguished
primitive cofactor after the forced confluent Vandermonde content is removed.
Known Mahler inverse-transpose duality does not preserve this cofactor
integrally; a monic normalization over a field may multiply the integral
anchor by a nonunit.  Likewise, full confluent determinants generally carry
contact exponents growing with the rank.

The exact useful theorem would be a
`ShortSpaceRelativePerfectSystem`: the origin-constrained space (6.1) has a
normal Pade basis for which the literal T4 contact determinant has bounded
`xi`-multiplicity and the selected basis still satisfies all Roy-smallness
bounds.  Existing E/G-function value and functional-independence theorems do
not provide this relative integral normality.  Explicit classical Pade
families are small at the origin, not simultaneously on the full Roy disk
and prescribed node/jet packet.

### 7.3 Mahler difference modules and difference Galois theory

Let `U` be the scale/translation operator.  A difference-module theorem
would supply the desired bound if all of the following were proved:

```text
S_short is an integral U-stable direct summand;
the literal T4 map is U-equivariant;
at every xi, the relevant residual generalized eigenspace has dimension C_0;
its nilpotence index is at most d;
the integral lattice comparison has bounded index.                 (7.3)
```

Then the generalized-eigenspace filtration identifies with the contact
Bockstein filtration, and (1.6) gives length at most `C_0 d`.

Difference-Galois irreducibility alone proves none of the last three bounds:
it detects invariant subspaces over a field, not the valuation of a
Casoratian.  In the actual finite translation module, the unipotent Jordan
block has size `A+1`, so the raw nilpotence index grows.  Spectral primary
decomposition separates the `W`-modes over the fraction field, but at bad
primes eigenvalues collide and the integral projector denominators are the
same Smith debt.  Finally, the Waldschmidt short body and its span have no
proved `U`-stability.  Thus (7.3) is a valid conditional supplier, not an
available theorem.

### 7.4 Routing conclusion

The three literatures converge on the same missing invariant:

```text
Iwasawa:       multiplicity of xi in a same-object characteristic element;
Pade:          xi-content of a same-object relative determinant/cofactor;
difference:    xi-order of a same-object Casoratian.
```

All are equal to the Fitting valuation (2.1) once the object identifications
are proved.  None bypasses the need to control that valuation on the actual
origin-constrained Roy short lattice.  This equivalence is useful because it
allows any one of the three toolchains to emit the finite Bockstein
certificate of Section 2, while preventing field-level rank or abstract
module structure from being misreported as bounded contact length.

## 8. Sufficient actual theorem

The following finite statement is enough for the contact part of
`JointAlternatingContactReturn`.

```text
RoyT4ContactBocksteinCertificate(N):
  same_object:
    M_N is Phi_T4 restricted to the saturated simultaneous Roy-short lattice;
  rank:
    M_N has fraction-field rank at least r_N;
  local_pages:
    for every contact divisor xi, select the same primitive r_N-plane W_N,
    and certify dim K_1(M_N|W_N)<=C_0 and K_(d+1)(M_N|W_N)=0;
  uniformity:
    C_0,d are absolute (or their product has the declared subcritical bound);
  support:
    the weighted number of xi is O(AB/K polylog N);
  arithmetic_selection:
    all finite-residue-field and CRT costs are included;
  labels:
    the pivot rows are the prescribed production/Hasse/four-face rows used
    by the analytic exterior and T2 return.
```

By (1.6), every local length is at most `C_0 d`; summing over the support
gives the required once-paid `O(AB/K polylog N)` contact degree.  The ideal
case is `C_0=d=1`.

The raw identity block proves the corresponding statement before
short-space restriction and T4 totalization.  No current result proves the
strict filtered survival needed to move it through those two operations.
Conversely, the counterexamples show that this missing assertion cannot be
deduced from the existing ambient rank, saturation or generic-plane facts.

## 9. Reproduction

Run

```powershell
python computations/check_roy_short_space_contact_bockstein_fitting.py
```

The checker verifies the Smith/contact-filtration identity, the first
Bockstein criterion, horizontal once-paid content, the ambient-unit versus
primitive-short-plane counterexample, arbitrary Hermite collision depth,
and the literal raw Roy identity minors.
