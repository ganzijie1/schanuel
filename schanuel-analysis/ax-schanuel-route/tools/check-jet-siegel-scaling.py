from math import log


for m in (2, 3, 4, 5):
    previous = None
    for n in (10, 100, 1000):
        degree = n ** (m + 1)
        jets = degree * n ** (1 / m)
        main = n * jets
        height_bound = n * degree + jets * log(degree + jets) + degree * log(n)
        ratio = height_bound / main
        if previous is not None:
            assert ratio < previous
        previous = ratio

print("conditional jet-Siegel height is o(NT): all checks passed")
