# The minimal envelope has a universal codimension-two flowbox

## 1. Conormal splitting after the envelope quotient

In the minimal-envelope branch,

```text
E=L_a x G_m^m,       dim E=m+1,
W subset E,          dim W=m-1.                              (1.1)
```

On the common smooth generic open, both embeddings `W->E->G` are regular.
Their conormal sequence is

```text
0 -> N^*_(E/G)|_W -> N^*_(W/G) -> N^*_(W/E) -> 0,           (1.2)
```

with ranks

```text
m-1,       m+1,       2.                                   (1.3)
```

### THEOREM 1.1 -- THE ACTIVE NORMAL RANK IS TWO

The radial field is tangent to `E`.  Hence its normal component annihilates
`N^*_(E/G)|_W` and factors through a nonzero section

```text
theta_E in (N^*_(W/E))^*.                                  (1.4)
```

After passing to the envelope coordinate ring as in note 188, the fixed
rank-`m-1` summand in (1.2) disappears.  The active Spencer/Koszul complex
has rank two in every arity `m`.

### Proof

The line `L_a` is scalar-invariant and the torus factor is preserved by the
radial flow, so `R` is tangent to `E`.  This proves the factorization.  If
`theta_E` vanished generically, `R` would preserve `W`, contradicting the
radial Ax--Schanuel dimension bound.  Quotienting by `I(E)` removes exactly
the first term of (1.2). QED.

Thus the normal rank `m+1` in notes 158 and 223 is not the terminal rank in
the minimal-envelope coordinate ring.  The latter is always two.

## 2. Generic formal flowbox

Let `eta` be the generic point of `W`.  The local ring `O_(E,eta)` is a
two-dimensional regular local ring with residue field `K_0(W)`.  After
divisorial saturation of `theta_E`, choose regular formal parameters
`z_1,z_2` such that

```text
W:(z_1,z_2)=0,
R(z_1)=1 mod (z_1,z_2),
R(z_2)=0 mod (z_1,z_2).                                    (2.1)
```

Characteristic-zero formal straightening improves these identities to

```text
R=partial_(z_1)                                             (2.2)
```

on the completed normal algebra, with the tangential derivation absorbed
into the coefficient field `K_0(W)`.

### THEOREM 2.1 -- LOCAL DIFFERENTIAL-POWER NORMAL FORM

At the generic point,

```text
I_R(T) completed at eta = (z_2,z_1^T).                      (2.3)
```

### Proof

Write a formal series as

```text
f=sum_(i,j>=0) a_(i,j)z_1^i z_2^j.                         (2.4)
```

The conditions `(R^qf)|_W=0` for `q<T` kill exactly
`a_(0,0),...,a_(T-1,0)`.  All terms divisible by `z_2`, and all terms
divisible by `z_1^T`, remain.  This is (2.3). QED.

The quotient is the curvilinear Gorenstein algebra

```text
K_0(W)[z_1]/(z_1^T).                                       (2.5)
```

Its terminal pairing is perfect and its shifted Koszul truncation is exact
by the graded lemma of note 224.  Hence there is no genuinely higher-arity
local terminal pairing.

## 3. The unique remaining formal transverse class

The class `z_2` in (2.3) is a formal first integral of the radial field.
It is the only local obstruction not detected by finite `z_1` jets.  In
the explicit ambient coordinates,

```text
R(x_i)=x_i,       R(y_i)=x_i y_i,
R(y_i exp(-x_i))=0.                                         (3.1)
```

On `E`, write `x_i=a_i t`.  The analytic radial quotient is therefore

```text
(t,y_1,...,y_m) |->
(y_1 exp(-a_1t),...,y_m exp(-a_mt)).                        (3.2)
```

The formal class `z_2` is an algebraic-coordinate presentation of one
transverse relation in this quotient.  If it algebraized globally, its
zero locus would be an `R`-invariant algebraic variety through the
counterexample point of dimension at most `m`, contradicting note 157.

Consequently the last minimal-envelope problem is precisely quantitative
non-algebraization of this one formal invariant; it is not an unknown
rank-`m+1` Koszul complex.

## 4. Why Bost's algebraic-leaf theorem does not close it

Bost's algebraization criterion for a formal leaf over a number field
requires finite total nonarchimedean size loss:

```text
sum_p log R_p^(-1)<infinity.                                (4.1)
```

The radial flow contains the ordinary exponential series.  At a prime
`p`, its natural convergence radius has loss

```text
log R_p^(-1)=log p/(p-1).                                  (4.2)
```

The prime sum in (4.1) therefore diverges.  Thus the hypotheses of Bost's
Theorem 3.4 on algebraic leaves are not satisfied by this exponential
flow.  Citing that theorem here would incorrectly prove algebraicity for a
formal `E`-function leaf.

### BARRIER 4.1 -- ARITHMETIC-GEVREY BOUNDARY

The remaining transverse class has arithmetic Gevrey order `-1`, whereas
Bost's finite-size algebraization criterion is of `G`-function type.  The
factorial loss must be cancelled by the terminal integral lattice, as in
the rank-two Jacobi calculation; it cannot be discarded by a general
algebraic-leaf theorem.

## 5. Revised all-arity target

### TARGET 5.1 -- TANGENTIAL TENSORING OF THE RANK-TWO TERMINAL LATTICE

Prove that, after the envelope quotient and the fixed coordinate changes,
the global finite-degree terminal lattice is

```text
(rank-two normal Jacobi/Koszul lattice)
 tensor
(unitriangular tangential Newton lattice),                  (5.1)
```

up to slopes `O_W(L log L)` independent of the number of tangential
frequency states.

The normal factor is the codimension-two model (2.3), controlled by notes
193 and 221--225.  The tangential factor should carry no Smith slope by the
arbitrary-subset pivot theorem of note 235.  Establishing (5.1) would give
the pointed maximum-slope bound in every arity and finish the remaining
minimal-envelope product formula.

### Later reduction

Note 241 constructs normalized finite-jet invariants at every algebraic
anchor and factors the Laurent-frequency substitution through tensor
Pascal and divided-power Stirling matrices.  Reverse pivots are therefore
preserved without a `T log V` height loss, while fixed algebraic diagonal
factors cost only `O_W(T+U+V)`.  This closes the tangential arithmetic part
of Target 5.1.  The remaining step is a global pointed Rees chain map from
the generic normal terminal pairing to the first-surviving anchor line;
the formal flowbox alone does not construct that map.
