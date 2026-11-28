# Simulated multiplicity by multilevel theta return

Date: 2026-11-27

## 1. Correction of terminology

The useful mechanism in the RH theta chain is not an increase of the order of
one zero and not automorphic representation multiplicity.  It is a
**simulated multiplicity**: independent alternating/divisibility conditions
live on successive quotients, their determinant-line valuations add, and an
exact return identity transports every quotient contribution to one terminal
integer certificate.

This distinction matters for Schanuel.  A fixed jet space may have a hard
ceiling on the order detectable at one point.  A growing family of independent
quotients can have unbounded total determinant valuation without increasing
the order of any one ordinary derivative.

## 2. Filtered simulated-multiplicity theorem

Let `O` be a DVR with uniformizer `pi`, fraction field `K`, and valuation
`v`.  For a scale `N`, suppose the following data are supplied.

1. `Lambda_N` is a based integral endpoint lattice with a primitive constant
   vector `E_N`.  A based endpoint map `Phi_N:C_N->Lambda_N` has a rank-one
   constant quotient and

       im(Phi_N) intersect K E_N = a_N O E_N,

   where `a_N>0` is the oriented integer certificate.
2. The nonconstant determinant-line object `V_N` has a saturated filtration

       V_N=F^0 superset F^1 superset ... superset F^m=0

   with free quotients `Q_j=F^(j-1)/F^j`.  The determinant-line isomorphism
   `det(V_N)=tensor_j det(Q_j)` is fixed by the declared bases.
3. On `Q_j`, an alternating symbol `omega_j` and a returned packet induce a
   square map `T_j`.  A termwise factorial/phase computation proves

       v(det T_j) >= G_j-C_j-D_j-X_j.                 (2.1)

   Here `G_j` is raw divisibility, `C_j` is the collision/capacity loss,
   `D_j` is the local formal-phase denominator loss, and `X_j` is the exact
   exchange price.  Repeated directions vanish inside `omega_j`.
4. The symbols are independent in the strict sense that they are the
   symbols on the distinct associated-graded quotients `Q_j`.  Equivalently,
   in a filtration-adapted basis the returned map is block triangular with
   diagonal blocks `T_j`.  Mere linear independence of scalar functionals is
   not enough.
5. There are exact based return maps to the same endpoint.  They fix `E_N`,
   intertwine the selected relation, production/four-face labels and
   evaluation, and preserve the oriented ideal `a_N O E_N`.  Any clearing
   factor belongs to one declared global return denominator `d_N`; it is not
   silently multiplied once per quotient.

Then the global returned determinant satisfies

    v(det T_N) = sum_j v(det T_j)
      >= sum_j (G_j-C_j-D_j-X_j).                     (2.2)

After adjoining the constant line, the same endpoint still has certificate
`a_N`; it does not acquire `a_N^m`.  If `S_N`, `H_N` and `A_N` denote,
respectively, the one global Smith/saturation cost, the one terminal
weighted-Gram/height cost and the one initial enhancement allowance, the
product-formula exponent available from this provider is

    M_N = sum_j (G_j-C_j-D_j-X_j)
          - S_N - H_N - v(d_N) - A_N.                 (2.3)

Thus `M_N` is a genuine contradiction margin only if every object in (2.3)
is computed on, or mapped with controlled based height to, the literal
Common--Roy consumer.

### Direct common-integer corollary

There is a sharper finite-place conclusion when the return really lands on
the same Common--Roy positive integer.  Assume `a_N | D_fin(N)`.  Let
`P_N` be a finite set of rational primes.  For each `p in P_N`, first prove a
**cumulative** same-prime estimate

    G_(p,N) = sum_j (G_(p,j)-C_(p,j)-D_(p,j)-X_(p,j))

and an exact returned identity on the common integer satisfying

    v_p(c_(p,N) a_N) >= G_(p,N).                       (2.4)

The return factor `c_(p,N)` may be rational; its normalized `p`-adic
valuation includes all genuine clearing and exchange factors used at that
prime.  Put

    r_(p,N)=max(G_(p,N)-v_p(c_(p,N)),0).

Then

    r_(p,N) <= v_p(a_N)

for every `p`, and therefore

    sum_(p in P_N) r_(p,N) log p
      <= log a_N <= log D_fin(N).                      (2.5)

Equivalently, the integer `prod_p p^r_(p,N)` divides `a_N`.  Hence the strict
inequality

    sum_p r_(p,N) log p > log D_fin(N)                 (2.6)

is already a contradiction.  It never interprets the number of theta levels
as an ordinary jet order.

The quantifiers in (2.4) are essential.  At one fixed prime, separate facts
`v_p(c_j a_N)>=g_j` imply only the maximum of the corrected `g_j`, not their
sum.  Summation over levels is legal only after the filtered determinant
theorem or an exact prefix identity has produced the single cumulative
inequality (2.4).  Across distinct primes, the corrected exponents add
automatically because they are valuations of the same positive integer
`a_N`.  The bound `a_N|D_fin` and its Smith/saturation cost are used once.
Likewise `c_(p,N)` is charged once per prime after combining all genuine
layer factors; copying one global return denominator into every level is
forbidden.

### Proof

