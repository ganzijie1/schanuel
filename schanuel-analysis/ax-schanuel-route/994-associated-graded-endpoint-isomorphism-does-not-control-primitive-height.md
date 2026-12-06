# The endpoint normal symbol proves rational rank, not primitive height

## 1. Audit verdict

Notes 216--219 correctly compute the principal odd-checkerboard boundary
map.  In particular, for `L=2k+1`, the pivot-normalized multiplication map

```text
mu_epsilon: K[s,r]_1 tensor W_epsilon -> K[s,r]_L
```

is square, and

```text
abs(det mu_0)=1,
abs(det mu_1)=[binom(2k,k)/4^k]^2.                         (1.1)
```

The first normal matrix of note 219 is also correct:

```text
A_0=[[-1,1],[-1,-1]],       det A_0=2.                    (1.2)
```

Consequently `N_L=A_0 tensor mu_epsilon` is nonsingular in
characteristic zero.  This is a genuine local rank theorem.

The stronger uses in notes 221, 222, 224, and 225 are not presently
proved.  The displayed arguments do not control the arithmetic height of
the triangular corrections in (3.2) of note 225 and do not prove integral
saturation of the global pointed lattice.

## 2. What the previous explicit matrices actually imply

Note 217 gives an explicit Hilbert--Burch matrix `H`, and note 218 gives
explicit differential operators.  But no preceding note writes the
finite matrix of the literal endpoint commutator `bar b_T` in the integral
source and target bases.  Note 225 instead proves only the statement

```text
gr(bar b_T)=N_L.                                           (2.1)
```

by discarding normal-ordering terms of smaller raising degree.  Notes
196--197 control the incidence sign around local rank-one Koszul squares;
they do not calculate those lower-order coefficients.  Lemma 3.1 of note
219 only says that evaluation does not kill a principal polynomial.  It
also does not calculate the lower-order coefficients.

For finite split filtrations over a field, (2.1), if established in fully
specified bases, is enough to prove that `bar b_T` is an isomorphism.  It
also allows one formally to write a triangular correction, for example

```text
bar b_T=N_L (N_L^(-1) bar b_T).                            (2.2)
```

Thus the existence of *some* field-valued triangular factorization is not
the difficult point.  The missing assertion is an integral and quantitative
one: (2.1) gives no bound on the entries or denominators of the factor in
parentheses.

This distinction is already visible in rank two.  Give
`V=Q e_0+Q e_1` the filtration `F_0=<e_0>`, `F_1=V`, and put

```text
B_M=[[1,M],[0,1]].                                        (2.3)
```

Then `gr(B_M)=I` and `det(B_M)=1` for every integer `M`, but the triangular
correction has height `log M`, with no bound whatever from the associated
graded map.  Constant nonzero diagonal is therefore insufficient for the
`O(L)` claim used in note 221.

## 3. Exact small-rank recomputation

The accompanying checker constructs the top forms (2.5)--(2.6) of note
216, normalizes their pivots, and forms the exact multiplication matrices.
For `L=3,5,7,9,11` it obtains (1.1) over `Q` exactly.  It then computes

```text
det(A_0 tensor mu)=2^(L+1) det(mu)^2.                       (3.1)
```

For the nontrivial parity, the first values are

```text
L=3:  1,
L=5:  81/64,
L=7:  625/256.                                             (3.2)
```

Thus even the normalized principal normal block is generally not an
integral unimodular map.  This is not a defect--its denominator can be
entered in a ledger--but it shows why nonsingularity alone cannot be called
integral saturation.

Run:

```text
python tools/audit-note225-endpoint-height.py
```

## 4. Local fibres do not control the primitive global lattice

Theorem 1.1 of note 225 is a theorem over the residue field `k`.  It proves
that the maps on the three Koszul homology spaces are
`1,Abar,det(Abar)`.  This supplies a characteristic-zero local
quasi-isomorphism when `det(Abar)` is nonzero.

It supplies neither an integral quasi-isomorphism nor a primitive-height
bound.  The one-line arithmetic counterexample is

```text
C_m=diag(1,m): Z^2 -> Z^2.                                 (4.1)
```

After tensoring with `Q` or `C`, this is an isomorphism for every nonzero
`m`; integrally its cokernel has order `m`.  Hence its saturation cost is
`log m`, invisible on the characteristic-zero fibre.  Local geometric
fibres can eliminate support of rational homology, but they do not bound
the index of one arithmetic lattice in another.

The shifted-truncation lemma of note 224 is correct for an exact graded
complex over a field.  It therefore supports rational exactness once the
literal filtered comparison and (2.1) are fully specified.  It cannot by
itself upgrade that statement to the global primitive estimate

```text
height = o(A log x)                                        (4.2)
```

used in note 222.  Truncation preserves degreewise exactness; it contains
no estimate for denominators, Smith indices, or the heights of filtered
splittings.

## 5. Correct replacement theorem and remaining finite task

The unconditional conclusion currently justified by notes 216--219 is:

### THEOREM 5.1 -- PRINCIPAL ENDPOINT RANK

For odd `L`, the principal proper-checkerboard endpoint normal map `N_L`
is an isomorphism over every characteristic-zero field.  Assuming the
literal endpoint comparison is filtration preserving and has associated
graded map `N_L`, the literal map and its shifted finite truncations are
also isomorphisms over that field.

This theorem does not assert integral primitivity or a height bound.

To recover the claims of notes 221--222, one must perform the following
finite calculation in the native divided-power lattice:

1. write the full matrices of `bar b_T` obtained from the explicit `H` of
   note 217 and the operators of note 218, including every lower
   normal-ordering term;
2. exhibit integral left and right elimination matrices after the already
   declared factorial, collision, Bernstein, and central-binomial factors
   are removed;
3. compute or bound their Smith factors and entry heights uniformly in
   `L,T,N,S`;
4. prove that the sum of these newly measured costs is
   `o(A log x)` in the asymptotic regime of note 222.

Until this calculation is supplied, (3.2) of note 225 is at most a
field-valued filtered factorization, and the unconditional primitive
pointed-height conclusion of notes 221--222 must be restored to a
conditional statement.
