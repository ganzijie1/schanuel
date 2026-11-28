# T4 Newton/binomial divided-power return audit

Date: 2026-11-27

## 1. Verdict

On the literal graded T4 packet

```text
M_q z_s=3E_s,                         0<=s<r<=q+1,
lambda_tau(E_s)=tau^s,
```

the integral change from powers to falling factorials is unimodular.  It
does not remove the consecutive-node Vandermonde content: it moves that
content to the diagonal `s!`.  The matrix which is unit lower triangular is
instead the binomial matrix `binom(i,s)`.  Its basis vector

```text
B_s=(E)_s/s!
```

does not belong to the literal T4 target lattice for `s>=2`.  Adjoining all
`B_s` gives an over-lattice of exact index

```text
H_r=product_(s=0)^(r-1) s!=|det V_(0,...,r-1)|.
```

The same over-lattice is required on the source packet.  Thus a binomial or
Newton presentation can make the displayed evaluation matrix unitriangular,
but only after moving the complete Vandermonde index into the comparison with
the actual source and target lattices.  On the determinant line the return
cost is exactly unchanged.

```text
FALLING_CHANGE_ON_LITERAL_PACKET: UNIMODULAR
BINOMIAL_EVALUATION_MATRIX: UNIT_LOWER_TRIANGULAR
BINOMIAL_OVERLATTICE_INDEX: product_(s=0)^(r-1) s!
MINIMAL_COMMON_BASIS_DENOMINATOR: (r-1)!
DETERMINANT_LINE_RETURN_COST: EXACTLY_VANDERMONDE
EXISTING_T4_HASSE_OWNS_PRODUCTION_BINOMIAL_LATTICE: FALSE
DISTINGUISHED_CONSTANT_CERTIFICATE: a_q=3
NEW_RANK_R_CONSUMER: STILL_OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited or mined.

## 2. Exact basis calculation on the actual labels

Put

```text
F_s=sum_(k=0)^s s(s,k)E_k,
```

where `s(s,k)` is the signed Stirling number of the first kind.  Then
`lambda_tau(F_s)=(tau)_s`.  If `C_r` has the coefficients `s(s,k)` as its
columns, both `C_r` and its Stirling-second-kind inverse are integral
triangular matrices with diagonal one.  Therefore

```text
det C_r=1,
<F_0,...,F_(r-1)>_Z=<E_0,...,E_(r-1)>_Z.             (2.1)
```

At the consecutive nodes `tau_i=i`, let

```text
P_(i,s)=binom(i,s),       D_r=diag(0!,1!,...,(r-1)!).
```

The literal evaluation matrix satisfies

```text
V C_r=P D_r,
Lambda M_q[z_0 ... z_(r-1)]C_r=3P D_r.               (2.2)
```

Here `P` is unit lower triangular, so

```text
SNF(V)=SNF(VC_r)=diag(0!,1!,...,(r-1)!),
SNF(3VC_r)=diag(3*0!,3*1!,...,3*(r-1)!).             (2.3)
```

The checker obtains (2.2) from the literal labelled production/four-face
endpoint and the actual shifted certificate vectors, not only from an
abstract polynomial matrix.

## 3. Where the unitriangular matrix lives

Define the rational binomial basis

```text
B_s=F_s/s!.
```

Then `lambda_i(B_s)=binom(i,s)`, and hence its evaluation matrix is `P`.
But the coordinate matrix of the `B_s` in the literal `E` basis is

```text
C_r D_r^(-1),                    det=1/H_r.           (3.1)
```

Equivalently, the inclusion of the literal power lattice into the
integer-valued polynomial lattice has matrix

```text
x^k=sum_s S(k,s)s! B_s
```

and Smith form `diag(0!,1!,...,(r-1)!)`.  Consequently:

* the smallest scalar clearing all entries of (3.1) is `(r-1)!`;
* the exponent of the finite quotient is `(r-1)!`;
* the order/index of the finite quotient is `H_r=product_s s!`;
* the top exterior comparison has multiplier `H_r`, exactly the consecutive
  Vandermonde determinant.

This separates two charges which should not be conflated.  The adjugate
formula uses `det(V)` as a common denominator but is not denominator-minimal
coordinate by coordinate; `(r-1)!` is the minimal common scalar for
consecutive nodes.  Nevertheless a rank-`r` determinant certificate lives on
the top exterior line, where the exact comparison is the index `H_r`, not
merely its exponent.  Therefore Newton interpolation improves the entrywise
description but does not create a free determinant gain.

The same issue occurs on the source.  The integral falling vectors

```text
z_s^F=sum_k s(s,k)z_k
```

are a unimodular basis and map to `3F_s`.  To obtain vectors mapping to
`3B_s`, one needs `z_s^B=z_s^F/s!`.  Since the supports of the literal `z_k`
are disjoint and each has a coefficient one, `z_s^B` is not in the literal
source for `s>=2`; its exact denominator cannot cancel internally.

## 4. Constant line and simulated multiplicity

Both changes fix degree zero:

```text
F_0=B_0=E_0,        z_0^F=z_0^B=z_0.
```

Therefore the oriented constant-line intersection remains

```text
M_q(S_q) intersect Q E_0=3 Z E_0,
a_q=3.                                                   (4.1)
```

The binomial basis does not turn this rank-one integer into `3^r`.  On the
rank-`r` over-lattices the formal matrix can be written as `3I_r` and its
determinant is `3^r`.  Each of the source and target binomial over-lattices has
index `H_r` over its literal lattice, but the commuting square contains one
`H_r` comparison in the composite from the literal source to values; it must
be owned once, not twice.  This factor is exactly the Vandermonde factor in
`det(3V)`.  A rank-`r` product-formula consumer is still needed; no basis
change maps its top exterior line to the original rank-one `a_q=3`.

### Arithmetic progressions

The same conclusion is exact for arbitrary integer arithmetic nodes

```text
tau_i=a+hi,                  h!=0.
```

Use the monic integral Newton polynomials

```text
F_s^(a,h)(t)=product_(j=0)^(s-1)(t-a-hj).
```

Their change from powers is again unimodular, while

```text
F_s^(a,h)(a+hi)=h^s s! binom(i,s).                    (4.2)
```

Consequently the Smith list is

```text
(1, |h|, |h|^2 2!, ..., |h|^(r-1)(r-1)!),
```

the binomial Newton over-lattice index is

```text
|h|^binom(r,2) product_(s<r)s!
 =|det V_(a,a+h,...,a+(r-1)h)|,                       (4.3)
