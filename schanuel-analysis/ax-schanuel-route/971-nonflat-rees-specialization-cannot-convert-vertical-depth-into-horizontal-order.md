# Nonflat Rees specialization cannot convert vertical depth into horizontal order

Status: THEOREM for coherent Rees, derived, blow-up, and Fitting
constructions over a mixed-characteristic circuit ring; SHARP TARGET for any
surviving exceptional-intersection bridge.

Let `O` be a characteristic-zero DVR with uniformizer `pi`, fraction field
`K`, and put

    A=O[[mu_1,...,mu_d]],       A_K=K[[mu_1,...,mu_d]].       (1.1)

The previous flat-base-change obstruction did not exclude the possibility
that a nonflat Rees or derived-specialization construction might turn a
large `pi`-adic filtration into a large horizontal order. It cannot do so
within the coherent algebraic category described below.

## 1. Coherent and derived localization kill the vertical layers

Localization `O -> K` is flat. Hence for every bounded complex `C` of
finitely generated `A`-modules,

    C tensor_O^L K = C tensor_O K.                         (1.2)

Every cohomology class killed by a power of `pi`, every `pi`-Bockstein
extension, and every cone supported on `V(pi)` becomes zero after (1.2).
This remains true if `C` was produced by a nonflat operation before the
final localization: only the resulting coherent complex matters.

For a finitely presented module, Fitting ideals commute with base change.
Thus

    Fitt_i(M) A_K = Fitt_i(M tensor_O K).                  (1.3)

In particular a factor `pi^b` in a minor is a unit over `A_K`; its exponent
cannot contribute to horizontal support or multiplicity.

## 2. The p-adic Rees algebra becomes trivial on the generic fibre

For the filtration `F^j M=pi^j M`, its nonnegative Rees module is

    Rees_pi(M)=sum_(j>=0) pi^j M t^j.                     (2.1)

After tensoring with `K`, multiplication by `pi^j` is an automorphism, so

    Rees_pi(M) tensor_O K = M_K[t].                       (2.2)

The filtration has become the constant filtration. Likewise the ideal
`I=(pi,mu_1,...,mu_d)` satisfies `I A_K=A_K`. Therefore its blow-up and
deformation to the normal cone restrict to the identity/trivial family on
the characteristic-zero generic fibre. Their exceptional divisor is
vertical and cannot acquire horizontal support there.

## 3. Exact Taylor-order criterion

Write a nonzero series

    f=sum_alpha a_alpha mu^alpha in A.                    (3.1)

Since every nonzero `a_alpha in O` remains nonzero in `K`,

    ord_mu(f in A_K)
      =min{|alpha|:a_alpha !=0}.                          (3.2)

The valuations `v_pi(a_alpha)` do not occur in (3.2). Consequently
`ord_mu(f_K)>=b` holds if and only if every coefficient with `|alpha|<b`
is exactly zero in `O`, not merely highly divisible by `pi`.

Applied to a matrix `B(mu)`, equation (3.2) holds for each normalized minor.
Thus a vertical depth `b_r=Theta(r^2)` can yield a horizontal multiplicity
of that order only if the filtered cross-minors satisfy the exact jet
identities

    partial^alpha det_minor(B)(0)=0
       for every |alpha|<b_r.                            (3.3)

Congruences modulo `pi^b`, Bockstein length, positive arithmetic degree,
and a nonsplit class over `O` do not imply (3.3).

## 4. Consequence for the Katz--Pade packet

Notes 967--970 construct a tensorial filtered cross-adjugate with
`Theta(r^2)` selected `7`-adic quotient length and `o(r^2)` transition
height. The present theorem shows that applying Rees, nearby-cycle,
derived-tensor, blow-up, or deformation-to-the-normal-cone functors to that
vertical filtration does not by itself produce the horizontal formal arc
needed by Ax--Schanuel.

There are now only two coherent exits:

1. **Exact mixed-jet exit.** Construct a genuinely `mu`-dependent bordered
   matrix whose characteristic-zero cross-minors obey (3.3). This is an
   interpolation/normal-function identity, not a divisibility statement.
2. **Adelic exceptional-subspace exit.** Keep the place-dependent filtered
   quotient and use an adelic subspace theorem to force a proper algebraic
   subspace or subgroup. The conclusion is geometric rather than a claimed
   conversion of vertical length into horizontal multiplicity.

This sharpens the remaining bridge: any proposed construction must display
either exact characteristic-zero jet vanishing or a genuine adelic
exceptional-subspace theorem. A Rees label alone is no longer sufficient.

The checker `tools/check_nonflat_rees_vertical_horizontal_no_go.py` verifies
the localization, Taylor-order, mixed-minor, and blow-up-chart models.
