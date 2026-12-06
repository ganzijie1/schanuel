# Commutator divisibility cannot cross to the symmetric log-product without paying `M`

## 1. Outcome

Note 1493 left one precise escape route: the complete depth-one congruence
`M` survives in the reversal-antisymmetric commutator, whereas the desired
log-product seed is reversal-symmetric.  Perhaps exterior powers,
polarization, a two-variable diagonal restriction, a Poisson bracket, or an
intersection pairing could transfer the former divisibility to the latter.

They cannot do so at bounded arithmetic cost.  Let

\[
 L=\mathbf Zf\oplus\mathbf Zh,\qquad g=f+Mh,
 \qquad T=L\otimes L,                                      \tag{1.1}
\]

with `L` saturated.  Put

\[
 S=T^+=\mathbf Zff\oplus\mathbf Z(fh+hf)\oplus\mathbf Zhh,
 \qquad A=T^-=\mathbf Z(fh-hf).                            \tag{1.2}
\]

The commutator and target are

\[
 C=fg-gf=M(fh-hf)\in MA,
 \qquad Q=4ff-fg-gf=2ff-M(fh+hf)\in S.                    \tag{1.3}
\]

Writing `d=M/gcd(M,2)`, the exact transfer obstruction is

\[
                     \boxed{\ \mathbf ZQ\cap MS=d\mathbf ZQ\ }.       \tag{1.4}
\]

Equivalently, a rational map from the determinant line to the symmetric
square which sends `M(fh-hf)` to `Q` has least possible denominator exactly
`d`.  An integral correspondence preserves the factor `M`; a rational one
can remove it only by returning `d` as denominator or coefficient height.
The only sector-changing torsion already present in the tensor lattice is
the fixed factor two.

This is a full-parameter no-go for the natural tensor, exterior, symmetric,
diagonal, Poisson/intersection, and perfect trace-dual operations.  It does
not rule out a new arithmetic extension whose connecting morphism is born
in the symmetric sector; it says that such an extension cannot be a
repackaging of the commutator class.

## 2. The saturated integral splitting

Use the ordered basis `(ff,fh,hf,hh)` of `T`.  The inclusion of `S+A` into
`T` has column matrix

\[
 P=
 \begin{pmatrix}
 1&0&0&0\\
 0&1&0&1\\
 0&1&0&-1\\
 0&0&1&0
 \end{pmatrix},                                           \tag{2.1}
\]

whose determinant has absolute value two and whose Smith factors are

\[
                         (1,1,1,2).                       \tag{2.2}
\]

Thus

\[
                         T/(S\oplus A)\simeq\mathbf Z/2\mathbf Z.       \tag{2.3}
\]

This is the complete integral defect of reversal polarization.  If
`alt:T -> wedge^2 L` is represented by `(0,1,-1,0)` and the alternating
line is included by `iota(omega)=fh-hf`, then

\[
                         alt\circ iota=2.                 \tag{2.4}
\]

Over `Z[1/2]` the two sectors split by `(1+tau)/2` and `(1-tau)/2`; over
`Z`, (2.2) says that this costs exactly the fixed prime 2 and no growing
part of `M`.

The first Fitting ideal of `A/MA` is `(M)`.  Hence the antisymmetric class
really does carry the whole depth-one congruence, but only as the scalar
multiple `M omega` in a saturated rank-one line.

## 3. Exact target-line intersection and denominator theorem

In the basis `(ff,fh+hf,hh)` of `S`,

\[
                            Q=(2,-M,0).                   \tag{3.1}
\]

For an integer `n`, membership `nQ in MS` is equivalent to

\[
                            M\mid 2n.                     \tag{3.2}
\]

The least positive solution is `n=d=M/gcd(M,2)`, proving (1.4).  Therefore
the target-line quotient has the exact Fitting/index invariant

\[
 {\mathbf ZQ\over \mathbf ZQ\cap MS}\simeq\mathbf Z/d\mathbf Z.       \tag{3.3}
\]

Now let `Phi:A_Q -> S_Q` satisfy `Phi(M omega)=Q`.  Necessarily

\[
                             \Phi(\omega)=Q/M.            \tag{3.4}
\]

The coordinate denominators of `Q/M=(2/M,-1,0)` have least common
denominator exactly `d`.  Thus `d` is simultaneously:

1. the index in (1.4);
2. the denominator needed by a rational sector transfer; and
3. the primitive coefficient height of `Q/gcd(M,2)`.

If a proposed correspondence has a fixed denominator/discriminant
`Delta`, then it can realize (3.4) only when `d` divides `Delta`.  No fixed
`Delta` works for an unbounded family of `M`.  Allowing `Delta` to grow
merely places the missing `M` on the correspondence's own height or
discriminant ledger.

There is also a representation-theoretic version.  Over characteristic
zero,

\[
             \operatorname {Hom}_{GL(L)}(\det L,\operatorname {Sym}^2L)=0.       \tag{3.5}
\]

So there is no frame-free linear transfer at all.  Choosing a polarization,
orientation, or basis can define a map, but any fixed integral such map
sends `M omega` into `MS` and is therefore subject to (1.4).

## 4. Diagonal restriction and transverse jets

The multiplication/diagonal map `T -> Sym^2 L` has matrix

