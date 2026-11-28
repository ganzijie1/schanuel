# Q_h/E_h packet: anisotropic Roy metric interface audit

Date: 2026-11-27

## 0. Verdict

The normalized derivative-conormal packet has an exact canonical boundary
quotient on which any successful Roy metric must act.  It is not enough to
put a weighted Euclidean Gram on the existing row matrix.

Let `Lambda_T` be the saturated origin kernel, of rank

```text
r=(A+1)(B+1)-T.
```

For every derivative depth `0<=h<=A`, the proved split is

```text
Q_h(P;X)=J_(<h) A_h(P;X)+X^h E_h(P;X),
deg E_h<=B-1.                                         (0.1)
```

After evaluation at the selected nodes, write

```text
Beta=L+R,
L(P)=(J_(<h)A_h(P;p))_(p,h),
R(P)=(p^h E_h(P;p))_(p,h),
Gamma=M Beta,       M_(p,h)=p^(T-h).                 (0.2)
```

The clean map `L` has rank at most `A`.  If a row-labelled restriction
`Beta_I:Lambda_T tensor Q -> Q^r` is invertible, put

```text
C_I=im L_I,
Y_I^bd=Q^r/C_I,
pi_I:Q^r -> Y_I^bd.                                  (0.3)
```

Then

```text
pi_I Beta_I=pi_I R_I,
dim Y_I^bd >= r-A.                                   (0.4)
```

This `Y_I^bd` is the smallest intrinsic target for the missing anisotropic
estimate.  Complete boundary cancellation would set (0.4) to zero and lose
the rank needed for the selected minor.

The existing weighted T2 results do not currently act on (0.4).  The first
cross-object typed failure is the absence of a based map from the boundary
state or its quotient to the T2 stabilized/assembled source.  Consequently
neither a pullback Gram nor a Roy energy of the `r-A` essential boundary
directions is defined.

```text
ESSENTIAL_BOUNDARY_QUOTIENT_DIMENSION:             AT_LEAST_R_MINUS_A
HOMOGENEOUS_EUCLIDEAN_REWEIGHTING:                STRICTLY_NEUTRAL
CURRENT_T2_GRAM_ACTION_ON_Y_I_BD:                  NOT_TYPED
FIRST_CROSS_OBJECT_FAILURE:                        BOUNDARY_TO_T2_BASED_MAP
SINGLE_LOCAL_T2_FIBRE_CAPACITY:                    AT_MOST_45
ANISOTROPIC_ROY_BOUNDARY_REALIZATION:              OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. The exact packet and the canonical quotient

Define the coefficient boundary module

```text
B_E=direct_sum_(h=0)^A Poly_(<B)(Q),
e_T:Lambda_T tensor Q -> B_E,
e_T(P)=(E_h(P))_h.                                  (1.1)
```

For a selected row set `I`, let

```text
ev_I^E:B_E -> Q^r,
(F_h)_h |-> (p^h F_h(p))_((p,h) in I).              (1.2)
```

Then `R_I=ev_I^E e_T`.  The clean map similarly factors through the next
`A` Taylor coefficients of the one analytic function `P(z,e^z)`, and hence
has rank at most `A`.

Because `Beta_I=L_I+R_I` is onto, its image in the quotient (0.3) is onto.
Equation (0.4) follows immediately.  It is stronger and more canonical than
choosing `r-A` individual `E_h` coefficient coordinates: arbitrary changes
inside `im L_I` do not change the quotient.

The exact samples in the companion checker compute

```text
rank(im L+im R)-rank(im L) >= r-A,                   (1.3)
```

and the uniform proof is just the quotient argument above.

## 2. Why another homogeneous Gram cannot help

The adelic normalization is

```text
Gamma=M Beta.
```

For every row-labelled maximal minor,

```text
det Gamma_I=det(M_I) det Beta_I.                     (2.1)
```

Any positive definite row Gram `W` used only as a homogeneous norm gives

```text
Gamma_I^T W Gamma_I
  =Beta_I^T M_I^T W M_I Beta_I.                      (2.2)

```

Thus the same `M_I` occurs in the finite factor and in the archimedean
determinant.  Choosing `W` to cancel `M_I` merely normalizes back to `Beta_I`;
choosing another fixed positive weight only moves the same homogeneous cost.
No strict product-formula surplus results.

Therefore "anisotropic" must mean more than unequal coordinate weights.  It
must mean that the boundary quotient is represented by actual Roy-small
analytic states and that their norm bound is not obtained by applying an
operator norm to `Gamma=M Beta`.

## 3. Minimal fields of a Q_h/E_h adelic pairing

The abstract `PrimeDerivativeAdelicPairingBridge` becomes well-typed on this
packet with the following minimal record.

```text
QhEhRoyBoundaryBridge(N,I):

  source:
    Lambda_T,N, its based integral lattice, rank r_N;
    a Roy-short full-rank family P_1,...,P_r in Lambda_T,N;

  labelled_finite_packet:
    I={(p_i,h_i)}_(i=1)^r;
    Beta_I=L_I+ev_I^E e_T;
    Gamma_I=M_I Beta_I;
    det Beta_I !=0;

  essential_boundary:
    C_I=im L_I;
    Y_I^bd=Q^r/C_I with a based lattice;
    pi_I ev_I^E e_T:Lambda_T -> Y_I^bd;
    dim Y_I^bd>=r-A;

  Roy_realization:
    a based adelic/Roy state lattice H_I;
    theta_I:Lambda_T -> H_I;
    rho_I:H_I -> Y_I^bd;
    rho_I theta_I=pi_I ev_I^E e_T;

  anisotropic_metric:
    positive archimedean Grams G_(I,sigma) on H_I;
    finite integral lattices on the same H_I;
    theta_I(P_j) has a Roy analytic covolume bound in G_(I,sigma);

  coercivity_and_rank:
    rho_I has rank dim(Y_I^bd);
    a subcritical lower singular-value/quotient-covolume bound for rho_I;
    a complementary clean-state metric for C_I, with no double charge;

  owner_ledger:
    the factorial clearing, derivative factors, index of the quotient
    lattice, denominators of theta_I and rho_I, and all Gram transitions are
    each charged exactly once;

  strict_budget:
    total archimedean covolume + all index/denominator/rank losses
      < log det M_I.
