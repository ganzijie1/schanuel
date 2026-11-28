# OM-3 actual relation map: type, labels, and Gram audit

Date: 2026-11-26

## 0. Verdict

The symbol `Q_N` in the current OM-3 notes conflates three different objects.
After restoring the labels, there is no production map of the advertised type

```text
relation-quotient coordinates -> Roy coefficient coordinates (a,b).
```

The Roy auxiliary polynomial has the full coefficient lattice

```text
Lambda_Roy,N = direct_sum_(0<=a<=A,0<=b<=B) Z e_(a,b).       (0.1)
```

For the literal sampled columns, the coefficient map is the identity.  In
divided-power coordinates it is exactly

```text
Q_Roy,N^dp = D_A=diag_(a,b)(a!),
(Q_Roy,N^dp)^*Q_Roy,N^dp=diag_(a,b)((a!)^2)>=I.              (0.2)
```

Thus the coefficient-coordinate contribution has `rho_Q=0`, but this fact has
nothing to do with a relation-prime standard-monomial section.

The actual relation-prime operation goes in the opposite direction.  For each
Roy node it substitutes the node in a polynomial and then takes normal-form
coordinates in the fixed relation ring.  Stacking these maps gives an explicit
matrix

```text
E_(p,N): Lambda_Roy,N -> direct_sum_(m,k) L_(p,T(m,k)).       (0.3)
```

Its rows are `(m,k,gamma)`, where `gamma` is a standard monomial of the
relation quotient, and its columns are `(a,b)`.  Evaluation of each normal
form at the fixed exponential point recovers the Roy sampling matrix.  A
monic normal-form section is a map from `L_(p,T)` back to the polynomial ring;
it is not a section of (0.3), and its coordinate Gram does not imply a Gram
bound for (0.3) or for the scalar sampled matrix.

This also exposes a decisive consistency check.  Since Waldschmidt--Roy
supplies a nonzero integer coefficient vector of height `exp(O(N))` whose full
Roy box has size `exp(-N^u)`, the production-point lower bound
`sigma_min(A_N)>=exp(-N^(kappa+o(1)))` with `kappa<u` is impossible on the full
lattice (0.1).  Relation-prime monicity cannot repair that contradiction,
because it acts after node substitution and does not remove the auxiliary
vector from (0.1).

## 1. Names and types

The following notation removes the collision.

```text
Lambda_Roy,N : full (a,b)-coefficient lattice in Z[Z,W];
D_A          : divided-power coordinate map diag(a!);
E_(p,N)      : stacked relation-normal-form map (0.3);
S_N          : scalar analytic Roy sampling matrix;
sigma_(p,T)  : monic standard-monomial lift L_(p,T)->S_T;
C_N^cert     : Phi_N^(-1)(Z*1)/ker(Phi_N), rank one when CRC applies.
```

In particular, `C_N^cert` is not a coefficient-basis matrix, and
`sigma_(p,T)` is not the rank-one certificate quotient.

## 2. The actual all-window relation matrix

Let

```text
S_Z=Z[X_1,...,X_l,Y_1,...,Y_l],
p_Z = p_Q intersect S_Z,
R_p^sat=(S_Z/p_Z)_tf,
```

For each cutoff `T`, first choose the actual saturated filtered lattice
`L_(p,T)` and a declared integral basis.  Write `coord_(p,T)` for the
coordinate map of the class in that basis.  If an integral monic Groebner
package exists, these coordinates may be taken to be standard-monomial normal
forms; this is a useful subclass, not an automatic consequence of primeness.
For a node `m=(m_1,...,m_l)`, define

```text
theta_m:Z[Z,W] -> S_Z,
theta_m(Z)=sum_i m_i X_i,
theta_m(W)=product_i Y_i^(m_i).                        (2.1)
```

Let `D=partial_Z+W partial_W`.  Define the class-valued map, and its based
matrix whenever the preceding lattice basis has been emitted, by

```text
E_(p,N)[(m,k,gamma),(a,b)]
 = coefficient_gamma coord_(p,T(m,k))
     ([theta_m(D^k(Z^a W^b))]).                        (2.2)
```

Here the complete labels are

```text
columns: (a,b), 0<=a<=A_N, 0<=b<=B_N;
rows:    (m,k,gamma), 0<=m_i<=M_N, 0<=k<=J_N,
         gamma in the declared standard monomials of L_(p,T(m,k)).
```

The cutoff `T(m,k)` must contain the displayed class; enlarging it compatibly
adds zero rows and does not change the map.  In the monic subclass,
`coord_(p,T)` is precisely the integral normal-form coefficient map.  Formula
(2.2), rather than an abstract quotient inclusion, is the actual all-window
relation operator attached to the Roy columns.  For an arbitrary prime, a
literal integral matrix still requires the CRC supplier to emit the compatible
bases of all `L_(p,T)`; the operator and its direction are already fixed.

Let `epsilon_x:R_p^sat->C` evaluate at the fixed tuple
`x=(xi,eta)`, with `eta_i=exp(xi_i)` and `p(x)=0`.  Then

```text
S_N[(m,k),(a,b)]
 = epsilon_x E_(p,N)[(m,k,*),(a,b)]
 = D^k(Z^a W^b)(sum_i m_i xi_i, product_i eta_i^m_i). (2.3)
```

Thus (2.3) is the literal same-column commuting square.  It also shows why
the standard-monomial row coordinate cannot be silently replaced by the
scalar evaluation row.

