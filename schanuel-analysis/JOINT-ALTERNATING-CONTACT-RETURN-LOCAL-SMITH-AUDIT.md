# Joint alternating contact return: local Smith and bounded-corank audit

Date: 2026-11-28

## 0. Verdict

There is one rigorous mechanism by which an exterior rank `r` packet can
pay a contact divisor only once: at every contact prime/divisor, the
**joint** matrix must lose only bounded rank and must lift transversely with
bounded depth.  In the ideal case its local Smith form is

```text
diag(1,...,1,pi),                                      (0.1)
```

so the top determinantal divisor contains `pi` once, independently of `r`.

This mechanism is compatible with many independent Roy-small polynomials.
If the contact conditions define finitely many nonempty Zariski-open
conditions on `r`-planes in the rational short span, bounded integral linear
combinations of the simultaneous Waldschmidt vectors can meet all of them
while losing only `O(log N)` in analytic smallness.

It is not currently proved for the literal Roy/T4 endpoint.  In particular,
none of the following implies (0.1):

```text
one fixed hypothetical curve G;
one shared sampling operator;
Q-linear independence of P_1,...,P_r;
injectivity of the complex Roy sampling map;
nonvanishing of one adaptive complex minor.
```

A shared operator can reduce to `pi I_r`, producing contact divisor
`pi^r`.  Even corank one is insufficient without bounded lifting depth:
`diag(1,...,1,pi^e)` has local cost `e`.

The exact missing actual theorem is therefore a
`RoyShortSpaceBoundedContactLength` statement, followed by the already
identified same-object determinant return.  It must bound local Smith
lengths of the selected short exterior in the literal integral T4 quotient,
not merely ranks over characteristic zero.

```text
LOCAL_SMITH_LENGTH_CRITERION:                    PROVED
SHARED_TARGET_CORANK_ONE_ONCE_PAID_MECHANISM:    PROVED
BOUNDED_COEFFICIENT_SHORT_SELECTION:             PROVED_CONDITIONAL_ON_LOCAL_RANK_OPENS
SHARED_CURVE_ALONE_SUFFICIENT:                   FALSE
SHARED_SAMPLING_OPERATOR_ALONE_SUFFICIENT:       FALSE
INDEPENDENT_AUXILIARY_POLYNOMIALS_SUFFICIENT:    FALSE
COMPLEX_INJECTIVITY_CONTROLS_CONTACT_SMITH:       FALSE
ACTUAL_ROY_SHORT_SPACE_LOCAL_RANK:               OPEN
ACTUAL_T4_LOCAL_LIFTING_DEPTH:                   OPEN
JOINT_ALTERNATING_CONTACT_RETURN:                OPEN
SCHANUEL_PROVED:                                 FALSE
```

## 1. Exact local criterion

Let `R` be a discrete valuation ring with uniformizer `pi`, fraction field
`K`, and residue field `k`.  Let

```text
M:R^r -> R^m,       m>=r,                         (1.1)
```

have rank `r` over `K`.  Its Smith form has nonnegative exponents

```text
alpha_1<=...<=alpha_r
```

and the ideal of top minors satisfies

```text
v_pi(I_r(M))=alpha_1+...+alpha_r.                 (1.2)
```

Moreover

```text
rank_k(M mod pi)=#{j:alpha_j=0},
corank_k(M mod pi)=#{j:alpha_j>0}.                 (1.3)
```

Thus:

* local cost is at least the residual corank;
* residual corank one costs exactly once only when its unique positive
  invariant factor has exponent one;
* bounded-rank loss is not enough if the positive invariant factors have
  growing depth.

Equivalently, the local cost is the torsion length

```text
length_R((coker M)_tors).                          (1.4)
```

For a family of contact divisors `xi`, the total polynomial/contact degree
is the sum of these local lengths.  If there are
`L=O(AB/K)` contact divisors and every length is at most a fixed `C`, then

```text
degree D_contact=O(C AB/K),                        (1.5)
```

which is the desired once-paid scale.  If every local length is `r`, the
degree is `Theta(r AB/K)` and no amortization occurs.

## 2. Shared target versus direct sum

The distinction is visible in the smallest exact matrices.

For each auxiliary direction put

