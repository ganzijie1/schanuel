# T3: primitive Hasse--Smith index for a selected polynomial row

## 1. Exact object (proved)

Let

```text
V = direct_sum_(j=0)^B Z[U][N]/(N^(A+1)),
S|V_j=j,                 J=S+N,
A_U=2^S exp(UN),         v=(1,...,1),
H(U)=[A_U^m J^k v : 0<=m<L, 0<=k<K].                 (1)
```

Rows use ordinary jets.  Explicitly,

```text
H_(j,r),(m,k)(U)
 =2^(mj) sum_(a<=min(k,r)) binom(k,a) j^(k-a)
       r!/(r-a)! m^(r-a) U^(r-a),                    (2)
```

so `H` is integral.  Fix a target coordinate `tau=(J0,d)` and a multiplier
degree `q`.  Linearize

```text
H(U)x(U)=D e_tau,       deg x<=q.                    (3)
```

coefficient by coefficient over `Z`.  Let `c` be the target constant row and
let `B_tau` contain every other coefficient equation.  Put

```text
M_tau=[c;B_tau].
```

Whenever `rank M_tau=rank B_tau+1`, the primitive output ideal is

```text
a_tau Z={c x : x in ker_Z(B_tau)},
a_tau=Delta_rank(M_tau)(M_tau)/Delta_rank(B_tau)(B_tau).    (4)
```

Here the kernel is the saturated integral kernel.  Formula (4) is just Smith
normal form and is independent of a chosen rational solution.  If a rational
right-inverse row is cleared to `Hy=D e_tau` and `g` is the content of all
coefficients of `y`, its primitive output is `D/g`, and `a_tau` divides
`D/g`.  Thus (4), rather than the denominator of a displayed Popov row or the
largest Smith factor of the full Wronskian, is the finite-place T3 invariant.

This reduction is unconditional.

## 2. A sharp warning: the minimal jet window is arithmetically wrong

The constant-factor node packet `L=2(B+1)` does not by itself remove repeated
spectral torsion when `K=A+1`.  Exact Smith computations for the highest
target give

| `(A,B,L,K,q)` | `a_(B,A)` | factorization |
|---|---:|---:|
| `(1,2,6,2,0)` | `36` | `2^2 3^2` |
| `(2,2,6,3,1)` | `216` | `2^3 3^3` |
| `(3,2,6,4,1)` | `3888` | `2^4 3^5` |

Increasing `L` from `6` to `8` leaves the first two indices unchanged and
only divides the third by `2`.  Hence node oversampling alone cannot prove a
one-factorial bound.  In particular, at `(2,2,6,3,1)` one has

```text
a=216  does not divide  A! (B!)^2=8.                 (5)
```

This is a counterexample to the naive T3 statement with `K=A+1`; it is not a
counterexample to the stable-frame route after a jet surplus.  The repeated
factor is a real integral defect of the raw coordinate lattice, not the large
denominator of one unlucky rational solution.

## 3. Jet surplus collapses the repeated spectral factor

The same exact calculation at `(A,B,L,q)=(2,2,6,1)` gives

| `K` | `a_(2,2)` |
|---:|---:|
| `3` | `216` |
| `4` | `36` |
| `5` | `12` |
| `6` | `2` |

At `K=6`, only `2!=2` remains.  Similar highest-target results with

```text
L=2(B+1),  q=max(1,floor(A/2)),  K=2A+2B+2           (6)
```

are

| `(A,B)` | primitive index `a_(B,A)` | `A!(B!)^2` |
|---:|---:|---:|
| `(1,4)` | `4` | `576` |
| `(1,5)` | `4` | `14400` |
| `(1,6)` | `36` | `518400` |
| `(2,3)` | `4` | `72` |
| `(2,5)` | `16` | `28800` |
| `(3,3)` | `12` | `216` |
| `(3,5)` | `96` | `86400` |
| `(4,3)` | `48` | `864` |
| `(4,4)` | `144` | `13824` |

Every displayed index divides `A!(B!)^2`.  For `(A,B)=(2,3)`, all twelve
targets were checked, not only the highest one; their indices are

```text
j=0: 1,1,2;   j=1: 4,4,4;   j=2: 1,1,2;   j=3: 4,4,4.   (7)
```

The bound `72=2!(3!)^2` is valid for all of them.  These are exact FLINT Smith
computations, but they are finite evidence rather than an asymptotic theorem.

For orientation, a separate threshold scan with the same `L,q` found the
first successful `K` values

| `A\B` | `1` | `2` | `3` | `4` | `5` |
|---:|---:|---:|---:|---:|---:|
| `1` | `2` | `4` | `4` | `4` | `4` |
| `2` | `3` | `6` | `6` | `7` | `7` |
| `3` | `4` | `8` | `8` | `10` | `10` |

All these finite cases satisfy `K<=2A+B`.  This is useful evidence that an
`AB` window is unnecessary, but it is not evidence for removing the extra
copy of `A` asymptotically.

## 4. The structural identity behind the collapse (proved)

On every column of (1), the commuting operators satisfy

```text
partial_U(A_U^m J^k v)=m N A_U^m J^k v,
(mJ-partial_U)(A_U^m J^k v)=m S A_U^m J^k v.         (8)
```

Thus extra consecutive `J`-jets convert the expensive interpolation in the
eigenvalues `2^j` into interpolation in the consecutive integral spectrum
`j=0,...,B`, at the cost of coefficient differentiation in `U`.  Cardinal
interpolation in `S` costs a divisor of

```text
J0! (B-J0)! | B!,                                    (9)
```

while conversion of one isolated spectral block from divided jets to
ordinary jets has cokernel exponent exactly `A!`.  Identity (8) explains both
observed features:

1. increasing `L` cannot repair a too-small `K`;
2. an `O(B)` jet surplus removes successive copies of the multiplicative
   spectral discriminant.

The subtlety is that transferring `partial_U` from columns to multiplier
coefficients produces endpoint terms.  Killing those terms with a finite
degree multiplier is precisely where the second `B!` and the degree `q`
enter.  Formula (8) alone does not prove that all endpoints are killed inside
the rectangle (6).

There is no hidden determinant cost in one transfer.  On the ordinary
coefficient lattice `Z[U]_(<=q)`, the nonzero matrix entries of

```text
partial_U : Z[U]_(<=q) -> Z[U]_(<=q-1)
```

