# A finite Pluecker packet cannot escape a projective exceptional subvariety

Status: BARRIER to the direct reading of Notes 979--980; THEOREM for the
finite-set obstruction; REFINED TARGET for a valid exceptional-intersection
exit.

## 1. Elementary finite-set obstruction

Let `X subset P^M` be a positive-dimensional irreducible projective
variety and let `P={p_1,...,p_s}` be any finite subset of `X`.  For every
`p_i`, choose a hyperplane `H_i` through `p_i` which does not contain `X`.
Then

    F=product_i H_i                                             (1.1)

vanishes on every point of `P` but does not vanish identically on `X`.
Thus every finite packet is contained in a proper hypersurface section of
`X`, regardless of whether its homogeneous representatives linearly span
the ambient vector space.

For the coordinate fixed points of `Gr(k,r)` this is completely explicit.
If `p_J` are the Pluecker coordinates and `binom(r,k)>1`, then

    F=product_J p_J                                             (1.2)

vanishes at every coordinate `k`-plane, but is not identically zero on
the Grassmannian: a generic Vandermonde `k`-plane has all maximal minors
nonzero.

Therefore the spanning statement of Note 979 defeats one proper **linear
subspace**, but it cannot defeat the proper algebraic subvariety allowed
by Evertse--Ferretti's projective-variety Theorem 2.1.

## 2. The precise quantifier supplied by Evertse--Ferretti

For a fixed projective variety `Y`, fixed weights `c`, and fixed
`delta>0`, Theorem 2.1 produces finitely many homogeneous polynomials
`F_1,...,F_t`, none identically zero on `Y`, such that for every sufficiently
large `Q` there is one index `i=i(Q)` for which the **entire** small set at
that `Q` lies in `Y cap {F_i=0}`.

This is stronger than a pointwise exceptional set, but it still gives no
contradiction for the finite packet of Note 979: one of the `F_i` may
contain the whole packet.  Linear spanning is irrelevant to a nonlinear
equation of degree greater than one.

## 3. What a valid density exit must provide

A projective-variety exit now requires one of the following genuinely
stronger inputs.

1. **Zariski-dense algebraic small points.**  For a fixed `Y_r` and fixed
   weights, construct algebraic points `y_m` which remain Zariski dense
   after passage to each of the finitely many possible exceptional
   colour classes, parameters `Q_m -> infinity`, and one uniform
   `delta>0` with

       H_(Q_m,c)(y_m) <= Q_m^(E_Y(c)-delta).                    (3.1)

2. **Degree-unisolvent packet.**  Use the explicit degree bound for the
   exceptional `F_i` and construct a packet not contained in any
   hypersurface of that degree.  The present `binom(r,k)` coordinate packet
   is far too small for the published bound
   `deg F_i <= (4 dim(Y)+3)deg(Y)/delta`.

3. **Return to a linear theorem with fixed forms.**  Then spanning is the
   right escape criterion, but Note 980 proves that one fixed normalized
   form system cannot make a whole basis strictly small.  Any successful
   version must add a coupled nonsplit coordinate, rather than merely
   rename the point-dependent permutations as fixed forms.

An analytic circuit germ is not by itself an input to the arithmetic
theorem: its values need not be algebraic.  To use Ax--Schanuel after the
arithmetic exceptional theorem, one must first build an algebraic family
of auxiliary points satisfying (3.1), and then prove that the resulting
exceptional equation pulls back identically along the exponential germ.
That arithmetic-to-analytic propagation is now the exact remaining bridge.

The checker `tools/check_finite_plucker_packet_hypersurface.py` verifies
the explicit obstruction (1.2) on exact Grassmannian coordinate points and
constructs a Vandermonde point at which the same polynomial is nonzero.