```text
M_i(T)=[[1,a_i],[0,T]].                            (2.1)
```

Every square block has determinant `T`.  If the blocks map to independent
target copies, the direct sum has

```text
det(direct_sum_i M_i)=T^r.                        (2.2)
```

If they map to the same two-dimensional target, concatenate their columns:

```text
M_joint=[M_1 ... M_r].                             (2.3)
```

Every `2` by `2` minor is divisible by `T`, and the minor made from the
first and second columns of any block equals `T`.  Hence

```text
gcd(maximal minors of M_joint)=T,                 (2.4)
```

independently of `r`.  Modulo `T`, the joint image is the common hyperplane
spanned by `(1,0)`, and one column lifts transversely.  This is precisely
the Smith form (0.1).

The same observation applies to genuine prolongation matrices.  If all
auxiliary blocks specialize at a contact fiber to the same codimension-one
polynomial ideal, horizontal concatenation into the one polynomial target
can carry that contact factor once.  Treating the blocks as separate
certificate targets instead forces the product in (2.2).

This positive fact concerns the determinantal content of the **joint
certificate map**.  It does not automatically turn an adaptively chosen
Roy analytic minor into the same joint primitive determinant line; that is
still a typing and product-formula requirement.

## 3. What shared structure does not prove

Let a single operator act on an `r`-plane `W` spanned by independent
auxiliary polynomials.  At a contact divisor, take

```text
L(T)=T I_r.                                        (3.1)
```

The curve, operator and target are shared, and the input basis is
independent over `Q(T)`, but

```text
det L(T)=T^r.                                      (3.2)
```

All directions collapse modulo `T`.  Therefore shared sampling is not the
missing theorem.

More generally, for the residue map

```text
bar L:bar S_short -> bar Y,
```

and a selected `r`-plane `bar W`, equation (1.3) gives the necessary
condition

```text
dim_k(bar W intersect ker bar L)=O(1).             (3.3)
```

Characteristic-zero independence of `W` gives no information about (3.3).
Nor does complex analytic injectivity: an integral matrix may be invertible
over `C` and reduce to zero modulo a contact prime.

Finally,

```text
diag(1,...,1,T^e)                                  (3.4)
```

has residual corank one but contact length `e`.  A proof based only on
rank mod `T` misses the lifting-depth obstruction.  One needs a nonzero
first Bockstein/transverse derivative, or a direct bound for the full local
Smith length.

## 4. Exact rational selection theorem

There is a useful positive selection result once the local ranks are known.
Let `S` be a `q`-dimensional vector space over an infinite field and let

```text
L_xi:S -> Y_xi,       xi in Xi,                   (4.1)
```

be finitely many linear maps.  There exists an `r`-plane `W` satisfying

```text
corank(L_xi|W)<=c       for every xi              (4.2)
```

if and only if

```text
rank L_xi>=r-c          for every xi.             (4.3)
```

Necessity is immediate.  For sufficiency, the set of `r`-planes on which
`L_xi` has rank at least `r-c` is a nonempty Zariski-open subset of the
Grassmannian whenever (4.3) holds.  A finite intersection of nonempty opens
in the irreducible Grassmannian is nonempty.

First-order transversality can be added in the same way: if at every `xi`
there exists one `r`-plane with the required nonzero Bockstein minor, that
minor defines another nonempty open.  The resulting plane has bounded local
length, equal to one in the corank-one/simple-lift case.

For the Roy application, let `x_1,...,x_q` be the simultaneous independent
integer vectors in the common Waldschmidt body.  Any combination

```text
y_j=sum_i c_(i,j)x_i,
|c_(i,j)|<=C_sel,                                  (4.4)
```

has Roy values enlarged by at most `q C_sel`.  The rank, independence and
Bockstein conditions are nonvanishing of finitely many polynomial minors
in the coefficients `c_(i,j)`.  If their product is a nonzero polynomial of
total degree `D`, the elementary grid lemma supplies an integral point with

```text
0<=c_(i,j)<=D.                                    (4.5)
```

A nonzero polynomial of degree `D` cannot vanish on the full grid
`{0,...,D}^{qr}`.  Hence the analytic loss is only

```text
log q+log D.                                      (4.6)
```

