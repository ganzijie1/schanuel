# Relative spectral theory for the four-state terminal complex

## 1. Verdict

Spectral theory is already useful in the finite-source problem, but the
operator must act on the Koszul--Veronese comparison complex, not on the
terminal row space itself.

Two facts fix this distinction.

1. Note 120 conjugates each Hahn spectral packet to the monomial packet
   `tanh(tz/2)^k tanh(t/(2z))^l` by an upper-unitriangular parity transform.
2. Note 77 proves that the terminal row space is not stable under the four
   natural source multiplications.  Hence it is not a source module, and the
   ordinary strong-Lefschetz operator cannot act on the desired quotient.

Thus the direct slogan

```text
source multiplication -> self-adjoint spectrum -> terminal rank
```

is false.  The viable replacement is

```text
four-state associated-graded complex
 -> Hodge--Dirac operator
 -> explicit Hahn/Krawtchouk block spectrum
 -> absence of harmonic vectors in the terminal quota sector.
```

## 2. The candidate operator

Let `C_L^bullet` denote the four-residue associated-graded complex proposed
in note 127.  Its `d=0` part is the direct sum of the local collision blocks
proved invertible in note 126.  The conjectural `d=1,2,3` arrows are the
Koszul maps and the odd Veronese matrix factorization of notes 63--64.

Choose the monomial basis orthogonal with the binomial weights for which the
finite `sl_2` raising and lowering maps are adjoint.  If `partial` is the
resulting boundary map, define

```text
D_L=partial+partial^*,
Delta_L=D_L^2=partial partial^*+partial^* partial.       (2.1)
```

This construction needs no module structure on the actual terminal row
space.  It only uses the chain map from the actual filtered matrix to
`C_L^bullet`; this is precisely why it is not ruled out by note 77.

For every finite complex,

```text
ker Delta_L = ker partial intersect ker partial^*.       (2.2)
```

Consequently terminal saturation follows if the terminal quota subspace
contains no zero-eigenvector of `Delta_L`, and if the filtered comparison map
has unit diagonal.

## 3. Why Hahn and Krawtchouk should occur

The rectangle algebra

```text
A_L=K[x,y]/(x^(L+1),y^(L+1))
```

is the tensor product of two finite `sl_2` strings.  Coupling the strings
decomposes it into irreducibles.  In a weight basis the Cartan operator is
diagonal and the coupled raising/lowering operator is irreducibly
tridiagonal.  Such a Leonard pair is diagonalized by finite orthogonal
polynomials: Krawtchouk in the symmetric tensor limit and Hahn/dual Hahn for
the coupled finite strings.

This is also consistent with the earlier calculation: the Hahn basis in
note 120 is not an accidental interpolation device; it is the spectral basis
of the same finite `sl_2` geometry before the tanh cone gauge.

The odd sector is not free over the quadratic-cone ring, but its two-periodic
matrix factorization gives a two-component block Jacobi operator.  Therefore
the expected global object is a matrix-valued Hahn operator with four
residue states, rather than four independent scalar Hahn systems.

## 4. Exact target

### TARGET FOUR-STATE SPECTRAL GAP

Construct `partial` over `Z_(3)` and prove all of the following.

1. Its `d=0` diagonal blocks are the scaled unit blocks of note 126.
2. Its off-diagonal blocks are exactly the parity Koszul maps and the two
   matrices of the odd Veronese factorization.
3. After binomial diagonal conjugation, `Delta_L` is a block Jacobi matrix
   whose scalar diagonal blocks are Hahn operators.
4. The terminal quota projection contains no harmonic vector.
5. The product of the nonzero eigenvalues is a `3`-adic unit after the row
   scaling of note 126.

Items 1 and the local part of item 5 are proved.  Notes 63--64 prove the
exactness needed for item 2 in the symbol model.  The missing step is the
filtered comparison identifying the actual four residue arrows with that
model.  Items 3--4 are then a finite representation-theoretic calculation,
not a new transcendence argument.

## 5. A practical falsification test

For `L=1,...,6`, build the cutoff-two terminal matrix of note 127, transport
it to collision coordinates, and form the weighted Gram matrix on each
parity sector.  The spectral proposal predicts:

1. block bandwidth bounded independently of `L` after ordering by coupled
   `sl_2` type;
2. characteristic polynomials factoring by parity and coupled spin;
3. eigenvalue multiplicities equal to the Koszul--Veronese Hilbert numbers;
4. no zero factor in the terminal quota sector.

Failure of bounded bandwidth would refute the simple Leonard-pair model but
would not refute the more general matrix-valued orthogonal-polynomial model.

## 6. Limits of the method

Even a proof of `FOUR-STATE SPECTRAL GAP` proves only finite-source
saturation.  It does not by itself prove Schanuel's conjecture, the
irrationality of `pi+e`, or the irrationality of `log(2)log(3)`.  The pointed
anchor, arithmetic height estimate, and final Ax--Schanuel contradiction
remain separate stages.

