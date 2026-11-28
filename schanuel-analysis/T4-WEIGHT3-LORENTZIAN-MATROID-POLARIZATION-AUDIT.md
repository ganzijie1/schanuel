# T4 weight-three Lorentzian and matroid polarization audit

## 0. Result

Lorentzian polynomials, matroid Chow rings, Khovanskii--Teissier
inequalities and Timorin's mixed Hodge--Riemann relations do provide an
exact geometric model of the four-step rank vector

    (1,2,2,1).

They do not, by themselves, provide the missing independent rank-two
arithmetic polarization for the two Kummer labels.

The smallest non-diagonal model is the binary cubic

    F(X,Y) = X Y (X+Y).

Its apolar Poincare-duality algebra has graded ranks `(1,2,2,1)`.  It is
also proportional to the intersection-volume cubic of the type `A2` full
flag variety (the exact intersection polynomial is `3F`).  Thus this is not
merely a formal cubic: it is an actual projective Hodge--Riemann example.

For an integral ample class `L=a u+b v`, the exact comparison is

    D = a^2+a b+b^2,
    Smith(L:A1->A2) = (1,D),
    det(Hodge metric on A1) = D.

Consequently its determinant-level metric gain divided by the integral
Lefschetz return is

    sqrt(D)/D = 1/sqrt(D) <= 1/sqrt(3) < 1

for positive coprime integers `a,b`.  The Hodge metric is positive, but it
is made from the same intersection owner and has no strict normalized
surplus.

The uniform-matroid Lorentzian polynomial does not repair this.  The basis
generating polynomial of `U_(3,4)` is `e3(z1,z2,z3,z4)`, and on the grouped
two-label slice `(X,X,Y,Y)` it is `2F`.  Its apparent factor two is exactly
the covolume two of the grouping lattice.  After support normalization the
same ratio `1/sqrt(D)` remains.

## 1. Exact four-step algebra

Let `u=d/dX` and `v=d/dY` act on `F`.  The apolar relations include

    u^3 = v^3 = 0,
    u^2-u v+v^2 = 0,
    u^2 v-u v^2 = 0.

Using `s=u^2 v=u v^2`, integral bases are

    A0=<1>,  A1=<u,v>,  A2=<u^2,v^2>,  A3=<s>.

The perfect pairing `A1 x A2 -> A3` and multiplication by
`L=a u+b v` are respectively

    J = [[0,1],[1,0]],

    M_L = [[a+b,a],
           [b,a+b]].

The gcd of the entries of `M_L` is one when `gcd(a,b)=1`, while

    det(M_L)=D=a^2+a b+b^2.

Hence the Smith factors are exactly `(1,D)`.

The raw Lefschetz form on `A1` is

    Q_L = J M_L
        = [[b,a+b],
           [a+b,a]],

with determinant `-D`.  It has signature `(1,1)`, as predicted by the
Lorentzian Hessian theorem.  In fact the Hessian of `F` at `(a,b)` is
`2 Q_L`.

## 2. Primitive signature and positive Hodge metric

Put

    ell = (a,b),
    p   = (a(a+2b), -b(2a+b)).

Then

    Q_L(ell,p)=0,
    Q_L(ell,ell)=V=3 a b(a+b),
    Q_L(p,p)=-V D.

Thus the primitive line is negative for the raw form, and sign reversal on
that line gives the positive Hodge metric.  In the orthogonal basis
`(ell,p)` it is `diag(V,V D)`.  Since the determinant of the change-of-basis
matrix is `-V`, its determinant in the integral label basis is exactly `D`.

This calculation exposes two distinct facts which must not be conflated:

1. Hodge--Riemann gives genuine positivity after the Lefschetz/primitive
   sign rule.
2. The positive metric and the return map are built from the same `L` and
   the same top-degree functional.  Their exact integral normalization has
   ratio `1/sqrt(D)`, not a free gain.

