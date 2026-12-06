# The naive augmented square exposes the residual kernel to be killed

## Status

- **THEOREM:** the Padé cofactor row and the companion Airy projection form
  an exact augmented chain map.
- **BARRIER:** the two-term augmented target still has a one-dimensional
  generic source kernel; merely adjoining the boundary row does not produce
  the desired residual completion.
- **TARGET:** add the marked Cartan/Yoneda differential that kills this
  kernel by a unit without choosing its growing source generator.

## 1. Exact augmented map

With (pi_A), (Sigma_L), (U_L), and (M_T) as in Note 893, define

  F^+_(L,T): A^4 -> A^2 + A,
  F^+_(L,T)(v) = (M_T pi_A(v), beta_L(v)).

Then

  F^+_(L,T) Sigma_L = (M_T U_L, 0).                       (1.1)

The identity uses both (pi_ASigma_L=U_L) and
(eta_LSigma_L=0). It is therefore a genuine chain map from the Padé
source presentation to the augmented companion/boundary presentation.

## 2. Generic rank calculation

At a generic point, `M_T` is invertible, (pi_A) is surjective, and
(eta_L) is independent of the two Airy rows. Hence (F^+_{L,T}) has rank
three and its kernel is one-dimensional. The restriction of (F^+) to
(operatorname{im}(Sigma_L)) has the same rank because (Sigma_L) has rank
three.

Thus the augmented square alone gives no new rank-one cancellation: the
companion source kernel remains present in the target resolution. This is the
same kernel whose primitive integral vector has height (T\log q) in Note
875.

## 3. Required Cartan completion

The full target must therefore contain an additional degree (-2) Cartan
term and differential

  K_(L,T) -> A^3,

whose image is the companion kernel and whose marked endpoint coefficient is
a unit. The resulting three-term target has generic exactness in the Airy
directions and leaves only the intended residual cokernel line. Its
determinant section is then the mapping-cone section of Note 892, while the
Cartan left selector supplies a bounded dual norm.

The image of this differential must be specified as a module map over the
global coefficient ring. Writing down the primitive kernel vector alone is
not acceptable, since clearing its denominators costs (T\log q).

## 4. Consequence

Notes 893--894 remove all ambiguity about the chain-map degrees. The exact
remaining construction is a Cartan resolution of the companion kernel,
glued to the augmented square with a unit endpoint map. If this resolution
is produced with the bounded marked metric, the determinant-functor section
and the (T/6) product-formula margin follow.