\[
 D=\begin{pmatrix}1&0&0&0\\0&1&1&0\\0&0&0&1\end{pmatrix}.             \tag{4.1}
\]

It kills `A` identically.  In two variables this is the elementary identity

\[
 K_M(x,y)=f(x)g(y)-g(x)f(y)
          =M\bigl(f(x)h(y)-h(x)f(y)\bigr),               \tag{4.2}
\]

and `K_M(x,x)=0`.  Taking the first normal jet does recover information,
but not a symmetric divisibility gain:

\[
 \partial_yK_M(x,y)|_{y=x}=M(fh'-hf'),                   \tag{4.3}
\]

while \((\partial_y-\partial_x)K_M|_{y=x}\) is twice the right side.  Thus the
diagonal value annihilates the class, and its first nonzero transverse jet
still contains `M`; the only new scalar is again the fixed polarization
factor two.  This spends one transverse derivative and creates no long
contact chain.

On the symmetric target,

\[
                             DQ=(2,-2M,0).                \tag{4.4}
\]

This does not transfer commutator divisibility: it is simply multiplication
of the already symmetric seed, whose primitive content is again bounded by
the fixed factor two.

## 5. Exterior, Poisson, and intersection operations

Exterior projection sends `C` to `2M omega` in tensor normalization, or to
`M omega` after choosing the primitive determinant generator.  It records
the antisymmetric class but does not map it to `Sym^2 L`.  Tensoring or
squaring `C` produces `M^2`; every homogeneous integral functor preserves
at least the original `M`-divisibility.  A later contraction can remove it
only through a denominator covered by Section 3.

For any bilinear Poisson or intersection bracket and `G=F+MH`, bilinearity
gives

\[
                              \{F,G\}=M\{F,H\}.           \tag{5.1}
\]

The same formula holds for cup products followed by an alternating
intersection pairing.  A perfect integral pairing is unimodular, hence
preserves content and Smith factors.  A nonperfect pairing may divide by
part of `M` only through its inverse discriminant; by (3.4), eliminating
the target obstruction requires discriminant divisible by `d`.

Poisson summation does not alter this conclusion.  It can exchange a
lattice with its Fourier dual and contribute covolume factors, but a
self-dual normalization is unimodular.  A non-self-dual normalization
contributes exactly the covolume/discriminant that must be charged.  It is
not a free sector-changing morphism.

## 6. Four exact ledgers

### 6.1 Smith and Fitting

The reversal splitting has Smith factors `(1,1,1,2)`.  The commutator line
has cokernel `A/MA` with Fitting ideal `(M)`.  The symmetric target line
meets `MS` with index `d=M/gcd(M,2)`.  These three invariants account for
all possible integral gain.

### 6.2 Height

The primitive symmetric target is

\[
                 Q/\gcd(M,2)
 =\bigl(2/\gcd(M,2),-M/\gcd(M,2),0\bigr),                \tag{6.1}
\]

with coefficient height `d`.  The rational transfer vector `Q/M` has the
same least denominator `d`.  Moving between numerator and denominator
therefore cannot improve the determinant-versus-height balance.

### 6.3 Contact

Diagonal contact is exactly order one generically: order zero vanishes by
antisymmetry and the normal derivative is the Wronskian (4.3), still
multiplied by `M`.  Exceptional higher Wronskian vanishing is an analytic
degeneracy of `f,h`, not an arithmetic transfer of `M`, and provides no
uniform all-parameter gain.

### 6.4 Representation sector

The source class lies in `det L`; the target lies in `Sym^2 L`.  There is
no `GL_2`-natural linear arrow between them.  Fixed auxiliary geometric
data can break the symmetry but cannot alter the exact lattice intersection
(1.4) without carrying a growing discriminant.

## 7. Scope of the no-go and the remaining positive criterion

For arbitrary \(M\ge2\), every construction assembled from integral tensor,
exterior, or symmetric functors, reversal projectors, diagonal pullback and
finite transverse jets, bilinear Poisson/intersection pairings, and perfect
trace-dual changes has the following dichotomy:

1. it stays in the antisymmetric sector and retains the factor `M`;
2. it maps integrally to the symmetric sector and lands in `MS`, missing
   the primitive target line by index `d`; or
3. it reaches `Q` only after a denominator, coefficient height, covolume,
   or discriminant divisible by `d` is introduced.

Accordingly, a positive construction must supply a genuinely symmetric
connecting morphism before the commutator projection.  Its integral
discriminant must be `o(M)` (ideally bounded), its image must have nonzero
component on `Q`, and it must create contact faster than the degree and
height used to define it.  Exteriorizing the existing Eisenstein
congruence, taking its diagonal normal jet, or applying a perfect pairing
does not meet any of these requirements.

## 8. Reproducibility

`tools/check-commutator-to-symmetric-transfer.py` verifies exactly:

- the Smith form `(1,1,1,2)` of the integral reversal splitting;
- `alt o iota=2` and annihilation of `A` by diagonal multiplication;
- (1.4) and the least denominator `M/gcd(M,2)` for every tested `M`;
- the Fitting factor `M` on the commutator line;
- the diagonal and first-normal-jet identities; and
- factorization of `M` from a genuine two-variable Poisson bracket.

The checker ranges over \(2\le M\le32\) and the representative congruence
moduli `120,240,264,691,1000`; Sections 2--5 prove the identities for every
integer `M`.