There is also a dimension obstruction.  In any Lefschetz algebra with
Hilbert vector `(1,2,2,1)`, the degree-one primitive dimension is

    dim(A1)-dim(L A0) = 2-1 = 1.

Therefore Hodge--Riemann positivity on the primitive part cannot itself be
a rank-two positive form on the two-label plane.  A positive form on all of
`A1` additionally uses the ample line and the sign-changing Hodge-star
construction.  It is a same-owner completion.  To obtain a rank-two
primitive space one must enlarge `dim(A1)` to at least three, changing the
owner and its cost ledger.

## 3. Actual geometric host

For the complete flag variety `Fl(1,2;3)=SL3/B`, the six Schubert cells have
length distribution `(1,2,2,1)`.  If `u,v` are the two fundamental ample
classes, the Weyl dimension formula gives

    dim V_(n a,n b)
      = ((n a+1)(n b+1)(n(a+b)+2))/2.

Comparing its leading term with Riemann--Roch gives

    int_(SL3/B) (a u+b v)^3 = 3 a b(a+b).

This is exactly the volume polynomial encoded above.  Hence classical,
mixed and polytope Hodge--Riemann theory all apply to a genuine integral
Poincare-duality lattice.

Substituting `a=log(2)` and `b=log(3)` only produces a real Kahler class in
this fixed geometric ring.  It does not turn `u,v` into Kummer extension
classes, construct a regulator, or give a comparison morphism from the
flag intersection lattice to the two-logarithm mixed-Tate object.  The
geometric owner is therefore real but arithmetically unattached.

## 4. Uniform-matroid slice and support normalization

The basis generating polynomial of the uniform matroid `U_(3,4)` is

    B(z1,z2,z3,z4) = e3(z1,z2,z3,z4).

It is Lorentzian.  At `(1,1,1,1)` its Hessian is `2(J_4-I_4)`, with
eigenvalues

    6,-2,-2,-2.

Thus even in the full four-variable model the theorem gives one positive
ample direction and three negative primitive directions, not a positive
form on the full label space.

Group the variables by the saturated embedding

    C(X,Y) = (X,X,Y,Y).

Then

    B(C(X,Y)) = 2 X Y(X+Y),
    C^t C = 2 I_2,
    covol(C)=sqrt(det(C^t C))=2.

The restricted Hodge metric is scaled by two, so its determinant-volume is
`2 sqrt(D)`.  Dividing by both the grouping support covolume `2` and the
same Lefschetz return index `D` gives

    (2 sqrt(D))/(2 D) = 1/sqrt(D).

The matroid lift is therefore a duplicated support realization of the same
binary owner.  It does not manufacture an uncharged arithmetic direction.

The matroid Chow-ring theorem is stronger than this example in breadth: it
gives Poincare duality, hard Lefschetz and Hodge--Riemann relations for any
matroid and strictly submodular Lefschetz class.  But its form is still the
degree map applied to products in that same Chow ring.  Even for a realizable
matroid, no theorem in this package supplies a morphism that identifies two
primitive Chow classes with the selected Kummer extensions and controls the
integral regulator/support norm.  Such a correspondence would be additional
arithmetic input, not a consequence of matroid Hodge theory.

## 5. Why Khovanskii--Teissier and mixed HR do not change the scale

Khovanskii--Teissier/Alexandrov--Fenchel inequalities, Lorentzian Hessian
signature, and Timorin's mixed Hodge--Riemann theorem all control signs and
log-concavity.  They do not give an absolute lower scale independent of the
chosen top-degree functional.

Indeed replacing a volume polynomial `F` by `c F`, `c>0`, preserves the
apolar quotient, the Lorentzian property, hard Lefschetz and every signature,
while scaling the bilinear form by `c`.  Thus signature theory alone cannot
prove an inequality of the form `lambda_min(q)>C^2` until a canonical
integral normalization and the comparison cost `C` are both fixed.  In the
integral model above, multiplying the top functional by an integer `c`
also multiplies its two-dimensional covolume cost by `c`; it cannot be used
as a terminal surplus.

