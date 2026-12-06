"""Check the Green/nome contraction and its integral leading-coefficient cost."""

import mpmath as mp


mp.mp.dps = 50
target_lambda = mp.mpf(-1) / 2
tau = 1j * mp.ellipk(1 - target_lambda) / mp.ellipk(target_lambda)

# The modular S transform sends the cusp lambda=1 to lambda=0.
tau_cusp = -1 / tau
q_cusp = mp.e ** (mp.pi * 1j * tau_cusp)
theta2 = mp.jtheta(2, 0, q_cusp)
theta3 = mp.jtheta(3, 0, q_cusp)
transformed_lambda = (theta2 / theta3) ** 4

assert abs(transformed_lambda - (1 - target_lambda)) < mp.mpf("1e-45")
assert mp.mpf("0.21190863378402") < abs(q_cusp) < mp.mpf("0.21190863378404")

boundary = mp.log(864) / 2
raw_factor = abs(q_cusp) * boundary
integral_factor = 16 * raw_factor

assert raw_factor < 1
assert integral_factor > 11

print("raw cusp nome contracts, but the integral leading coefficient 16 reverses the sign")
