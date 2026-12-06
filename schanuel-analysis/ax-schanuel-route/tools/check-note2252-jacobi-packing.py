from math import exp


def gain(D, w, c, J, kappa):
    return J*D/w*kappa*kappa*(1-(1+c)*kappa)**(D-1)


for D in range(2, 25):
    for w in (1.0, 3.0, 20.0):
        for c in (0.25, 1.0, 3.0):
            J = 0.7
            opt = 2/((1+c)*(D+1))
            exact = (4*J*D/(w*(1+c)**2*(D+1)**2)
                     *((D-1)/(D+1))**(D-1))
            assert abs(gain(D, w, c, J, opt)-exact) < 1e-14
            for h in (-1e-4, 1e-4):
                assert gain(D, w, c, J, opt+h) <= exact*(1+1e-10)

# Large-D asymptotic and exponential weight collapse.
for D in (100, 1000, 10000):
    w, c, J = 2.0, 0.8, 1.3
    exact = (4*J*D/(w*(1+c)**2*(D+1)**2)
             *((D-1)/(D+1))**(D-1))
    asymp = 4*exp(-2)*J/(w*(1+c)**2*D)
    if D == 10000:
        assert abs(exact/asymp-1) < 1e-3

B = 0.8
vals = []
for T in range(1, 30):
    D, w = 3*T+4, B**(-T)
    vals.append(4*exp(-2)/(w*D))
assert vals[-1] < vals[0]/1000

print("note2252 Jacobi packet packing constant and T-scale collapse verified")
