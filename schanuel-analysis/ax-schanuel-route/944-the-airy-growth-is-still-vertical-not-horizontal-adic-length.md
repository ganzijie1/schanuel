# The Airy growth is still vertical, not horizontal adic length

Status: THEOREM for the Padé truncation limit and characteristic-zero base
change; BARRIER for the current exceptional-intersection exit.

Normalized diagonal Padé pairs satisfy

    P_L - exp(x) Q_L in (x^(2L+1)),
    Q_L(0)=1.

Therefore, modulo every fixed power of the complex maximal ideal, the Padé
residual ideals eventually agree with the genuine exponential residual
ideal. Adjacent levels are compatible because

    P_L Q_(L+1) - P_(L+1) Q_L in (x^(2L+1)).

This gives a genuine horizontal inverse limit, but its limit is only the
original residual ideal I_exp. In the selected simple circuit Note 430 gives

    I_exp = m,

so all intersection truncation lengths remain one.

The Airy high quotient does not change this complex support. A local bordered
equation of the form

    p^(b_T) mu_L

has large vertical length over the p-adic integral ring, but after base
change to C the scalar p^(b_T) is a unit and the ideal becomes simply
(mu_L). Hence increasing T supplies no unbounded m-adic length and no fixed
positive-dimensional complex support.

The exact Padé congruences and the disappearance of the p-power factor over
Q are checked in
`tools/check_pade_horizontal_limit_vertical_loss.py`.

Consequently Notes 503, 527, and 813 cannot yet be invoked. The remaining
new theorem must transfer the vertical Airy quotient into genuine horizontal
m-adic multiplicity, for example by producing compatible modules H_N whose
complex Fitting ideals satisfy

    length R_N/(Fitt_0(H_N)+I_exp R_N) -> infinity.

Neither the positive Arakelov degree nor the compatible Padé approximation
alone implies this transfer.
