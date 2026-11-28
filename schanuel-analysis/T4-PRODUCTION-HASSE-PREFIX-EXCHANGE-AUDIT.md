# T4 production-Hasse integral prefix exchange audit

Date: 2026-11-27

## 1. Verdict

There is an explicit integral, prefix-compatible alternative to multinode
Vandermonde evaluation on the literal selected packet

```text
M_q z_s=3E_s,                    0<=s<r<=q+1.
```

Let `partial_T^[k]` be divided Hasse lowering in the translated production
degree,

```text
partial_T^[k] E_s=binom(s,k)E_(s-k),
```

and let `lambda_3(E_s)=3^s`.  Stacking the single-node rows
`lambda_3 partial_T^[k]`, `0<=k<r`, gives

```text
C_r[k,s]=binom(s,k)3^(s-k).                            (1.1)
```

This is upper unitriangular and

```text
C_r(3)^(-1)=C_r(-3),
det(C_r M_q|Z_r)=3^r,
SNF(C_r M_q|Z_r)=(3,...,3).                           (1.2)
```

Thus the selected coefficient packet has a genuine integral confluent return
with no Vandermonde, factorial or localization denominator.  It is the
Taylor-translation correspondence on one node, not multinode interpolation.

This closes only the algebra on the selected packet.  The determinant `3^r`
is a new rank-`r` top-exterior certificate; it is not the old oriented
rank-one integer `a_q=3`.  Moreover the positive rows in (1.1) are not the
currently declared ordinary-jet evaluation rows of the actual endpoint.
Their Roy-smallness, arbitrary-relation descent, non-tangent conormal
totalization and weighted high-rank product-formula consumer remain open.

```text
SELECTED_HASSE_CONSUMER_C_R: UNIMODULAR
SELECTED_TOP_EXTERIOR_CERTIFICATE: 3^r_NEW_NOT_A_Q
FULL_PHI_PURE_PRODUCTION_INTERTWINER: FALSE
FULL_PHI_MIXED_HASSE_EXCHANGE: PROVED
SELECTED_PREFIX_EXCHANGE_ALGEBRA: CLOSED
IPR_4_SCALAR_PREFIX_IDENTITY_AS_STATED: OPEN
IPR_4_COMMONROY_SAME_OBJECT: OPEN
IPR_7_HIGH_RANK_PRODUCT_FORMULA_CONSUMER: OPEN
ARBITRARY_RELATION_NONTANGENT_CONORMAL_TOTALIZATION: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited or mined.

## 2. Prefix and divided-Weyl identities

Let `R E_s=E_(s+1)` be production translation.  The divided lowering
operators obey the exact integral Weyl identity

```text
partial_T^[k] R
 =R partial_T^[k]+partial_T^[k-1],                    (2.1)
```

with the last term zero for `k=0`.  More generally,

```text
partial_T^[k] R^b
 =sum_(j=0)^min(k,b) binom(b,j)
    R^(b-j) partial_T^[k-j].                          (2.2)
```

All coefficients are integral.  The matrices `C_r(3)` are nested by leading
prefix, their new diagonal entry is one, and translation by `-3` supplies an
integral inverse.  This is the exact finite-dimensional analogue of an
integral correspondence algebra: grades can be exchanged for divided jets
without solving a Vandermonde system.

Shift-only correspondences cannot do this.  Away from the top boundary,

```text
lambda_3 R^b=3^b lambda_3.
```

Therefore every row obtained from a polynomial in `R` alone is a scalar
multiple of `lambda_3` and still has rank one.  Divided lowering, not another
translation polynomial, is the essential new operator.

## 3. The exact full-`Phi_q` mixed exchange

Pure production lowering does not intertwine the full Toeplitz production
map.  Write its labels as

```text
source (s,m,k),          target (t,j,r),       u=t-s,
```

and recall

```text
Phi[(t,j,r),(s,m,k)]
 =2^(mj) binom(r,u)m^u(k)_(r-u)j^(k-r+u).             (3.1)
```

Indeed `binom(t,h)=binom(s+u,h)` contains both production and displacement
terms.  Define:

```text
A_i e_(s,m,k)=binom(s,i)e_(s-i,m,k),
M_m e_(s,m,k)=m e_(s,m,k),
J_a e_(t,j,r)=binom(r+a,a)e_(t,j,r+a),
D_h e_(t,j,r)=binom(t,h)e_(t-h,j,r).
```

Then the correct all-integral exchange is

```text
D_h Phi_q
 =sum_(i=0)^h J_(h-i) Phi_q A_i M_m^(h-i).           (3.2)
