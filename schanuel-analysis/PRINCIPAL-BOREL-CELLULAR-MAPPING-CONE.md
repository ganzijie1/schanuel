# Principal-Borel cellular mapping-cone target

## 1. Exact periodic principal Borel form

Reverse the interleaved variable order and write

```text
x_1=r_(n-1), x_2=p_(n-1), ..., x_(2n-1)=r_0, x_(2n)=p_0.
```

Then the flag ideal is

```text
K_A = product_(j=1)^n (x_1,...,x_(2j))^2
    = Borel(x_2^2 x_4^2 ... x_(2n)^2).                (1)
```

Thus its Borel generator has the periodic data `lambda_j=2j,d_j=2`. This is
the same even-column periodicity already seen in the wall-tableau model.

## 2. Available cellular resolution

Sinefakopoulos, *On Borel fixed ideals generated in one degree*, Theorem
3.11, constructs for every principal Borel ideal `Borel(m)` a shellable
polyhedral cell complex `Q(m)` supporting its minimal free resolution:

https://arxiv.org/abs/math/0702629

The complex is the subcomplex of a regular subdivision of the degree simplex
whose vertices are precisely the Borel generators lying below `m`.  Its
inductive construction glues resolutions of successive prefix-ideal
products along their intersections. For (1), these are exactly the factors
`(x_1,...,x_(2j))^2`.

Consequently the target mapping cone need not be invented abstractly. The
periodic principal-Borel complex `Q(x_2^2...x_(2n)^2)` is a geometric model
whose vertices are the flag monomials and whose gluing order agrees with the
additive-layer induction.

## 3. Match with the source Newton filtration

The integral node projector theorem separates every interior source layer
using two upward shifts and leaves only the highest two layers as boundary
data. On the target side, deleting the last periodic factor in (1) is the
same one-layer induction, while the intersection term in the cellular
gluing is a two-layer boundary complex.

The `A=2` `Sym^2` defect packet is therefore the first nontrivial cell of
this intersection complex. Its three color vertices and the factorial
Smith content `2` match the second Newton correction.

This is a target-side identification, not yet a proof of source strictness.
The remaining theorem is to construct a cellular chain map from the
factorial-path Plucker filtration to `Q(m)` and prove that its relative
two-layer boundary maps have unit Fitting ideal after structural
localization. Shellability and the known resolution then supply all higher
target-side confluence automatically.
