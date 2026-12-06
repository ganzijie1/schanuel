# The full framed companion removes the naive source kernel

## Status

- **THEOREM:** the full framed companion has an explicit block-power formula
  with a unit boundary coordinate and the same (C^T) Airy block.
- **REDUCTION:** using this full framed object, the residual source-kernel
  problem is replaced by a filtered cokernel problem with a canonical unit
  boundary selector.
- **TARGET:** attach the Padé cofactor line to this framed receiver while
  retaining the cross-Fitting quotient.

## 1. Explicit framed power

Let

  C = [[0,1],[-delta,tau]],
  u = (1,0),
  Phi_hat = [[1,u],[0,C]].

Since the upper-left block is the identity, direct block multiplication gives

  Phi_hat^T = [[1, u S_T], [0,C^T]],
  S_T = I + C + ... + C^(T-1).                         (1.1)

The identity is valid over the coefficient ring, including when `C-I` is not
invertible; no geometric-series denominator is introduced.

## 2. Filtered cokernel

Let (B_T=\widehat\Phi^T) and filter its target by the first boundary
coordinate. The boundary graded piece is represented by the unit (1), and
the quotient graded piece is represented by (C^T). Consequently the
associated filtered Fitting data are

  first Airy ideal  J_T = Fitt_1(C^T),
  high quotient    Q_T = (det C^T) J_T^(-1),

while the boundary selector has norm one in the fixed framed basis. The
source of the full matrix is free and (B_T) is generically invertible, so
there is no residual generic source kernel analogous to `ker(M_T U_L)`.

The extension entry is retained in the upper-right block `u S_T`; it is not
discarded when passing to the filtered quotient. The quotient computation is
therefore filtered, not an ordinary determinant computation.

## 3. Candidate map from the Padé block

The map of Note 894 should be replaced by a map into the framed target whose
Airy projection is (M_TU_L) and whose boundary component is (eta_L).
On the generic fibre this target has full rank, while its filtered quotient
still records (Q_T). The desired determinant-line section is the image of
the Padé cofactor boundary under this map.

The remaining compatibility equation is a finite matrix identity: the
boundary row and the two Airy rows must be sent to the corresponding three
rows of (B_T), up to a filtered-unimodular gauge. If this identity holds on
the global etale open, the unit boundary selector and the (T/2) quotient
metric coexist in one receiver without principalizing a source kernel.

## 4. Limitation

The block formula (1.1) does not by itself prove the global Padé attachment.
The unresolved part is now narrower: construct the filtered map to (B_T)
and prove its generic determinant section is the cross-Fitting Plücker
section rather than the full balanced determinant.