In a filtration-adapted basis the global return is block triangular.  Its
determinant is the product of the diagonal determinants, proving (2.2).
This is the determinant-line version of accumulating independent vanishing
conditions.  Alternation prevents reuse of a direction within a block, and
the associated-graded decomposition prevents reuse between blocks.

Every return map fixes the primitive constant line and its orientation.
Therefore it carries `im(Phi_N) intersect K E_N` to the same ideal, so the
positive generator remains `a_N`.  Smith content, terminal Gram comparison
and global denominator clearing are invariants of the totalized returned
endpoint and are consequently charged once.  The local phase, collision and
exchange terms occur in the proof of (2.1), so they are charged layer by
layer.  This gives (2.3).

## 3. Cost ownership rule

| Cost | Owner | Permitted charge |
|---|---|---|
| factorial versus nonintegral theta phase | one quotient `Q_j` | once in that layer |
| determinant collision/capacity and digit loss | one alternating symbol `omega_j` | once in that layer |
| Hecke/intertwining exchange price | exact prefix identity | once in the layer where used |
| chain norm factor | actual lift step | once per actual factor, or once through an equal global chain Gram, never both |
| initial enhancement allowance | common source lattice | once globally |
| endpoint Smith/saturation content | totalized endpoint matrix | once globally |
| return denominator | one cleared based comparison `d_N` | once through its actual valuation; not a product of identical copies |
| terminal weighted Gram/leverage | literal Common--Roy endpoint | once globally |
| constant certificate `a_N` | oriented rank-one quotient | retained once; never replaced by `a_N^m` |

If levels use genuinely different denominators or norm factors, their actual
valuations must of course be summed.  The rule forbids double counting the
same totalized invariant; it does not erase real layerwise costs.

## 4. Finite exact model

`computations/check_simulated_multiplicity_theta_provider.py` constructs a
five-dimensional nonconstant lattice with quotient ranks `(2,1,2)` at
`pi=5`.  The three diagonal determinant valuations are `(3,3,3)`, while no
matrix entry has valuation above three.  A block-lower-triangular coupling
therefore has global determinant valuation nine: the gain is distributed,
not a ninth-order scalar zero.

Adjoining a primitive constant line gives an integral endpoint matrix with

    im(Phi) intersect Q E = 3 Z E.

Several nontrivial unimodular filtration-preserving return shears fix `E`.
The checker proves exactly that they preserve the determinant valuation,
the constant image ideal and the oriented generator `a=3`.  It also checks a
ledger in which local collision/phase/exchange losses are summed by layer
and each global Smith, terminal-Gram and return-clearing cost occurs once.
Finally it checks (2.5) by exact integer divisibility for a multiprime sample
and verifies that replacing a cumulative same-prime exponent by separate
layer inequalities would justify only their maximum.

This model verifies the algebraic theorem and the accounting discipline.  It
is not evidence that the required Schanuel theta kernels exist.

## 5. Does this bypass the jet-multiplicity ceiling?

**Abstractly, yes.**  It bypasses a ceiling caused by asking one fixed jet at
one point to have ever larger order: the total gain can instead grow through
new saturated quotients `Q_j`, each with bounded local order.  This is the
precise content of “theta lifting simulates multiplicity.”

**For the present Schanuel proof, not yet.**  Current Common--Roy/Gate I data
do not supply the hypotheses that make the abstraction active.  In
particular, the following suppliers remain open:

1. an actual theta or theta-like kernel attached to every hypothetical
   exponential relation, with a Dwork phase normal form;
2. actual growing quotient packets and alternating symbols detecting that
   relation's rank defect, with an all-window independence/capacity theorem;
3. active nonvanishing for every prefix of the actual orbit (a chain Gram or
   an equivalent theorem), rather than dimension counting;
4. exact prefix intertwining identities and their local gain/collision/
   denominator ledgers;
5. a label-preserving return to the actual `a_N` endpoint, including the
   filtered triangular leakage, Spencer and four-face totalization;
6. a based comparison with the actual T2/Gamma-square weighted metric and a
   positive transverse complement;
7. a final proof that (2.3), on that same object, is strictly positive after
   the Roy/product-formula budget.

If the stronger hypotheses of the common-integer corollary hold, item 7 can
instead be closed directly by (2.6).  The present obstruction is still the
actual cumulative return identity (2.4), not the elementary inequality
(2.5).

Consequently the theorem changes the target: one need not surpass the true
single-jet multiplicity ceiling.  One must construct unbounded independent
associated-graded theta packets with a common return.  Until those suppliers
exist, `Gate I` remains open and Schanuel's conjecture is not proved.

## 6. Status

```text
SIMULATED_MULTIPLICITY_ABSTRACT_THEOREM: PROVED
FINITE_FILTERED_MODEL: VERIFIED
SINGLE_JET_CEILING_BYPASS: CONDITIONAL
ACTUAL_SCHANUEL_THETA_KERNEL: OPEN
ACTUAL_ALL_WINDOW_INDEPENDENT_QUOTIENTS: OPEN
SAME_OBJECT_A_N_RETURN: OPEN
WEIGHTED_COMMONROY_CONSUMER: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited or mined here.
