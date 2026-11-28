# Two-saturated exponential profile packets: criterion and obstruction

Date: 2026-11-28

## 0. Outcome

Let

```text
J_T[h;(i,j)]=(h)_i j^(h-i),
0<=h<T, 0<=i<=A, 0<=j<=B,
K_Z=ker(J_T:Z^D -> Z^T),       D=(A+1)(B+1),
r=D-T.                                                   (0.1)
```

This note tests the proposed `2-saturated profile packet` using adjacent
normal multi-indices, confluent Vandermonde determinants, and their
Desnanot--Jacobi diamonds.

There is a clean scalable sufficient condition.

```text
Take r primitive integral profile circuits q_1,...,q_r in K_Z.
If some r coefficient coordinates give an r x r packet matrix of odd
determinant, then L=<q_1,...,q_r> has odd index in K_Z.              (0.2)
```

Equivalently, the packet circuits must have full rank `r` after literal
reduction in the ambient coefficient space modulo two.  A unitriangular
parity staircase is an immediately checkable special case.

However, the raw Mahler/confluent Plucker coordinates cannot satisfy (0.2).
At active parameters `A,B>=1` and `T>4`,

```text
rank_F2(J_T mod 2)=4.                                      (0.3)
```

Therefore every raw `T x T` minor is even and every unnormalized cofactor
circuit is zero modulo two.  For initial-segment profile minors, the common
factorial contribution is much larger:

```text
v_2(Delta_rho)>=T^2/(2(B+1))-O(T log T)
               =N^(21/10+o(1))                            (0.4)
```

at the active scales.  Primitive division is not optional; it owns the whole
parity problem.

Adjacent profile determinants do obey an exact diamond relation, but it
tracks only the initial-segment determinant.  It does not determine the gcd
of all cofactors of a profile circuit.  The bounded exact example

```text
rho=(2,1,3),  nodes=(0,1,2),  T=5
```

has raw cofactor vector

```text
(-40,-16,128,-88,64,-16),
```

gcd `8`, and primitive vector

```text
(-5,-2,16,-11,8,-2).                                   (0.5)
```

All three top-degree coordinates are even after primitive division; the odd
coordinates arise from internal deletions.  Thus top-degree Mahler
determinants and their adjacent diamonds do not determine primitive parity.

The proposed packet remains viable only in a corrected form: it must carry
the **full primitive cofactor vector**, or an equivalent 2-adic
Schur/Smith refinement, at every profile.  Scalar Mahler determinants alone
are insufficient.

