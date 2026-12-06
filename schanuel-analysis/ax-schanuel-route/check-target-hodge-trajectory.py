"""Check the Hodge-normalized Rankin--Cohen trajectory at lambda=-1/2."""

from math import gcd, log

import mpmath as mp


mp.mp.dps = 50
target = mp.mpf(-1) / 2
tau = 1j * mp.ellipk(1 - target) / mp.ellipk(target)
nome = mp.e ** (mp.pi * 1j * tau)
theta2 = mp.jtheta(2, 0, nome)
theta3 = mp.jtheta(3, 0, nome)
computed_lambda = (theta2 / theta3) ** 4
rho = abs(theta3**4) * mp.im(tau)

assert abs(computed_lambda - target) < mp.mpf("1e-45")
assert mp.mpf("0.95054034718707") < rho < mp.mpf("0.95054034718708")


def transition(p: list[int], r: int) -> list[int]:
    result = [0] * (r + 2)
    for j, coefficient in enumerate(p):
        for i, value in (
            (j - 1, 2 * j),
            (j, r - 3 * j),
            (j + 1, 2 * r - 3 * j),
            (j + 2, 2 * j - 2 * r),
        ):
            if 0 <= i <= r + 1:
                result[i] += coefficient * value
    return result


def content(p: list[int]) -> int:
    return gcd(*(abs(value) for value in p))


def log_abs_at_minus_half(p: list[int]) -> float:
    degree = len(p) - 1
    numerator = sum(
        coefficient * (-1)**j * 2**(degree - j)
        for j, coefficient in enumerate(p)
    )
    assert numerator != 0
    return log(abs(numerator)) - degree * log(2)


# G_6=Y(X^2-XY+Y^2), in ascending powers of lambda.
p = [0, 1, -1, 1]
r = 3
initial_log_value = log_abs_at_minus_half(p)
checkpoints = {}

for stage in range(1, 501):
    image = transition(p, r)
    divisor = content(image)
    p = [value // divisor for value in image]
    r += 1
    if stage in (100, 200, 500):
        checkpoints[stage] = (
            stage * float(mp.log(rho))
            + log_abs_at_minus_half(p)
            - initial_log_value
        )

assert 211.4 < checkpoints[100] < 211.6
assert 495.0 < checkpoints[200] < 495.2
assert 1456.8 < checkpoints[500] < 1457.1

print("target Hodge trajectory expands through 500 primitive Rankin--Cohen stages")