```

To prove it, form the target-degree polynomial of one source column at fixed
`(j,r)`:

```text
2^(mj) X^s Q_r(X),
Q_r(X)=sum_u binom(r,u)(mX)^u(k)_(r-u)j^(k-r+u).
```

Its divided derivatives satisfy

```text
partial_X^[a]Q_r=binom(r,a)m^a Q_(r-a).              (3.3)
```

The divided Leibniz rule applied to `X^sQ_r` is exactly (3.2).  The identity
is valid at finite cutoffs: `A_i` lowers `s`, `D_h` lowers `t`, and `J_a`
uses only ordinary-jet blocks already at or below the destination cutoff.
Terms crossing `s=0` or `r=0` vanish by the binomial convention.  No forward
high-degree collar is needed for this direction.

The checker verifies (3.2), entry by entry, for `q=1,2,3`, ordinary-jet
cutoffs `1,2,3`, three orbit modes, four Euler orders and three colours.  It
also verifies that deleting the `J_a` displacement terms makes the identity
false already at the first nontrivial cutoff.

Equation (3.2) extends formally after tensoring with a static conormal role
block independent of `s,t,r`.  It does not yet extend to the complete
arbitrary-relation endpoint: a non-tangent derivation differentiates relation
coefficients, and the signed four-face totalization has returned cells on
which `J_a`, `A_i` and the relation Hasse operators must be combined.  No
typed all-face operator or augmented null-homotopy is asserted here.

## 4. What the confluent matrix does and does not certify

On the selected packet, define the rank-`r` output lattice with basis indexed
by Hasse order.  Equations (1.1)--(1.2) give a based integral map

```text
Z_r --M_q--> Y_r --C_r(3)--> H_r
```

whose top exterior value is `3^r`.  Because `C_r` is unimodular, this value
contains no interpolation index.  The constant is preserved:

```text
C_r E_0=e_0,       C_r^(-1)e_0=E_0.
```

Nevertheless this cannot be relabelled as `a_q^r`.  The existing certificate
is the intersection with the single constant line and remains

```text
M_q(S_q) intersect Q E_0=3 Z E_0,
a_q=3.                                                   (4.1)
```

The new object is `det(H_r)`, not that line.  A product formula must consume
this exact determinant before any projection to `lambda_3`; otherwise its
top exterior power again vanishes.

Nor does (3.2) itself create enhanced finite valuation.  It transports the
already present diagonal factors `3`; all exchange coefficients are ordinary
integers and the translation determinant is one.  Unlike the RH prefix
identity, there is not yet a coefficient theorem supplying valuation beyond
the explicit exchange price.  More strictly, IPR-4 as stated is not closed:
(3.2) is a sum of mixed branches, not an identity

```text
Z_(v,b) K^[b]=3^P K^[b] y_v
```

for a composable prefix, one input correspondence and one explicit scalar
price.  What is closed is the integral selected-prefix exchange algebra from
which such an identity might be built.  The scalar prefix theorem and the
same-object Common--Roy IPR-4 both remain open.

## 5. Analytic smallness and Cauchy cost

For a coefficient polynomial `F(T)=sum_s y_sT^s`, the `k`-th output of
`C_r(3)` is exactly

```text
F^[k](3)=F^(k)(3)/k!.
```

If the Waldschmidt small-disc estimate applied to this exact `F` on a unit
disc about `3`, Cauchy's inequality would give

```text
|F^[k](3)|<=sup_disc |F|,                             (5.1)
```

and even the ordinary-derivative convention would lose only `log(k!)`.
For `k<r<=N^(rho+o(1))` with `rho<=s0=32/25`, that loss is
`O(N^rho log N)=o(N^u)` whenever `rho<u=27/20`.  Matrix entries and inverse
entries of `C_r(+-3)` have logarithmic height `O(r)`, also subcritical for
such `rho`.

But premise (5.1) is not currently typed on the emitted residual endpoint.
The actual declared evaluation row at ordinary jet zero is the first row of
`C_r`; for `k>0`, `lambda_3 partial_T^[k]` is supported on the
ordinary-jet-zero coefficient block.  The declared positive ordinary-jet
row is instead supported on the separate target labels `(t,j,k)`.  Their
supports are disjoint in the literal endpoint, and on the selected packet the
declared positive ordinary-jet row is zero while the Hasse row is nonzero.

The raw Waldschmidt/Cauchy theorem can absorb derivatives up to
`O(N^s0)` and polynomial-height combinations.  To use it here one still must
prove an evaluation-preserving based attachment identifying the rows in
(1.1) with Hasse derivatives of the same raw Roy-small holomorphic function.
This is a strengthening of the currently open `H_change`/augmented endpoint
comparison.  Without it, Cauchy estimates for a raw function cannot be
assigned to an abstract coefficient row merely because both are called
Hasse derivatives.

There is a second analytic gap: the structural vectors `z_s` establish the
integer matrix `3I_r`; they are not by that fact `r` independent Roy-small
auxiliary vectors.  A determinant smallness estimate must be emitted on the
same `r` columns and same `C_r` rows.  Entrywise smallness of one selected
auxiliary polynomial does not automatically provide that alternating
family.

## 6. Arbitrary relations and the IPR boundary

For a relation ideal stable under the Roy derivation, relation Hasse
prolongation introduces coefficient derivatives and non-tangent conormal
returns.  Formula (3.2) handles the raw production Toeplitz factor only.  A
full provider must totalize it with:

1. the relation-resolution Hasse differential;
2. the Spencer and four signed boundary faces;
3. the saturation/clearing map at exceptional primes;
4. an augmentation fixing the primitive constant;
5. the same weighted `T2/Gamma^2` Gram and transverse complement.

Until that typed totalization is constructed, the RH-style fields have the
following exact status:

```text
selected E_s/z_s exchange algebra:   integral confluent identity proved;
raw full Phi_q exchange algebra:     mixed exchange (3.2) proved;
IPR-4 scalar prefix identity:        open;
IPR-4 on arbitrary-relation endpoint: open;
IPR-4 returned CommonRoy integer:    open, new determinant not old a_q;
IPR-7 high-rank analytic consumer:   open;
weighted/product-formula budget:     open.
```

This is concrete progress over the multinode route: the Vandermonde return
is no longer an algebraic necessity.  The bottleneck moves to a precise
analytic and homological statement, namely that the production Hasse rows
survive arbitrary-relation totalization and are the same Roy-small rows
consumed by a high-rank weighted product formula.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_production_hasse_prefix_exchange.py
```

The checker reconstructs the literal endpoint through rank seven, verifies
the unimodular confluent matrices and their inverses, checks their Smith
forms and support mismatch with ordinary jets, proves the divided-Weyl
identity, and tests the full mixed exchange (3.2) on nine finite production
packets.
