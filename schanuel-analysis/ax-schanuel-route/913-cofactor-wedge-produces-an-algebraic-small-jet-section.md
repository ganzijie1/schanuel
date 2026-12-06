# The cofactor wedge produces an algebraic small-jet section

## Status

THEOREM for the cancellation identity; REDUCTION for its use in the
Pade/Hermite construction; TARGET for the uniform height and nonvanishing
estimates.

## 1. The exact residual identity

For each Pade channel i, write

    nu_i = P_i - y Q_i,
    mu   = y exp(-x) - 1,
    s_i  = y(exp(-x) P_i - Q_i).

The elementary identity from Note 841 is

    s_i = nu_i + P_i mu.                                  (1.1)

Here nu_i and P_i are algebraic functions on the circuit chart, while s_i
is the marked exponential period row with Pade-small jets.

## 2. Two-channel exterior cancellation

For two channels define the algebraic section

    G_ij = P_i nu_j - P_j nu_i.

Substituting (1.1) gives the exact identity

    G_ij = P_i s_j - P_j s_i.                              (2.1)

The residual mu cancels because P_i P_j - P_j P_i = 0.  The left side is
algebraic, so it is eligible for specialization and the product formula; the
right side is a linear combination of the genuinely small period rows.

This is the missing same-line operation: it does not append an external
comparison determinant and it does not principalize a Fitting ideal.

## 3. Jet transfer

Let D^alpha be any finite collection of algebraic derivations on an etale
chart. Differentiating (2.1) gives

    D^alpha G_ij
      = sum_(beta+gamma=alpha) binom(alpha,beta)
          (D^beta P_i D^gamma s_j
           - D^beta P_j D^gamma s_i).                    (3.1)

No derivative of mu appears. If the Pade packet satisfies

    max_(i,|gamma|<T) |D^gamma s_i(p)| <= J_L exp(-S_L),

and the algebraic coefficient derivatives obey

    max_(i,|beta|<T) |D^beta P_i(p)| <= H_L,

then

    |D^alpha G_ij(p)|
       <= 2^|alpha| H_L J_L exp(-S_L),  |alpha|<T.        (3.2)

Thus the algebraic section inherits the full small-jet packet without ever
asserting that a fixed algebraic residual vanishes at the generic point.

## 4. Nonvanishing and relation to the two-channel splitter

The section G_ij is nonzero provided the two algebraic coefficient pairs
(P_i,nu_i) and (P_j,nu_j) are not proportional in the circuit function
field. The primitive three-channel Pade frame of Note 841 supplies a direct
test at the base point: its boundary/Airy initial matrix has determinant -1,
so at least one such 2 by 2 wedge is nonzero.

The moving cofactor ratio t=C_i/C_j from Note 775 can now be used to split
the two channel coefficients by the unimodular packet

    (F,D_t F) = (t u + v, u).

The wedge section is therefore compatible with the saturated two-channel
Farey carrier at the coefficient level. This is the precise algebraic place
where the Hasse splitter and the period cancellation meet.

## 5. Remaining quantitative theorem

The identity (2.1) closes the formal same-line cancellation, but a complete
Schanuel proof still needs uniform estimates for the actual selected packet:

1. S_L must dominate the derivative-growth and specialization height;
2. the wedge must remain primitive after the Farey/Hermite elimination; and
3. its algebraic specialization must satisfy the strict product-formula
   inequality, equivalently the two-radius bound of Notes 907--908.

These are quantitative/global issues. The residual-jet obstruction itself is
removed by (2.1), and the checker tools/check_cofactor_wedge_cancellation.py
verifies the identity and its first-jet Leibniz form symbolically.
