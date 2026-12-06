import mpmath as mp


mp.mp.dps = 50


def lambda_at_a(a):
    q = -mp.e ** (-a)
    return (mp.jtheta(2, 0, q) / mp.jtheta(3, 0, q)) ** 4


a_b = mp.findroot(lambda a: lambda_at_a(a) + mp.mpf("0.5"), (3.5, 3.8))
q_b = -mp.e ** (-a_b)
x_b = mp.jtheta(3, 0, q_b) ** 4

a_rest = 15 / (a_b * abs(x_b))
a_odd = 3 / (a_b * abs(x_b))
c_rest = 4 * mp.log(a_rest) + mp.mpf("5.5")
c_odd = 4 * mp.log(a_odd) + mp.mpf("5.5")

assert abs(lambda_at_a(a_b) + mp.mpf("0.5")) < mp.mpf("1e-45")
assert abs(a_rest / a_odd - 5) < mp.mpf("1e-45")
assert abs(c_rest - c_odd - 4 * mp.log(5)) < mp.mpf("1e-45")

print("a_b =", mp.nstr(a_b, 30))
print("X_b =", mp.nstr(x_b, 30))
print("A_rest, C_rest =", mp.nstr(a_rest, 30), mp.nstr(c_rest, 30))
print("A_odd, C_odd =", mp.nstr(a_odd, 30), mp.nstr(c_odd, 30))
