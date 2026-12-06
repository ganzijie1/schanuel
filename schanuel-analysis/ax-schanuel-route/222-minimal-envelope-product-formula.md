# Product-formula closure on the rank-two minimal radial envelope

> **CORRECTION (Note 993).**  The rank-two contradiction stated below is
> conditional, not proved.  Note 221 does not construct the required global
> filtered intertwiner identifying the actual terminal quotient with a
> consecutive `J_L` primary band.  Even assuming that identification, the
> present argument does not control one and the same Cramer coordinate at all
> adelic places: terminal Smith data and primitivity do not bound its
> archimedean height.  See the two Note 993 audits.  Consequently this note
> does not presently exclude the `m=2` minimal-envelope branch.

## 1. Uniform analytic gain in the anchor order

Work in the minimal-envelope branch

```text
c=alpha a,       a in K_0^m,       rank_Q(a_1,...,a_m)=m.   (1.1)
```

In this note take `m=2`, use the optimized rank-two parameters of note 192,
and put

```text
A=NT,       x=T/L.                                           (1.2)
```

For first surviving anchor order `S`, note 189 gives

```text
G(S)=(S+A)log((S+A)/tau)-A log N,       tau<=C_c L.          (1.3)
```

### LEMMA 1.1 -- UNIFORM GAIN

Uniformly for every `S>=0`,

```text
G(S)>=A log x-O_c(A).                                       (1.4)
```

### Proof

Since `A/L=Nx` and `x->infinity`, the derivative

```text
G'(S)=log((S+A)/tau)+1                                      (1.5)
```

is positive for all `S>=0` and all sufficiently large parameters.  Hence
the minimum is at `S=0`, where

```text
G(0)=A log(A/(C_cL))-A log N
    =A log x-O_c(A).                                        (1.6)
```

This proves (1.4). QED.

Thus high anchor order can only improve the analytic estimate once the
pointed determinant, rather than a raw scalar Taylor coefficient, is used.

## 2. Uniform arithmetic cost

The first survival bound of note 190 gives

```text
S<Q_L=O_m(L^(m+1)),       log(S+1)=O_m(log L).               (2.1)
```

Note 221 proves

```text
h_pointed
 <=C_K[L log L+T log N+log(S+1)].                            (2.2)
```

The average envelope-quotient Siegel cost is `o(A log x)` by the rank-two
parameter optimization of note 192.  The extra terms in (2.2) have the
same property.  Explicitly,

```text
N asymp x asymp L^(1/3)/sqrt(omega),
A asymp L^(5/3)/omega,                                      (2.3)
```

so `(T log N)/(A log x)=1/N+o(1)` and `L log L/(A log x)->0`.
Equation (2.1) handles the last term.  Consequently the total primitive pointed
height satisfies

```text
H_L=o(A log x),                                              (2.5)
```

uniformly in `S`.

## 3. Product formula

### THEOREM 3.1 -- RANK-TWO MINIMAL-ENVELOPE CONTRADICTION

No arity-two minimal Schanuel counterexample can have radial envelope of
dimension three.

### Proof

Assume such a counterexample.  Notes 224--225 prove boundary saturation,
so note 221 supplies the pointed height bound.  Notes 188--190 construct
the first pointed Plucker line over a fixed number field, while notes
219--221 give its nonzero primitive coordinate and height bound (2.5).
Call that coordinate `Delta_L`.

At the distinguished complex embedding, the leading-coefficient disk
estimate of note 189 and the normalization of the pointed line give

```text
log|Delta_L| <=-G(S)+o(A log x).                              (3.1)
```

At all other archimedean and finite places, the saturated lattice and
arithmetic Hilbert--Samuel bounds contribute in total at most `H_L`.
Therefore the product formula gives

```text
0=sum_v n_v log|Delta_L|_v
 <=-G(S)+o(A log x).                                        (3.2)
```

By Lemma 1.1 the right side is negative for large `L`, a contradiction.
QED.

### COROLLARY 3.2

The boundary saturation of notes 224--225 closes the rank-two cases of
`MINIMAL-ENVELOPE ARITHMETIC DESCENT` and `ALGEBRAIC-DIRECTION
SPECIALIZATION DETERMINANT`.  In particular it would prove the core

```text
trdeg_Q Q(alpha,e^alpha,e^(beta alpha))>=2
```

whenever it arises as the minimal radial envelope of a putative arity-two
counterexample.

## 4. Remaining geometric branch

The conclusion is not yet the full Schanuel conjecture.  Even in arity two,
note 186 leaves the alternative

```text
dim E_R(W)>=m+2.                                              (4.1)
```

In that branch the scalar orbit is not Zariski dense in the whole envelope,
so the minimal-envelope quotient and its pointed coefficient cannot simply
be reused.  The next target is to turn one of the additional normal
directions into either:

1. a smaller-dimensional `R`-invariant exceptional support, forbidden by
   differential Ax--Schanuel; or
2. a quotient by the exact scalar-orbit closure `L_c x G_m^m`, after which
   the minimal-envelope product-formula argument applies to a nonzero
   conormal class.

Even after the rank-two terminal target, this remains the next geometric
branch.

For `m>=3` there is an earlier additional gap: the rank-two four-state
terminal lattice must be replaced by the generic rank-`m+1` normal-bundle
Koszul comparison of note 158 before the maximum-slope and product-formula
argument can be applied.

Note 240 sharpens this statement: after passing to the minimal-envelope
coordinate ring, the active normal rank is two in every arity.  The
remaining task is not a rank-`m+1` Koszul calculation but the global
tangential tensoring/descent of this rank-two normal lattice.

Note 241 subsequently proves the arithmetic part of that tensoring
statement by normalized radial invariants and a Laurent-frequency Newton
factorization.  It removes the spurious `T log L` coefficientwise cost and
leaves only `O_W(T+L)`, which is negligible in the higher-arity one-center
regime of note 192.  It does not yet construct the global pointed Rees
chain map carrying the generic normal pairing to the anchor line.  That
map remains the higher-arity minimal-envelope gap.

### Later resolution of the rank-two condition

Note 225 supplies the local Koszul-fibre comparison and note 224 then proves
the boundary saturation assumed in Reduction 3.1.  Hence Theorem 3.1's
conclusion is unconditional for the arity-two minimal-envelope branch.  No
higher-arity conclusion is asserted.
