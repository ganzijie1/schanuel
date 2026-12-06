# The Cayley-symmetric cone gauge

## 1. Tanh as a post-gauge Möbius transform

Let

```text
F(A)=exp(A)-1,
theta(U)=2U/(U+2),
W(A)=2tanh(A/2).                                (1.1)
```

### THEOREM 1.1 -- CAYLEY-EXPONENTIAL-IDENTITY

There is an exact identity

```text
W(A)=theta(F(A)).                                (1.2)
```

Both `F` and `W` have linear coefficient one, while

```text
W(A)=A-A^3/12+A^5/120-17A^7/20160+... .        (1.3)
```

### Proof

Put `E=exp(A)`.  Then

```text
theta(F(A))=2(E-1)/(E+1)=2tanh(A/2).            (1.4)
```

The remaining assertions follow by Taylor expansion.

## 2. An exact automorphism of the completed cone

Work in

```text
Rhat=K[[A,B,C]]/(AC-B^2).                        (2.1)
```

Define the lower tanh gauge

```text
Psi_-(A)=W(A),
Psi_-(B)=B sqrt(W(A)/A),
Psi_-(C)=C.                                     (2.2)
```

Define `Psi_+` by reflecting `A` and `C`.

### THEOREM 2.1 -- TANH-CONE-AUTOMORPHISM

The maps `Psi_-` and `Psi_+` are continuous filtered automorphisms of
`Rhat`, with identity associated graded.  Moreover

```text
Psi_-=Theta_- o Phi_-,                           (2.3)
```

where `Phi_-` is the exponential cone gauge of note 88 and

```text
Theta_-(A)=theta(A),
Theta_-(B)=B sqrt(theta(A)/A),
Theta_-(C)=C.                                   (2.4)
```

### Proof

Equation (2.2) preserves the cone relation because

```text
Psi_-(A)Psi_-(C)=W(A)C
 =B^2 W(A)/A=Psi_-(B)^2.                         (2.5)
```

Since `W(A)=A+O(A^3)`, formal substitution is invertible and the square-root
factor is a unit.  This proves the automorphism and associated-graded
claims.  Equation (2.3) is Theorem 1.1 applied to the `A` coordinate; the
`B` factors then agree by (2.5).

## 3. Compatibility with the existing chain equivalence

On the Veronese cover `A=x^2,B=xy,C=y^2`, put

```text
kappa(x)=sqrt(2tanh(x^2/2)).                    (3.1)
```

The two gauges lift to

```text
K_-(x,y)=(kappa(x),y),
K_+(x,y)=(x,kappa(y)),                           (3.2)
```

and their exact overlap is

```text
K_+^(-1)K_-(x,y)
 =(kappa(x),kappa^(-1)(y)).                     (3.3)
```

Because `Theta_+` and `Theta_-` are filtered cone automorphisms, the proof
of Theorem 2.1 in note 94 applies verbatim after conjugation: they carry the
rectangle regular sequence to a regular sequence with the same initial
forms, preserve the parity-split Koszul resolution and odd Veronese matrix
factorization, and act finitely on every radial truncation.

### COROLLARY 3.1 -- TANH-CHAIN-EQUIVALENCE

The tanh terminal normal form of note 120 is linked to the original
coefficient complex by an exact filtered chain equivalence on both cone
charts and their overlap.  Therefore Reduction 3.1 of note 120 does not
require a new invariance assumption about the selected row set.

## 4. Delayed overlap symbol

Exact expansion gives

```text
kappa(x)=x-x^5/24+19x^9/5760+O(x^13),
kappa^(-1)(x)=x+x^5/24+31x^9/5760+O(x^13).      (4.1)
```

Thus the tanh lower-to-upper transition is the identity through cover
degree four.  Its first infinitesimal symbol is proportional to

```text
-x^5 partial_x+y^5 partial_y,                   (4.2)
```

which raises cover degree by four.  In the old exponential gauge the first
symbol raised degree by two (note 89).  The Cayley-symmetric normalization
has absorbed that first transition into the local chart coordinates.

The script `tools/derive-tanh-cone-transition.py` computes (1.3), (4.1),
and verifies the inverse composition exactly to any requested truncation.

### TARGET TANH-TRANSITION-HOMOLOGY

Conjugate the finite rectangle Koszul differential explicitly by `Theta_+`
and `Theta_-`, then compute the homology action of (3.3).  Determine whether
the delayed degree-four symbol makes the terminal quota map block
unitriangular on the simplex chambers of note 122.

## 5. Exact mod-four splitting and first residue

Let `v_T(x)partial_x` be the iterative logarithm of `kappa`.  Since

```text
kappa(ix)=i kappa(x),                            (5.1)
```

uniqueness of the iterative logarithm gives

```text
v_T(ix)=i v_T(x).                                (5.2)
```

### THEOREM 5.1 -- TANH-MOD-FOUR-TRANSITION

The generator has the form

```text
v_T(x)=sum_(j>=1) c_j x^(4j+1),                 (5.3)
c_1=-1/24,       c_2=-1/960.                    (5.4)
```

Consequently the lifted Koszul transition preserves cover degree modulo
four.  Its first chain derivation is

```text
D_1=(-x^5 partial_x+y^5 partial_y)/24,
D_1(e_x)=-(L+1)x^4e_x/24,
D_1(e_y)= (L+1)y^4e_y/24.                       (5.5)
```

For `L>=5`, its degree-one residue satisfies

```text
ker(D_1:(A_L)_1 -> (A_L)_5)=0,
coker(D_1:(A_L)_1 -> (A_L)_5)
 =span{x^4y,x^3y^2,x^2y^3,xy^4}.                (5.6)
```

### Proof

Equation (5.1) follows by squaring both sides and using oddness of `tanh`,
with the branch fixed by the linear term.  Formal-flow uniqueness proves
(5.2), which forces the support (5.3).  The exact composition-matrix
logarithm computed by the checker gives (5.4), hence (5.5).  In degrees at
most five the rectangle cutoff is absent for `L>=5`; (5.5) sends `x,y` to
nonzero multiples of `x^5,y^5`.  The four mixed degree-five monomials give
the stated cokernel.

The four-state residue in (5.6) replaces the first two-state residue of the
old exponential gauge.  Since the two gauges are chain-conjugate, the
missing lower-degree contribution has been absorbed into the local Cayley
chart differentials rather than lost.  The mod-four splitting is the
candidate block structure for the terminal simplex LGV map.