Timorin's mixed theorem allows different ample/polytope factors in the
product, but the mixed form remains a polarization of the same volume
polynomial.  It can improve conditioning for a selected real cone; it does
not create a new motivic regulator owner or an uncharged integral return.

## 6. Exact transfer verdict

The reviewed theories supply:

- an actual `(1,2,2,1)` geometric Lefschetz object;
- a canonical primitive signature rule;
- exact log-concavity and mixed-intersection inequalities;
- torsion-free integral Chow lattices in the matroid setting.

They do not supply:

- two independent arithmetic weight-two owners attached to `log(2),log(3)`;
- a Kummer-to-Chow or Kummer-to-polytope regulator comparison;
- a rank-two primitive positive space inside the minimal Hilbert vector;
- a strict lower eigenvalue bound after Smith and support normalization.

Accordingly these theories are valuable certification tools for a future
arithmetic owner, but are not themselves that owner.

## 7. Machine-readable status

    MINIMAL_LORENTZIAN_CUBIC: X*Y*(X+Y)
    APOLAR_HILBERT_VECTOR: (1,2,2,1)
    RAW_HESSIAN_SIGNATURE: (1,1)
    DEGREE_ONE_PRIMITIVE_RANK: 1
    PRIMITIVE_RANK_TWO_IN_MINIMAL_MODEL: FALSE
    LEFSCHETZ_RETURN_SMITH: (1,a^2+a*b+b^2)
    HODGE_METRIC_DETERMINANT: a^2+a*b+b^2
    SUPPORT_NORMALIZED_VOLUME_GAIN: 1/sqrt(a^2+a*b+b^2)
    POSITIVE_INTEGRAL_AMPLE_GAIN_LE_ONE_OVER_SQRT3: TRUE
    U34_GROUPED_SLICE: 2*X*Y*(X+Y)
    U34_GROUPING_COVOLUME: 2
    U34_POST_SUPPORT_GAIN: 1/sqrt(a^2+a*b+b^2)
    MATROID_CHOW_INDEPENDENT_ARITHMETIC_OWNER: NOT_CONSTRUCTED
    STRICT_TERMINAL_SURPLUS: FALSE
    SCHANUEL_PROVED: FALSE

## 8. Primary sources

- P. Branden and J. Huh, *Lorentzian Polynomials*, Annals of Mathematics
  192 (2020), arXiv:1902.03719.  In particular, the Hessian of a nonzero
  Lorentzian polynomial has exactly one positive eigenvalue on the positive
  orthant, and matroid basis generating polynomials belong to the theory:
  https://arxiv.org/abs/1902.03719
- K. Adiprasito, J. Huh and E. Katz, *Hodge Theory for Combinatorial
  Geometries*, Annals of Mathematics 188 (2018), arXiv:1511.02888,
  Theorem 1.4 and the mixed statement Theorem 8.9:
  https://arxiv.org/abs/1511.02888
- C. Eur, *Simplicial Generation of Chow Rings of Matroids*, Journal of
  the European Mathematical Society 26 (2024), arXiv:1905.07114, for the
  integral monomial basis, volume polynomial and degree-one HR framework:
  https://arxiv.org/abs/1905.07114
- V. A. Timorin, *An Analogue of the Hodge--Riemann Relations for Simple
  Convex Polytopes*, Russian Mathematical Surveys 54 (1999), especially
  Theorems 5.1.1, 5.3.1 and 5.7.1:
  https://doi.org/10.1070/RM1999v054n02ABEH000134

## 9. Reproduction

Run

    python computations/check_t4_weight3_lorentzian_matroid_polarization.py

The checker verifies the apolar relations, Hessian signature, primitive
orthogonal decomposition, Smith factors, exact Hodge determinant,
support-normalized inequality and the `U_(3,4)` grouped slice.
