# The bounded Krylov frame gives the global quotient metric bound

## Status

- THEOREM: if the initial Padé/return Krylov frame and its inverse have
  archimedean norm at most exp(H_L), then the full depth-T framed companion
  has norm at most exp(H_L) q^(T/2) T^O(1).
- THEOREM: the filtered high quotient inherits the same bound; no extra
  T-dependent selector is needed.
- METRIC PROGRESS: on the bounded etale grid of Notes 773 and 886,
  H_L=O_m(L log L), so the candidate ideal-valued pushout satisfies the
  required global quotient metric bound.
- OPEN: verify that the actual global chain map preserves the bounded
  Krylov frame rather than replacing it by a principal generator of the high
  Fitting ideal.

## 1. Bounded initial frame

At every archimedean grid point, write the two-row Airy Krylov block as

  K_T=K_0 C^T,

where C is the algebraic rank-two companion and K_0 is the two-row return
frame. The etale grid stays in a fixed compact subset avoiding the
discriminant and det(S_L)=0. Therefore

  ||K_0||, ||K_0^(-1)|| <= exp(H_L),                       (1.1)

with H_L=O_m(L log L). The endpoint line transition of Note 886 changes H_L
only by the same Padé cost and is independent of T.

## 2. Companion norm

Purity of the cubic Airy L-polynomial gives, at every complex embedding,

  ||C^T|| <= q^(T/2) (T+1)^c,                             (2.1)

for an absolute fixed exponent c. This includes the repeated-root limiting
case by the usual Jordan polynomial factor.

Combining (1.1) and (2.1),

  ||K_T|| <= exp(H_L) q^(T/2) (T+1)^c,
  ||K_T^(-1)|| <= exp(H_L) q^(-T/2) (T+1)^c

on the corresponding filtered quotient after removing the fixed Tate
normalization. Only the first inequality is needed for the complex upper
bound.

## 3. Filtered quotient bound

Let V_1 be the marked first filtered line and V_2 the rank-two Airy quotient.
The bounded endpoint/Krylov frame identifies V_1 and V_2 with the fixed
Cartan/companion model by matrices of norm and inverse norm exp(H_L).
Taking the quotient by V_1 cannot increase the operator norm by more than
the product of these two condition numbers. Hence the high quotient section
has norm

  log ||Q_T||_infty <= (T/2) log q + 2 H_L + O(log(T+1)).    (3.1)

The constant 2 can be absorbed into O_m(L log L). This is a quotient-line
estimate; no Smith generator or right kernel vector of height T log q is
chosen.

## 4. Grid and all embeddings

The two-centre/Hermite grid of Note 773 keeps every archimedean lift inside
fixed compact etale charts. The finite-map height of the algebraic Padé frame
and the line transition is O_m(L log L). Thus (3.1) holds simultaneously at
all complex embeddings, with the same leading T coefficient.

At the selected finite place, Notes 877 and 883 identify the quotient with
the Cartan chain and give the high Fitting valuation 2T/3+O(1). Combining
the finite and complex ledgers leaves the conditional margin

  (2/3-1/2) T log q - O_m(L log L)-O(log T).

This is exactly the metric inequality required by Note 843, now for the
ideal-valued residual receiver rather than a principal scalar.

## 5. Remaining strictness

The estimate is proved for the explicit companion/Cartan receiver and the
Padé line transition. To apply it to Schanuel, the global filtered chain map
must identify the actual Hermite cross-Fitting ideal with I_L and preserve
the bounded frame at every grid point. A map which is only determinant-level
does not satisfy this statement by Note 880.

