# The first pointed Pluecker height is not controlled by the terminal Smith data

Status: THEOREM for field of definition and the conditional parameter
comparison; NO-GO for the inference made in Notes 221--222 from terminal
Smith factors to the absolute pointed height; OPEN global metric theorem.

This note audits the arithmetic step of Note 222, especially Notes
189--192, 190, and 221.  It does not question the analytic gain or the
local terminal nonvanishing.

## 1. What is genuinely proved about the field

Fix one putative minimal counterexample.  Its coefficient field, the
algebraic direction

    c=alpha a,       a in K_0^m,

and the field `K` containing the coefficients of the envelope are fixed as
`L,N,T,S` vary.  Projective normalization gives

    ell_s(P)=c_1^(-s)[t^s]P(tc,exp(tc)) in K.            (1.1)

The transcendental scalar `alpha` cancels.  Therefore the row lattice, its
first surviving quotient line, and the pointed Pluecker tensor are defined
over one fixed number field.  Passing to all embeddings of `K` introduces
only the fixed local-degree weights in the product formula, not a growing
field-degree factor.

This part of Notes 189--190 is correct.

There is also a nonzero `K`-coordinate of the pointed tensor.  Clearing a
fixed fractional ideal gives a scalar to which the product formula applies.
But this algebraic existence does not bound the absolute height of that
coordinate or identify its selected complex norm with the quotient norm
used in the analytic disk estimate.

## 2. Primitive and Smith do not control archimedean height

The proof of Note 221 controls the diagonal Smith factors of the edge
Jacobi recurrence and the Bernstein change.  Note 225 identifies the actual
normal map only up to

    b_T=U_out N_L U_in,                                  (2.1)

where `U_in,U_out` are triangular with nonzero constant diagonal.  No
uniform operator-height estimate at every embedding is proved there.

This omission cannot be repaired by the words integral, triangular,
primitive, or unimodular.  For

    U_M=[[1,M],[0,1]] in GL_2(Z),                         (2.2)

all Smith factors and the determinant have height zero, while the primitive
vector

    U_M(0,1)=(M,1)                                      (2.3)

has projective height `log M`.  Taking `M=exp(c A log x)` produces an
arbitrarily large pointed height without changing any finite Smith factor.

Consequently the implication

    one consecutive Jacobi Smith factor has height O(L log L)
      => h(first pointed quotient)=O(L log L+T log N+log S) (2.4)

is false without bounds for the complete comparison matrices and their
inverses at every archimedean embedding.  The local Smith calculation
proves primitivity/nonvanishing, not the asserted absolute height.

The same issue separates a primitive line from a primitive coordinate.  A
primitive Pluecker vector may have gcd one at every finite place and still
have arbitrarily large conjugate coordinates.  Product-formula use requires
an absolute adelic norm bound, not only finite saturation.

## 3. The factorial/frequency saturation has not been globalized

Note 176 proves an exact affine, one-centre confluent determinant identity.
It removes the factorial and frequency discriminant as a base divisor and
computes the normalized affine cost.  But Section 6 of that note explicitly
leaves `MULTICENTER RADIAL SATURATION` open: toric-boundary transitions and
collisions between different dilation centres still require control.

The optimized rank-two construction in Note 222 uses

    N asymp x asymp L^(1/3)/sqrt(omega),                 (3.1)

so it is genuinely multicentre.  Notes 224--225 close shifted `z`-truncation
and the local two-dimensional Koszul-fibre comparison.  They do not prove
the missing multicentre/toric transition metric of Note 176.  Therefore the
affine saturation identity cannot yet be promoted to the statement that
all conjugate embeddings and all boundary charts contribute only the
quantity in Note 221.

In particular, division by a frequency or collision base divisor is an
identity of fractional lines.  At a specialized algebraic direction its
transition functions still have archimedean norms.  Those norms must be
bounded simultaneously at every embedding; declaring the divisor
saturated controls finite content but does not make these transition norms
equal to one.

## 4. The parameter comparison is correct if the claimed bound is assumed

Let

    N=x=L^(1/3)/sqrt(omega),
    T=Lx,
    A=NT=L N x=L^(5/3)/omega.                           (4.1)

Assume `omega -> infinity` slowly enough that it is subpolynomial.  Then

    (T log N)/(A log x)=1/N,
    (L log L)/(A log x)=O(omega/L^(2/3)),
    log(S+1)/(A log x)=o(1),                             (4.2)

because `S=O(L^3)`.  Thus the displayed bound

    h_pointed=O_K(L log L+T log N+log(S+1))              (4.3)

would indeed imply `h_pointed=o(A log x)`.  There is no arithmetic error in
this final substitution.

The problem is that (4.3) has not been proved for the actual pointed line.

## 5. Hidden rank or exterior-dimension factors are fatal

For `m=2`, Note 192's optimized target-rank bound is

    r_L=O(L^2(xN^2+x^2N))
       =O(L^3/omega^(3/2)).                              (5.1)

The source dimension is `Theta(L^3)`.  If an uncontrolled comparison
requires paying even `O(L log L)` per effective row rather than once for
the final rank-one quotient, its cost is

    O(r_L L log L),                                     (5.2)

and relative to the analytic scale it is of order

    (r_L L log L)/(A log x)
       asymp L^(7/3)/sqrt(omega),                        (5.3)

up to fixed logarithmic constants.  This diverges for every slowly growing
`omega`.

Likewise, replacing a sup norm on the Pluecker line by an unproved Euclidean
exterior norm can add a combinatorial dimension term.  Since the ambient
source has dimension `Theta(L^3)`, even an `Omega(L^3)` logarithmic norm
loss exceeds the target `L^(5/3)log L/omega`.  Such terms cannot be hidden
inside a field-dependent constant.

This explains why Note 191 required a genuine maximum-slope theorem.  Local
Smith factors plus average determinant height do not provide it.

## 6. Exact missing theorem

To validate Note 222 one still needs an adelic pointed comparison theorem
with all of the following features.

1. The actual multicentre envelope-quotient row lattice, after factorial
   and frequency saturation, is compared to the Jacobi endpoint lattice by
   maps whose operator norms and inverse norms have total logarithmic height
   `O_K(L log L+T log N+log(S+1))` at every embedding.
2. The same comparison is integral on all toric/additive boundary charts,
   with the collision divisors between centres included exactly once.
3. A primitive scalar coordinate `Delta_L` of the pointed line is chosen so
   that the distinguished complex disk estimate applies to its norm, while
   the sum of the remaining local norms is bounded by its absolute height.
4. No row-rank, exterior-dimension, or number-of-centres multiplier occurs.

The existing local terminal theorems establish nonvanishing and finite
primitivity, but not items 1--4.

## 7. Verdict

`PROVED`: fixed field of definition; cancellation of the transcendental
radial scalar; existence of a nonzero algebraic pointed line; local
factorial/Smith identities; and the conditional asymptotic implication
(4.3) `=> o(A log x)`.

`NOT PROVED`: an absolute primitive-coordinate height bound valid at all
conjugate embeddings and all multicentre boundary charts.

`INVALID INFERENCE`: triangular/unimodular comparison and bounded Smith
diagonal factors alone imply the pointed maximum-slope bound.

Therefore Note 222's product-formula conclusion does not currently follow.
The exact missing input is the adelic operator-height theorem of Section 6,
not another local nonvanishing or Smith-form computation.

The checker `tools/check_pointed_plucker_height_audit.py` verifies the
unimodular-height counterexample and the optimized parameter comparisons,
including the fatal effect of a hidden row-rank multiplier.

