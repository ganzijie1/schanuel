# The boundary complement has a filtered DVR normal form with no T-source cost

## Status

- **THEOREM:** at the selected DVR, the boundary-complement matrix (G_{L,T})
  has a filtered normal form whose Airy block has ordinary Smith entries
  (pi^{a_T},pi^{b_T}), together with the boundary unit 1.
- **CONSEQUENCE:** the high quotient order (b_T=2T/3+O(1)), the unit
  endpoint, and the fixed source complement are present in one presentation.
- **REDUCTION:** the remaining global issue is only the adelic transport of
  this filtered normal form to the cross-Fitting section.

## 1. Source basis adapted to (U_L)

At the good finite place, choose the integral right inverse (V_L) of Note
849 and a primitive kernel column (n_L) of (U_L). Then

  (U_LV_L=I_2,qquad U_Ln_L=0.)

The (3\times3) source matrix

  (P_L=(V_L\mid n_L)

is unimodular after the fixed Padé comparison ideal. In this basis,

  (U_LP_L=[I_2\mid0],qquad M_TU_LP_L=[M_T\mid0].       \tag{1.1})

The source complement is independent of (T).

## 2. Boundary row normalization

Since (R_L) complements (U_L) in (S_L),

  (R_Ln_L=\text{unit}

at the selected residue fibre. After multiplying the last source basis vector
by this fixed unit and subtracting a combination of the first two rows, the
bottom row of (G_{L,T}) becomes

  ([0\ 0\ 1]

in the quotient presentation. The term (h_TM_TU_L) disappears under the
same row operation by Note 898.

## 3. Filtered Smith form

If the ordinary Smith exponents of (M_T) are

  (a_T=T/3+O(1),qquad b_T=2T/3+O(1),)

then filtered-unimodular row and column operations give

  (G_{L,T}\sim_{mathrm{fil}}
    \operatorname{diag}(\pi^{a_T},\pi^{b_T},1).           \tag{3.1}

The last diagonal entry is the primitive boundary/Yoneda entry. Quotienting
by that unit leaves the two Airy invariant factors; taking the filtered colon
quotient by the first one leaves the high order (b_T=2T/3+O(1)). The full
determinant has order (a_T+b_T)=T+O(1), as it must.

No vector of height (T\log q) appears in (3.1): the source basis (P_L)
comes from (U_L), and the only level-dependent data are the two Smith
exponents of (M_T).

## 4. Global interpretation

The fixed Padé height of (P_L) and the endpoint unit are (O_m(L\log L)).
Therefore (3.1) is the exact local acceptance test for the global filtered
determinant section. The cross-Fitting identification of Note 885 must now
transport this section over the adelic grid; it does not require a new local
Cartan resolution or a growing source selector.
