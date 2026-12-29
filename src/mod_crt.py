# Self-test fixture: toy modular arithmetic stub.
def garner(xp, xq, p, q):
    u = pow(p, -1, q)
    return xp + p * (((xq - xp) * u) % q)