are `1,2,...,q`.  Its cokernel exponent is therefore exactly
`lcm(1,...,q)` (and the formal adjoint has the same nonzero Smith factors).
Moreover one may use the `m=1` block in (8), so no division by a node label is
introduced.  Section 7.6 now proves that the whole degree-`B` Newton
polynomial admits one integral homotopy on the flat top-jet quotient; no
derivative cost is repeated there.  Sections 7.13--7.16 construct the lift of
that homotopy through the curved lower-jet filtration and identify its finite
last-`k` layer.

## 5. Conservative T3 theorem

Identity (8) and the endpoint construction below prove the following
correctly normalized statement.

**Conservative primitive Weyl--Hasse selector theorem.**  For

```text
L=2(B+1),
K>=2A+2B+2,
q>=max(1,floor(A/2)),                                 (10)
```

(or a sharper tradeoff with the same Roy budget), every coordinate `tau` in
the polynomial image, equivalently every `tau` satisfying the rank condition
`rank M_tau=rank B_tau+1` of (4), has a primitive selector and

```text
a_tau | A! (B!)^2.                                   (11)
```

For the fixed-`P` application it is enough to prove (11) for the highest
active pair `(J0,d)`, with `A,B` replaced by its actual additive and spectral
degrees.  The logarithmic cost is

```text
log a_tau <= log(A!)+2 log(B!)
          = O(A log(A+2)+B log(B+2)),                 (12)
```

strictly better than the permitted Hasse--Smith budget.  It contains no
factor proportional to the rank and no repeated `A B^2` spectral cost.

This is the actual window used in the divisibility table above.  It is the
conservative version proved here.  Since it
is still `O(A+B)`, it preserves the exponent budget when the Roy jet exponent
strictly exceeds the additive-degree exponent; the main audit must retain its
constant-factor slack.

A sharper future target would replace `2A+2B+2` by `A+1+cB`.  Identity (8)
makes such a tradeoff conceivable, but the current experiments do **not**
support deleting the additional `A`: the observed threshold is as large as
`2A+B` in the audited table.  No argument may use this sharper form, and in
particular no argument may silently revert to `K=A+1`.

## 6. Proof roadmap for (11)

The proof is finite and local; its last gluing step is completed in Section
7.16.

1. Work in the coefficient pairing on `Z[U]_(<=q)` and use the formal adjoint
   of `partial_U`.  Iterate (8) only inside the selected rank-one quotient,
   never on a full exterior inverse.
2. Apply the Newton cardinal polynomial
   `prod_(ell!=J0)(S-ell)` once.  Clear its endpoint values by one `B!`.
3. Use the integral polynomial homotopy (21)--(22) on the flat top-jet
   quotient.  Then lift it through the curved lower-jet filtration, proving
   that the finite last-`k` boundary costs at most one additional `B!`.
4. On the isolated `J0` block apply the shifted Pascal factorization.  Its
   largest Smith factor is `A!`, and direct sums do not repeat it.
5. Prove saturation of each intermediate image over every `Z_p`.  Equivalently,
   use truncated Toeplitz ranks to show that the local length increase in the
   selected mapping cone is at most
   `v_p(A!)+2v_p(B!)`.

The flat arithmetic part of Step 3 is proved in Section 7.6, and its
saturated finite-rectangle gluing is completed in Sections 7.13--7.16.  The
argument remains a rank-one filtered mapping-cone calculation and never
takes a determinant of the full confluent matrix.

## 7. Reproducibility and present status

### 7.1 Formal-adjoint rectangle lemma (proved)

Write `c_(m,k)=A_U^m J^k v` and pair output coefficients with an integral
functional `lambda`.  Put

```text
T_m = m S^* + partial_U^*.
```

The product rule and (8) give the exact identity

```text
<T_m lambda, U^h c_(m,k)>
 = m <lambda,U^h c_(m,k+1)>
   + h <lambda,U^(h-1)c_(m,k)>.                      (13)
```

Hence, if `lambda` annihilates the `(h,k)` rectangle for node `m`, then
`T_m lambda` annihilates the same `h` window and loses only its last `k`
layer.  At constant output degree, `partial_U^*` vanishes, so the Newton
polynomial

```text
prod_(ell!=J0)(T_1-ell)
```

multiplies the selected color by `J0!(B-J0)! | B!` and kills the other
constant-layer colors.  Also

```text
R=J^*-T_1=N^*-partial_U^*
```

preserves the rectangle (its pairing is `-h` times the preceding `h` layer)
and acts as `N^*` on the constant layer.  Moving a highest nonzero ordinary
jet to the boundary costs one divisor of `A!`.  These assertions are exact
over `Z`, not only over `Q`.

This proves the desired `B!` color factor and `A!` ordinary-jet factor on the
constant associated graded.  It does not close the upper `U` endpoint.

### 7.2 Minimal obstruction to a sequential endpoint proof

After a color is separated over `Q`, its natural coefficient space is the
Ferrers module

```text
F_(A,q)=span {U^t N^r : 0<=r<=A, 0<=t<=q+r},         (14)
rank F=(A+1)(q+1)+A(A+1)/2.
```

Formula (14) explains exactly the per-color rank seen in every full selector
calculation.  However, it cannot be generated from two nodes in general.
Using `K=A+1`, the first node count giving full rank and its largest Smith
factor are

| `A` | `q=max(1,floor(A/2))` | first full node count | exponent |
|---:|---:|---:|---:|
| `1` | `1` | `2` | `1` |
| `2` | `1` | `3` | `2` |
| `3` | `1` | `4` | `6` |
| `4` | `2` | `5` | `24` |
| `5` | `2` | `6` | `120` |
| `6` | `3` | `7` | `720` |

The smallest failure is `(A,q,M)=(2,1,2)`: the two-node lattice has rank
`8`, while (14) has rank `9`.  Three nodes give full rank and exponent `2`.
Thus the sequential strategy

```text
separate a color -> generate its Ferrers module
```

requires `A+1` nodes.  It is unavailable in the intended regime, where
`L=2(B+1)` may be much smaller than `A+1`.  The missing endpoint homotopy must
couple color Newton elimination and node Toeplitz elimination in one block
mapping cone.  Applying the scalar `T_1` projector first is not a proof of
the desired theorem, even though it is correct on the constant associated
graded.

### 7.3 Further local evidence

The local unit-pivot/divide-by-`p` algorithm avoids global Smith growth.  At
the previously inaccessible conservative case

```text
(A,B,L,K,q)=(4,5,12,20,2), target=(5,4),
```

it gives

