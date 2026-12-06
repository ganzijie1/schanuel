# Fixed forms cannot make a spanning basis small: the permutations must live on a flag variety

Status: THEOREM for the fixed-form determinant obstruction; CORRECTION to
the direct reading of Note 979.  Notes 981--982 further correct the proposed
geometric exit: a finite packet cannot escape a nonlinear exceptional
subvariety, and a proper flag condition does not itself produce an Ax germ.

## 1. Fixed-form basis obstruction

Let `E` be a number field, let `L_1^(w),...,L_N^(w)` be one fixed
independent system of local linear forms, and let `c_(i,w)` satisfy

    sum_i c_(i,w)=0.                                     (1.1)

For `N` linearly independent algebraic points `x_1,...,x_N`, put their
columns in a matrix `X`. At every nonarchimedean place, the ultrametric
determinant bound gives

    product_j max_i |L_i^(w)(x_j)|_w
      >=|det(L^(w))det X|_w.                             (1.2)

At an archimedean place, Hadamard gives the same inequality up to
`N^(-N/2)`. Multiplication by the twisted factors `Q^(-c_(i,w))` does not
change the determinant because of (1.1). Taking the product over all places
and using the product formula for `det X` yields

    product_j H_(L,c,Q)(x_j)
      >=N^(-N/2) Delta_L.                               (1.3)

Consequently a spanning basis cannot satisfy

    H_(L,c,Q)(x_j)
      <N^(-1/2) Delta_L^(1/N) Q^(-delta)                 (1.4)

for every `j` and any `delta>0,Q>1`.

This is the elementary determinant core behind the Subspace Theorem. It
also shows why the permutation packet of Note 979 cannot be inserted into
Theorem 2.1 by allowing the local forms to depend silently on `J`.

## 2. Correct geometric packaging

Let `Gr(k,V)` be the Grassmannian and `Fl(V)` the complete flag variety.
The pairs

    (F,J) with the J-plane transverse to the top k-step of F             (2.1)

form an open incidence variety `U` in `Fl(V) x Gr(k,V)`. The unit blocks
of Note 979 are rational points of this one variety, and the minors of
`P_r` are the pullbacks of its Plücker/Schubert coordinates.

The varying local channels must be represented by one adelic line bundle
and one finite family of global sections on `U`. Then the applicable input
is the Evertse--Ferretti Subspace Theorem for projective varieties (or an
equivalent Faltings--Wüstholz product theorem), whose conclusion is a
proper exceptional subvariety of `U`, not a pointwise choice of unrelated
linear subspaces.

### TARGET FLAGGED KATZ--PADE EXCEPTIONAL INTERSECTION

Construct on the closure of `U`:

1. the Plücker line carrying the middle Newton degree `S_(r,k)log 7`;
2. the quotient-Padé sections whose Schubert coordinates are the minors of
   Notes 977--978;
3. integral metrics in which rational `x_r`-scaling and factorial content
   cancel by the product formula;
4. an `o(r^2)` residual transition bound; and
5. an algebraic small-point family which cannot be contained in any of the
   bounded-degree exceptional subvarieties, together with an
   arithmetic-to-analytic propagation theorem producing an exponential
   atypical germ.

Notes 976 and 978 supply items 1 and the nonvanishing part of 2. Note 970
supplies the candidate transition bound. Items 3 and 5 are the remaining
arithmetic-geometric work.

## 3. Corrected Ax--Schanuel exit

Proper containment in a flag exceptional subvariety does not imply a
Schubert/character incidence.  Note 982 gives the elementary nonlinear
obstruction: every finite packet lies in a proper hypersurface.  Note 981
(`flag-exceptional-subvarieties-do-not-yet-give-an-ax-germ`) gives the
typing obstruction: ordinary Ax--Schanuel requires a positive-dimensional
germ in the exponential graph and the atypical inequality

    dim Z_E < dim A+r.

The minimal circuit intersection is currently isolated, so neither the
germ nor this inequality follows from Evertse--Ferretti.  A valid exit must
therefore construct an EXPONENTIAL ATYPICAL-LIFT, or realize the whole
Katz--Pade flag as a genuine VHS/VMHS period map with the required maximal
germ theorem and transport of Hodge weak specialness to an integer
exponential character.

The checker `tools/check_fixed_form_spanning_determinant_obstruction.py`
verifies (1.2)--(1.3) in exact rational and p-adic valuation models.
