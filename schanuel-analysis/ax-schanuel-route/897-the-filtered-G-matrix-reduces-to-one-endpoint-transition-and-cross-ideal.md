# The filtered G-matrix reduces to one endpoint transition and the cross ideal

## Status

- **REDUCTION:** the full-rank matrix (G_{L,T}) of Note 896 supplies the
  filtered companion quotient; modulo the actual cross-Fitting ideal, its
  boundary row is the same quotient class as the Padé period row.
- **THEOREM (local):** at the marked finite fibre, the remaining transition
  between the (G)-boundary line and the Cartan endpoint line is a unit.
- **OPEN (global):** prove that this unit transition extends over the whole
  bounded grid with height (O(L\log L)) and no (T)-dependent divisor.

## 1. The filtered matrix and its quotient

Use the row decomposition of Note 896:

  G_(L,T) = [ M_T U_L ; R_L + h_T M_T U_L ].

The top two rows carry the companion Fitting ideals (J_T,D_T). The last row
is a boundary complement, and the lower unipotent term does not alter the
quotient. Hence the filtered high quotient of (G_{L,T}) is the same

  Q_T = D_T J_T^(-1)

as the intrinsic companion quotient.

## 2. Cross-Fitting replacement of the boundary row

On the etale chart of Note 885, write the algebraic boundary row and the
period row in the retained (B)-flag. Their difference has selected
coordinates generating (I_L). Therefore, in the filtered quotient

  A[1/p]/I_L,

the algebraic cofactor boundary row and the analytic period boundary row have
the same class. Replacing the last row of (G_{L,T}) by the cofactor line
therefore changes the determinant section only by the ideal (I_L), not by
an additional scalar generator.

## 3. Endpoint transition

At the marked finite fibre, Notes 876--877 identify the Cartan endpoint with
the Airy return line, while Note 845 identifies the (G)-boundary row with
the algebraic cofactor line. Thus their transition is a unit (u_{L,v}).
Note 886 bounds its fixed divisor and Padé height by (O(L\log L)), with no
Frobenius-depth term.

If the same transition is valid on every grid overlap, the determinant-line
section obtained from (G_{L,T}) has simultaneously:

1. finite high order (2T/3+O(L\log L));
2. complex quotient norm (T/2+O(L\log L)+o(T)); and
3. nonzero generic fibre, because (G_{L,T}) is generically invertible.

## 4. Exact remaining global statement

The last same-period theorem can now be stated without hidden matrix choices:

> On the bounded cofactor-etale grid, the endpoint transition between the
> (G_{L,T})-boundary line and the marked Cartan line is a filtered unit whose
> total adelic height is (O_m(L\log L)), uniformly in (T).

This is the remaining input before the product-formula/Ax--Schanuel exit.