## 3. Divided powers and the only actual coefficient Gram

Write `psi_(a,b)=Z^a W^b/a!`.  If `c` is the original integer coefficient
vector and `d=D_A c`, then

```text
sum c_(a,b) Z^a W^b = sum d_(a,b) psi_(a,b).
```

Consequently

```text
S_N^dp=S_N D_A^(-1),
S_N^dp D_A=S_N.                                        (3.1)
```

The map called `Q_N^dp` in the conditional OM-3 factorization is therefore
`D_A` when the actual Waldschmidt--Roy auxiliary lattice is used.  Its labelled
matrix and Gram are exactly (0.2).  No arbitrary-prime relation coordinates
occur in (3.1).

By contrast, divided-power normalization of (2.2) is

```text
E_(p,N)^dp=E_(p,N)D_A^(-1),                            (3.2)
```

because (2.2) maps functions to normal forms.  This is the opposite side from
the formerly postulated `D_A Q_N`.  Equations (3.1)--(3.2) are a useful type
test for future assemblies.

## 4. Earliest concrete conflict with a monic coordinate section

Take the perfectly monic prime

```text
p=(Y-2) subset Z[X,Y],        xi=log 2, eta=2.
```

Its standard monomials are `1,X,X^2,...`, and the normal-form lift sends
`X^d` to the identical ambient monomial.  Nevertheless at node `m=1`, jet
order `k=0`,

```text
theta_1(W)=Y = 2 in S/p.
```

Hence the `(m,k,gamma)=(1,0,1)` row and `(a,b)=(0,1)` column of `E_(p,N)` is
`2`, not a coordinate pivot `1`.  Already at `m=0`,

```text
theta_0(W^b)=1 for every b,
```

so all spectral columns have the same order-zero normal form.  Therefore
`sigma_(p,T)^*sigma_(p,T)=I` does not imply
`E_(p,N)^*E_(p,N)>=I`; the maps do not even have the same domain or direction.
This is the first concrete conflict, before saturation, Smith data, endpoint
collars, or exponent accounting.

For this example, (2.2) has the closed formula

```text
E[(m,k,d),(a,b)]
 = sum_(0<=c<=min(k,a), d=a-c)
     binom(k,c)(a)_c m^(a-c)b^(k-c)2^(mb).             (4.1)
```

Evaluating the row monomial `X^d` at `X=log 2` gives exactly the OM-3 entry
formula.  The checker verifies this equality and the non-coordinate entries
on a nontrivial finite box.

## 5. Production-point no-go for the full-lattice frame target

Suppose on the actual lattice (0.1) that

```text
sigma_min(S_N)>=exp(-C N^(kappa+o(1))),  kappa<u.       (5.1)
```

On any production ray whose samples are claimed to inherit the Roy-box
smallness, the Waldschmidt--Roy auxiliary sequence supplies
`0!=c_N in Lambda_Roy,N`
with coefficient height `exp(O(N))` and

```text
||S_N c_N||_2 <= sqrt(R_N) exp(-N^u).                  (5.2)
```

But `||c_N||_2>=1`, so (5.1) gives the opposite lower bound
`||S_Nc_N||_2>=exp(-C N^(kappa+o(1)))`.  Since
`log R_N=O(log N)` and `max(1,kappa)<u` on every proposed Roy track, these
bounds contradict each other for large `N`.

Therefore `MatrixHermiteMZ` with exponent below `u` cannot hold at the full
production point on a Roy-small ray.  A ray outside the Roy grid avoids this
contradiction only by losing the required smallness premise, so it cannot feed
the stated consumer.  A valid Schanuel object must instead be a new
certificate/resultant assembled from the Roy-small vector and the fixed
Khovanskii/relation data, as required by
`EAJLB-INVALIDATION-AND-CORRECTED-TARGET.md`; it cannot be a lower frame bound
for the same auxiliary coefficient lattice.

## 6. Status

```text
Q_N TYPE COLLISION                                      = RESOLVED
ACTUAL ROY COEFFICIENT MAP                              = IDENTITY
ACTUAL DIVIDED-POWER COEFFICIENT GRAM                   = diag((a!)^2)>=I
COEFFICIENT rho_Q                                       = 0 (TAUTOLOGICAL)
ACTUAL STACKED RELATION OPERATOR E_(p,N)                = EXPLICIT, (2.2)
ARBITRARY-PRIME INTEGRAL BASED MATRIX                   = REQUIRES L_(p,T) BASES
MONIC SECTION BINDS TO E_(p,N) AS A COORDINATE INCLUSION = FALSE
EARLIEST CONFLICT                                       = NODE SUBSTITUTION, (4.1)
FULL-LATTICE PRODUCTION MatrixHermiteMZ WITH kappa<u     = IMPOSSIBLE
CORRECTED SYLVESTER / FIXED-ROY EXTERIOR OBJECTS         = EMITTED
MAX-TYPE / FINITE-CUTOFF FREA BOUND                      = OPEN
SCHANUEL                                                 = NOT CLAIMED
```

## 7. Reproduction

Run

```powershell
python computations/check_om3_actual_relation_map_type_and_gram.py
```

The checker uses exact integer and symbolic arithmetic only.  It verifies the
labelled matrix (4.1), its normal-form construction, the evaluation square,
the divided-power Gram, the concrete type conflict, and the exponent no-go.
