# A filtered asymmetric column map couples theta to all Padé remainders

Status: THEOREM for the chain-map criterion and quotient determinant;
TARGET for realizing its quotient block by the complete p=7 Katz ordering.

Let A and B be the s by 2s algebraic row blocks of Note 951 and put

    R=A-exp(x)B.

Let U and V be two integral column transformations used respectively on the
A and B blocks. Assume there is an s by s matrix C such that

    B U = C B V.                                          (1.1)

Then an allowed row operation gives the exact identity

    det[ A U ; B V ]
      = det[ A U-exp(x) C B V ; B V ]
      = det[ R U ; B V ].                                 (1.2)

Thus all s Padé remainder rows survive although the upper and lower column
maps are different.

To identify the finite divisor, set W=UV^(-1) and choose a source basis in
which B=[I_s,0]. Condition (1.1) says that W preserves the B-row flag and has
block form

    W = [ C  0 ; D  E ].                                  (1.3)

Block elimination yields

    det[ A W ; B ] = det(E) det[ A ; B ].                 (1.4)

The determinant sees only the action E on ker(B), namely the filtered
quotient block. The full determinant det(W)=det(C)det(E) is not inserted as
an external comparison factor. Equations (1.2)--(1.4) are checked in
`tools/check_filtered_asymmetric_pade_theta_chain_map.py`.

This supplies the exact interface missing from Notes 945--955. A successful
construction now needs integral maps U_n,V_n for the full staircase such
that:

1. their relative map preserves the denominator/Hermite flag as in (1.1);
2. the quotient block E_n is the complete p=7 Katz--Bockstein ordering block,
   with determinant depth k_n from Note 955;
3. C_n and the off-diagonal D_n have primitive, controlled global height;
4. after the fixed circuit comparison, E_n is the unwanted low-slope Airy
   coordinate, so T_n=3k_n selects the high quotient.

Unlike a common column transformation U=V, this asymmetric filtered map can
retain every complex small row while supporting a nonsplit class.  It is not
automatically nonsplit: Note 959 proves that the class of D is measured by
the Sylvester cokernel coker(X |-> E X-X C).  In particular, residual spectral
matching between C and the nonunit part of E is necessary.
