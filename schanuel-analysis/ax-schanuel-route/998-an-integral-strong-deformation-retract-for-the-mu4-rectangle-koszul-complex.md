# An integral strong deformation retract for the mu4 rectangle Koszul complex

Status: THEOREM for every rectangle size and every character component;
REDUCTION for the terminal A3/Appell comparison.

## 1. The rectangle complex

Let `R` be any commutative coefficient ring and put `B=R[a,b]` (the same
formula works coefficientwise for formal power series).  For `P,Q>=1`,
consider the Koszul complex

```text
C_2=B e_ab --d_2--> C_1=B e_a direct_sum B e_b --d_1--> C_0=B,
d_1(f e_a+g e_b)=a^P f+b^Q g,
d_2(h e_ab)=-b^Q h e_a+a^P h e_b.                       (1.1)
```

Its degree-zero homology is the rectangle

```text
A=B/(a^P,b^Q),                                            (1.2)
```

with monomial representatives `a^i b^j`, `0<=i<P`,
`0<=j<Q`.

## 2. Ordered monomial division

Let `pi:C_0->A` retain precisely the rectangle monomials and let `i:A->C_0`
be their standard inclusion.  Define `h_0:C_0->C_1` on monomials by

```text
h_0(a^i b^j)=
  a^(i-P)b^j e_a,                 if i>=P,
  a^i b^(j-Q) e_b,                if i<P and j>=Q,
  0,                              if i<P and j<Q.          (2.1)
```

Define `h_1:C_1->C_2` by

```text
h_1(a^i b^j e_a)=0,
h_1(a^i b^j e_b)=
  a^(i-P)b^j e_ab,                if i>=P,
  0,                              if i<P.                  (2.2)
```

The priority given to `a^P` in (2.1) is essential: (2.2) is the correction
for the overlap `(a^P) intersect (b^Q)`.

### THEOREM 2.1 -- INTEGRAL RECTANGLE CONTRACTION

The maps `(i,pi,h_0,h_1)` satisfy

```text
d_1 h_0=1-i pi                         on C_0,
h_0 d_1+d_2 h_1=1                      on C_1,
h_1 d_2=1                              on C_2,             (2.3)
```

as well as

```text
pi i=1,       pi h=0,       h i=0,       h^2=0.           (2.4)
```

Thus (1.1) is an integral strong deformation retract onto `A`, and every
matrix coefficient of the retract is `0`, `1`, or `-1`.

### Proof

For a monomial outside the rectangle, (2.1) divides it by the first
available member of the ordered regular sequence; applying `d_1` restores
the monomial.  This proves the first identity.

For an `e_a` monomial, multiplication by `a^P` forces the first case of
(2.1), so `h_0d_1` is already the identity.  For `a^i b^j e_b` with
`i<P`, the second case of (2.1) gives the identity.  If `i>=P`, then

```text
h_0d_1(a^i b^j e_b)=a^(i-P)b^(j+Q)e_a,
d_2h_1(a^i b^j e_b)
 =-a^(i-P)b^(j+Q)e_a+a^i b^j e_b,                         (2.5)
```

so the unwanted overlap term cancels.  This proves the middle identity.
Finally, the `e_b` component of `d_2(a^i b^j e_ab)` is
`a^(i+P)b^j e_b`, and (2.2) sends it back to the original `e_ab` monomial;
the `e_a` component is killed.  This proves the last identity.  The side
conditions follow immediately from the three mutually exclusive cases in
(2.1). QED.

## 3. Character compatibility

Give `a,b` the `mu_4` characters of Note 144 and give `e_a,e_b` the inverse
characters of `a^P,b^Q`.  Division by `a^P` or `b^Q` together with the
corresponding exterior generator preserves total character.  Therefore
all maps in (2.1)--(2.2) commute with the four character idempotents.

### COROLLARY 3.1 -- CHARACTERWISE STRONG RETRACT

Every character projection of the A3 rectangle Koszul complex has an
explicit integral strong deformation retract.  No matrix-factorization
inversion and no division by four is needed after the character component
has been selected.

This strengthens the exactness statement of Note 144: it supplies the
actual homotopy required by the filtered perturbation formula of Note 997.

## 4. Adelic cost

In the native monomial bases, the contraction has operator sup norm one at
every place.  Its adelic height is zero.  Tensoring it with an independently
controlled spectral flag therefore introduces no row-rank or rectangle-size
height factor.  All arithmetic cost must come from the spectral/Appell
perturbation, terminal quota projection, and changes away from the native
monomial bases.

## 5. Remaining assembly

For the rank-two Schanuel route, Theorem 2.1 supplies the untruncated
rectangle part of the model retract `(i_L,p_L,h_L)` in Note 997.  The
remaining pieces are now sharply separated:

1. splice the three nonfree character modules with their two-periodic A3
   matrix factorizations in bases compatible with (2.1)--(2.2);
2. tensor with the banded checkerboard/Sylvester spectral complex;
3. include the shifted radial cutoffs and four terminal chart classes;
4. prove that the transferred differential on the claimed Jacobi endpoint
   band is zero;
5. transport the first anchor functional through the same retract.

The rectangle/Koszul homotopy itself is no longer an open target.

## 6. Verification

`tools/check_rectangle_koszul_sdr.py` verifies all identities and side
conditions monomial by monomial for many rectangle sizes and a window
extending well beyond both boundary generators.