```text
v_2(a)=7, v_3(a)=1,
v_p(a)=0 for p=5,7,11,13,17,19,23,29,31.
```

Thus every tested local valuation is compatible with `a | 4!(5!)^2`; without
a proved support theorem this does not establish `a=384`.  The full matrices
have ranks `150/149`; their largest local `2`-adic exponents reach `26`,
showing again that the small adjacent length is invisible in the full Smith
exponent.

`computations/t3_primitive_selector_index.py` builds (2), linearizes (3), and
computes (4) by fraction-free FLINT Smith form.  It enumerates no minors and
keeps memory bounded in the audited range.
`computations/t3_jet_surplus_scan.py` reproduces the threshold table.
`computations/t3_local_smith.py` computes local invariant-factor histograms
without global determinants.  `computations/t3_ferrers_smith.py` reproduces
the obstruction table.  `computations/t3_scalar_homotopy_obstruction.py`
checks the formal-adjoint action on exact annihilator bases in the smallest
cases.

The conservative T3 selector theorem is proved by the construction completed
in Section 7.16.  What is established is:

- the exact primitive invariant is identified;
- the minimal `K=A+1` formulation is disproved;
- the jet-surplus formulation has divisor `A!(B!)^2`;
- the operator identity and the flat integral Newton endpoint homotopy are
  proved.

The audit further proves the constant-associated-graded adjoint homotopy and
the flat top-line color complex.  A sequential color/Ferrers lift still fails
in the target parameter range, but the simultaneous saturated gluing through
the curved lower-jet filtration is supplied in Sections 7.13--7.16.

This closes only the finite T3 gate.  No Schanuel conclusion follows until
the Roy parameter compatibility and every other independent gate have also
been proved.

### 7.4 Simultaneous node--color curvature identities (proved)

The correct block object is more rigid than the scalar `T_1` calculation
suggests.  On the common output dual put

```text
T_m=mS^*+partial_U^*,
D_m=T_m-mJ^*=partial_U^*-mN^*.
```

Then, integrally and before passing to an associated graded,

```text
T_(m+1)-T_m=S^*,                  (15)
D_(m+1)-D_m=-N^*.                 (16)
```

Moreover the node-adapted boundary is exact on its own node:

```text
<D_m lambda,U^h c_(m,k)>
   =h <lambda,U^(h-1)c_(m,k)>.    (17)
```

Thus color difference and jet boundary are not sequential operations.  They
are the two faces of a curved discrete square, whose curvature is `-N^*`.
In ordinary-jet coordinates

```text
(N^* lambda)_r=(r+1)lambda_(r+1).
```

Consequently every vector with zero top-jet coordinate becomes an
`N^*`-boundary after multiplication by `lcm(1,...,A)`, hence by `A!`: for
`eta_A=0`, take `mu_(r+1)=A! eta_r/(r+1)`.  This proves an adjacent-node
transport lemma: discrepancies between the node-adapted homotopies can be
transported through any consecutive node path at one `A!` cost, rather than
one factorial per node.  The multiplier-boundary map analogously has weights
`1,...,q`, whose exponent divides `A!` for `q<=A`.

The residual associated-graded object is the top ordinary-jet line together
with the Newton endpoint functionals.  Section 7.6 proves that its flat color
complex is killed already by `B!`.  To close (11), one must still prove that
this associated-graded reduction is induced by a saturated exact filtered
quotient of the finite column rectangle, with at most one extra `B!` in the
curved lift.  Identities (15)--(17) do not themselves assert that gluing.
`computations/t3_block_cone_identities.py`
checks the identities directly against the exact linearized matrix, including
the anisotropic case `(A,B,L,K,q)=(4,1,4,12,2)`.

The two-window divided-jet factorization gives a useful but delicate local
coordinate system for the same cone.  At every odd prime the diagonal twist
`D=diag(2^((B+1)j))` is a `Z_p`-automorphism, so it does not change local
length.  At `p=2`, however, `D^(-1)` changes the lattice by a filtration of
width `B(B+1)`; this is much larger than `2v_2(B!)`.  Hence the rational
normal form cannot by itself prove the 2-primary bound.  Section 7.6 resolves
this coordinate obstruction by retaining the original integral lattice and
using a unimodular node-difference chart.  What it does not resolve is the
saturation of the curved finite-window lift.

The local Smith implementation was also corrected to use actual rational
ranks.  The Ferrers count is only an upper bound: in the anisotropic example
above the ranks are `48/47`, not `50/49`.

### 7.5 A complete boundary theorem: two colors

The conservative T3 statement is a theorem for `B=1`, for every `A` and
every target `(j,d)`.  The sharper assumptions `K>=2A+2`, `L>=1`, `q>=0`
suffice, and

```text
a_(j,d)=d!.                       (18)
```

Indeed, use only the `m=0` node and constant multipliers.  Its columns are
`J^k v`.  The ideals `(X^(A+1))` and `((X-1)^(A+1))` are comaximal in
`Z[X]` (their resultant is one).  Integral Chinese remaindering gives a
polynomial `P` of degree `<2A+2` satisfying

```text
P(X)=(X-j)^d mod (X-j)^(A+1),
P(X)=0         mod (X-(1-j))^(A+1).
```

The ordinary-jet row `r` of `P(J)v` on color `i` is `P^(r)(i)`.  Thus this
column combination vanishes everywhere except at `(j,d)`, where it is `d!`.
Conversely, every entry of the constant target row `(j,d,0)` is divisible by
`d!`: in (2), constant output degree forces `a=d`.  This proves both
divisibilities in (18).

The theorem covers the entire anisotropic ray `A>>B=1`, where full Ferrers
rank fails.  `computations/t3_two_color_crt.py` constructs the integral CRT
selector and verifies every target through `A=8`; the proof is uniform.

### 7.6 Integral node basis and the flat top-line endpoint lemma

The rational two-window diagonal `D` from Section 7.4 is unnecessary.  For
consecutive node columns `c_(m,k)=A_U^m J^k v`, make the integral change

```text
delta_(s,k)=sum_(m=0)^s (-1)^(s-m) binom(s,m)c_(m,k)
           =(A_U-I)^s J^k v.                           (19)
```

The binomial change-of-basis matrix is lower triangular with diagonal one,
so (19) is unimodular over `Z`, simultaneously at every prime.  On color
`j`, the ordinary-jet matrix of `A_U-I` is triangular with diagonal
`2^j-1`.  At `p=2` it is therefore a unit for every `j>0`; only color zero
has the nilpotent diagonal.  Thus the apparent width `B(B+1)` of `D^(-1)`
is a coordinate artifact and contributes no 2-primary lattice loss.  This
does not by itself select a color, but it removes the obstruction identified
at the end of Section 7.4 without a rational twist.