```

and its minimal common scalar denominator is
`|h|^(r-1)(r-1)!`.  Translation by `a` is unimodular and adds no index.
Thus changing the offset or spacing does not evade the return cost; it gives
the exact Vandermonde for that arithmetic progression.

## 5. Why the existing divided-power/Hasse conventions do not own it

Three indices in the current corpus must remain distinct.

1. In Common--Roy, `D_A=diag(a!)` is the divided-power coordinate map on the
   ambient Roy coefficient label `(a,b)`.  It multiplies the additive
   monomial coefficient by `a!`; it does not divide the T4 production label
   `s` by `s!`.
2. In the T4 Hasse--Schmidt totalization, the Hasse index is the relation-jet
   level `r`, with blocks `binom(r,b) theta^(r-b)`.  It is carried as a
   separate tensor label and does not mix production degrees.
3. The `s` in the literal T4 source label `(s,m,k)` is a Rees multiplier
   degree.  The construction explicitly does not identify it with a relation
   exponent or a Hasse level.

Hence none of the emitted integral lattices contains the elements
`z_s^F/s!` or `F_s/s!` under the same object key.  Installing them would be a
new production-direction divided-power isogeny of index `H_r`, not reuse of
an already-paid `D_A` or Hasse denominator.  Calling all three normalizations
"divided powers" would double-count a cost owned by different labels.

## 6. Height ledger

The integral Stirling changes have entry height `O(r log(r+1))`.  The Pascal
matrix and its inverse have entry height `O(r)`.  The exact lattice charges
are

```text
log((r-1)!)=Theta(r log r),
log H_r=sum_(s<r)log(s!)
       =1/2 r^2 log r-3/4 r^2+O(r log r).             (6.1)
```

For spacing `h`, add `binom(r,2)log|h|` to the determinant-line charge
and `(r-1)log|h|` to the common-denominator charge.  Constant or
polynomially growing spacing does not alter the distinction between their
power exponents.

At a finite prime `p`, the same exact owner is

```text
v_p(H_r)=sum_(j>=1) sum_(s=0)^(r-1) floor(s/p^j).     (6.2)
```

In particular `v_3(H_r)=Theta(r^2)`, whereas the genuine scalar-three part
has valuation only `r`.  The quadratic valuation is therefore the Newton
lattice index, not additional simulated multiplicity.

Thus for `r=N^(rho+o(1))`, the coordinate/common-denominator height has power
`rho`, while the determinant-line comparison has power `2rho` (both with
logarithmic factors).  The latter is exactly the consecutive-node
Vandermonde scale.  It can be cancelled once against the same lattice index,
but it cannot simultaneously be counted as extra finite-place multiplicity.
After that cancellation the genuine diagonal contribution is `3^r`, which
still lacks the legal growing-node, same-object weighted metric and rank-`r`
product-formula consumer required by Gate I.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_newton_divided_power_return_audit.py
```

The checker verifies consecutive ranks `1..7`, two nontrivial arithmetic
progressions through rank `6`, exact Stirling/Pascal identities, Smith forms,
over-lattice indices, minimal common denominators, preservation of the
constant direction, and the literal T4 endpoint identity.
