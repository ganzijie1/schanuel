"""Check the exact Bernoulli-to-spectrum normalization at lambda=-1/2."""

from fractions import Fraction
import importlib.util

import mpmath as mp


spec = importlib.util.spec_from_file_location(
    "transition", "check-level4-bernoulli-transition.py"
)
transition = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(transition)
tower = transition.tower


for weight in range(6, 81, 2):
    _, _, content = transition.global_polynomial(weight)
    bernoulli_factor = Fraction(2**weight - 1, 2 * weight)
    bernoulli_factor *= tower.bernoulli_number(weight)
    exponent, _, _ = tower.global_theta_lattice_audit(weight)
    assert content == abs(bernoulli_factor.numerator)
    assert bernoulli_factor.denominator == 2 ** (tower.v2(weight) + 2)
    assert exponent == tower.v2(weight) + 3


mp.mp.dps = 60
target_q = -mp.mpf(
    "0.0253199133662851868666269711106802025040489877318671800752592"
)
x_coefficients, z_coefficients = tower.theta_generators(250)


def evaluate(coefficients: list[int], value: mp.mpf) -> mp.mpf:
    return mp.fsum(mp.mpf(coefficient) * value**j
                   for j, coefficient in enumerate(coefficients))


target_x = evaluate(x_coefficients, target_q)
target_y = 16 * evaluate(z_coefficients, target_q)
assert abs(target_y / target_x + mp.mpf("0.5")) < mp.mpf("1e-50")

rho = -target_q
for weight in range(6, 43, 2):
    coefficients, _, content = transition.global_polynomial(weight)
    exponent, _, _ = tower.global_theta_lattice_audit(weight)
    affine_value = mp.fsum(
        mp.mpf(coefficient) * mp.mpf("-0.5")**j
        for j, coefficient in enumerate(coefficients)
    ) / content
    odd_eisenstein = mp.fsum(
        mp.mpf(tower.sigma_power(n, weight - 1)) * rho**n
        for n in range(1, 250, 2)
    )
    spectral_value = (
        -mp.mpf(2)**exponent * odd_eisenstein
        / (content * target_x**(weight // 2))
    )
    assert abs(affine_value - spectral_value) < mp.mpf("1e-45")

print("Bernoulli content cancels the factorial scale in the target spectrum")