There is also a complete integral calculation on the residual top ordinary-
jet line.  Let

```text
C=direct_sum_(j=0)^B direct_sum_(t=0)^M Z e_(j,t),
S e_(j,t)=j e_(j,t),
R e_(j,t)=(t+1)e_(j,t+1),
T=S+R,
w=sum_(j=0)^B e_(j,0),
Q_J(X)=prod_(ell!=J)(X-ell),
c_J=Q_J(J)=(-1)^(B-J)J!(B-J)!.
```

Here terms above `M` are truncated.  Expanding the integral polynomial
`Q_J(j+R)` shows

```text
Q_J(T)w = c_J e_(J,0) + y,             y in direct_sum_(t>=1) C_t.   (20)
```

In fact the tail is much more structured than an arbitrary positive-level
vector.  Since `S` and `R` commute, polynomial division inside
`Z[S,R]` gives

```text
Q_J(S+R)-Q_J(S)=R P_J(S,R),       P_J in Z[S,R].          (21)
```

Thus, for `z=P_J(S,R)w`, the exact endpoint identity is already

```text
Q_J(T)w - Rz = c_J e_(J,0),
|c_J| divides B!.                                        (22)
```

This proves that the **abstract flat rank-one color endpoint complex** is
killed by `B!`, uniformly for every truncation `M`.  Equivalently, the
level-`t` coefficient of the special Newton tail is automatically divisible
by `t`; multiplying an arbitrary tail by `B!` would be a valid but strictly
weaker argument.  No determinant and no inverse of `D` occurs.

Equation (22) is the missing arithmetic calculation suggested in Step 3,
but it also relocates the possible second `B!`: it cannot come from the flat
Newton endpoint itself.  It can only occur while transporting the integral
boundary `z` through the curved lower-jet square and the last `k` layer.  To
conclude the full
primitive selector theorem from it, the curvature reduction of Section 7.4
must be promoted to an exact filtered quotient map for the finite
`(L,K,q)` rectangle: every lower-jet discrepancy must be lifted through the
actual column lattice at the single `A!` cost and at most one additional
`B!` cost, with no uncontrolled leakage through the last `k` layer.
Identities (15)--(17) prove the local transports, while (22) proves their
flat quotient; the global finite-rectangle gluing and its
saturation are written as an exact presentation in Sections 7.13--7.16.
Thus this section closes the general-`B` flat 2-primary endpoint calculation,
while the later sections supply the lift needed for theorem (11).

`computations/t3_integral_top_endpoint.py` verifies (19)--(22) exactly for
all targets through `B=12`, several truncations, and representative
anisotropic ordinary-jet matrices.  The script is a check of uniform
identities, not the source of their proof.

### 7.7 Evidence levels and methodological role

The present result has three deliberately separated evidence levels.

1. **Proved uniformly over `Z`.**  The consecutive-node binomial transform
   (19) is unimodular; at `p=2` its positive-color diagonal entries are odd.
   The polynomial identity (21) and selector identity (22) hold for every
   `B,J,M`.  These are formal integral identities, not extrapolations from
   computation.
2. **Exact finite verification.**  The accompanying script checks every
   target for `1<=B<=12`, truncations `M=0,min(B,2),B,B+2`, and verifies the
   node-difference recurrence on `(A,B)=(2,2),(4,1),(3,5)`.  These checks guard
   coordinate conventions and truncation signs; they do not enlarge the
   theorem beyond the uniform proof.
3. **Subsequently closed.**  Sections 7.13--7.16 identify the finite
   `(L,K,q)` column lattice with the saturated curved lift and compute the
   actual last-`k` truncation commutator.  This proves (11), but not the
   downstream Schanuel application.

Within the methodology distilled from the RH/GRH proof, this result plays the
role of a **local integral framing lemma**: first change to a prime-adapted
unimodular chart, then isolate the rank-one defect, and only then estimate its
torsion.  The transferable mechanism is broader than this selector problem:

```text
rational normal form with a bad diagonal
 -> consecutive-difference unimodular chart
 -> flat associated-graded polynomial homotopy
 -> one remaining filtered extension class.
```

This is the same proof-design pattern as defect isolation and local--global
slope bookkeeping in the RH package, but here it is implemented in an
ordinary-jet/Smith lattice.  Two failed routes now have exact boundaries:

- the rational two-window `D^(-1)` chart creates a fictitious 2-primary width
  `B(B+1)` and cannot certify the desired local length;
- sequentially selecting a color and then generating its Ferrers module
  needs `A+1` nodes, so it is incompatible with the anisotropic Roy window.

For the Schanuel toolchain the concrete gain is that the general-`B`
2-primary obstruction is no longer an unexplained Smith factor.  The flat
color selector costs only `B!`; any additional factor is confined to one
named curved finite-window extension and is allowed at most one further
`B!` by the target budget.  This turns T3 from a global determinant problem
into a single saturation/gluing theorem, while preserving the required
`O(A log A+B log B)` height scale.  It is not yet a Schanuel proof.

### 7.8 Filtered saturation: exact obstruction and one-factorial contraction

Let `W=W_< direct_sum W_top` be the integral output coefficient lattice,
split into the ordinary-jet rows `r<A` and `r=A`, and let `I=im(H)` for the
finite `(L,K,q)` column rectangle.  Projection to the top row gives the
canonical exact sequence

```text
0 -> W_</(I intersect W_<)
  -> W/I
  -> W_top/pi_top(I)
  -> 0.                                                (23)
```

Thus a selector in the top quotient need not lift integrally: its lower-row
residual is an extension class in the left term.  Equivalently, define

```text
I_top=pi_top(I),
I_lift=I intersect W_top,
E_filt=I_top/I_lift.                                   (24)
```

The finite-window saturation problem is exactly the exponent of `E_filt`
along the selected top relation.  Formula (24), rather than a largest Smith
factor of `H`, is the correct mapping-cone obstruction.

There is a uniform integral contraction for the curvature.  On ordinary-jet
coordinates define

```text
(h eta)_(r+1)=A! eta_r/(r+1)   (0<=r<A),
(h eta)_0=0.
```

It is integral and satisfies

```text
N^* h = A! (1-pi_top).                                 (25)
```

Together with `D_(m+1)-D_m=-N^*`, this gives

