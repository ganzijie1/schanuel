# Amplitude Smith strings of the terminal pencil

## 1. The Rees pencil

Separate the first three amplitude orders of the tanh terminal matrix:

```text
M_L(lambda)=A_0+lambda A_1+lambda^2 A_2.         (1.1)
```

Here `A_h` contains exactly the contribution of the coefficient of amplitude
order `h` in `(1+t)^|e|(2+t)^r`; all tanh spectral coefficients are retained.
The specialization `lambda=1` is the amplitude-cutoff-two matrix of note 127.

Over a field, let the nonzero Smith invariant factors at `lambda=0` have
valuations

```text
nu_1,...,nu_N.                                   (1.2)
```

For `s>=1`, the nullity of multiplication by `M_L(lambda)` on
`K[lambda]/(lambda^s)` is

```text
N_s=sum_i min(s,nu_i).                           (1.3)
```

Hence

```text
c_s=N_s-N_(s-1)=#{i: nu_i>=s}.                  (1.4)
```

The sequence `c_s` is the spectral-string tail profile.

## 2. Exact recursive computation

The tool

```text
tools/analyze-tanh-amplitude-smith.py
```

computes (1.4) in two independent ways.

1. It forms the block Toeplitz matrix of (1.1) modulo `lambda^s`.
2. It recursively lifts formal kernel chains.  If
   `K_s=ker(M mod lambda^s)`, the next obstruction is

```text
K_s -> coker A_0,
(x_0,...,x_(s-1)) |->
[A_1 x_(s-1)+A_2 x_(s-2)].                      (2.1)
```

The second algorithm keeps only the small formal kernel and avoids a dense
`sN` by `sN` matrix.  The two algorithms agree in every overlapping case.

For the first obstruction, if columns of `K` and `C` are bases of
`ker A_0` and `ker A_0^T`, its matrix is simply

```text
O_1=C^T A_1 K.                                   (2.2)
```

This is the finite-dimensional spectral-sequence differential associated to
the amplitude filtration.

## 3. Certified profiles

Over `F_1000003` the tail profiles are

```text
L=1: c_s = 6,0;
L=2: c_s = 34,2,2,0;
L=3: c_s = 98,1,1,0;
L=4: c_s = 215,20,4,2,1,0;
L=5: c_s = 394,41,3,3,0.                         (3.1)
```

Equivalently, the exact valuation multiplicities are

```text
L=1: 6*[1];
L=2: 32*[1] + 2*[3];
L=3: 97*[1] + 1*[3];
L=4: 195*[1] + 16*[2] + 2*[3] + 1*[4] + 1*[5];
L=5: 353*[1] + 38*[2] + 3*[4].                  (3.2)
```

The determinant valuations of the reduced pencils are respectively

```text
6, 38, 100, 242, 441.                            (3.3)
```

For every `L=1,2,3,4`, the complete calculation was repeated over
`F_1000033` and gave the same profiles.  The `L=5` calculation is presently
certified over `F_1000003`.

Since the determinant of (1.1) is nonzero modulo `1000003`, it is nonzero
over characteristic zero.  The exact characteristic-zero valuation is not
claimed solely from reduction modulo one prime: lower coefficients could be
nonzero multiples of the prime.

## 4. Consequences for the spectral model

The data rule out two overly simple models.

1. The missing terminal modes are not all lifted independently at first
   order.
2. The exceptional sector is not a direct sum of uniform length-three odd
   Veronese strings: `L=4` has lengths two through five.

Thus the correct object is a filtered block complex.  The four residue
states of note 127 are internal states, while the Smith valuation is the
length of propagation through successive radial blocks.  A scalar Jacobi
operator cannot encode both structures without multiplicity.

The positive result is stronger than the former raw rank checks: for every
computed `L`, all strings terminate.  In particular, the cutoff-two pencil
is generically invertible even though its coefficient degree is only two;
long valuations are produced by repeated passage through its kernel and
cokernel.

## 5. Refined all-degree target

### TARGET SMITH-STRING TERMINATION

Construct a combinatorial basis for the successive obstruction spaces in
(2.1) such that:

1. `A_0` is the direct sum of the unit collision blocks of note 126;
2. `O_1` is the degree-two hyperbola covariant of note 130 composed with the
   first Koszul boundary;
3. higher `O_s` alternate through the odd Veronese matrix factorization and
   the rectangle Koszul maps;
4. every string reaches a nonzero obstruction before the terminal quota is
   exhausted;
5. the sum of the string lengths has a closed Hilbert-series formula.

Item 4 is equivalent to generic invertibility of (1.1), hence suffices for
finite-source saturation after specializing away from the finite exceptional
set of `lambda`.  To recover the actual matrix at `lambda=1`, one must also
show that `1` is not an exceptional root.  The mod-3 leading-unit argument
of notes 126--127 is intended to provide precisely that specialization
control.
