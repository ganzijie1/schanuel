# Mu4 Koszul and Gorenstein resolution of the finite A3 truncation

## 1. Cyclic-quotient normalization

Adjoin a primitive fourth root `i` to `O`.  This is an unramified quadratic
extension at three.  Let

```text
B=O'[ [a,b] ],
sigma(a)=i a,       sigma(b)=i^(-1)b.           (1.1)
```

Then

```text
B^(mu_4)=O'[[a^4,b^4,ab]]
        =O'[[U,V,eta]]/(UV-eta^4).              (1.2)
```

The four character modules are

```text
M_j={f in B:sigma(f)=i^j f},       j mod 4.     (1.3)
```

Here `M_0=R_4`, and `M_j` represents the class `I_j` of note 143.  Descent
from `O'` to `O` is faithful, so exactness may be checked after this
unramified extension.

## 2. Equivariant finite rectangle

For arbitrary positive integers `P,Q`, put

```text
A_(P,Q)=B/(a^P,b^Q).                            (2.1)
```

The regular sequence has its ordinary Koszul resolution

```text
0 -> B --(-b^Q,a^P)--> B^2 --(a^P,b^Q)--> B
  -> A_(P,Q) ->0.                               (2.2)
```

Give the two Koszul generators the inverse characters of `a^P` and `b^Q`.
Then every arrow is `mu_4`-equivariant.

### THEOREM 2.1 -- FOUR-CHARACTER KOSZUL EXACTNESS

Every character projection of (2.2) is an exact complex of `R_4`-modules.
Each term is a direct sum of shifts of the four MCM modules `M_j`; replacing
the three nonfree modules by the matrix factorizations of note 143 gives an
explicit free `R_4`-resolution.

### Proof

Because four is invertible in `O'`, the character idempotents

```text
e_j=(1/4) sum_(h=0)^3 i^(-jh) sigma^h           (2.3)
```

are exact projections.  Applying them to the exact complex (2.2) preserves
exactness.  The decomposition `B=direct_sum_j M_j` identifies every term,
and the matrix-factorization splice is exact by note 143.

### COROLLARY 2.2 -- NO EXTRA A3 VERTEX HOMOLOGY

Finite rectangular truncation creates only the two Koszul relations and the
three known periodic MCM resolutions.  There is no additional finite-length
homology supported at the `A_3` vertex.

This proves the untruncated algebraic part of `FINITE A3 TRUNCATION
EXACTNESS`; any remaining homology must come from the nonrectangular
terminal row selection, not from the singularity or frequency cutoff.

## 3. Four-character Gorenstein duality

The socle of (2.1) is

```text
a^(P-1)b^(Q-1).                                 (3.1)
```

Define

```text
<f,g>=[a^(P-1)b^(Q-1)](fg).                     (3.2)
```

### THEOREM 3.1 -- RESIDUE-REFLECTED PERFECT PAIRING

The pairing (3.2) is perfect.  If

```text
sigma_0=P-Q mod 4,                              (3.3)
```

then it pairs the character component `j` perfectly with

```text
sigma_0-j mod 4.                                (3.4)
```

### Proof

Every rectangle monomial `a^p b^q` has the unique complement
`a^(P-1-p)b^(Q-1-q)`.  Their characters add to the character of the socle,
which is `P-Q mod 4`.  This proves both perfection and (3.4).

The Koszul resolution (2.2) is self-dual under this pairing, so the two
ends of every truncated `A_3` periodic string have complementary residue
classes.

## 4. Relation with the Cartier flags

The Bernstein complement spaces `E_d^i` of note 142 carry residue labels
compatible with finite pieces of character modules after a choice of
semi-invariant normalization.  Lemma 2.1 there writes the leading source as
a Ferrers sum of tensor products of these pieces.  However, multiplication
by the invariant `eta=ab` preserves the `mu_4` character, whereas it shifts
the power-residue basis `1,eta,eta^2,eta^3` over `O[[U,V]]`.  Therefore
Theorem 2.1 proves exactness of the character-projected rectangle Koszul
complex, but does not by itself identify the amplitude Bockstein arrows
with maps between the `M_i`; that is `RESIDUE-TO-MCM COMPARISON` in note
173.

The remaining comparison is therefore sharply localized:

### TARGET TERMINAL-ROW A3 COMPARISON

Show that the selected terminal coefficient functionals form a filtered
deformation of the character-projected Gorenstein dual basis (3.2).  Its
associated graded statement is Theorem 4.1 of note 142.  If the deformation
has unit triangular diagonal, Theorems 2.1 and 3.1 imply that no finite
periodic string can close and the full terminal determinant is nonzero for
every `L`.