```

The factorization

```text
rho_I theta_I=pi_I ev_I^E e_T                       (3.1)
```

is the indispensable new analytic assertion.  A freely declared positive
form on `B_E` is not sufficient: it gives no reason that the actual values
`E_h(P_j)` are Roy-small.  Likewise, positivity on `ker theta_I` cannot be
added as an unrelated identity block unless an actual analytic or arithmetic
owner controls that block.

For determinant closure, the clean and boundary states may be assembled as

```text
Theta_I:Lambda_T -> H_I^clean direct_sum H_I^bd,
J_I Theta_I=Beta_I,                                  (3.2)
```

where the boundary component induces (3.1).  Since the clean component has
rank at most `A`, the boundary component of `Theta_I` must retain at least
`r-A` independent directions.  This is the precise Q_h/E_h version of the
rank requirement in `PrimeDerivativeAdelicPairingBridge`.

## 4. Audit of the current weighted T2 providers

### 4.1 Raw lifted coefficient metric

`T2-LIFTED-GRAM-LEVERAGE.md` defines a concrete integer matrix `Phi_q` whose
rows are indexed by `(t,j,r)` and columns by `(s,m,k)`.  Its coefficient norm
and pseudoinverse leverage are well-typed on that T2 coefficient source.

The Q_h/E_h packet instead supplies

```text
e_T:Lambda_T -> direct_sum_h Poly_(<B),               (4.1)
```

followed by evaluation at selected relation primes.  No current theorem
defines a parameter assignment and based map

```text
J_E: B_E or Y_I^bd -> F_T2,N                         (4.2)
```

that intertwines (1.2) with the T2 evaluation rows.  The symbols `h`, `B`
and "boundary" occurring in both constructions do not define (4.2).
Therefore `J_E^T G_T2 J_E` is not presently an expression in the project.

This is the **first cross-object typed map failure**.

### 4.2 Local 45-dimensional seven-layer Gram

`T2-SEVEN-LAYER-INTEGRAL-LATTICE-BUNDLE-AUDIT.md` supplies a genuine positive
Gram on each transported 45-dimensional fibre
`Lambda45_(j,m)`.  It is a local same-object theorem, but there is no map from
`Y_I^bd` to that fibre.

Even a hypothetical injection into one fibre can cover at most 45 independent
boundary directions.  Whenever `r-A>45`, one local fibre is dimensionally
insufficient.  A growing assembled chain may have enough capacity, but the
current local theorem alone does not.  For example, the admissible arithmetic
rank formula at `(A,B,T)=(9,9,18)` gives `r-A=73`.

### 4.3 Adjacent-window and finite-chain assembly

`T2-WEIGHTED-ASSEMBLY-ADJACENT-WINDOW.md` constructs an exact positive Gram

```text
G_F=A_n^T G_W A_n+K
```

on an abstract cap/residual/kernel source.  This resolves the formal issue of
assembling local Grams, but its own scope statement says that the actual
coefficient-to-state maps at the caps and central defect are not identified
with that source decomposition.

Hence it does not supply (4.2), (3.1), or an identification of the assembled
energy with Roy smallness of `E_h(P)`.  Granting the boundary-to-assembly map
would still leave the internal T2 requirement of an actual stabilized-source
Gram and complete cap-to-bottom energy.

### 4.4 Exact order of failures

Starting from the Q_h/E_h packet, the failures occur in this order:

```text
1. no based map from B_E or Y_I^bd to a T2 source;
2. no intertwining of boundary evaluation with T2 readout;
3. no global G_T2 on the actual stabilized source;
4. no proof that its energy is a Roy analytic bound for theta_I(P_j);
5. no subcritical coercivity on all essential r-A boundary directions;
6. no same-minor determinant and once-paid adelic owner ledger.
```

The first item already prevents a pullback.  The later items explain why an
arbitrary coordinate identification would not solve the analytic problem.

## 5. Smallest next lemma

The next useful theorem should not attempt the full product formula.  It is:

```text
BoundaryRoyT2Realization:
  for every admissible N and one nonzero labelled minor I,
  construct H_I, theta_I, rho_I and based lattices such that

    rho_I theta_I=pi_I ev_I^E e_T,
    rank(rho_I theta_I)>=r-A,

  and prove that the covolume of theta_I on the actual Roy-short family,
  together with the quotient condition of rho_I, has logarithmic cost
  o(log det M_I).
```

If T2 is the intended provider, this lemma must also emit the explicit map
from `H_I` into the actual assembled T2 source and identify its Gram pullback.
Without the equality to the Q_h/E_h boundary readout, a T2 metric theorem is
not a supplier for the present selected-prime packet.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_qh_eh_anisotropic_roy_metric_interface.py
```

The checker verifies the exact boundary-quotient rank on representative
packets, the dimension obstruction for a single 45-dimensional fibre, and
the report's typed-interface contract.  It does not construct the missing
Roy realization.
