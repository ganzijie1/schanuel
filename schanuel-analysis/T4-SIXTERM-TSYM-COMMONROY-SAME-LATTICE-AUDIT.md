# T4 six-term TSym/Common--Roy same-lattice audit

## 0. Verdict

The top theta packet can be kept integrally in the divided-power lattice all
the way through **Hasse coefficient evaluation**.  Let `L=Z^2`, let

```text
C=[[-16,8],[3,9]],             SNF(C)=(1,168),
Gamma_h=TSym^h(L),             rank Gamma_h=h+1.
```

In the orbit-sum basis of `Gamma_h`, the integral action
`TSym^h(C)` has

```text
SNF(TSym^h(C))=(1,168,168^2,...,168^h).                (0.1)
```

The integral Hasse consumer is not obtained by converting `Gamma_h` to the
ordinary symmetric lattice.  It is the canonical perfect pairing

```text
TSym^h(L) x Sym^h(L^*) -> Z,                            (0.2)
```

where the dual monomial extracts the corresponding divided Taylor
coefficient.  Thus the complete vector of `h+1` Hasse coefficient consumers
pulls back by the exact matrix

```text
TSym^h(C)^T                                               (0.3)
```

and pays no `product_i binom(h,i)` comparison index.  This closes the
abstract same-coefficient-system consumer, not its attachment to the actual
Common--Roy endpoint.

There are two strict remaining obstructions.

1. The distinguished Common--Roy certificate currently ends in one
   primitive constant line.  Any map from the rank-`h+1` packet to that line
   has rank at most one, and its second exterior power is zero.  Taking a
   divided power of the scalar endpoint does not help because
   `TSym^h(Z)=Z`.  A vector Hasse endpoint of rank at least `h+1`, attached to
   the same selected Roy polynomial and then descended to the same nonzero
   scalar certificate, is still missing.
2. If one uses the elliptic tensor polarization to identify the Hasse dual
   in (0.2) with `TSym^h(L)` itself, the pairing matrix has anti-diagonal
   entries `(-1)^i binom(h,i)`.  Its discriminant is exactly

   ```text
   I_h=product_(i=0)^h binom(h,i).                       (0.4)
   ```

   Hence the binomial index can be avoided for evaluation, but not for a
   self-dual integral return through the tensor polarization.  An
   independently supplied perfect dual lattice avoids (0.4); silently
   calling the polarized `TSym` lattice self-dual does not.

## 1. The integral divided-power action

Write `gamma_i` for the sum of all words containing `i` copies of `y` and
`h-i` copies of `x`.  These form the invariant/divided-power basis of
`TSym^h(L)`.  Let `m_i=x^(h-i)y^i` be the coinvariant monomial basis and put

```text
B_h=diag(binom(h,0),...,binom(h,h)).
```

The invariants-to-coinvariants map is `B_h`.  If `S_h=Sym^h(C)` is the
ordinary polynomial matrix and `T_h=TSym^h(C)`, naturality gives

```text
B_h T_h = S_h B_h.                                      (1.1)
```

Although `T_h=B_h^(-1)S_hB_h` is useful for computation, its integrality
does not depend on division: it is the restriction of `C^(tensor h)` to
tensor invariants.  For example,

```text
T_2 = [[256,-256,64],[-48,-120,72],[9,54,81]].          (1.2)
```

Choose integral unimodular matrices `U,V` with
`UCV=diag(1,168)`.  Functoriality sends `U,V` to integral automorphisms of
`TSym^h(L)`, since their integral inverses induce the inverse maps.  On the
divided-power basis,

```text
TSym^h(diag(1,168))=diag(1,168,...,168^h),
```

which proves (0.1) for every `h`.  In particular, moving from the polynomial
matrix to the actual divided-power matrix changes neither the Smith factors
nor the determinant charge

```text
168^(h(h+1)/2).                                         (1.3)
```

At `h=N^(33/50+o(1))`, (1.3) still has power exponent `33/25`, below
`27/20` by `3/100`.

## 2. The Hasse consumer is the integral dual

For

```text
F(U,V)=sum_(i=0)^h a_i U^(h-i)V^i,
```

the bivariate Hasse derivative satisfies

```text
(partial_U^[h-i] partial_V^[i] F)(0,0)=a_i.             (2.1)
```

Thus the `h+1` coefficient functionals are the basis of
`Sym^h(L^*)=Hom(TSym^h(L),Z)`, dual to the `gamma_i`.  Their pairing matrix
is the identity, not `B_h`.  Under `C`, contravariance gives (0.3).  It is
integral, has full rank `h+1`, and has the same Smith factors (0.1).

