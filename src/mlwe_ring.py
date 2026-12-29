# Self-test fixture: negacyclic multiply on toy parameters.
def negacyclic_mul(a, b, n, q):
    res = [0] * n
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            k = i + j
            if k >= n:
                res[k - n] = (res[k - n] - x * y) % q
            else:
                res[k] = (res[k] + x * y) % q
    return res