```text
(D_(m+1)-D_m)h=-A!(1-pi_top).                          (26)
```

Hence all adjacent-node homotopies are identical on the top quotient, and
their entire lower-jet discrepancy has one global `A!` contraction.  The
factor does not repeat with the number of nodes or jet layers.  This is a
proved statement on the output complex.

However, (25) must not be multiplied naively by the `A!` already present in
ordinary top-jet conversion.  Such an argument would give
`(A!)^2 B!`, which is outside the stated target and is not what the exact
matrices do.  The required filtered chain map must **share** the same `A!`:
the top relation and its lower-row contraction have to be produced by one
column combination before passing to the cokernel.  It must also remain
inside the `k<K` rectangle.  Equations (25)--(26) alone do not prove that
compatibility, because `h` is an output homotopy and has not yet been lifted
to an integral endomorphism of the truncated column domain.

Exact layer scans strongly support this shared-factor strictness.  With
`L=2(B+1)`, `K=2A+2B+2`, and `q=max(1,floor(A/2))`, the primitive index of
the highest target is unchanged as lower ordinary-jet layers are added:

| `(A,B)` | indices for `r=A`, then `r>=A-1`, ..., full |
|---|---|
| `(2,2)` | `2,2,2` |
| `(3,2)` | `6,6,6,6` |
| `(3,3)` | `12,12,12,12` |
| `(4,2)` | `24,24,24,24,24` |

These are exact determinantal-divisor calculations.  They prove the selected
saturation only in the displayed finite cases.  They do not prove that
`E_filt` vanishes, or has the required exponent, for general `A,B`.

At this stage of the construction, the remaining theorem was:

> Construct an integral filtered chain lift of (21)--(22) through (25)--(26)
> whose domain word length stays below `K`, and prove that its last-`k`
> boundary class is killed by at most one `B!`.  The `A!` in (25) must be the
> same ordinary-jet factor appearing in the selected output, not a second
> multiplicative loss.

Such a lift gives `a_tau | A!(B!)^2`; it is constructed in Sections
7.13--7.16.  `computations/t3_filtered_saturation.py`
checks (25) on bases through `A=16` and reproduces the bounded layer table;
the algebraic proof of (25) is uniform, while the table is evidence only.

### 7.9 Finite-translation boundary and the last-`k` endpoint complex

The finite-jet translation identity gives an exact model for the leakage
which was left unnamed in Section 7.8.  On the coefficient lattice
`P_A=Z[t]_(<=A)`, let `L` be truncated multiplication by `t` and let
`Tau_a p(t)=p(t+a)`.  Then

```text
Tau_a^(-1) L Tau_a=L-aI+u_a e_A^T,                  (27)
(u_a)_r=(-1)^(A-r) binom(A+1,r)a^(A+1-r).
```

For `L^s`, the conjugation defect has rank at most `s` and factors through
the top `s` coefficient functionals.  This is the same endpoint support as
the loss of the last `s` powers of `J` in the formal-adjoint rectangle: the
finite-window leakage is not a bulk lower-jet module.

There are two integral consequences.

First, embed the coefficient lattice into the ordinary-jet lattice by

```text
sum_r p_r t^r  ->  sum_r r! p_r e_r.                (28)
```

Under (28), multiplication by `t` becomes the unit shift
`r!e_r -> (r+1)!e_(r+1)`.  Every anomaly vector `u_a`, and every power defect
obtained from (27), therefore lies in the factorial sublattice

```text
D_A=direct_sum_(r=0)^A r! Z e_r.                    (29)
```

This is the structural explanation for the shared `A!` seen in the layer
table: the top vector is `A!e_A`, while curvature correction inside `D_A`
uses a unit shift.  It does not require a second ordinary-jet factorial.

Second, let `E_B` evaluate the falling-factorial basis at the consecutive
colors:

```text
(E_B)_(j,s)=(j)_s,       0<=j,s<=B.
```

The Pascal factorization gives

```text
SNF(E_B)=diag(0!,1!,...,B!).                         (30)
```

Hence the cokernel exponent is `B!`.  Taking a direct sum over all top
bands in (27) does not repeat this exponent.  Therefore the **abstract
finite-translation endpoint anomaly module**, in the original integral
coefficient lattice, is killed by one `B!`.  Combined with the flat color
value of Section 7.6, this has exactly the desired formal budget
`A!(B!)^2`.

Equations (27)--(30) are uniform integral theorems.  They do not yet prove
that this abstract anomaly module is the actual quotient `E_filt` in (24).
One commutative square remains:

```text
original integral (m,k,h)-column rectangle  --->  finite output lattice
              |                                      |
              v                                      v
falling-color / translation correction module ---> endpoint anomaly cone.
                                                               (31)
```

The bottom arrow is now controlled by (27)--(30).  To finish T3, the left
arrow must be constructed integrally, shown to hit every correction used by
the bottom homotopy, and kept inside `k<K` and `h<=q`.  The rational
central-fiber Weyl normalization cannot establish (31), because its inverse
may change the small-prime lattice.  The unimodular consecutive-node basis
of Section 7.6 must be used instead.

The word-length budget is consistent but is not a substitute for that
diagram: jet extraction uses at most `A` powers, the first color homotopy at
most `B`, and the endpoint correction at most another `A+B`, fitting
`K>=2A+2B+2`.  Proving that these words represent the required original
columns without crossing the multiplier boundary is the remaining exact
task.

`computations/t3_filtered_saturation.py` additionally verifies (30) through
`B=12` and checks the ordinary embedding of (27) through `A=16`, `0<=a<8`.
These computations validate conventions; the proofs of (27)--(30) are
uniform.  Diagram (31) is still open.

### 7.10 Explicit endpoint basis and a rank-free Schur--Smith theorem

The endpoint module in (31) has a natural integral basis.  For every nested
top band use

```text
epsilon_(r,j),     0<=r<A, 0<=j<=B,
```

where `r` records the distance from the top coefficient and `j` the color.
Use two copies: `E^flat` for the flat Newton selector and `E^curv` for the
finite-translation/last-`k` anomaly.  Within either copy, replace the color
basis by the falling-factorial columns `(j)_s`.  For any number `d` of bands,
the resulting diagonal endpoint map is

```text
mathcal E_(B,d)=I_d tensor E_B.                       (32)
```

By (30), every cokernel of (32) has exponent dividing `B!`, independently
of `d`.  This turns the desired Smith bound into a two-step extension lemma.

