# Full jets of the cofactor wedge neither detect an Ax germ nor beat the height ledger

Status: THEOREM for coherence and the direction of the jet-ideal chain;
EXPLICIT NO-GO for `m^N not_subset I` detection; CRITICAL-WALL THEOREM for
the unsaturated Pade/grid ledger.  This audits the full-jet target at the
end of Note 990 using Notes 774, 780, 789, and 913.

## 1. What the full cofactor-wedge jets actually form

On a smooth etale chart let `D_(<T)` be the sheaf of algebraic differential
operators of order `<T`, and let

    A_L=(G_(ij,L))_(i,j),
    G_(ij,L)=P_(i,L) nu_(j,L)-P_(j,L) nu_(i,L).        (1.1)

For each fixed scale `L` define

    J_(L,T)=D_(<T) A_L
           =(D^alpha G_(ij,L): |alpha|<T).             (1.2)

Since `D_(<T)` is locally finite free as an `O`-module on an etale chart,
`J_(L,T)` is a coherent ideal.  It is independent of a change of etale
coordinates when (1.2) is defined using all differential operators, rather
than one arbitrarily selected list of partial derivatives.

The nesting direction is

    J_(L,T) subset J_(L,T+1).                          (1.3)

Thus for fixed `L` this is an ascending chain and stabilizes.  Locally, if
one nonzero generator `G` has order `e` at a point, then its derivatives of
order `e` include a unit, so

    J_(L,e+1)=O.                                       (1.4)

At the `Qbar`-generic circuit point of Note 774 every nonzero algebraic
`G_(ij,L)` has nonzero value and is already a unit.  Therefore

    J_(L,1)=O                                          (1.5)

there.  Numerical smallness of `G_(ij,L)(p)` does not change this ideal-
theoretic fact.

If `L` varies with `T`, the ideals `J_(L(T),T)` need not be nested and are
not reductions of one finite presentation.  Coherence at each scale is not
the inverse-system compatibility of Note 813.

## 2. Full wedge jets do not detect non-primary intersection ideals

Even granting exact vanishing of every jet in (1.2), the proposed
implication to the local exponential ideal is false.

Take

    R=C[[x]],       m=(x),       I=(x),
    G_T=x^T.                                             (2.1)

Then

    D^a G_T(0)=0       for every 0<=a<T,                (2.2)

and the full derivative ideal is

    (G_T,DG_T,...,D^(T-1)G_T)=(x).                      (2.3)

These ideals are coherent, proper, and even constant in `T`.  Nevertheless

    m^N subset I       for every N>=1,                  (2.4)

so `R/I` is the reduced point and has no positive-dimensional germ.

The same example can be embedded as one coordinate of any regular local
ring, with the remaining coordinates included in `I`.  Hence no formal
property of the full jets of an auxiliary scalar wedge can prove

    m^N not_subset I(W intersect Gamma_exp).            (2.5)

What is missing is a comparison morphism from the jet-Fitting system of the
bordered complex to the *actual quotient* `R/I`, with a proved lower bound
on its Loewy length.  Smallness or vanishing of an auxiliary `G_T` alone
contains no such comparison.

There is also a simple fixed-section obstruction.  For `G=x^e`,

    D_(<T)(G)=(x^(e-T+1))   for 1<=T<=e,
    D_(<e+1)(G)=R.                                      (2.6)

Thus differentiating a fixed section destroys, rather than deepens, its
zero ideal.

## 3. The exact unsaturated Pade/grid critical wall

Let `L` denote the diagonal Pade scale.  The bounded-centre estimates used
in Note 913 have the following leading ledger for all jets of order `<T`,
with `0<T<2L`:

    raw selected saving       S_(L,T)
       =(2L-T)log L+O(L),                              (3.1)
    coefficient height       h_coeff
       =L log L+O(L),                                  (3.2)
    algebraic evaluation     h_eval
       >= L log Q+O(L)                                 (3.3)

in the standard unsaturated homogeneous evaluation.  Formula (3.1) is the
linear derivative loss behind the estimate
`-(2-theta)L log L` for `T=theta L`.  Formula (3.2) is sharp at leading
order: Note 789 gives exactly

    P_L(0) [z^(2L+1)]E_L(z)=+-1/(2L+1),                (3.4)

so the factorial coefficient lattice contains no uncharged `L log L`
reserve.  Formula (3.3) is Note 780's degree-times-centre-height term.

Taylor transfer in Note 774 requires, at best,

    log Q >= S_(L,T)/T+O(1).                           (3.5)

Ignore the positive cofactor rank charge `s log Q`; this only makes the
comparison more favourable.  There are two cases.

### Case `T<=L`

Equations (3.3)--(3.5) give

    h_eval >= (L/T)S_(L,T)+O(L) >= S_(L,T)+O(L).        (3.6)

The grid evaluation alone consumes the selected saving.

### Case `L<T<2L`

Now include the sharp coefficient height.  The possible leading margin is

    M(L,T)=S_(L,T)-h_coeff-(L/T)S_(L,T).                (3.7)

Writing `theta=T/L`, its `L log L` coefficient is

    (2-theta)(1-1/theta)-1
      =2-theta-2/theta.                                (3.8)

For `1<theta<2`,

    max_(1<theta<2)(2-theta-2/theta)
      =2-2sqrt(2)<0.                                   (3.9)

Thus the coefficient plus grid height strictly exceeds the saving by a
positive multiple of `L log L` for every possible proportional jet order.
At the endpoints the deficit is again one full `L log L` unit.

Consequently no choice of `T` makes the unsaturated cofactor-wedge jet
packet satisfy Note 774's strict slope.  The omitted two-centre rank,
Leibniz factor `2^T`, number of multi-jets, and other conjugates only worsen
the inequality.

## 4. A simpler degree-versus-jet interpretation

For a nonzero Pade certificate with contact order `M`, restriction to the
Pade base curve has degree at least `M`.  Asking for all jets below
`T<=M` therefore gives the raw slope inequality

    degree >= M >= T.                                  (4.1)

But Note 774 requires the strict reverse inequality after adding channel
and coefficient costs.  This is the geometric form of the calculation in
Section 3: ordinary high contact and ordinary evaluation degree grow
together.  A strict surplus can only come from a separately proved
primitive saturation or finite-place divisor that survives in the
normalized jet quotient.

## 5. Verdict and corrected target

1. The full derivative ideals of the cofactor wedges are coherent, but for
   fixed scale they form a stabilizing ascending chain and become the unit
   ideal after the first nonzero Taylor coefficient.
2. Scale-dependent wedges do not automatically form a compatible nested
   Fitting system.
3. Even a compatible family with all `<T` jets zero does not imply
   `m^N not_subset I`; (2.1)--(2.4) are an explicit counterexample.
4. The available Pade smallness, coefficient height, and etale-grid
   evaluation remain strictly subcritical for every `T` in the ordinary
   unsaturated ledger.

A viable theorem must construct one compatible bordered complex over the
completed circuit ring and prove that its truncated cokernels map
nontrivially into `R/I` with Loewy length tending to infinity.  It must also
provide a primitive arithmetic gain not already reciprocal to the Pade
coefficient height.  Applying all derivations to the scalar wedges does
neither.

The checker `tools/check_cofactor_wedge_full_jet_no_go.py` verifies the
derivative-ideal examples, exact Pade leading-coefficient criticality, and
the optimized height deficit.