When the number and degrees of contact conditions are powers of `N`, (4.6)
is `O(log N)`, negligible relative to `N^u`.  Thus Roy smallness is
compatible with generic rational selection.  The unresolved issue is the
hypothesis that the actual short span has the local ranks and transverse
lifts required to make the product polynomial nonzero.

For genuine finite residue fields, nonempty geometric opens need not have a
rational point of the required small height.  A CRT selection can add the
sum of the logarithms of the bad primes.  That finite cost must be retained;
the characteristic-zero grid lemma cannot erase it.

## 5. Necessary actual Roy theorem

Let `S_short,Z` be the primitive lattice spanned by the simultaneous
Waldschmidt vectors, and let

```text
Phi_T4:S_short,Z -> Y_T4,Z                       (5.1)
```

be the literal relation/conormal/four-face endpoint under one object key.
For every geometric contact divisor or arithmetic bad prime `xi`, reduce
the saturated map and its first infinitesimal lift.

The minimal local theorem is:

```text
RoyShortSpaceBoundedContactLength(N,p,r):
  local_rank:
    rank(Phi_T4 mod xi | S_short)>=r-C0;
  local_depth:
    some r-plane in S_short has total positive Smith exponent <=C1
    at xi, equivalently bounded torsion length;
  simultaneous_selection:
    one primitive r-plane satisfies these conditions for all xi while
    retaining the declared Roy bounds;
  support_bound:
    the weighted number/degree of xi is O_p(AB/K polylog N);
  integral_owner:
    saturation, residue fields, Bocksteins and all CRT denominators are
    computed in the literal T4 lattices;
```

with constants `C0,C1` independent of `r,N`.  It implies

```text
log Norm D_contact,r
 =O_p((AB/K) log H(P) polylog N),                 (5.2)
```

the shared term required by the previous exponent audit.

The theorem must be local-Smith, not merely local-rank.  A weaker averaged
version is also sufficient if the sum of local torsion lengths is
`O(AB/K polylog N)`.

## 6. What the existing Roy structure currently supplies

The existing corpus gives three relevant but incomplete facts.

1. The full raw analytic Roy sampling map is injective over `C`; hence
   independent short columns have a nonzero adaptive exterior minor.
2. The growing node/jet family is qualitatively overdetermined, unlike one
   or two fixed nodes, and the full-orbit unit-ideal theorem rules out the
   simplest common-zero obstruction in characteristic zero.
3. The principal theta thickening has enough rational rank to preserve a
   large short exterior.

None determines the reductions of the literal totalized T4 map at its
contact divisors, small primes or normal-form denominators.  The full-orbit
unit ideal gives no bound for torsion length (1.4); rational theta survival
does not own the T4 Smith lattice; and adaptive analytic rows need not be
the prescribed arithmetic rows.

The fixed curve `G` can help only through a proved local-rank statement for
the quotient map.  Its mere presence is neutral: it may align all contact
images into one hyperplane, as in Section 2, or make an entire normal layer
vanish, as in Section 3.

## 7. Same-object completion condition

Even after (5.2), `JointAlternatingContactReturn` needs one commuting
determinant diagram:

```text
det W_short  --wedge^r Phi_T4--> det Q_T4
     |                                  |
 Roy analytic minor               integral/T2 return
     |                                  |
     v                                  v
distinguished small value       one rational adelic section. (7.1)
```

The horizontal joint certificate of Section 2, the analytic minor and the
T2 determinant must be three realizations of the same primitive section.
Using horizontal concatenation to obtain once-paid content and then using a
direct-sum determinant for analytic gain would mix two different objects
and is invalid.

Conditional on (7.1), the earlier CommonRoy budget applies: a shared
contact exponent `38/25` is amortized by any exterior rank exponent
`rho>17/100`, and `rho=3/5` is numerically feasible.  This document proves
the local algebra needed for such sharing; it does not prove that the
actual T4 map has the required bounded local lengths.

## 8. Reproduction

Run

```powershell
python computations/check_joint_alternating_contact_return_local_smith.py
```

The checker verifies exact once-paid horizontal Fitting content, additive
direct-sum content, failure for a shared scalar operator, the distinction
between residual corank and lifting depth, and a simultaneous finite-contact
rank selection example.