**Endpoint Schur--Smith lemma (proved).**  Let an integral square endpoint
matrix preserve a two-step filtration and have, in filtration-compatible
bases, the form

```text
S_endpoint = [ mathcal E_(B,d_0)       X
               0                 mathcal E_(B,d_1) ],  (33)
```

where `X` is arbitrary integral.  Then

```text
exp coker(S_endpoint) divides (B!)^2.                 (34)
```

Indeed, the quotient by the first filtered piece is killed by `B!`; hence
`B!` times any cokernel class lies in the first piece, which is itself killed
by `B!`.  This proof uses exponents, not determinants, so neither the number
of endpoint bands nor the rank of `X` repeats the cost.  The same statement
holds for quotients of the two diagonal cokernels and for rectangular maps
after restriction to their rational image.

Combining (28)--(29) with (34) gives exactly the intended ledger:

```text
ordinary/divided top conversion:       A!,
flat color endpoint quotient:          B!,
curved last-k endpoint extension:       B!,
total exponent:                         A!(B!)^2.       (35)
```

This proves the Smith estimate for the explicit abstract endpoint Schur
complex.  It also shows that no separate Smith analysis of a large Schur
matrix is needed: arbitrary integral coupling `X` is harmless once the
two-step filtration and its diagonal maps are established.

At this stage, what remained was an identification theorem, not an exponent bound:
assemble the original finite rectangle as `bulk + U_endpoint V_endpoint`,
choose its reachable relative target, and prove by unimodular operations
that the associated endpoint Schur map preserves the two-step basis above
with diagonal subquotients of (32).  The finite-translation lemma proves the
factorization through the stated top bands, but the left vertical arrow in
(31) must still show that every falling-factorial correction is represented
by original integral columns without crossing `k=K` or `h=q`.  A rational
right inverse of the graded bulk does not prove this integral assertion.

The script constructs dense arbitrary off-diagonal blocks `X` and verifies
(34) by exact Smith form through `B=6`; the extension proof is uniform.

### 7.11 The actual translation write map and the first raw obstruction

The color dependence of the finite-translation anomaly is compatible with
the endpoint basis (32) integrally, not merely over `Q`.  The coefficient
in (27) at ordinary band `r` is an integer multiple of

```text
j^(A+1-r).
```

For every `d>=0` and every `0<=j<=B`, the Stirling identity truncates to

```text
j^d=sum_(s=0)^B Stirling2(d,s) (j)_s.                (36)
```

Terms `s>B` vanish at all the retained colors.  Thus the anomaly write map
factors as

```text
integer band-coupling matrix -> I tensor E_B.        (37)
```

Pure translation words obtained by multiplying `u_j` by integral scalar
polynomials in `j` remain covered by (36).  The top-band support from the
finite-translation lemma orders these couplings triangularly by distance
from the endpoint.  This proves that the pure translation write map has
diagonal color blocks which are copies or quotients of `E_B`.

It does **not** yet prove the same statement for the full `C_0`/Duhamel
operator.  The central color operator mixes different `j` blocks and is
rational in the geometric-node chart; it is not multiplication by one
integral scalar polynomial in `j`.  Showing that its integral incarnation
preserves the falling-band filtration, with all remaining terms confined to
the upper block `X` of (33), is part of the unresolved left-arrow
identification.  The Stirling factorization must not be used to assume this.

There is an exact safe word identity behind the left-hand attempt.  Put
`T_m=mS^*+partial_U^*`.  Since `S^*` and `partial_U^*` commute,

```text
sum_(i=0)^s (-1)^(s-i) binom(s,i) T_(a+i)^s
   =s! (S^*)^s.                                      (38)
```

On its matching node, each application of `T_m` raises `k` by at most one
and lowers the multiplier degree `h`; hence (38) uses at most `s<=B` extra
`k` layers and never crosses `h=q`.  This proves the formal word-length and
multiplier-bound assertions requested by (31).

However, (38) acts with all `T_(a+i)` on the **same output vector**.  The
original column rectangle supplies the intertwining formula for `T_m` only
on the matching node-`m` column.  Replacing the common vector by the varying
columns `A_U^(a+i)J^k v` leaves the first cross-node class

```text
Xi_(m,k,h)=S(A_U^m J^k v U^h).                       (39)
```

Equivalently, (39) is the mismatch between transporting `T_(m+1)` onto a
node-`m` column and the node-adapted recurrence.  The rational central-fiber
translation chart sends (39) to the endpoint anomaly treated by (36)--(37),
but that chart is not an integral basis change at the small primes.  Thus
(39) is the minimal unresolved class in the left vertical arrow of (31).

Exact cokernel computations show why it cannot be assigned prematurely to
one `B!` diagonal subquotient.  In the conservative window there are the
explicit witnesses

```text
(A,B,m,k,h)=(2,3,0,0,1): order 4,
(A,B,m,k,h)=(3,3,0,0,1): order 8,
(A,B,m,k,h)=(3,3,1,0,0): order 2.
```

The orders `4` and `8` need the two endpoint layers, and in the latter case
also the ordinary-jet `A!` layer; they are nevertheless compatible with
`A!(B!)^2`.  This is finite evidence, not an asymptotic support theorem.

Accordingly, the identification theorem is now reduced to one explicit
integral statement:

> show that every class (39), after the single ordinary-jet conversion, maps
> into the two-step Stirling endpoint filtration (37) by operations in the
> unimodular consecutive-node basis.

The safe horizon estimate is already proved by (38).  What remains is the
small-prime integrality of the horizontal node alignment and preservation of
the falling filtration by the non-scalar `C_0`/Duhamel coupling.  The main
script verifies (36) for `A,B<=8` and extra **scalar-polynomial** color
degrees `0,1,3`.  `computations/t3_cross_node_obstruction.py` reproduces the
three bounded witnesses above.

### 7.12 What `C_0` does to the falling filtration

The unresolved `C_0` qualification in Section 7.11 is necessary.  Let `W`
be the geometric Vandermonde matrix `W_(j,m)=2^(jm)` and

```text
C_0=W diag(0,...,B) W^(-1).
```

Direct conjugation by the falling evaluation matrix does not preserve either
orientation of the degree flag.  At `B=2`, one obtains

```text
E_2^(-1) C_0 E_2 =
 [ 0    7/6  -1/3
   0    1/2   1
   0   -3/4   5/2 ].                                  (40)
```

Thus both upper and lower off-diagonal entries occur, and the chart is not
integral.  For `B=3,4,5` the same exact check remains two-sided, with common
denominators `1008,53760,133324800`.  This disproves the shortcut

