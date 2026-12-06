# Modular Wronskians and cyclic frequency anchors

## 1. The modular spectral packet

Use the weight-`12B` forms of note 78

```text
F_v=Delta^B J^(B-v)=Delta^v E_4^(3(B-v)),
0<=v<B,                                           (1.1)
```

and the modular spectral operator `V` satisfying

```text
V F_v=vF_v.                                      (1.2)
```

### THEOREM 1.1 -- MODULAR SPECTRAL WRONSKIAN

The `V`-Wronskian is

```text
det(V^k F_v)_(0<=k,v<B)
 =product_v F_v product_(0<=i<j<B)(j-i)          (1.3)
 =Delta^(B(B-1)/2)
  E_4^(3B(B+1)/2)
  product_(i<j)(j-i).                            (1.4)
```

It is nonzero at every finite modular point with `J` nonzero, in particular
at `J=2` and `J=3`.

### Proof

By (1.2), the matrix entry is `v^kF_v`.  Factoring `F_v` from column `v`
leaves the ordinary Vandermonde determinant, proving (1.3).  Summing the
exponents in (1.1) gives (1.4).  On the upper half-plane `Delta` has no
zero; finite nonzero `J=E_4^3/Delta` also forces `E_4` nonzero.

## 2. Cyclicity of the transported anchor

For `rho!=0`, let the frequency anchor be

```text
Lambda_rho(F_v)=rho^v.                           (2.1)
```

This is the binomial anchor transported in note 79; `rho=1/2,1/3`
correspond to the algebraic Hauptmodul evaluations `J=2,3`.

### THEOREM 2.1 -- CYCLIC ANCHOR FUNCTIONAL

The functionals

```text
Lambda_rho, Lambda_rho V,...,Lambda_rho V^(B-1) (2.2)
```

form a basis of the dual frequency packet.  Explicitly,

```text
det(Lambda_rho(V^kF_v))
 =rho^(B(B-1)/2) product_(i<j)(j-i) !=0.         (2.3)
```

### Proof

The matrix is `(v^k rho^v)`.  Factor `rho^v` from column `v` and use the
Vandermonde determinant.

The tensor product of the `rho_1` and `rho_2` packets is cyclic for the two
commuting spectral operators.  Hence the pair `(rho_1,rho_2)=(1/2,1/3)`
has no frequency-primary blind subspace.

## 3. Jordan thickening

For the generalized packet

```text
F_v L^r/r!,       0<=r<R,                        (3.1)
```

the corresponding matrix of `V`-jets is a confluent Vandermonde.  Its
determinant is a nonzero product of powers of `F_v`, factorials, and
`(j-i)`.  Therefore polynomial Jordan thickening introduces no new blind
frequency direction at either anchor.  This is the modular form of the
Weyl--Appell perfectness theorem from notes 62 and 76.

## 4. The exact remaining covariance lemma

Theorem 2.1 does not use the false source-module stability ruled out in
note 77.  It gives the following narrower route.

### TARGET TERMINAL-SPECTRAL-COVARIANCE

Let `K_term` be the constant summand of the last nonsaturated angular
kernel bundle.  Show that its lowest-weight projection has a finite
filtration whose associated graded pieces are invariant under the two
commuting frequency spectral operators `V_1,V_2`, and that every nonzero
graded piece contains a full primary line.

Then cyclicity (2.3) implies

```text
Lambda_(1/2,1/3)(pi_00(K_term)) !=0,             (4.1)
```

which is the pointed anchor survival required for `log(2)log(3)`.

This target is weaker than asking the terminal row space to be a module
over the four source multiplications.  The chain equivalence of note 94
already makes the boundary complex covariant under `(Q,X)`; what remains is
to pass that covariance through the finite-source crossing and the
lowest-weight projection.

Note 99 supplies an exact additional symmetry: its Krawtchouk involution
transports the centered anchor `(-1/2,-2/3)` to positive evaluation at
`(1,2)`, equivalently to `(J_1,J_2)=(2,3)`.  In the binomial spectral basis
this functional has weights `2^k3^l`, all positive.  Thus the remaining
pointed statement can be attacked as a positive weighted sum of
complementary minors of the same Bessel--Motzkin network used for terminal
saturation.

## 5. Saturation interface

At the last nonsaturated order, note 94 and the cohomology sequence give

```text
K=O^c direct_sum O(-1)^(R-c),       c=M^2-G_L(T). (5.1)
```

The next coefficient map must inject the constant factor `O^c` into the
new central-interval section space.  `TERMINAL-SPECTRAL-COVARIANCE` would
identify this injection with a submatrix of the confluent Krylov matrix in
Sections 2--3.  Its nonzero determinant would simultaneously prove finite
source saturation and pointed survival.

Thus the remaining one-center gate has become a finite spectral-covariance
comparison, not a new zero estimate for the complete analytic family.