This is the precise same-lattice version of the Hasse principal symbol.  It
removes the extra comparison cost asserted when one first transports the
owner to ordinary `Sym^h(L)` and later transports a consumer back.  No such
round trip is needed.

The phrase "same lattice" must nevertheless be typed correctly: the owner
is `TSym^h(L)` and the consumer is its perfect integral dual
`Sym^h(L^*)`.  Requiring both sides literally to be `TSym` invokes a
polarization and is a different claim.

## 3. Where the binomial index really returns

Let `<x,y>=1`, `<y,x>=-1` be the integral elliptic polarization on `L`.
Restrict its `h`-fold tensor product to orbit sums.  A word with `i` copies
of `y` pairs only with its complementary word, and there are `binom(h,i)`
such words.  Therefore

```text
<gamma_i,gamma_j>_h = 0                         if j != h-i,
<gamma_i,gamma_(h-i)>_h = (-1)^i binom(h,i).           (3.1)
```

The absolute determinant of (3.1) is `I_h` in (0.4), with

```text
log I_h = h^2/2+O(h log h).                             (3.2)
```

Consequently:

```text
Hasse evaluation against the integral dual:       index 1;
polarized TSym-to-itself return:                   index I_h.
```

This is not a contradiction.  The first statement uses the full dual
lattice; the second uses the generally non-unimodular image of `TSym` in
that dual.  Any all-place self-dual-height argument must say which of these
two objects it consumes.

## 4. Exact incompatibility with the current scalar endpoint

The present Common--Roy object defines a distinguished line

```text
C_N=Z*1,
Q_N=Phi_N^(-1)(C_N)/ker(Phi_N),
```

and ultimately one nonzero scalar class.  For every `h>0`, a homomorphism

```text
TSym^h(L) -> C_N
```

has rank at most one, strictly below `h+1`.  Its second exterior power is
zero.  Likewise, applying `TSym^h` to a scalar map still lands in
`TSym^h(C_N)`, which has rank one.  Repeating the same scalar row `h+1`
times also has rank one.

Therefore the full-rank matrix (0.3) cannot be attached merely by tensoring,
repeating, or polarizing the existing scalar consumer.  The minimum new
typed endpoint is

```text
J_N^[h] : R_N^sat -> Sym^h(L^*)                         (4.1)
```

or its transpose convention, satisfying all of the following on the same
object key:

```text
(a) rank J_N^[h] >= h+1 after saturation;
(b) its rows are the actual bivariate Hasse coefficient rows (2.1);
(c) on the eta theta owner its pullback is exactly TSym^h(C)^T,
    including lower-filtration and I_21 boundary terms;
(d) it preserves Roy smallness and has subcritical based height;
(e) a based descent retains the already selected nonzero scalar class.
```

The existing finite T2/T4 matrices do not establish (4.1): their target
ranks and positive Grams concern fixed production packets, while their
distinguished Common--Roy evaluation is the single constant line.  A large
ambient target rank is not a substitute for the labelled Hasse rows in
(a)--(e).

## 5. Updated gate boundary

```text
INTEGRAL_TSYM_THETA_ACTION:                    PROVED
TSYM_THETA_SMITH_FACTORS:                      (168^i)_(i=0..h)
INTEGRAL_HASSE_DUAL_CONSUMER:                  PROVED ABSTRACTLY
HASSE_DUAL_EVALUATION_INDEX:                   1
POLARIZED_TSYM_SELFDUAL_INDEX:                 product_i binom(h,i)
SCALAR_ENDPOINT_MAXIMUM_RANK:                  1
REQUIRED_VECTOR_HASSE_ENDPOINT_RANK:           h+1
ACTUAL_COMMONROY_VECTOR_HASSE_ATTACHMENT:       OPEN
LOWER_FILTER_AND_I21_COMPATIBILITY:             OPEN
COMMONROY_SCALAR_DESCENT_WITH_NONZERO_CLASS:    OPEN
SCHANUEL_PROVED:                               FALSE
```

## 6. Reproduction

Run

```text
python computations/check_t4_sixterm_tsym_commonroy_same_lattice.py
```

The checker constructs both symmetric-power matrices, proves (1.1), checks
integrality and exact Smith factors through independent finite regression,
verifies the perfect Hasse dual pairing, computes the tensor-polarization
discriminant, and certifies the scalar rank obstruction.