```text
Stirling-triangular translation anomaly
  => full C_0/Duhamel Schur map is triangular.         (false)
```

The original integral columns do contain one genuine diagonal lift which
does not use `C_0`.  Since `J=S+N`, the falling words

```text
(J)_s=sum_(k=0)^s signedStirling1(s,k) J^k,
0<=s<=B,                                               (41)
```

are integral combinations of the node-zero columns, use only `k<=B`, and
preserve the `N`-adic jet filtration.  On every associated-graded jet layer,
(41) acts by `(S)_s`, hence its color write matrix is exactly `E_B`.  It also
leaves the multiplier degree unchanged.  Therefore (41) constructs an
integral lift of **one** diagonal endpoint layer with the correct horizon and
Smith exponent.

What is not yet proved is that the cross-node class (39) and the second
endpoint layer can be reduced to combinations of (41) plus a filtration-
raising integral map.  Formula (40) shows why passing through the rational
`C_0` chart cannot prove this.  A successful proof must establish the
cancellation directly in the consecutive-node basis, before applying any
geometric Vandermonde inverse.

`computations/t3_c0_falling_obstruction.py` reproduces (40) and the bounded
denominator/triangularity checks through `B=5` using small exact matrices.

### 7.13 Consecutive-node recurrence for the minimal class

The first cross-node class (39) has an integral recurrence before any
Vandermonde normalization.  Put `E=A_U-I` and use the unimodular difference
columns

```text
d_(s,k,h)=U^h E^s J^k v
          =sum_(m=0)^s (-1)^(s-m)binom(s,m)
             U^h A_U^m J^k v,
Xi_(s,k,h)=S d_(s,k,h).                               (42)
```

Since `partial_U E=N(E+I)` and all displayed operators commute,

```text
partial_U d_(s,k,h)
 =h d_(s,k,h-1)+sN(d_(s,k,h)+d_(s-1,k,h)).           (43)
```

Using `N=J-S`, (43) gives the exact integral recurrence, for `s>=1`,

```text
s Xi_(s,k,h)
 =s d_(s,k+1,h)-partial_U d_(s,k,h)+h d_(s,k,h-1)
  +s d_(s-1,k+1,h)-s Xi_(s-1,k,h).                  (44)
```

Every term except the last class is either an original difference column or
the coefficient-derivative boundary already present in the formal-adjoint
rectangle.  Thus the horizontal curvature descends from level `s` to
`s-1` with diagonal weight `s`.  On the endpoint range `1<=s<=B`, these
weights have Smith exponent `B!`, exactly the curved endpoint factor in
(33).  No node label `m` and no prime larger than `B` is introduced.

The base class is

```text
Xi_(0,k,h)=d_(0,k+1,h)-N d_(0,k,h).                  (45)
```

The first term is an allowed node-zero column.  The second strictly raises
the `N`-adic ordinary-jet filtration.  On the associated graded, (45) is
therefore represented by the integral falling words (41), whose diagonal
color write map is `E_B`.  Equations (44)--(45) give the requested shape:

```text
curved difference layer (weights 1,...,B)
 -> flat E_B layer
 -> strictly filtration-raising remainder.           (46)
```

The horizon accounting is exact.  Recurrence (44) raises `k` only once per
step, so iterating through `s<=B` uses at most `B` spare `k` layers.  It
never raises `h`; the term with `h-1` remains inside the multiplier window.
The formal-adjoint transfer of `partial_U` has the same property and loses
only its already-recorded last `k` layer.  Hence the conservative margin
`K>=2A+2B+2` is ample for this recurrence.

This is not yet the complete identification theorem.  Two compatibility
statements remain:

1. prove that the coefficient-derivative terms in all iterations assemble
   into the **same** flat endpoint copy, rather than successive extensions;
2. prove that the filtration-raising `N` remainders in (45) contract with
   the single ordinary-jet factor already present in the target relation.

The second statement is consistent with (25), and the first with the flat
polynomial homotopy (21), but their chain maps must be shown to commute with
(44).  Merely multiplying their separate exponents would repeat a factor.

`computations/t3_difference_xi_recurrence.py` verifies (43)--(45) directly
against the original linearized matrix for `1<=A,B<=4`, all retained
multiplier degrees, and representative `k` values.  The proof above is
uniform; the script fixes conventions and boundary indices.

### 7.14 The horizontal presentation and the exact remaining landing map

There is no hidden repetition of the curved denominator in (44).  Introduce
formal generators `x_0,...,x_B` for the classes `Xi_(s,k,h)` and write its
right-hand side as `b_s`.  The horizontal relations are

```text
s(x_s+x_(s-1))=b_s,                    1<=s<=B.       (47)
```

The coefficient matrix from `(x_1,...,x_B)` to the left sides is lower
bidiagonal (after keeping `x_0` in the base module) with diagonal
`1,2,...,B`.  Consequently its cokernel exponent is

```text
lcm(1,...,B), which divides B!,                         (48)
```

independently of the number and ranks of the coefficient, jet, and
multiplier bands.  Equivalently, the closed integral formula

```text
s! x_s=(-1)^s s! x_0
       +sum_(r=1)^s (-1)^(s-r) (s!/r) b_r             (49)
```

shows directly that all divisions belong to this one horizontal
presentation.  Formula (49) is only a presentation identity; it does not
claim that each `b_r/r` is an integral vector.

This isolates the compatibility issue more sharply.  Let `F_flat` denote
the single flat endpoint module of (21)--(22), and let `C_N` denote the
single lower-jet curvature quotient contracted by (25).  It would suffice
to construct one integral map

```text
rho : span_Z{b_1,...,b_B} -> F_flat plus C_N           (50)
```

such that the derivative summands in every `b_s` land in `F_flat`, while
the base remainder `N d_(0,k,h)` lands in `C_N`.  Once (50) exists, the
endpoint presentation has the block form

```text
[ D_hor   X_flat   X_N
  0       E_B      *
  0       0        C_A ],                              (51)
```

where `exp coker(D_hor)` divides `B!`, `exp coker(E_B)` divides `B!`, and
`exp coker(C_A)` divides `A!`.  Arbitrary integral off-diagonal blocks do
not repeat any factor: the standard filtered-cokernel exact sequence gives
the single bound `A!(B!)^2`.  In particular, the many summands in (49) do
not by themselves create many endpoint extensions.

