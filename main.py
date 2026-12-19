import os
from math import gcd, isqrt

_s = bytearray(b"\x01") * 1000
for _i in range(2, 32):
    if _s[_i]:
        _s[_i * _i:: _i] = b"\x00" * len(_s[_i * _i:: _i])
PRIMES = [i for i in range(2, 1000) if _s[i]]


def is_prime(n):
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1


def factor(n, out):
    for p in PRIMES:
        if p * p > n:
            break
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        if n == 1:
            return
    r = isqrt(n)
    if r * r == n:
        sub = {}
        factor(r, sub)
        for p, e in sub.items():
            out[p] = out.get(p, 0) + 2 * e
        return
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def sigma(x):
    f = {}
    factor(x, f)
    s = 1
    for p, e in f.items():
        s *= (p ** (e + 1) - 1) // (p - 1)
    return s


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outd = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(inp)[0]
    data = open(os.path.join(inp, name), "rb").read().split()
    cache = {}
    lines = []
    for tok in data[1:1 + int(data[0])]:
        x = int(tok)
        v = cache.get(x)
        if v is None:
            v = cache[x] = sigma(x)
        lines.append(str(v))
    os.makedirs(outd, exist_ok=True)
    base = os.path.splitext(name)[0] + ".out"
    with open(os.path.join(outd, base), "w") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
