# A two-radius multicenter factor can match the T/6 margin

## Status

- **REDUCTION:** a two-radius/multicenter Schwarz estimate would bypass scalar
  principalization if its capacity gain is charged to the same filtered
  determinant line.
- **THEOREM (numerical form):** if the outer/inner radius ratio grows like a
  positive power of (L), (O(L)) selected contacts contribute an
  (O(L\log L)) small-value term.
- **TARGET:** construct such a two-radius domain on the cofactor circuit and
  prove the filtered evaluation determinant remains primitive.

## 1. The desired inequality

Let (Delta_{L,T}) be the filtered evaluation section obtained from the
cross-Fitting packet and the companion quotient. Suppose it is controlled on
an outer analytic domain (\Omega_{\rm out}) and evaluated on an inner domain
(\Omega_{\rm in}), with (N_L) selected Hermite/multicenter conditions. A
Schwarz estimate would give

  `log ||Delta||_in <= log ||Delta||_out
      - N_L log(R_out/R_in)`.                         (1.1)

The arithmetic finite/complex comparison contributes the positive line
degree

  `T/6 log q - A_m L log L - o(T)`.                    (1.2)

To retain a strict exceptional-intersection surplus, it is enough that

  `N_L log(R_out/R_in) > A_m L log L + o(T)`.            (1.3)

This estimate uses the quotient norm of the filtered line and never asks for
a scalar generator of (J_T^{-1}).

## 2. Polynomial radius growth

If (N_L\asymp L) and

  `R_out/R_in >= L^rho`  for some `rho>0`,

then the left side of (1.3) is at least

  `rho N_L log L = rho c L log L`.                      (2.1)

Thus a fixed positive two-radius exponent can match the entire Padé/grid
height budget. The required domain is not a fixed local disk: it must contain
the selected dilation/multicenter packet while avoiding the cofactor and
Airy discriminants.

## 3. Filtered primitivity requirement

The outer-domain determinant must be formed before principalizing (J_T). A
valid construction must verify:

1. the evaluation map is a morphism of the filtered row module;
2. its finite Fitting minors retain the ordered (a_T,b_T) layers;
3. the cross-Fitting Plücker ideal remains nonzero on the selected packet;
4. the outer norm uses the companion quotient metric, not a scalar Smith
   generator; and
5. collision and horizontal-divisor costs are (O(L\log L)).

If these hold, (1.1) supplies the missing exponential smallness while the
positive quotient-line degree supplies the finite-place side.

## 4. Ax--Schanuel exit

For infinitely many (L), a nonzero filtered section with the estimate
(1.1) and unbounded selected contact produces an analytic residual germ on
the circuit. The Ax--Schanuel dimension inequality then forces its tangent
space into the exponential graph, yielding the residual arc excluded by the
minimal defect-one circuit.

The remaining theorem is therefore geometric/analytic: build the
polynomially expanding two-radius domain and prove filtered evaluation
primitivity on it.