The remaining task here is precisely the existence of (50) for the actual
finite rectangle; Sections 7.15--7.16 complete it.  The fact that every derivative term is an image of the
same operator `partial_U` is necessary but not sufficient: one must show
that its last-`k` anomaly agrees with the polynomial boundary `R P_J(S,R)w`
of (21), in the original consecutive-node lattice.  Likewise, containment
of the base remainder in the `N`-adic positive filtration must be made
compatible with the already chosen contraction (25).  Thus (47)--(51)
remove the possible rank/repetition problem, but deliberately leave one
chain-map square, rather than an exponent estimate, as the final T3 gap.

### 7.15 The landing square and the minimal noncommuting endpoint

The first part of (50) is in fact canonical on the coefficient complex.
Let `pi=pi_top` be projection to ordinary-jet row `A`.  Both `S^*` and
`partial_U^*` preserve the ordinary-jet row, so for

```text
T_1=S^*+partial_U^*
```

there is a strictly commuting square

```text
 coefficient complex  -- Q_J(T_1) -->  coefficient complex
        | pi                                  | pi
        v                                     v
 flat top complex    -- Q_J(S+R) -->    flat top complex,   (52)
```

where `R` is the restriction of `partial_U^*` to the top row (up to the
fixed sign convention used for coefficient pairing).  Polynomial
naturality gives

```text
pi Q_J(T_1)=Q_J(S+R) pi.                              (53)
```

Combining (53) with (21) shows that the sum of all coefficient-derivative
terms produced by the Newton word is the **single** boundary

```text
R P_J(S,R) pi(w),                                    (54)
```

not one boundary for every horizontal difference level.  Thus the
derivative summands of the `b_s` in (47), after they are assembled with the
Newton coefficients, land in the one module `F_flat` of (50).  This uses
the assembled polynomial word; it would be false to infer the statement
for arbitrary unrelated derivative vectors merely from their all being
images of `partial_U`.

The curvature side has the one-sided chain homotopy already implicit in
(25)--(26):

```text
A! pi=A! id-N^* h,
D_(m+1)h-D_m h=-A!(1-pi).                            (55)
```

Since `D_m` is the multiplier-lowering boundary (17), (55) is the desired
commuting square before truncation in `k`: the same scalar `A!` both
projects to the ordinary top row and contracts every positive-curvature
remainder.  It is one occurrence of `A!`, not a product of an ordinary-jet
conversion factor and a second homotopy factor.  The homotopy `h` changes
neither multiplier degree nor node-difference degree.

There is a precise reason to retain the orientation in (55).  A direct
coordinate calculation gives

```text
h N^*=A!(1-pi_0),
[N^*,h]=A!(pi_0-pi_top).                             (56)
```

Thus `h` is not a two-sided inverse to `N^*`; the smallest noncommuting
piece is supported only on the bottom and top ordinary-jet rows.  It has
filtration support at the two endpoints and no bulk component.  Any proof
which silently interchanges `h` and `N^*` would therefore create a false
extra exactness assertion.

Equations (52)--(56) close the two compatibility questions on the
**untruncated coefficient complex**.  For the actual column rectangle one
last check remains: `D_m` contains the `J^*` shift, so at `k=K-1` its lift
crosses the window.  The commutator with truncation is supported on that
single last-`k` band.  It is exactly the curved endpoint module governed by
the horizontal presentation (47), rather than a new lower-jet module.
Consequently the remaining identification problem has been reduced to the
following sharply local assertion:

> the last-`k` truncation commutator of (55), after the Newton assembly
> (54), is the same integral endpoint class as the `b_s` presentation
> (47), in the consecutive-node basis.

Proving this equality of endpoint classes would make (51) an actual
presentation of the finite rectangle and finish the T3 divisor bound.  The
identities above show that there is no additional bulk obstruction; they do
not by themselves identify the two last-`k` representatives.

### 7.16 Identification of the last-`k` representative

The final equality in Section 7.15 follows from a binomial identity in the
original node lattice.  For a node-indexed family `y_m`, write

```text
Delta_s y=sum_(m=0)^s (-1)^(s-m) binom(s,m)y_m.
```

Using `m binom(s,m)=s binom(s-1,m-1)` and
`c_(m,k)=A_U^m J^k v` gives, integrally,

```text
Delta_s(m c_(m,k))
 =s A_U(A_U-I)^(s-1)J^k v
 =s(d_(s,k)+d_(s-1,k)).                              (57)
```

Now truncate the `k`-window after `K-1`.  The only commutator of `D_m` with
this truncation comes from its term `-mJ^*`, and its primal endpoint write
map is, up to the fixed adjoint sign,

```text
Delta_s(m c_(m,K))
 =s d_(s,K)+s d_(s-1,K).                             (58)
```

These are exactly the two `k+1` terms on the right of (44), evaluated at
`k=K-1`.  Hence the last-`k` commutator in (55) and the horizontal endpoint
class `b_s` of (47) are not merely isomorphic after rational
normalization: they are the same integral vector in the unimodular
consecutive-node basis.  No saturation or small-prime loss occurs in this
identification.

The fixed minus sign coming from the formal-adjoint convention is absorbed
by multiplying this endpoint generator by `-1`; this is a unimodular basis
change and leaves every Smith factor unchanged.  Moreover, the Pascal
node-to-difference matrix is unit lower triangular.  Therefore (57)--(58)
compute the actual truncation commutator in a presentation of the finite
column rectangle, not merely an isomorphism between two ambient output
spaces.

Combining (52)--(58) supplies the landing map (50):

```text
derivative/Newton part  -> the single F_flat by (52)--(54),
positive N-curvature    -> the single C_N by (55),
last-k commutator       -> D_hor by (57)--(58).        (59)
```

All changes on the node side are binomial-unimodular, all multiplier shifts
in (17) stay inside `0<=h<=q`, and iterating the horizontal recurrence uses
at most `B` extra `k` layers.  Thus the conservative horizon in (10)
contains the chain lift.  The finite endpoint presentation is (51), with
diagonal cokernel exponents dividing respectively `B!`, `B!`, and `A!`.
The filtered-cokernel exact sequence therefore yields

```text
a_tau divides A!(B!)^2.                              (60)
```

This completes the integral identification required for the conservative
primitive Weyl--Hasse selector statement (10)--(11).  Formula (56) remains
important: the proof uses the oriented homotopy `N^*h`, and does not assert
a false two-sided contraction.  The conclusion is the finite T3 selector
bound only; the downstream Roy parameter audit and the other Schanuel gates
remain separate requirements.