```text
ODD_COORDINATE_MINOR_SATURATION_CRITERION:          PROVED
UNITRIANGULAR_PARITY_PACKET_SUFFICIENT:             PROVED
RAW_JET_MOD2_RANK_AT_ACTIVE_PARAMETERS:             4
RAW_PROFILE_CIRCUIT_PARITY_PACKET:                  IMPOSSIBLE
INITIAL_PROFILE_DETERMINANT_FORMULA:                PROVED
ADJACENT_PROFILE_DIAMOND:                           PROVED
ACTIVE_INITIAL_PROFILE_V2_LOWER_POWER:              21/10
DIAMONDS_DETERMINE_PRIMITIVE_CIRCUIT_PARITY:        FALSE
ACTIVE_PRIMITIVE_PARITY_STAIRCASE:                  OPEN
ACTIVE_2SATURATED_SHORT_PACKET:                     OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. The exact odd-saturation criterion

The kernel `K_Z` is saturated in `Z^D`: if `nx in K_Z` for a nonzero integer
`n`, then `J_Tx=0` because the target is torsion-free.  Hence reduction gives
an injection

```text
K_Z/2K_Z -> F_2^D                                    (1.1)
```

with image dimension `r`.

Let `q_1,...,q_r` be independent vectors in `K_Z`, let `Q` be the `D x r`
matrix with these columns, and put `L=QZ^r`.

**Lemma 1.1 (odd coordinate-minor criterion).**  The following are
equivalent:

1. `[K_Z:L]` is odd;
2. `rank_F2(Q mod 2)=r`;
3. at least one `r x r` coordinate minor of `Q` is odd.

**Proof.**  The inclusion `L subset K_Z` induces a map
`L/2L -> K_Z/2K_Z`.  Its cokernel is the mod-two quotient of the finite group
`K_Z/L`; it vanishes exactly when that group has odd order.  By (1.1), the
map has full rank exactly when the columns of `Q` have rank `r` in the
ambient `F_2^D`.  The latter is equivalent to a nonzero maximal coordinate
minor.  QED.

This is a scalable sufficient condition because it never asks for a Smith
normal form of the full jet matrix.  It asks for one parity certificate on
the proposed packet itself.

**Corollary 1.2 (parity staircase).**  Suppose the packet circuits and `r`
coefficient coordinates can be ordered so that their parity matrix is upper
or lower unitriangular.  Then the packet is odd-saturated.

For the marked map

```text
pi(P)=(p_1(0),p_1'(0),p_1(1)) mod 2,                 (1.2)
```

odd saturation implies `pi(L)=pi(K_Z)`.  It does not by itself prove that
`(0,0,1)` lies in that common image; that is a separate Bockstein/parity-hit
statement.  Nor does it bound the heights of a packet basis.

## 2. Complete mod-two collapse of the raw jet matrix

Reduce (0.1) modulo two.  If `i>=2`, `(h)_i` is a product of at least two
consecutive integers and is even.  Hence all columns with `i>=2` vanish.
For `i=0,1`, columns depend only on the parity of `j`:

```text
i=0, j even: e_0,
i=0, j odd:  (1,1,1,1,...),
i=1, j even: e_1,
i=1, j odd:  (0,1,0,1,...).                         (2.1)
```

For `A,B>=1` these four vectors are independent once `T>=4`.  Therefore

```text
rank_F2 J_T=min(T,4),
A,B>=1.                                               (2.2)
```

**Corollary 2.1.**  If `T>4`, every `T x T` minor of `J_T` is even.  In
particular every coordinate of every raw cofactor circuit is even.

This disproves the literal “odd Plucker chart” proposed in the preceding
audit.  An odd chart can exist only **after** dividing every circuit by its
full integer content.  Since those contents may differ by profile, ordinary
Plucker relations cannot simply be reduced modulo two before normalization.

It also explains why `ker(J_T mod 2)` is the wrong object: it has dimension
`D-4`, whereas the reduction of the exact saturated kernel has dimension
only `D-T`.  The extra `T-4` directions are Bockstein-obstructed mod-two
solutions, not reductions of exact integer relations.

## 3. Initial-profile determinant

For a multi-index `rho=(rho_0,...,rho_B)` of total size

```text
|rho|=n,
```

take rows `0,...,n-1` and, at node `j`, the initial derivative columns
`i=0,...,rho_j-1`.  Write their determinant as `Delta(rho)`.  The ordinary
confluent Vandermonde formula gives

```text
Delta(rho)
 = product_j product_(i=0)^(rho_j-1) i!
   * product_(0<=j<k<=B) (k-j)^(rho_j rho_k).        (3.1)
```

With increasing nodes and the displayed column order the sign is positive.
This is the determinant relevant to top-degree deletions of a type-I profile
circuit.

Let `V_2(rho)=v_2(Delta(rho))`.  Legendre's formula gives

```text
V_2(rho)
 =sum_j sum_(i<rho_j) [i-s_2(i)]
  +sum_(j<k) rho_j rho_k v_2(k-j),                   (3.2)
```

where `s_2(i)` is the binary digit sum.

For `m=B+1`, Cauchy's inequality and
`s_2(i)<=log_2(i+1)` imply

```text
V_2(rho)
 >=(1/2)(sum_j rho_j^2-n)-n log_2(n+1)
 >=n^2/(2m)-O(n log n).                              (3.3)
```

At `n=T` and the active exponents, the main term has power

```text
2*(27/20)-3/5=21/10.                                (3.4)
```

The node-difference part of (3.2) is nonnegative, so it can only increase
the valuation.  Thus the scalar initial-profile chart is extremely far from
odd in the active regime.

## 4. Adjacent Desnanot--Jacobi diamond

Let `e_j` denote the `j`-th unit multi-index and suppose
`rho_j,rho_k>=1`, `j<k`.  Direct cancellation in (3.1) gives

```text
Delta(rho) Delta(rho-e_j-e_k)
 =(k-j) Delta(rho-e_j) Delta(rho-e_k).               (4.1)
```

Equivalently,

```text
V_2(rho)+V_2(rho-e_j-e_k)
 =V_2(rho-e_j)+V_2(rho-e_k)+v_2(k-j).                (4.2)
```

This is the exact tropical slack of the adjacent-profile diamond.  For
neighboring nodes `k=j+1`, the slack is zero; for equal-parity nodes it is
positive and explicitly known.  After dividing each scalar determinant by
its exact power of two, the unit parts satisfy a nondegenerate identity
modulo two.

But this does not solve the packet problem.  A type-I circuit for a profile
of size `T+1` has one cofactor for every coefficient column.  Formula (3.1)
describes the cofactors obtained by deleting a top derivative column.  An
internal deletion produces a confluent Schur-type minor.  The primitive
content is the gcd of **all** these cofactors, so it can have smaller
2-valuation than every top cofactor.

## 5. Exact internal-deletion obstruction

Take nodes `0,1,2` and profile

```text
rho=(2,1,3).
```

In column order

```text
(0,0),(1,0),(0,1),(0,2),(1,2),(2,2),                (5.1)
```

the first five jet rows form a `5 x 6` matrix.  Its signed cofactors are

```text
c=(-40,-16,128,-88,64,-16),
v_2(c)=(3,4,7,3,6,4).                               (5.2)
```

The top derivative columns of the three blocks have indices `1,2,5`, with
valuations `(4,7,4)`.  However the full content has valuation three, attained
at the internal constant columns of nodes zero and two.  Division by the gcd
eight gives (0.5), whose parity support is exactly those two internal
coordinates.

Consequences:

1. adjacent scalar diamonds (4.1) do not determine primitive circuit parity;
2. selecting top-degree leading terms can miss every odd coordinate;
3. a packet recurrence must transport Schur/internal-deletion data or the
   complete primitive cofactor vector;
4. Mahler normality, which only says the profile line is nonzero and has the
   expected degrees, does not supply this content refinement.

This example is a finite exact counterexample to a proposed inference, not
an asymptotic no-go for corrected packets.

## 6. Corrected packet target

A viable construction can now be stated without ambiguity.

**Target 6.1 (primitive parity staircase packet).**  Construct `r=D-T`
normal profiles `rho^(1),...,rho^(r)` and their primitive integral cofactor
circuits `q_1,...,q_r` such that:

1. each `q_s` lies in the same active exact kernel `K_Z`;
2. there are coefficient coordinates `c_1,...,c_r` for which

   ```text
   q_s[c_t]=0 mod 2 for t<s,
   q_s[c_s]=1 mod 2;                                  (6.1)
   ```

3. a reduced basis of their span has logarithmic height
   `N^(9/10+o(1))`;
4. the marked target `(0,0,1)` belongs to `pi(K_Z)`.

Conditions 1--2 prove odd saturation by Corollary 1.2.  Condition 4 then
transfers the marker into the packet span, while condition 3 supplies a short
representative.

The new arithmetic datum required at each adjacent-profile move is

```text
g(rho)=min over all deleted columns c of
       v_2(det(profile jet matrix with c deleted)),  (6.2)
```

together with the set of deletions attaining this minimum.  Scalar
`V_2(rho-e_j)` values from (3.2) give only a subset of the candidates in
(6.2).  A recurrence for `(g(rho), initial support at g(rho))` is the minimal
2-adic Schur refinement of Mahler's adjacent transfer formalism.

## 7. Relation to existing exact tools

The finite-difference/Stirling normal form already proved for this jet matrix
is

```text
K[h;(i,k)]=(h)_i k! S(h-i,k),                        (7.1)
```

after a unimodular transform in the node direction.  It preserves all Smith
data and makes the factorial filtration explicit.  It is a better starting
point for computing (6.2) than dense powers `j^(h-i)`.

The existing Hasse-minor audit also shows that initial derivative loads need
not minimize p-adic determinant valuation: arbitrary derivative-order Schur
factors can improve a minor.  The exact example in Section 5 is the profile-
circuit version of the same warning.

Accordingly, neither a balanced profile nor real total positivity can certify
(6.1).  The missing theorem is a 2-adic valuated-matroid exchange statement
that transports primitive minimum-deletion support along adjacent profiles.
Desnanot--Jacobi supplies the scalar diamonds but not this support transport.

## 8. Status and next theorem

The constructive question has been narrowed to:

```text
PrimitiveSupportExchange:
  along a chosen chain of normal profiles, control the full minimum-deletion
  sets in (6.2) strongly enough to select distinct odd pivots c_s and form
  the staircase (6.1).                                      (8.1)
```

An affirmative theorem must also be uniform when `B` grows.  A negative
result would require proving that the primitive parity vectors of all active
profiles span a proper subspace of `K_Z/2K_Z`; the raw rank collapse (2.2)
does not prove that, because primitive division changes every vector.

Thus the current result is balanced:

* a precise and scalable odd-saturation certificate is proved;
* the literal raw-Plucker implementation is ruled out;
* scalar adjacent determinant relations are completely evaluated;
* the remaining primitive Schur-support exchange theorem is explicit.

No marked active short packet, and no consequence for Schanuel's conjecture,
is claimed.

## 9. Sources

1. K. Mahler, *Perfect systems*, Compositio Mathematica 19 (1968), 95--166,
   especially the profile uniqueness and transfer-matrix discussion:
   https://www.numdam.org/article/CM_1968__19_2_95_0.pdf
2. The ordinary confluent Vandermonde identity is applied directly to the
   exponential jet matrix (0.1); all factorial and node-difference factors
   are displayed in (3.1).
3. The Desnanot--Jacobi relation is used here only through the specialized
   identity (4.1), which is independently proved by cancellation in (3.1).

Mahler's determinant normalizations are over the common scalar freedom of a
perfect system.  This report does not attribute primitive integral or
mod-two content control to them.

## 10. Reproduction

Run

```powershell
python .\check_t4_2saturated_exponential_profile_packet.py
```

The checker uses only bounded exact integer arithmetic.  It verifies the
mod-two rank collapse, confluent determinant formula, adjacent diamond,
active exponent ledger, odd-coordinate-minor criterion on finite models, and
the primitive internal-deletion counterexample (5.2).
